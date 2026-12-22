"""Fusion 360 script: the drawer box cut list, laid out on the plywood.

Shows the 1695 x 1220 offcut and the 2440 x 1220 sheet flat, side by side, as
cut-list-drawer-boxes.md describes. Every part is a body in its place, coloured
by type and labelled with its final and rough sizes. Each part sits inside its
rough (4 mm oversize) footprint. Each piece of ply is grey with the parts cut out
of it, so everything grey is waste: saw kerfs, trimming margins, length offcuts,
the spare at the end of each strip and the left over.

Each piece of ply is cut into strips 560 wide straight across its 1220 width; each
strip is then ripped into rough parts, widest first, from its straight edge. Every
part is then trimmed to size on the MFT.

The plan below must match cut-list-drawer-boxes.md: change both together.
Run from Utilities > Add-ins > Scripts and Add-ins.
"""

import traceback

import adsk.core
import adsk.fusion

MM = 0.1  # the Fusion API works in centimetres

PLY_T = 11.4            # "12 mm" plywood, measured
KERF = 2.5              # track saw
ALLOW = 4               # rough parts are this much oversize in each direction
SHEET_W = 1220
STRIP = 560             # every strip is cut this wide, straight across the sheet
SHEET_SPACING = 300     # gap between the two pieces of ply in the view

# Part types: name, final length (along the strip), final width (across it)
PARTS = {
    "B": ("Bottom", 547, 534),
    "DS": ("Double side", 553, 317),
    "DF": ("Double front", 524, 317),
    "DB": ("Double back", 524, 292),
    "S": ("Single side", 553, 142),
    "F": ("Single front", 524, 142),
    "K": ("Single back", 524, 117),
}

# The plan: each piece of ply with its strips, rough parts in the order they come off
PLAN = [
    ("Offcut 1695 x 1220", 1695, [
        (1, ["B", "B", "K"]),
        (2, ["B", "B", "K"]),
        (3, ["B", "B", "K"]),
    ]),
    ("Sheet 2440 x 1220", 2440, [
        (4, ["B", "DB", "K", "K", "K"]),
        (5, ["DS", "S", "S", "S", "S", "S", "S"]),
        (6, ["DS", "S", "S", "S", "S", "S", "S"]),
        (7, ["DF", "F", "F", "F", "F", "F", "F"]),
    ]),
]

COLOURS = {
    "Bottom": (255, 0, 200),        # magenta
    "Double side": (140, 60, 255),  # purple
    "Double front": (255, 140, 0),  # orange
    "Double back": (0, 200, 60),    # green
    "Single side": (255, 30, 30),   # red
    "Single front": (255, 225, 0),  # yellow
    "Single back": (0, 110, 255),   # blue
    "Waste": (128, 128, 128),       # grey
}


class Flat:
    """Maps flat-lay coordinates (x along the sheet, y across it, z up; mm) to model cm."""

    def __init__(self, z_up):
        self.z_up = z_up

    def point(self, x, y, z=0):
        if self.z_up:
            return adsk.core.Point3D.create(x * MM, y * MM, z * MM)
        return adsk.core.Point3D.create(x * MM, z * MM, -y * MM)

    def plane(self, comp):
        return comp.xYConstructionPlane if self.z_up else comp.xZConstructionPlane


def dot(p, v):
    return p.x * v.x + p.y * v.y + p.z * v.z


def slabs(flat, comp, name, rects, cut_from=None):
    """Ply-thick blocks over (x0, x1, y0, y1) rectangles, top face at z = 0.

    Makes one new body from the first rectangle, or cuts all of them out of cut_from.
    """
    sketch = comp.sketches.add(flat.plane(comp))
    sketch.name = name
    lines = sketch.sketchCurves.sketchLines
    for x0, x1, y0, y1 in rects:
        pts = [sketch.modelToSketchSpace(flat.point(x, y)) for x, y in
               ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
        first = lines.addByTwoPoints(pts[0], pts[1])
        last = first
        for p in pts[2:]:
            last = lines.addByTwoPoints(last.endSketchPoint, p)
        lines.addByTwoPoints(last.endSketchPoint, first.startSketchPoint)
    profiles = adsk.core.ObjectCollection.create()
    for i in range(sketch.profiles.count):
        profiles.add(sketch.profiles.item(i))

    normal = sketch.xDirection.crossProduct(sketch.yDirection)
    lo, hi = sorted((dot(flat.point(0, 0, -PLY_T), normal), dot(flat.point(0, 0, 0), normal)))
    ops = adsk.fusion.FeatureOperations
    extrudes = comp.features.extrudeFeatures
    inp = extrudes.createInput(profiles,
                               ops.CutFeatureOperation if cut_from else ops.NewBodyFeatureOperation)
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(
        adsk.core.ValueInput.createByReal(lo))
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(hi - lo))
    if cut_from:
        inp.participantBodies = [cut_from]
    feature = extrudes.add(inp)
    feature.name = name
    sketch.isVisible = False
    if cut_from:
        return None
    body = feature.bodies.item(0)
    body.name = name
    return body


def label(flat, sketch, text, x0, x1, y0, y1, height):
    """Text on the top face, inside the given box. Returns False if Fusion refuses it."""
    try:
        inp = sketch.sketchTexts.createInput3(
            "'" + text.replace("'", "") + "'", adsk.core.ValueInput.createByReal(height * MM))
        inp.setAsMultiLine(sketch.modelToSketchSpace(flat.point(x0, y0)),
                           sketch.modelToSketchSpace(flat.point(x1, y1)),
                           adsk.core.HorizontalAlignments.CenterHorizontalAlignment,
                           adsk.core.VerticalAlignments.MiddleVerticalAlignment, 0)
        sketch.sketchTexts.add(inp)
        return True
    except Exception:
        return False


def build(flat, root, bodies):
    """Lay out the plan. bodies collects (colour name, body). Returns (counts, labels ok)."""
    counts = {}
    labels_ok = True
    y_sheet = 0
    for title, length, strips in PLAN:
        comp = root.occurrences.addNewComponent(adsk.core.Matrix3D.create()).component
        comp.name = title
        text = comp.sketches.add(flat.plane(comp))
        text.name = "Labels"
        labels_ok &= label(flat, text, title, 0, length, y_sheet + SHEET_W + 20,
                           y_sheet + SHEET_W + 120, 60)
        cut_outs = []
        x = 0
        for number, parts in strips:
            labels_ok &= label(flat, text, f"Strip {number}: {STRIP:g} wide", x, x + STRIP,
                               y_sheet - 110, y_sheet - 20, 40)
            y = 0
            for key in parts:
                name, part_l, part_w = PARTS[key]
                counts[name] = counts.get(name, 0) + 1
                # The final part, inside its rough footprint, half the allowance in from each edge
                x0, y0 = x + (STRIP - max(p[1] for p in PARTS.values())) / 2, y_sheet + y + ALLOW / 2
                rect = (x0, x0 + part_l, y0, y0 + part_w)
                cut_outs.append(rect)
                bodies.append((name, slabs(flat, comp, f"Strip {number}: {name} {part_l} x {part_w}",
                                           [rect])))
                labels_ok &= label(flat, text,
                                   f"{name} {part_l} x {part_w}  (rough {STRIP} x {part_w + ALLOW})",
                                   x0 + 10, x0 + part_l - 10, y0 + 5, y0 + part_w - 5,
                                   min(30, part_w * 0.22))
                y += part_w + ALLOW + KERF
            x += STRIP + KERF
        if length - x > 0:
            labels_ok &= label(flat, text, f"Left over {length - x:g} x {SHEET_W}", x, length,
                               y_sheet, y_sheet + SHEET_W, min(40, (length - x) * 0.2))

        # The rest of the sheet is waste: the whole piece, with the parts cut out of it
        waste = slabs(flat, comp, "Waste", [(0, length, y_sheet, y_sheet + SHEET_W)])
        slabs(flat, comp, "Parts cut out of the waste", cut_outs, cut_from=waste)
        bodies.append(("Waste", waste))
        y_sheet += SHEET_W + SHEET_SPACING
    return counts, labels_ok


def paint(design, bodies):
    """Colour the bodies. Returns "" or a description of the problem."""
    try:
        made = {}
        for name, body in bodies:
            if name not in made:
                rgba = COLOURS[name]
                appearance = design.appearances.add(name + " colour")
                appearance.color = adsk.core.Color.create(*rgba[:3], rgba[3] if len(rgba) > 3 else 255)
                made[name] = appearance
            body.appearance = made[name]
        return ""
    except Exception:
        return traceback.format_exc()


def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface

        z_up = True
        try:
            orientation = app.preferences.generalPreferences.defaultModelingOrientation
            z_up = orientation == adsk.core.DefaultModelingOrientations.ZUpModelingOrientation
        except Exception:
            pass

        app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
        design = adsk.fusion.Design.cast(app.activeProduct)
        design.designType = adsk.fusion.DesignTypes.ParametricDesignType

        bodies = []
        counts, labels_ok = build(Flat(z_up), design.rootComponent, bodies)
        problem = paint(design, bodies)

        app.activeViewport.fit()
        listing = "\n".join(f"{name}: {n}" for name, n in counts.items())
        ui.messageBox(
            f"Cut list laid out: {sum(counts.values())} parts.\n\n{listing}"
            + ("" if labels_ok else "\n\nSome labels could not be placed.")
            + (f"\n\nColouring failed:\n{problem}" if problem else "")
            + "\n\nView it from the top.",
            "Drawer box cut list")
    except Exception:
        if ui:
            ui.messageBox("Failed:\n{}".format(traceback.format_exc()))

"""Fusion 360 script: the drawer box cut list, laid out on the plywood.

Shows the 1695 x 1220 offcut and the 2440 x 1220 sheet flat, side by side, as
cut-list-drawer-boxes.md describes. Every part is a body in its place, coloured
by type and labelled with its final and rough sizes. Each part sits inside its
rough (4 mm oversize) footprint: the track saw kerfs and the trimming margins show
as gaps; waste is pale and see-through.

Each piece of ply is cut into strips 557 wide straight across its 1220 width; each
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
STRIP = 557             # every strip is cut this wide, straight across the sheet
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
    "Waste": (200, 200, 200, 90),   # pale and see-through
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


def slab(flat, comp, name, x0, x1, y0, y1):
    """A body the thickness of the ply, its top face at z = 0."""
    sketch = comp.sketches.add(flat.plane(comp))
    sketch.name = name
    pts = [sketch.modelToSketchSpace(flat.point(x, y)) for x, y in
           ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
    lines = sketch.sketchCurves.sketchLines
    first = lines.addByTwoPoints(pts[0], pts[1])
    last = first
    for p in pts[2:]:
        last = lines.addByTwoPoints(last.endSketchPoint, p)
    lines.addByTwoPoints(last.endSketchPoint, first.startSketchPoint)

    normal = sketch.xDirection.crossProduct(sketch.yDirection)
    lo, hi = sorted((dot(flat.point(0, 0, -PLY_T), normal), dot(flat.point(0, 0, 0), normal)))
    extrudes = comp.features.extrudeFeatures
    inp = extrudes.createInput(sketch.profiles.item(0),
                               adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(
        adsk.core.ValueInput.createByReal(lo))
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(hi - lo))
    feature = extrudes.add(inp)
    feature.name = name
    sketch.isVisible = False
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
        x = 0
        for number, parts in strips:
            labels_ok &= label(flat, text, f"Strip {number}", x, x + STRIP,
                               y_sheet - 110, y_sheet - 20, 45)
            y = 0
            for key in parts:
                name, part_l, part_w = PARTS[key]
                counts[name] = counts.get(name, 0) + 1
                rough_w = part_w + ALLOW
                # The final part, inside its rough footprint, half the allowance in from each edge
                x0, y0 = x + ALLOW / 2, y_sheet + y + ALLOW / 2
                bodies.append((name, slab(flat, comp, f"Strip {number}: {name} {part_l} x {part_w}",
                                          x0, x0 + part_l, y0, y0 + part_w)))
                size = min(30, part_w * 0.22)
                labels_ok &= label(flat, text, f"{name} {part_l} x {part_w}  (rough {STRIP} x {rough_w})",
                                   x0 + 10, x0 + part_l - 10, y0 + 5, y0 + part_w - 5, size)
                end = x0 + part_l + ALLOW / 2      # where the final length cut leaves off
                if x + STRIP - end > KERF:          # offcut from cutting to length
                    bodies.append(("Waste", slab(flat, comp, f"Strip {number}: length offcut",
                                                 end + KERF, x + STRIP, y0, y0 + part_w)))
                y += rough_w + KERF
            if SHEET_W - y > 0:             # left at the far edge of the strip
                bodies.append(("Waste", slab(flat, comp, f"Strip {number}: spare {SHEET_W - (y - KERF):g}",
                                             x, x + STRIP, y_sheet + y, y_sheet + SHEET_W)))
            x += STRIP + KERF
        if length - x > 0:                  # left at the end of the piece of ply
            bodies.append(("Waste", slab(flat, comp, f"Left over {length - x:g} x {SHEET_W}",
                                         x, length, y_sheet, y_sheet + SHEET_W)))
            labels_ok &= label(flat, text, f"Left over {length - x:g} x {SHEET_W}", x, length,
                               y_sheet, y_sheet + SHEET_W, min(40, (length - x) * 0.2))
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

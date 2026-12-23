"""Fusion 360 script: a router table that hangs off the end of the MFT.

Made from plywood for the Benchdogs ULTRA MFT Workstation, to cut the grooves for
the drawer box bottoms with a DeWalt D26200 fixed-base router. See router-table.md.

The top lies on the MFT for its back part, located by the dog holes, and overhangs
the end of the workstation. The router hangs under the overhang, inside a frame of
aprons; the back apron butts against the end of the workstation. An L-shaped fence
with a dust hood is clamped to the top behind the bit.

Coordinates as in the kitchen script: x along the table (left to right as you
stand at it), d away from you (0 at the end of the MFT, so the overhang is at
negative d), h up (0 on the MFT surface).

Values marked "measure" are assumptions: check them before cutting.
Run from Utilities > Add-ins > Scripts and Add-ins. Builds in a new document.
"""

import traceback

import adsk.core
import adsk.fusion

MM = 0.1  # the Fusion API works in centimetres

# --- Plywood ----------------------------------------------------------------
T = 17                  # "18 mm" ply: the carcass sheets measure 17. Measure yours.

# --- Benchdogs ULTRA MFT Workstation top --------------------------------------
MFT_W = 742             # the end the table hangs off (the top is 1126 x 742 x 18)
MFT_T = 18
MFT_SHOW = 500          # how much of the MFT to show
DOG_DIA, DOG_PITCH = 20, 96
DOG_FROM_EDGE = 35      # measure: centre of the first holes from the edges; (742 - 7 x 96) / 2

# --- Table ------------------------------------------------------------------
TABLE_L = 900           # along the end of the MFT, centred on it
OVERLAP = 290           # lying on the MFT: three rows of dog holes
OVERHANG = 470          # beyond the end of the MFT
DOG_ROWS = 3
APRON_H = 80
APRON_INSET = 100       # aprons stop this far from the ends, so clamps can grip the top
BACK_APRON_GAP = 0      # measure: from the end of the MFT top to the back apron (if the frame stands proud)

# --- Router: DeWalt D26200 fixed base ---------------------------------------
BIT_FROM_EDGE = 140     # bit centre beyond the end of the MFT
BIT_HOLE_DIA = 40       # opening in the top
BASE_DIA = 100          # measure: the router's base
BASE_T = 15             # measure
RECESS = 10             # pocket under the top for the base, leaving T - RECESS above it
SCREW_SQUARE = 61       # measure: the base screws, on a square, as the DWP611 (same router)
SCREW_DIA = 4.5         # clearance for M4; countersink from the top
MOTOR_DIA = 70          # placeholder size, for clearance only
ROUTER_H = 200

# --- Groove for the drawer bottoms (from base-cabinet-design.md) ------------
BIT_DIA = 8             # straight bit
GROOVE_FROM_EDGE = 14   # bottom edge of the box part to the groove
GROOVE_W = 11.4         # the measured "12 mm" ply
GROOVE_DEPTH = 6
FENCE_OFFSET = GROOVE_FROM_EDGE + BIT_DIA / 2     # fence face to bit centre: 18
SPACER = GROOVE_W - BIT_DIA                       # second pass, between fence and part: 3.4

# --- Fence and dust hood ----------------------------------------------------
FENCE_H = 80            # face height above the top
FENCE_BASE_D = 120
NOTCH_W, NOTCH_H = 50, 30   # opening round the bit
HOOD_D = 100            # behind the face
PORT_DIA = 36           # measure: to suit the extractor hose

SHOW_WORKPIECE = True   # a single drawer box side, part-way through its groove
WORKPIECE = (553, 142, 11.4)    # length, width, thickness

PLY = "Plywood"
MFT = "MFT top"
ROUTER = "DeWalt yellow"
BLACK = "Black"
STEEL = "Steel"
WORK = "Workpiece"
COLOURS = {
    PLY: (222, 190, 145),
    MFT: (40, 40, 42),
    ROUTER: (254, 204, 0),
    BLACK: (30, 30, 30),
    STEEL: (175, 180, 185),
    WORK: (238, 215, 175),
}


class Space:
    """Maps (x across, d depth, h up) in mm to model cm, for either model orientation."""

    def __init__(self, z_up):
        self.z_up = z_up

    def _cm(self, x, d, h):
        if self.z_up:
            return x * MM, d * MM, h * MM
        return x * MM, h * MM, -d * MM

    def point(self, x, d, h):
        return adsk.core.Point3D.create(*self._cm(x, d, h))

    def upright_plane(self, comp):
        """A plane facing you: outlines in (x, h), extruded along d."""
        return comp.xZConstructionPlane if self.z_up else comp.xYConstructionPlane

    def flat_plane(self, comp):
        """A level plane: outlines in (x, d), extruded along h."""
        return comp.xYConstructionPlane if self.z_up else comp.xZConstructionPlane


def dot(p, v):
    return p.x * v.x + p.y * v.y + p.z * v.z


def extrude(comp, sketch, name, start_pt, end_pt, cut_from=None):
    """Extrude everything in a sketch between the levels of two model points."""
    normal = sketch.xDirection.crossProduct(sketch.yDirection)
    lo, hi = sorted((dot(start_pt, normal), dot(end_pt, normal)))
    profiles = adsk.core.ObjectCollection.create()
    for i in range(sketch.profiles.count):
        profiles.add(sketch.profiles.item(i))
    ops = adsk.fusion.FeatureOperations
    extrudes = comp.features.extrudeFeatures
    inp = extrudes.createInput(
        profiles, ops.CutFeatureOperation if cut_from else ops.NewBodyFeatureOperation)
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(
        adsk.core.ValueInput.createByReal(lo))
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(hi - lo))
    if cut_from:
        inp.participantBodies = [cut_from]
    feature = extrudes.add(inp)
    feature.name = name
    sketch.name = name
    sketch.isVisible = False
    if cut_from:
        return None
    body = feature.bodies.item(0)
    body.name = name
    return body


def outline(sketch, pts):
    lines = sketch.sketchCurves.sketchLines
    first = lines.addByTwoPoints(pts[0], pts[1])
    last = first
    for p in pts[2:]:
        last = lines.addByTwoPoints(last.endSketchPoint, p)
    lines.addByTwoPoints(last.endSketchPoint, first.startSketchPoint)


def box(space, comp, name, x0, x1, d0, d1, h0, h1, cut_from=None):
    """A rectangular block (or a cut of one)."""
    sketch = comp.sketches.add(space.upright_plane(comp))
    outline(sketch, [sketch.modelToSketchSpace(space.point(x, 0, h))
                     for x, h in ((x0, h0), (x1, h0), (x1, h1), (x0, h1))])
    return extrude(comp, sketch, name, space.point(0, d0, 0), space.point(0, d1, 0), cut_from)


def upright_holes(space, comp, name, centres, dia, h0, h1, cut_from=None):
    """Round holes (or cylinders) at (x, d) centres, from height h0 to h1."""
    sketch = comp.sketches.add(space.flat_plane(comp))
    for x, d in centres:
        sketch.sketchCurves.sketchCircles.addByCenterRadius(
            sketch.modelToSketchSpace(space.point(x, d, 0)), dia / 2 * MM)
    return extrude(comp, sketch, name, space.point(0, 0, h0), space.point(0, 0, h1), cut_from)


def level_hole(space, comp, name, x, h, dia, d0, d1, cut_from):
    """A round hole running front to back, centred at (x, h)."""
    sketch = comp.sketches.add(space.upright_plane(comp))
    sketch.sketchCurves.sketchCircles.addByCenterRadius(
        sketch.modelToSketchSpace(space.point(x, 0, h)), dia / 2 * MM)
    extrude(comp, sketch, name, space.point(0, d0, 0), space.point(0, d1, 0), cut_from)


def part(space, parent, parts, name, finish, *extent):
    """A new component holding one block. Returns (component, body)."""
    comp = parent.occurrences.addNewComponent(adsk.core.Matrix3D.create()).component
    comp.name = name
    body = box(space, comp, name, *extent)
    parts.append((finish, body))
    return comp, body


def dog_holes(rows_from, rows_to):
    """(x, d) of the MFT's dog holes between two depths, in table coordinates."""
    left = (TABLE_L - MFT_W) / 2
    xs = [left + DOG_FROM_EDGE + i * DOG_PITCH
          for i in range(int((MFT_W - 2 * DOG_FROM_EDGE) // DOG_PITCH) + 1)]
    ds = [DOG_FROM_EDGE + j * DOG_PITCH for j in range(20)]
    return [(x, d) for d in ds if rows_from < d < rows_to for x in xs]


def build(space, root, parts):
    bit_x, bit_d = TABLE_L / 2, -BIT_FROM_EDGE

    # Top, with the MFT's dog holes over the part that lies on it
    top, body = part(space, root, parts, "Top", PLY, 0, TABLE_L, -OVERHANG, OVERLAP, 0, T)
    rows = [(x, d) for x, d in dog_holes(0, OVERLAP - DOG_DIA)
            if d < DOG_FROM_EDGE + DOG_ROWS * DOG_PITCH]
    upright_holes(space, top, "Dog holes", rows, DOG_DIA, 0, T, body)
    upright_holes(space, top, "Bit opening", [(bit_x, bit_d)], BIT_HOLE_DIA, 0, T, body)
    upright_holes(space, top, "Recess for router base", [(bit_x, bit_d)], BASE_DIA + 2,
                  0, RECESS, body)
    s = SCREW_SQUARE / 2
    upright_holes(space, top, "Router base screws",
                  [(bit_x + a, bit_d + b) for a in (-s, s) for b in (-s, s)], SCREW_DIA, 0, T, body)

    # Aprons under the overhang; the back one butts against the end of the MFT
    aprons = root.occurrences.addNewComponent(adsk.core.Matrix3D.create()).component
    aprons.name = "Aprons"
    x0, x1 = APRON_INSET, TABLE_L - APRON_INSET
    back = -BACK_APRON_GAP
    part(space, aprons, parts, "Back Apron", PLY, x0, x1, back - T, back, -APRON_H, 0)
    part(space, aprons, parts, "Front Apron", PLY, x0, x1, -OVERHANG, -OVERHANG + T, -APRON_H, 0)
    for side, x in (("Left", x0), ("Right", x1 - T)):
        part(space, aprons, parts, f"{side} Apron", PLY, x, x + T,
             -OVERHANG + T, back - T, -APRON_H, 0)

    # Fence: face standing on the top, base behind it, hood over the notch
    fence = root.occurrences.addNewComponent(adsk.core.Matrix3D.create()).component
    fence.name = "Fence"
    f = bit_d + FENCE_OFFSET            # working face
    n0, n1 = bit_x - NOTCH_W / 2, bit_x + NOTCH_W / 2
    hood_back = f + T + HOOD_D
    comp, body = part(space, fence, parts, "Fence Face", PLY, 0, TABLE_L, f, f + T, T, T + FENCE_H)
    box(space, comp, "Notch for bit", n0, n1, f, f + T, T, T + NOTCH_H, body)
    comp, body = part(space, fence, parts, "Fence Base", PLY,
                      0, TABLE_L, f + T, f + T + FENCE_BASE_D, T, 2 * T)
    box(space, comp, "Opening under hood", n0, n1, f + T, hood_back - T, T, 2 * T, body)
    for side, x in (("Left", n0 - T), ("Right", n1)):
        part(space, fence, parts, f"Hood {side} Side", PLY, x, x + T, f + T, hood_back,
             2 * T, T + FENCE_H)
    comp, body = part(space, fence, parts, "Hood Back", PLY, n0, n1, hood_back - T, hood_back,
                      2 * T, T + FENCE_H)
    level_hole(space, comp, "Dust port", bit_x, (3 * T + FENCE_H) / 2, PORT_DIA,
               hood_back - T, hood_back, body)
    part(space, fence, parts, "Hood Lid", PLY, n0 - T, n1 + T, f, hood_back,
         T + FENCE_H, 2 * T + FENCE_H)

    # Reference only: the MFT top, the router and the bit
    comp, body = part(space, root, parts, "MFT Top (reference)", MFT,
                      (TABLE_L - MFT_W) / 2, (TABLE_L + MFT_W) / 2, 0, MFT_SHOW, -MFT_T, 0)
    upright_holes(space, comp, "Dog holes", dog_holes(0, MFT_SHOW), DOG_DIA, -MFT_T, 0, body)

    router = root.occurrences.addNewComponent(adsk.core.Matrix3D.create()).component
    router.name = "DeWalt D26200 (reference)"
    base_top = RECESS
    parts.append((BLACK, upright_holes(space, router, "Router Base", [(bit_x, bit_d)],
                                       BASE_DIA, base_top - BASE_T, base_top)))
    parts.append((ROUTER, upright_holes(space, router, "Router Motor", [(bit_x, bit_d)],
                                        MOTOR_DIA, base_top - ROUTER_H, base_top - BASE_T)))
    parts.append((STEEL, upright_holes(space, router, "Bit", [(bit_x, bit_d)], BIT_DIA,
                                       base_top - BASE_T - 20, T + GROOVE_DEPTH)))

    if SHOW_WORKPIECE:
        length, width, thick = WORKPIECE
        comp, body = part(space, root, parts, "Drawer Box Side (example)", WORK,
                          bit_x - length * 0.6, bit_x + length * 0.4, f - width, f, T, T + thick)
        # Groove already cut on the part that has passed the bit (fed right to left)
        box(space, comp, "Groove, first pass", bit_x - length * 0.6, bit_x, f - GROOVE_FROM_EDGE - BIT_DIA,
            f - GROOVE_FROM_EDGE, T, T + GROOVE_DEPTH, body)


def make_appearance(app, design, name, rgb):
    colour = adsk.core.Color.create(*rgb, 255)
    try:
        appearance = design.appearances.add(name)
        appearance.color = colour
        return appearance
    except Exception:
        pass  # older Fusion: recolour a copy of a library plastic instead
    library = app.materialLibraries.itemById("BA5EE55E-9982-449B-9D66-9F036540E140")
    plastic = library.appearances.itemById("Prism-113")
    appearance = design.appearances.addByCopy(plastic, name + " (copy)")
    prop = appearance.appearanceProperties.itemById("opaque_albedo")
    adsk.core.ColorProperty.cast(prop).value = colour
    return appearance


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

        parts = []
        build(Space(z_up), design.rootComponent, parts)
        made = {}
        problem = ""
        try:
            for finish, body in parts:
                if finish not in made:
                    made[finish] = make_appearance(app, design, finish, COLOURS[finish])
                body.appearance = made[finish]
        except Exception:
            problem = "\n\nColours could not all be applied:\n" + traceback.format_exc()

        app.activeViewport.fit()
        ui.messageBox(
            f"Router table built: top {TABLE_L:g} x {OVERHANG + OVERLAP:g}, "
            f"{OVERHANG:g} beyond the end of the MFT.\n\n"
            f"Fence face {FENCE_OFFSET:g} from the bit centre: first pass cuts the groove "
            f"{GROOVE_FROM_EDGE:g} to {GROOVE_FROM_EDGE + BIT_DIA:g} from the edge. "
            f"Second pass with a {SPACER:g} spacer against the fence: "
            f"{GROOVE_FROM_EDGE + SPACER:g} to {GROOVE_FROM_EDGE + GROOVE_W:g}." + problem,
            "Router Table")
    except Exception:
        if ui:
            ui.messageBox("Failed:\n{}".format(traceback.format_exc()))

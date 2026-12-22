"""Fusion 360 script: space model of a RIGHT Blum MOVENTO 760H5500S runner.

Builds one runner in a new document. Save the document, then insert it into a
cabinet design once per drawer.

Origin of the runner:
    across  inside face of the right cabinet side
    depth   front edge of the cabinet side
    height  bottom edge of the runner
In these cabinets the runner is set back 13 mm from the front edge of the side,
so that the locking devices engage behind the 11.4 mm box front and 2 mm shim.

MoventoRunnerLeft is the mirror image. The two files are the same apart from
SIDE and this note, so make any change in both.

The model contains:
    Cabinet profile   the fixed part, with all 18 mounting holes cut through it
    Middle profile    the part that shows behind the cabinet profile
    Drawer profile    the moving part (closed); the drawer base rests on top
    Rear hook         the plate and pin that enter the back of the drawer box

Run from Utilities > Add-ins > Scripts and Add-ins.
"""

import traceback

import adsk.core
import adsk.fusion

SIDE = "Right"

MM = 0.1  # the Fusion API works in centimetres

# --- Dimensions printed in the Blum catalogue (mm) --------------------------
NL = 550                                    # nominal length
SCREW_DEPTHS = [19, 37, 69, 243, 261, 293]  # holes Blum says to use, from the front edge
SCREW_HEIGHT = 38                           # above the runner bottom edge
SIDE_SPACE = 21                             # cabinet side to inside of drawer side
BASE_HEIGHT = 28.5                          # runner bottom to underside of drawer base
BOX_L = NL - 10                             # drawer box length
HOOK_IN, HOOK_UP = 7, 11                    # pin: from inside of drawer side; above underside of base
HOOK_DIA, HOOK_DEPTH = 6, 10

# --- Scaled off Blum's drawings: good to about 1 mm (mm) --------------------
# Holes from data sheet TD-132/1, p. 13. The spare top holes follow the 9 mm
# hole spacing; the lower row and the rear hole are measured off the drawing.
SPARE_DEPTHS = [10, 28, 51, 60, 252, 275, 284]   # top row, at SCREW_HEIGHT
LOWER_HEIGHT = 26
LOWER_DEPTHS = [10, 19, 28, 37]
REAR_HOLE_DEPTH = 329                       # optional extra screw, at LOWER_HEIGHT
CABINET_PROFILE = (2, 367)                  # start and end of the fixed part
FLANGE_T, FLANGE_H = 2, 49
FOOT_H = 3.5
RAIL_IN, RAIL_OUT, RAIL_H = 22, 54, 14.5
DRAWER_IN, DRAWER_OUT = 22.5, 51
HOUSING_OUT, HOUSING_LOW, HOUSING_HIGH = 65.5, 4, 27.5
DRAWER_PROFILE_START = 16                   # behind the box front
HOOK_PLATE_T, HOOK_PLATE_UP = 8, 15
MOUNT_HOLE_DIA = 6

HOLE_GROUPS = [
    ("Mounting holes: use these", [(d, SCREW_HEIGHT) for d in SCREW_DEPTHS]),
    ("Mounting hole: optional rear", [(REAR_HOLE_DEPTH, LOWER_HEIGHT)]),
    ("Mounting holes: spare", [(d, SCREW_HEIGHT) for d in SPARE_DEPTHS]
     + [(d, LOWER_HEIGHT) for d in LOWER_DEPTHS]),
]


class Space:
    """Maps cabinet coordinates (x across, d depth, h up; mm) to model cm."""

    def __init__(self, z_up):
        self.z_up = z_up

    def point(self, x, d, h):
        if self.z_up:
            return adsk.core.Point3D.create(x * MM, d * MM, h * MM)
        return adsk.core.Point3D.create(x * MM, h * MM, -d * MM)


def dot(p, v):
    return p.x * v.x + p.y * v.y + p.z * v.z


def extrude(comp, sketch, profile, start_pt, end_pt, cut_from=None):
    """Extrude a profile between the levels of two model points."""
    normal = sketch.xDirection.crossProduct(sketch.yDirection)
    lo, hi = sorted((dot(start_pt, normal), dot(end_pt, normal)))
    ops = adsk.fusion.FeatureOperations
    extrudes = comp.features.extrudeFeatures
    inp = extrudes.createInput(
        profile, ops.CutFeatureOperation if cut_from else ops.NewBodyFeatureOperation)
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(
        adsk.core.ValueInput.createByReal(lo))
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(hi - lo))
    if cut_from:
        inp.participantBodies = [cut_from]
    feature = extrudes.add(inp)
    return feature if cut_from else feature.bodies.item(0)


def section(space, comp, name, outline, d0, d1):
    """Extrude an (x, h) outline from depth d0 to d1."""
    plane = comp.xZConstructionPlane if space.z_up else comp.xYConstructionPlane
    sketch = comp.sketches.add(plane)
    sketch.name = name + " section"
    pts = [sketch.modelToSketchSpace(space.point(x, 0, h)) for x, h in outline]
    lines = sketch.sketchCurves.sketchLines
    first = lines.addByTwoPoints(pts[0], pts[1])
    last = first
    for p in pts[2:]:
        last = lines.addByTwoPoints(last.endSketchPoint, p)
    lines.addByTwoPoints(last.endSketchPoint, first.startSketchPoint)
    body = extrude(comp, sketch, sketch.profiles.item(0),
                   space.point(0, d0, 0), space.point(0, d1, 0))
    body.name = name
    sketch.isVisible = False
    return body


def circle_sketch(space, comp, plane, name, centres, dia):
    """A sketch of equal circles at (x, d, h) centres, with all their profiles."""
    sketch = comp.sketches.add(plane)
    sketch.name = name
    for x, d, h in centres:
        sketch.sketchCurves.sketchCircles.addByCenterRadius(
            sketch.modelToSketchSpace(space.point(x, d, h)), dia / 2 * MM)
    profiles = adsk.core.ObjectCollection.create()
    for i in range(sketch.profiles.count):
        profiles.add(sketch.profiles.item(i))
    sketch.isVisible = False
    return sketch, profiles


def build_runner(space, comp):
    def place(x):
        """Distance in from the cabinet side to model x."""
        return x if SIDE == "Left" else -x

    def outline(points):
        return [(place(x), h) for x, h in points]

    fixed = section(space, comp, "Cabinet profile", outline([
        (0, 0), (RAIL_OUT, 0), (RAIL_OUT, RAIL_H), (RAIL_IN, RAIL_H),
        (RAIL_IN, FOOT_H), (FLANGE_T, FOOT_H), (FLANGE_T, FLANGE_H), (0, FLANGE_H),
    ]), *CABINET_PROFILE)

    section(space, comp, "Middle profile", outline([
        (DRAWER_IN, HOUSING_LOW), (RAIL_OUT, HOUSING_LOW),
        (RAIL_OUT, RAIL_H), (DRAWER_IN, RAIL_H),
    ]), CABINET_PROFILE[1], NL)

    section(space, comp, "Drawer profile", outline([
        (DRAWER_IN, RAIL_H), (RAIL_OUT, RAIL_H), (RAIL_OUT, HOUSING_LOW),
        (HOUSING_OUT, HOUSING_LOW), (HOUSING_OUT, HOUSING_HIGH),
        (DRAWER_OUT, HOUSING_HIGH), (DRAWER_OUT, BASE_HEIGHT), (DRAWER_IN, BASE_HEIGHT),
    ]), DRAWER_PROFILE_START, NL)

    # Rear hook: plate behind the box, pin entering the back of the box
    section(space, comp, "Rear hook plate", outline([
        (DRAWER_IN, BASE_HEIGHT), (DRAWER_OUT, BASE_HEIGHT),
        (DRAWER_OUT, BASE_HEIGHT + HOOK_PLATE_UP), (DRAWER_IN, BASE_HEIGHT + HOOK_PLATE_UP),
    ]), NL - HOOK_PLATE_T, NL)
    depth_plane = comp.xZConstructionPlane if space.z_up else comp.xYConstructionPlane
    sketch, profiles = circle_sketch(
        space, comp, depth_plane, "Rear hook pin",
        [(place(SIDE_SPACE + HOOK_IN), 0, BASE_HEIGHT + HOOK_UP)], HOOK_DIA)
    pin = extrude(comp, sketch, profiles,
                  space.point(0, BOX_L - HOOK_DEPTH, 0), space.point(0, NL - HOOK_PLATE_T, 0))
    pin.name = "Rear hook pin"

    for group, holes in HOLE_GROUPS:
        sketch, profiles = circle_sketch(space, comp, comp.yZConstructionPlane, group,
                                         [(0, d, h) for d, h in holes], MOUNT_HOLE_DIA)
        cut = extrude(comp, sketch, profiles, space.point(place(0), 0, 0),
                      space.point(place(FLANGE_T), 0, 0), cut_from=fixed)
        cut.name = group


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
        space = Space(z_up)

        build_runner(space, design.rootComponent)

        app.activeViewport.fit()
        ui.messageBox(
            f"{SIDE} runner built, with {sum(len(h) for _, h in HOLE_GROUPS)} mounting holes.\n\n"
            f"Screw through these: {SCREW_HEIGHT} mm above the runner bottom, at\n"
            f"{', '.join(str(d) for d in SCREW_DEPTHS)} mm from the front edge.",
            f"MOVENTO runner, {SIDE.lower()}")
    except Exception:
        if ui:
            ui.messageBox("Failed:\n{}".format(traceback.format_exc()))

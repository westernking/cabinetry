"""Fusion 360 script: space model of a pair of Blum MOVENTO 760H5500S runners.

Builds a left and a right runner in a new document, spaced for the cabinet
width you enter. Save the document, then insert it into a cabinet design once
per drawer.

Origin of the pair:
    across  inside face of the LEFT cabinet side
    depth   front edge of the cabinet side
    height  bottom edge of the runner

Each runner contains:
    Cabinet profile   the fixed part, with the mounting holes cut through it
    Drawer profile    the moving part (closed); the drawer base rests on top
    Rear hook         the plate and pin that enter the back of the drawer box
    Drill <n>         pilot holes as solids reaching into the cabinet side, <n> mm
                      from the front; use them as Combine > Cut tools

Run from Utilities > Add-ins > Scripts and Add-ins.
"""

import traceback

import adsk.core
import adsk.fusion

MM = 0.1  # the Fusion API works in centimetres

# --- Dimensions printed in the Blum catalogue (mm) --------------------------
NL = 550                                    # nominal length
SCREW_DEPTHS = [19, 37, 69, 243, 261, 293]  # from the front edge of the side
SCREW_HEIGHT = 38                           # above the runner bottom edge
SIDE_SPACE = 21                             # cabinet side to inside of drawer side
BASE_HEIGHT = 28.5                          # runner bottom to underside of drawer base
BOX_L = NL - 10                             # drawer box length
HOOK_IN, HOOK_UP = 7, 11                    # pin: from inside of drawer side; above underside of base
HOOK_DIA, HOOK_DEPTH = 6, 10
PILOT_DIA, PILOT_DEPTH = 2.7, 8             # Blum centre bit for 3.5 mm chipboard screws

# --- Cabinet ----------------------------------------------------------------
T_CARCASS = 17

# --- Scaled off the catalogue cross-section: good to about 1 mm (mm) --------
FLANGE_T, FLANGE_H = 2, 48
FOOT_H = 3.5
RAIL_IN, RAIL_OUT, RAIL_H = 22, 54, 14.5
DRAWER_IN, DRAWER_OUT = 22.5, 51
HOUSING_OUT, HOUSING_LOW, HOUSING_HIGH = 65.5, 4, 27.5
DRAWER_PROFILE_START = 16                   # behind the box front
HOOK_PLATE_T, HOOK_PLATE_UP = 8, 15
MOUNT_HOLE_DIA = 6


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
    return None if cut_from else feature.bodies.item(0)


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


def circle_sketch(space, comp, plane, name, x, d, h, dia):
    sketch = comp.sketches.add(plane)
    sketch.name = name
    sketch.sketchCurves.sketchCircles.addByCenterRadius(
        sketch.modelToSketchSpace(space.point(x, d, h)), dia / 2 * MM)
    return sketch


def build_runner(space, root, name, place):
    """Build one runner. place(x) maps distance from its cabinet side to model x."""
    occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    comp = occ.component
    comp.name = name

    def outline(points):
        return [(place(x), h) for x, h in points]

    fixed = section(space, comp, "Cabinet profile", outline([
        (0, 0), (RAIL_OUT, 0), (RAIL_OUT, RAIL_H), (RAIL_IN, RAIL_H),
        (RAIL_IN, FOOT_H), (FLANGE_T, FOOT_H), (FLANGE_T, FLANGE_H), (0, FLANGE_H),
    ]), 0, NL)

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
    sketch = circle_sketch(space, comp, depth_plane, "Rear hook pin",
                           place(SIDE_SPACE + HOOK_IN), 0, BASE_HEIGHT + HOOK_UP, HOOK_DIA)
    pin = extrude(comp, sketch, sketch.profiles.item(0),
                  space.point(0, BOX_L - HOOK_DEPTH, 0), space.point(0, NL - HOOK_PLATE_T, 0))
    pin.name = "Rear hook pin"
    sketch.isVisible = False

    # Mounting holes, and pilot holes as solids in the cabinet side
    for depth in SCREW_DEPTHS:
        sketch = circle_sketch(space, comp, comp.yZConstructionPlane, f"Screw centre {depth}",
                               0, depth, SCREW_HEIGHT, MOUNT_HOLE_DIA)
        extrude(comp, sketch, sketch.profiles.item(0),
                space.point(place(0), 0, 0), space.point(place(FLANGE_T), 0, 0), cut_from=fixed)
        sketch.isVisible = False

        sketch = circle_sketch(space, comp, comp.yZConstructionPlane, f"Pilot {depth}",
                               0, depth, SCREW_HEIGHT, PILOT_DIA)
        drill = extrude(comp, sketch, sketch.profiles.item(0),
                        space.point(place(-PILOT_DEPTH), 0, 0), space.point(place(0), 0, 0))
        drill.name = f"Drill {depth}"
        sketch.isVisible = False


def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface

        value, cancelled = ui.inputBox(
            f"Cabinet outside width (mm), with {T_CARCASS} mm sides", "MOVENTO runners", "600")
        if cancelled:
            return
        try:
            width = float(value)
        except ValueError:
            ui.messageBox(f"'{value}' is not a number.")
            return
        inside = width - 2 * T_CARCASS
        if inside < 2 * HOUSING_OUT + 50:
            ui.messageBox("That width is too narrow for a pair of runners.")
            return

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

        build_runner(space, design.rootComponent, "Runner L (760H5500S)", lambda x: x)
        build_runner(space, design.rootComponent, "Runner R (760H5500S)", lambda x: inside - x)

        app.activeViewport.fit()
        ui.messageBox(
            f"Runner pair built for a {width:g} mm cabinet ({inside:g} mm inside).\n\n"
            f"Screw centres: {SCREW_HEIGHT} mm above the runner bottom, at\n"
            f"{', '.join(str(d) for d in SCREW_DEPTHS)} mm from the front edge.",
            "MOVENTO runners")
    except Exception:
        if ui:
            ui.messageBox("Failed:\n{}".format(traceback.format_exc()))

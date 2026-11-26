"""Fusion 360 script: four-drawer kitchen base cabinet (Blum MOVENTO 760H5500S).

Builds a new design document with one component per part:
carcass, four identical drawer boxes (grooved, with bottoms), four fronts,
runner zones, legs and a reference worktop.

All dimensions follow base-cabinet-design.md in this repository.
Run from Utilities > Add-ins > Scripts and Add-ins.
"""

import traceback

import adsk.core
import adsk.fusion

MM = 0.1  # the Fusion API works in centimetres

# ---------------------------------------------------------------------------
# Design values (mm). Keep in step with base-cabinet-design.md.
# ---------------------------------------------------------------------------
CARCASS_H = 725
CARCASS_D = 600
T_CARCASS = 18          # carcass plywood
T_BACK = 9              # back board, fixed on behind the sides
T_BOX = 12              # drawer box sides, front and back
T_BOX_BOTTOM = 9        # drawer box bottom
T_FRONT = 18            # drawer fronts (material to be confirmed)

LEG_H = 150
LEG_SIZE = 40           # placeholder legs
LEG_INSET = 50

WORKTOP_T = 25
WORKTOP_D = 720
WORKTOP_FRONT = 50      # worktop front edge ahead of the carcass: 30 overhang + 20 front/gap

# MOVENTO 760H5500S
RUNNER_NL = 550
RUNNER_SIDE_SPACE = 21  # cabinet side to inner face of drawer side
RUNNER_TO_BOX = 15.5    # runner bottom edge to drawer side bottom edge (28.5 - 13 recess)
BOX_L = RUNNER_NL - 10  # 540

# Drawer box
BOX_H = 135
GROOVE_FROM_BOTTOM = 13  # bottom recess: side bottom edge to underside of the bottom
GROOVE_DEPTH = 6
BOTTOM_CLEARANCE = 1     # play per edge inside the groove

# Fronts (full overlay)
FRONT_H = 178
FRONT_SIDE_GAP = 1.5
FRONT_BOTTOMS = [0, 181, 362, 543]   # bottom edge of each front, bottom drawer first
RUNNER_BOTTOMS = [19, 181, 362, 543]  # bottom edge of each runner


class Space:
    """Maps cabinet coordinates (x across, d front-to-back, h up; mm) to model cm.

    Works with either the Z-up or the Y-up modelling preference, so the
    cabinet always stands upright with its front facing the Front view.
    """

    def __init__(self, z_up):
        self.z_up = z_up

    def xyz(self, x, d, h):
        if self.z_up:
            return x * MM, d * MM, h * MM
        return x * MM, h * MM, -d * MM

    def vector(self, x, d, h):
        return adsk.core.Vector3D.create(*self.xyz(x, d, h))

    def matrix(self, x=0, d=0, h=0):
        m = adsk.core.Matrix3D.create()
        m.translation = self.vector(x, d, h)
        return m


def add_component(space, parent, name, x=0, d=0, h=0):
    occ = parent.occurrences.addNewComponent(space.matrix(x, d, h))
    occ.component.name = name
    return occ


def add_copy(space, parent, comp, x=0, d=0, h=0):
    return parent.occurrences.addExistingComponent(comp, space.matrix(x, d, h))


def block(space, comp, x0, x1, d0, d1, h0, h1, cut_from=None):
    """Extrude an axis-aligned block in component space; cut it from a body if given."""
    a = space.xyz(x0, d0, h0)
    b = space.xyz(x1, d1, h1)
    lo = [min(a[i], b[i]) for i in range(3)]
    hi = [max(a[i], b[i]) for i in range(3)]

    sketch = comp.sketches.add(comp.xYConstructionPlane)
    sketch.sketchCurves.sketchLines.addTwoPointRectangle(
        adsk.core.Point3D.create(lo[0], lo[1], 0),
        adsk.core.Point3D.create(hi[0], hi[1], 0),
    )
    profile = sketch.profiles.item(0)

    op = (adsk.fusion.FeatureOperations.CutFeatureOperation if cut_from
          else adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
    extrudes = comp.features.extrudeFeatures
    ext_input = extrudes.createInput(profile, op)
    ext_input.setDistanceExtent(False, adsk.core.ValueInput.createByReal(hi[2] - lo[2]))
    ext_input.startExtent = adsk.fusion.OffsetStartDefinition.create(
        adsk.core.ValueInput.createByReal(lo[2]))
    if cut_from:
        ext_input.participantBodies = [cut_from]
    feature = extrudes.add(ext_input)
    sketch.isVisible = False
    return None if cut_from else feature.bodies.item(0)


def part(space, parent, name, x0, x1, d0, d1, h0, h1):
    """A new component holding one block. Returns (occurrence, body)."""
    occ = add_component(space, parent, name)
    body = block(space, occ.component, x0, x1, d0, d1, h0, h1)
    body.name = name
    return occ, body


def build(design, space, W):
    root = design.rootComponent

    # --- Carcass ----------------------------------------------------------
    carcass = add_component(space, root, "Carcass").component
    t = T_CARCASS
    part(space, carcass, "Side L", 0, t, 0, CARCASS_D, 0, CARCASS_H)
    part(space, carcass, "Side R", W - t, W, 0, CARCASS_D, 0, CARCASS_H)
    part(space, carcass, "Base", t, W - t, 0, CARCASS_D, 0, t)
    part(space, carcass, "Top", t, W - t, 0, CARCASS_D, CARCASS_H - t, CARCASS_H)
    part(space, carcass, "Back", 0, W, CARCASS_D, CARCASS_D + T_BACK, 0, CARCASS_H)

    # --- Drawer box (built once, placed four times) -------------------------
    # Local origin: outer left face of the box, front face of the box front,
    # bottom edge of the box sides.
    box_w = W - 2 * T_CARCASS - 2 * RUNNER_SIDE_SPACE + 2 * T_BOX  # W - 54
    b = T_BOX
    g0, g1 = GROOVE_FROM_BOTTOM, GROOVE_FROM_BOTTOM + T_BOX_BOTTOM
    gd = GROOVE_DEPTH

    box_occ = add_component(space, root, "Drawer box",
                            T_CARCASS + RUNNER_SIDE_SPACE - T_BOX, 0,
                            RUNNER_BOTTOMS[0] + RUNNER_TO_BOX)
    box = box_occ.component

    occ, body = part(space, box, "Box side L", 0, b, 0, BOX_L, 0, BOX_H)
    block(space, occ.component, b - gd, b, 0, BOX_L, g0, g1, cut_from=body)

    occ, body = part(space, box, "Box side R", box_w - b, box_w, 0, BOX_L, 0, BOX_H)
    block(space, occ.component, box_w - b, box_w - b + gd, 0, BOX_L, g0, g1, cut_from=body)

    occ, body = part(space, box, "Box front", b, box_w - b, 0, b, 0, BOX_H)
    block(space, occ.component, b, box_w - b, b - gd, b, g0, g1, cut_from=body)

    occ, body = part(space, box, "Box back", b, box_w - b, BOX_L - b, BOX_L, 0, BOX_H)
    block(space, occ.component, b, box_w - b, BOX_L - b, BOX_L - b + gd, g0, g1, cut_from=body)

    inset = b - gd + BOTTOM_CLEARANCE  # 7
    part(space, box, "Box bottom", inset, box_w - inset, inset, BOX_L - inset, g0, g1)

    for r in RUNNER_BOTTOMS[1:]:
        add_copy(space, root, box,
                 T_CARCASS + RUNNER_SIDE_SPACE - T_BOX, 0, r + RUNNER_TO_BOX)

    # --- Fronts ---------------------------------------------------------------
    front_w = W - 2 * FRONT_SIDE_GAP
    front_occ = add_component(space, root, "Drawer front", FRONT_SIDE_GAP, 0, FRONT_BOTTOMS[0])
    front = front_occ.component
    block(space, front, 0, front_w, -T_FRONT, 0, 0, FRONT_H).name = "Drawer front"
    for fb in FRONT_BOTTOMS[1:]:
        add_copy(space, root, front, FRONT_SIDE_GAP, 0, fb)

    # --- Runner zones (indicative: the space under each drawer side) --------
    runner_occ = add_component(space, root, "Runner zone (760H5500S)",
                               T_CARCASS, 0, RUNNER_BOTTOMS[0])
    runner = runner_occ.component
    block(space, runner, 0, RUNNER_SIDE_SPACE, 0, RUNNER_NL, 0, RUNNER_TO_BOX).name = "Runner zone"
    for i, r in enumerate(RUNNER_BOTTOMS):
        if i:
            add_copy(space, root, runner, T_CARCASS, 0, r)
        add_copy(space, root, runner, W - T_CARCASS - RUNNER_SIDE_SPACE, 0, r)

    # --- Legs (placeholders) --------------------------------------------------
    leg_occ = add_component(space, root, "Leg (placeholder)", LEG_INSET, LEG_INSET, 0)
    leg = leg_occ.component
    block(space, leg, 0, LEG_SIZE, 0, LEG_SIZE, -LEG_H, 0).name = "Leg"
    far_x = W - LEG_INSET - LEG_SIZE
    far_d = CARCASS_D - LEG_INSET - LEG_SIZE
    for x, d in ((far_x, LEG_INSET), (LEG_INSET, far_d), (far_x, far_d)):
        add_copy(space, root, leg, x, d, 0)

    # --- Worktop (reference) --------------------------------------------------
    part(space, root, "Worktop (reference)", 0, W,
         -WORKTOP_FRONT, WORKTOP_D - WORKTOP_FRONT, CARCASS_H, CARCASS_H + WORKTOP_T)

    return box_w, front_w


def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface

        value, cancelled = ui.inputBox("Cabinet width (mm)", "Base cabinet", "600")
        if cancelled:
            return
        try:
            W = float(value)
        except ValueError:
            ui.messageBox(f"'{value}' is not a number.")
            return
        if W < 2 * T_CARCASS + 2 * RUNNER_SIDE_SPACE + 100:
            ui.messageBox("That width is too narrow for a MOVENTO drawer.")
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
        design.userParameters.add("CabinetWidth", adsk.core.ValueInput.createByString(f"{W} mm"),
                                  "mm", "Width used to generate this cabinet (re-run the script to change)")

        box_w, front_w = build(design, Space(z_up), W)

        app.activeViewport.fit()
        ui.messageBox(
            f"Base cabinet built: {W:g} mm wide.\n\n"
            f"Drawer box: {box_w:g} wide x {BOX_L} long x {BOX_H} high (outside)\n"
            f"Drawer front: {front_w:g} x {FRONT_H}\n"
            f"Runner bottoms: {', '.join(f'{r:g}' for r in RUNNER_BOTTOMS)} mm from the bottom of the side",
            "Base cabinet")
    except Exception:
        if ui:
            ui.messageBox("Failed:\n{}".format(traceback.format_exc()))

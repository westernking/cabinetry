"""Fusion 360 script: complete three-drawer base cabinet, with drawer boxes and runners.

Builds a 600 mm wide cabinet with three drawers, a double at the
bottom and two singles above, in a new document,
without asking anything.

The parts are shown in their real finishes: carcass and drawer faces in Farrow &
Ball Wevet, drawer boxes in clear varnished plywood.

BaseCabinet3Drawer is the same cabinet in bright colours, for telling the parts
apart. The two files are the same apart from the finishes and these notes, and
BaseCabinet4DrawerRealistic differs only in DRAWERS, so make any change in all.

It builds:
    carcass          sides (with pilot holes for the runner screws), base, top, back
    drawer boxes     one component per part, repeated for each drawer
    runners          Blum MOVENTO 760H5500S, left and right, for each drawer
    drawer faces     grouped in one component, so one click hides them all
    legs             placeholders, for reference

Origin: outside bottom front corner of the left cabinet side. Left and right
are as you face the front of the cabinet.

All dimensions follow base-cabinet-design.md in this repository. The drawer box
and runner shapes match DrawerBoxSingle, MoventoRunnerLeft and MoventoRunnerRight,
so make any change in both places.
Run from Utilities > Add-ins > Scripts and Add-ins.
"""

import traceback

import adsk.core
import adsk.fusion

MM = 0.1  # the Fusion API works in centimetres

# --- What to build ----------------------------------------------------------
CABINET_W = 600         # outside width (mm)
DRAWERS = 3             # 4 = all single; 3 = a double at the bottom, two singles above

# --- Carcass (mm) -----------------------------------------------------------
CARCASS_H = 725
CARCASS_D = 580         # inside depth; the back is fixed on behind
T_CARCASS = 17
T_BACK = 9              # fixed on behind the sides

LEG_H = 150             # legs are placeholders
LEG_SIZE = 40
LEG_INSET_SIDE = 50
LEG_INSET_FRONT = 70
LEG_INSET_BACK = 50

# --- Drawer layout (mm) -----------------------------------------------------
RUNNERS = [0, 175, 350, 525]    # runner bottom edges above the cabinet base, lowest first
SINGLE_H, DOUBLE_H = 142, 317     # double = single + one runner spacing
LAYOUTS = {     # (runner used, counted from 0; faces' worth of height; box name; box height)
    4: [(0, 1, "Single", SINGLE_H), (1, 1, "Single", SINGLE_H),
        (2, 1, "Single", SINGLE_H), (3, 1, "Single", SINGLE_H)],
    3: [(0, 2, "Double", DOUBLE_H), (2, 1, "Single", SINGLE_H), (3, 1, "Single", SINGLE_H)],
}

# --- Drawer faces (mm): full overlay, all alike -----------------------------
SIDE_REVEAL = 8         # cabinet edge left showing at each side of the faces
FACE_GAP = 4            # between faces, and above and below them
FACE_H = round((CARCASS_H - 5 * FACE_GAP) / 4)    # 176, whole mm; the spare 1 mm goes
                                                  # under the worktop. A double is two plus the gap
T_FACE = 17             # assumed: same plywood as the carcass

# --- Drawer box (mm) --------------------------------------------------------
BOX_L = 553             # box sides: 550 - 10 + box front (11.4) + shim (2), whole mm
# The locking devices screw into the box front through a 2 mm oak shim, so the
# drawer works without its face (Blum's inner drawer layout): the runners are set
# back by the front and the shim.
RUNNER_SETBACK = 13     # runner front edge behind the front edge of the cabinet side
SHIM_T = 2              # solid oak, glued to the back of the box front
SHIM_W = 75             # in from the inside of each box side: where the locking device sits
T_BOX = 11.4            # sides, front and back: "12 mm" ply, measured
T_BASE = 11.4           # base panel: "12 mm" ply, measured
SKIRT = 14              # bottom edge of the box to underside of the base
GROOVE_DEPTH = 6
BASE_PLAY = 1           # gap between the base edge and the bottom of the groove

# --- Runner: dimensions printed by Blum (mm) --------------------------------
NL = 550                                    # nominal length
SCREW_DEPTHS = [19, 37, 69, 243, 261, 293]  # holes Blum says to use, from the front edge
SCREW_HEIGHT = 38                           # above the runner bottom edge
SIDE_SPACE = 21                             # cabinet side to inside of drawer side
BASE_HEIGHT = 28.5                          # runner bottom to underside of drawer base
HOOK_IN, HOOK_UP = 7, 11                    # hook: from inside of drawer side; above underside of base
HOOK_DIA, HOOK_DEPTH = 6, 10
PILOT_DIA, PILOT_DEPTH = 2.7, 8             # for 3.5 x 15 mm chipboard screws

# --- Scaled off Blum's drawings: good to about 1 mm (mm) --------------------
# Holes from data sheet TD-132/1, p. 13. The spare top holes follow the 9 mm
# hole spacing; the lower row and the rear hole are measured off the drawing.
SPARE_DEPTHS = [10, 28, 51, 60, 252, 275, 284]   # top row, at SCREW_HEIGHT
LOWER_HEIGHT = 26
LOWER_DEPTHS = [10, 19, 28, 37]
REAR_HOLE_DEPTH = 329                       # optional extra screw, at LOWER_HEIGHT
CABINET_PROFILE = (2, 367)                  # start and end of the fixed part
FLANGE_T, FLANGE_H = 2, 49

# --- Connector screws to the neighbouring carcass (mm) -----------------------
# SPAX 4 x 30 flat-head cabinet connectors (4 x 25 into an 11.4 spacer), driven from
# inside this cabinet through clearance holes, so the heads pull the sides tight.
# One in each gap between a runner's flange and the next runner (or the top), centred.
CONNECTOR_DIA = 4.5     # clearance for the 4 mm screw
CONNECTOR_IN = 50       # from the front edge of the side
CONNECTOR_HEIGHTS = [T_CARCASS + (low + FLANGE_H + high) / 2     # from the bottom of the side
                     for low, high in zip(RUNNERS, RUNNERS[1:] + [CARCASS_H - 2 * T_CARCASS])]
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


WEVET = "Farrow & Ball Wevet"
PLYWOOD = "Clear varnished plywood"
OAK = "Solid oak"
STEEL = "Zinc-plated steel"
BLACK = "Black plastic"

# Screen colours. Wevet No. 273 is an unofficial match (#ECEBE9), as Farrow & Ball
# does not publish one. The plywood colour is only used if the library appearance
# below is missing.
FINISHES = {
    WEVET: (236, 235, 233),
    PLYWOOD: (222, 190, 145),
    OAK: (196, 154, 100),
    STEEL: (175, 180, 185),
    BLACK: (30, 30, 30),
}
LIBRARY_FINISHES = {PLYWOOD: "Plywood - Maple veneer - Satin varnish", OAK: "Oak - Semigloss"}

PART_FINISHES = {
    "Cabinet Left Side": WEVET,
    "Cabinet Right Side": WEVET,
    "Cabinet Base": WEVET,
    "Cabinet Top": WEVET,
    "Cabinet Back": WEVET,
    "Single Drawer Face": WEVET,
    "Double Drawer Face": WEVET,
    "Drawer Box Left Side": PLYWOOD,
    "Drawer Box Right Side": PLYWOOD,
    "Drawer Box Front": PLYWOOD,
    "Drawer Box Back": PLYWOOD,
    "Drawer Box Base": PLYWOOD,
    "Locking Device Shim": OAK,
    "Left Runner": STEEL,
    "Right Runner": STEEL,
    "Leg": BLACK,
}


class Space:
    """Maps cabinet coordinates (x across, d depth, h up; mm) to model cm.

    ox and oh move the origin, so a part can be drawn from its own reference point.
    """

    def __init__(self, z_up, ox=0, oh=0, od=0):
        self.z_up, self.ox, self.oh, self.od = z_up, ox, oh, od

    def shifted(self, ox, oh, od=0):
        return Space(self.z_up, self.ox + ox, self.oh + oh, self.od + od)

    def _cm(self, x, d, h):
        if self.z_up:
            return x * MM, d * MM, h * MM
        return x * MM, h * MM, -d * MM

    def point(self, x, d, h):
        return adsk.core.Point3D.create(*self._cm(x + self.ox, d + self.od, h + self.oh))

    def move(self, x=0, d=0, h=0):
        matrix = adsk.core.Matrix3D.create()
        matrix.translation = adsk.core.Vector3D.create(*self._cm(x, d, h))
        return matrix

    def upright_plane(self, comp):
        """The plane facing the front of the cabinet."""
        return comp.xZConstructionPlane if self.z_up else comp.xYConstructionPlane


def make_appearance(app, design, name, rgb):
    """A plain coloured appearance in this design."""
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


def library_appearance(app, design, finish):
    """A copy of the finish's library appearance, or None if there isn't one."""
    wanted = LIBRARY_FINISHES.get(finish)
    if not wanted:
        return None
    for i in range(app.materialLibraries.count):
        try:
            found = app.materialLibraries.item(i).appearances.itemByName(wanted)
            if found:
                return design.appearances.addByCopy(found, finish)
        except Exception:
            pass  # a library that can't be read; try the next one
    return None


def paint_parts(app, design, parts):
    """Finish (part name, body) pairs. Returns "" or a description of the problem."""
    try:
        made = {}
        note = ""
        for name, body in parts:
            finish = PART_FINISHES[name]
            if finish not in made:
                appearance = library_appearance(app, design, finish)
                if not appearance:
                    appearance = make_appearance(app, design, finish, FINISHES[finish])
                    if finish in LIBRARY_FINISHES:
                        note = (f'"{LIBRARY_FINISHES[finish]}" was not found in your appearance '
                                "libraries, so those parts have a plain colour without wood grain.")
                made[finish] = appearance
            body.appearance = made[finish]
            if body.appearance.name != made[finish].name:
                return f"{name} did not keep its finish (it shows {body.appearance.name})."
        return note
    except Exception:
        return traceback.format_exc()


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


def section(space, comp, name, outline, d0, d1, cut_from=None):
    """Extrude an (x, h) outline from depth d0 to d1."""
    sketch = comp.sketches.add(space.upright_plane(comp))
    pts = [sketch.modelToSketchSpace(space.point(x, -space.od, h)) for x, h in outline]
    lines = sketch.sketchCurves.sketchLines
    first = lines.addByTwoPoints(pts[0], pts[1])
    last = first
    for p in pts[2:]:
        last = lines.addByTwoPoints(last.endSketchPoint, p)
    lines.addByTwoPoints(last.endSketchPoint, first.startSketchPoint)
    return extrude(comp, sketch, name, space.point(0, d0, 0), space.point(0, d1, 0), cut_from)


def rect(x0, x1, h0, h1):
    return [(x0, h0), (x1, h0), (x1, h1), (x0, h1)]


def circles(sketch, points, dia):
    for p in points:
        sketch.sketchCurves.sketchCircles.addByCenterRadius(
            sketch.modelToSketchSpace(p), dia / 2 * MM)


def holes_from_rear(space, comp, name, centres, dia, d0, d1, cut_from=None):
    """Round holes (or pins) at (x, h) centres, running front to back."""
    sketch = comp.sketches.add(space.upright_plane(comp))
    circles(sketch, [space.point(x, -space.od, h) for x, h in centres], dia)
    return extrude(comp, sketch, name, space.point(0, d0, 0), space.point(0, d1, 0), cut_from)


def holes_from_side(space, comp, name, centres, dia, x0, x1, cut_from):
    """Round holes at (d, h) centres, running across the cabinet."""
    sketch = comp.sketches.add(comp.yZConstructionPlane)
    circles(sketch, [space.point(-space.ox, d, h) for d, h in centres], dia)
    extrude(comp, sketch, name, space.point(x0, 0, 0), space.point(x1, 0, 0), cut_from)


def new_component(parent, name):
    comp = parent.occurrences.addNewComponent(adsk.core.Matrix3D.create()).component
    comp.name = name
    return comp


def add_part(space, parent, parts, name, outline, d0, d1):
    """A new component holding one panel. Returns (component, body)."""
    comp = new_component(parent, name)
    body = section(space, comp, name, outline, d0, d1)
    parts.append((name, body))
    return comp, body


def build_carcass(space, root, parts, W):
    carcass = new_component(root, "Cabinet Carcass")
    t = T_CARCASS

    # Every side gets the screw holes for all four runner positions
    pilots = [(RUNNER_SETBACK + d, t + runner + SCREW_HEIGHT) for runner in RUNNERS for d in SCREW_DEPTHS]
    # Both sides, as the neighbours aren't known here. Next to the sink cabinet,
    # leave out the top screw: that side is cut away there and the sink is behind it.
    connectors = [(CONNECTOR_IN, h) for h in CONNECTOR_HEIGHTS]
    comp, body = add_part(space, carcass, parts, "Cabinet Left Side",
                          rect(0, t, 0, CARCASS_H), 0, CARCASS_D)
    holes_from_side(space, comp, "Pilot holes for runner screws", pilots, PILOT_DIA,
                    t - PILOT_DEPTH, t, body)
    holes_from_side(space, comp, "Holes for connector screws", connectors, CONNECTOR_DIA,
                    0, t, body)
    comp, body = add_part(space, carcass, parts, "Cabinet Right Side",
                          rect(W - t, W, 0, CARCASS_H), 0, CARCASS_D)
    holes_from_side(space, comp, "Pilot holes for runner screws", pilots, PILOT_DIA,
                    W - t, W - t + PILOT_DEPTH, body)
    holes_from_side(space, comp, "Holes for connector screws", connectors, CONNECTOR_DIA,
                    W - t, W, body)

    add_part(space, carcass, parts, "Cabinet Base", rect(t, W - t, 0, t), 0, CARCASS_D)
    add_part(space, carcass, parts, "Cabinet Top",
             rect(t, W - t, CARCASS_H - t, CARCASS_H), 0, CARCASS_D)
    add_part(space, carcass, parts, "Cabinet Back",
             rect(0, W, 0, CARCASS_H), CARCASS_D, CARCASS_D + T_BACK)


def build_box(space, root, parts, name, inside, box_h):
    """Build a drawer box, drawn from the runner origin of its left runner."""
    box = new_component(root, name)
    t = T_BOX
    x1, x2 = SIDE_SPACE, inside - SIDE_SPACE    # inside faces of the drawer sides
    x0, x3 = x1 - t, x2 + t                     # outside faces of the drawer sides
    h1 = BASE_HEIGHT                            # underside of the base
    h0 = h1 - SKIRT                             # bottom edge of the box
    h2 = h1 + T_BASE                            # top face of the base
    top = h0 + box_h
    g = GROOVE_DEPTH

    comp, body = add_part(space, box, parts, "Drawer Box Left Side",
                          rect(x0, x1, h0, top), 0, BOX_L)
    section(space, comp, "Groove for base", rect(x1 - g, x1, h1, h2), 0, BOX_L, body)

    comp, body = add_part(space, box, parts, "Drawer Box Right Side",
                          rect(x2, x3, h0, top), 0, BOX_L)
    section(space, comp, "Groove for base", rect(x2, x2 + g, h1, h2), 0, BOX_L, body)

    comp, body = add_part(space, box, parts, "Drawer Box Front",
                          rect(x1, x2, h0, top), 0, t)
    section(space, comp, "Groove for base", rect(x1, x2, h1, h2), t - g, t, body)

    # Back: no skirt, stands on top of the base. Panel sizes are rounded to whole mm.
    hooks = [(x1 + HOOK_IN, h1 + HOOK_UP), (x2 - HOOK_IN, h1 + HOOK_UP)]
    comp, body = add_part(space, box, parts, "Drawer Box Back",
                          rect(x1, x2, h2, h2 + round(top - h2)), BOX_L - t, BOX_L)
    holes_from_rear(space, comp, "Runner hook holes", hooks, HOOK_DIA, BOX_L - HOOK_DEPTH, BOX_L, body)

    # Base: in the front and side grooves, running out flush with the rear face
    e = g - BASE_PLAY
    comp, body = add_part(space, box, parts, "Drawer Box Base",
                          rect(x1 - e, x2 + e, h1, h2), BOX_L - round(BOX_L - t + e), BOX_L)
    holes_from_rear(space, comp, "Runner hook holes", hooks, HOOK_DIA, BOX_L - HOOK_DEPTH, BOX_L, body)

    # Shims behind the locking devices: below the base, on the back of the front
    for side, x in (("Left", x1), ("Right", x2 - SHIM_W)):
        add_part(space, box, parts, "Locking Device Shim", rect(x, x + SHIM_W, h0, h1), t, t + SHIM_T)
    return box


def build_runner(space, root, parts, side):
    """Build a runner, drawn from the inside face of its own cabinet side."""
    name = f"{side} Runner"
    comp = new_component(root, name)

    def place(x):
        """Distance in from the cabinet side to x."""
        return x if side == "Left" else -x

    def outline(points):
        return [(place(x), h) for x, h in points]

    fixed = section(space, comp, "Cabinet profile", outline([
        (0, 0), (RAIL_OUT, 0), (RAIL_OUT, RAIL_H), (RAIL_IN, RAIL_H),
        (RAIL_IN, FOOT_H), (FLANGE_T, FOOT_H), (FLANGE_T, FLANGE_H), (0, FLANGE_H),
    ]), *CABINET_PROFILE)

    middle = section(space, comp, "Middle profile", outline([
        (DRAWER_IN, HOUSING_LOW), (RAIL_OUT, HOUSING_LOW),
        (RAIL_OUT, RAIL_H), (DRAWER_IN, RAIL_H),
    ]), CABINET_PROFILE[1], NL)

    drawer = section(space, comp, "Drawer profile", outline([
        (DRAWER_IN, RAIL_H), (RAIL_OUT, RAIL_H), (RAIL_OUT, HOUSING_LOW),
        (HOUSING_OUT, HOUSING_LOW), (HOUSING_OUT, HOUSING_HIGH),
        (DRAWER_OUT, HOUSING_HIGH), (DRAWER_OUT, BASE_HEIGHT), (DRAWER_IN, BASE_HEIGHT),
    ]), DRAWER_PROFILE_START, NL)

    # Rear hook: plate behind the box, pin entering the back of the box
    plate = section(space, comp, "Rear hook plate", outline([
        (DRAWER_IN, BASE_HEIGHT), (DRAWER_OUT, BASE_HEIGHT),
        (DRAWER_OUT, BASE_HEIGHT + HOOK_PLATE_UP), (DRAWER_IN, BASE_HEIGHT + HOOK_PLATE_UP),
    ]), NL - HOOK_PLATE_T, NL)
    pin = holes_from_rear(space, comp, "Rear hook pin",
                          [(place(SIDE_SPACE + HOOK_IN), BASE_HEIGHT + HOOK_UP)], HOOK_DIA,
                          NL - 10 - HOOK_DEPTH, NL - HOOK_PLATE_T)

    for group, centres in HOLE_GROUPS:
        holes_from_side(space, comp, group, centres, MOUNT_HOLE_DIA,
                        place(0), place(FLANGE_T), fixed)

    for body in (fixed, middle, drawer, plate, pin):
        parts.append((name, body))
    return comp


def build(space, root, parts, W, drawers):
    inside = W - 2 * T_CARCASS
    layout = LAYOUTS[drawers]
    build_carcass(space, root, parts, W)

    # Draw each different part once, in the lowest position that uses it, then
    # place copies straight above it for the other drawers.
    drawn = {}

    def place_part(key, slot, draw):
        if key in drawn:
            comp, first = drawn[key]
            root.occurrences.addExistingComponent(comp, space.move(h=RUNNERS[slot] - RUNNERS[first]))
        else:
            drawn[key] = (draw(T_CARCASS + RUNNERS[slot]), slot)

    for slot, _, kind, box_h in layout:
        place_part(kind, slot, lambda h: build_box(
            space.shifted(T_CARCASS, h), root, parts, f"{kind} Drawer Box", inside, box_h))
        place_part("Left", slot, lambda h: build_runner(
            space.shifted(T_CARCASS, h, RUNNER_SETBACK), root, parts, "Left"))
        place_part("Right", slot, lambda h: build_runner(
            space.shifted(W - T_CARCASS, h, RUNNER_SETBACK), root, parts, "Right"))

    # Faces: the first starts just above the underside of the cabinet
    faces = new_component(root, "Drawer Faces")
    drawn_faces = {}
    for slot, count, kind, _ in layout:
        bottom = FACE_GAP + slot * (FACE_H + FACE_GAP)
        if kind in drawn_faces:
            comp, first = drawn_faces[kind]
            faces.occurrences.addExistingComponent(comp, space.move(h=bottom - first))
        else:
            height = count * FACE_H + (count - 1) * FACE_GAP
            comp, _ = add_part(space, faces, parts, f"{kind} Drawer Face",
                               rect(SIDE_REVEAL, W - SIDE_REVEAL, bottom, bottom + height),
                               -T_FACE, 0)
            drawn_faces[kind] = (comp, bottom)

    left, front = LEG_INSET_SIDE, LEG_INSET_FRONT
    leg, _ = add_part(space, root, parts, "Leg",
                      rect(left, left + LEG_SIZE, -LEG_H, 0), front, front + LEG_SIZE)
    across = W - 2 * LEG_INSET_SIDE - LEG_SIZE
    back = CARCASS_D - LEG_INSET_BACK - LEG_SIZE - front
    for x, d in ((across, 0), (0, back), (across, back)):
        root.occurrences.addExistingComponent(leg, space.move(x, d))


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

        parts = []      # (part name, body), for finishing at the end
        build(Space(z_up), design.rootComponent, parts, CABINET_W, DRAWERS)
        problem = paint_parts(app, design, parts)

        app.activeViewport.fit()
        screw_lines = ", ".join(f"{runner + SCREW_HEIGHT:g}" for runner in RUNNERS)
        ui.messageBox(
            f"Base cabinet built: {CABINET_W:g} mm wide with {DRAWERS} drawers.\n\n"
            f"Drawer faces: {CABINET_W - 2 * SIDE_REVEAL:g} x {FACE_H:g}"
            + (f" and {CABINET_W - 2 * SIDE_REVEAL:g} x {2 * FACE_H + FACE_GAP:g}" if DRAWERS == 3 else "") + "\n"
            f"Runner screw lines above the cabinet base: {screw_lines} mm"
            + (f"\n\nAbout the finishes:\n{problem}" if problem else ""),
            "Base cabinet, 3 drawers, real finishes")
    except Exception:
        if ui:
            ui.messageBox("Failed:\n{}".format(traceback.format_exc()))

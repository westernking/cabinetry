"""Fusion 360 script: the whole kitchen installation.

Builds the run of units listed in RUN, in order from the right-hand wall towards
the left, with an oak worktop over it, in a new document. Each unit is one
component, and repeated cabinets are copies of the first. The wall and floor are grouped in "Room", so one click
hides them.

Origin: on the floor, at the right-hand wall, level with the front edge of the
cabinet sides (behind the drawer faces). The run extends to the left. Left and
right are as you face the units.

All dimensions follow base-cabinet-design.md in this repository. The cabinets
match BaseCabinet3DrawerRealistic and BaseCabinet4DrawerRealistic, so make any
change in all of them.
Run from Utilities > Add-ins > Scripts and Add-ins.
"""

import traceback

import adsk.core
import adsk.fusion

MM = 0.1  # the Fusion API works in centimetres

# --- What to build ----------------------------------------------------------
CABINET_W = 600         # outside width of a drawer cabinet (mm)

# The units from the right-hand wall towards the left:
#   ("washing machine", width of the cavity)
#   ("cabinet", number of drawers: 3 or 4)
#   ("dishwasher", width of the cavity)
#   ("spacer", thickness): a full-height panel fixed to the cabinet next to it
#   ("sink", outside width of the sink cabinet)
RUN = [
    ("washing machine", 640),
    ("cabinet", 3),
    ("spacer", 12),     # 12 mm plywood either side, for the dishwasher screws
    ("dishwasher", 600),
    ("spacer", 12),
    ("sink", 600),
    ("cabinet", 4),
]

# --- Room (mm) --------------------------------------------------------------
BACK_WALL = 680         # front of the cabinet sides to the back wall
WALL_H = 1200           # how much of the walls to show
WALL_T = 50
FLOOR_FRONT = 600       # how far the floor shows in front of the cabinets

# --- Worktop: solid oak (mm) ------------------------------------------------
WORKTOP_T = 25
WORKTOP_D = 720
WORKTOP_WALL_GAP = 10   # expansion gap to the back wall and to the right-hand wall
WORKTOP_FRONT = WORKTOP_D + WORKTOP_WALL_GAP - BACK_WALL    # ahead of the cabinet sides: 50
SINK_LIP = 5            # worktop overhang past the inside edge of the bowl (proposed)

# --- Washing machine: Samsung WW90T534DAN, graphite (mm) --------------------
# From the user manual: 600 x 850 x 550, or 635 deep overall with the door.
# All of the extra 85 is shown as door. The door size is scaled off a drawing.
WASHER_W, WASHER_D, WASHER_H = 600, 550, 850
WASHER_OVERALL_D = 635
WASHER_DOOR_DIA, WASHER_DOOR_UP = 500, 465

# --- Dishwasher: Lamona LAM8607, fully integrated (mm) ----------------------
# Raised on its feet until it touches the underside of the worktop, as the
# installation guide says. The recess for the toe kick is not dimensioned by the
# maker: its depth is assumed and its height is scaled off a drawing.
DISHWASHER_W, DISHWASHER_D, DISHWASHER_H = 598, 550, 818
DISHWASHER_RECESS_D, DISHWASHER_RECESS_H = 70, 100
DISHWASHER_FRONT_OVERLAP = 8    # past the cavity each side: leaves 4 of the 12 mm spacers showing

# --- Toe kick (mm) ----------------------------------------------------------
TOE_KICK_T = 17
TOE_KICK_SETBACK = 100  # behind the front edge of the worktop
TOE_KICK_GAP = 3        # below the cabinets

# --- Sink: Butler & Rose 595 fluted Belfast, BR-FLUBUT01 (mm) ----------------
SINK_W, SINK_D, SINK_H = 595, 450, 220
BOWL_W, BOWL_D, BOWL_H = 551, 406, 198
SINK_FRONT = 50         # ahead of the cabinet sides, flush with the worktop edge
WASTE_FROM_BACK = 115   # centre of the waste to the back edge of the sink
WASTE_DIA = 90          # assumed: usual size for a Belfast sink

# --- Sink cabinet (mm); the rail size is a proposal --------------------------
NOTCH_BEHIND = 5        # sides are cut down to this far behind the sink
RAIL_FACE = 80          # height of the front and back rails under the sink
SINK_DOOR_GAP = 4       # doors to the underside of the sink

# --- Carcass (mm) -----------------------------------------------------------
CARCASS_H = 725
SILICONE = 2            # joint between the sink rim and the worktop
SINK_BASE = CARCASS_H - SILICONE - SINK_H   # 503: the sides are cut down to this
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
FACE_REVEAL = 4         # cabinet edge left showing all round the faces
FACE_GAP = 4            # between faces on the same cabinet
FACE_H = (CARCASS_H - 2 * FACE_REVEAL - 3 * FACE_GAP) / 4   # 176.25; a double is two plus the gap
T_FACE = 17             # assumed: same plywood as the carcass

# --- Drawer box (mm) --------------------------------------------------------
BOX_L = 540             # runner length 550 - 10
T_BOX = 12              # sides, front and back
T_BASE = 12             # base panel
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
GRAPHITE = "Graphite appliance"
CERAMIC = "White fireclay"
WALL = "Wall and floor"

# Screen colours. Wevet No. 273 is an unofficial match (#ECEBE9), as Farrow & Ball
# does not publish one. The wood colours are only used if none of the library
# appearances below is found.
FINISHES = {
    WEVET: (236, 235, 233),
    PLYWOOD: (222, 190, 145),
    OAK: (196, 154, 100),
    STEEL: (175, 180, 185),
    BLACK: (30, 30, 30),
    GRAPHITE: (75, 77, 80),
    CERAMIC: (246, 245, 240),
    WALL: (205, 200, 190),
}
LIBRARY_FINISHES = {    # the first one found is used
    PLYWOOD: ["Plywood - Maple veneer - Satin varnish"],
    OAK: ["Oak - Semigloss", "Oak", "White Oak - Natural", "Wood - oak finished semigloss"],
}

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
    "Left Runner": STEEL,
    "Right Runner": STEEL,
    "Leg": BLACK,
    "Washing Machine Body": GRAPHITE,
    "Washing Machine Door": BLACK,
    "Dishwasher Spacer": WEVET,
    "Dishwasher Body": STEEL,
    "Dishwasher Front": WEVET,
    "Sink Cabinet Left Side": WEVET,
    "Sink Cabinet Right Side": WEVET,
    "Sink Cabinet Base": WEVET,
    "Sink Cabinet Back": WEVET,
    "Sink Rear Top": WEVET,
    "Sink Front Rail": WEVET,
    "Sink Back Rail": WEVET,
    "Sink Left Door": WEVET,
    "Sink Right Door": WEVET,
    "Belfast Sink": CERAMIC,
    "Worktop": OAK,
    "Toe Kick": WEVET,
    "Right Wall": WALL,
    "Back Wall": WALL,
    "Floor": WALL,
}


class Space:
    """Maps cabinet coordinates (x across, d depth, h up; mm) to model cm.

    ox and oh move the origin, so a part can be drawn from its own reference point.
    """

    def __init__(self, z_up, ox=0, oh=0):
        self.z_up, self.ox, self.oh = z_up, ox, oh

    def shifted(self, ox, oh):
        return Space(self.z_up, self.ox + ox, self.oh + oh)

    def _cm(self, x, d, h):
        if self.z_up:
            return x * MM, d * MM, h * MM
        return x * MM, h * MM, -d * MM

    def point(self, x, d, h):
        return adsk.core.Point3D.create(*self._cm(x + self.ox, d, h + self.oh))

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
    for wanted in LIBRARY_FINISHES.get(finish, []):
        for i in range(app.materialLibraries.count):
            try:
                found = app.materialLibraries.item(i).appearances.itemByName(wanted)
                if found:
                    return design.appearances.addByCopy(found, finish)
            except Exception:
                pass  # a library that can't be read; try the next one
    return None


def grain_along_run(body):
    """Turn solid wood grain to run along the worktop, where Fusion allows it."""
    try:
        control = adsk.core.TextureMapControl3D.cast(body.textureMapControl)
        if control:
            vector = adsk.core.Vector3D.create
            matrix = adsk.core.Matrix3D.create()
            matrix.setWithCoordinateSystem(    # the grain follows the last axis
                adsk.core.Point3D.create(0, 0, 0),
                vector(0, 1, 0), vector(0, 0, 1), vector(1, 0, 0))
            control.transform = matrix
    except Exception:
        pass  # only affects the look of the grain


def paint_parts(app, design, parts):
    """Finish (part name, body) pairs. Returns "" or a description of the problem."""
    try:
        made = {}
        missing = []
        for name, body in parts:
            finish = PART_FINISHES[name]
            if finish not in made:
                appearance = library_appearance(app, design, finish)
                if not appearance:
                    appearance = make_appearance(app, design, finish, FINISHES[finish])
                    if finish in LIBRARY_FINISHES:
                        missing.append(finish)
                made[finish] = appearance
            body.appearance = made[finish]
            if body.appearance.name != made[finish].name:
                return f"{name} did not keep its finish (it shows {body.appearance.name})."
            if name == "Worktop":
                grain_along_run(body)
        if missing:
            return (f"No library appearance was found for: {', '.join(missing)}. "
                    "Those parts have a plain colour without wood grain.")
        return ""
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
    pts = [sketch.modelToSketchSpace(space.point(x, 0, h)) for x, h in outline]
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
    circles(sketch, [space.point(x, 0, h) for x, h in centres], dia)
    return extrude(comp, sketch, name, space.point(0, d0, 0), space.point(0, d1, 0), cut_from)


def holes_from_side(space, comp, name, centres, dia, x0, x1, cut_from):
    """Round holes at (d, h) centres, running across the cabinet."""
    sketch = comp.sketches.add(comp.yZConstructionPlane)
    circles(sketch, [space.point(-space.ox, d, h) for d, h in centres], dia)
    extrude(comp, sketch, name, space.point(x0, 0, 0), space.point(x1, 0, 0), cut_from)


def hole_downwards(space, comp, name, x, d, dia, h0, h1, cut_from):
    """A round vertical hole at (x, d), from height h0 to h1."""
    flat = comp.xYConstructionPlane if space.z_up else comp.xZConstructionPlane
    sketch = comp.sketches.add(flat)
    circles(sketch, [space.point(x, d, -space.oh)], dia)
    extrude(comp, sketch, name, space.point(0, 0, h0), space.point(0, 0, h1), cut_from)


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
    pilots = [(d, t + runner + SCREW_HEIGHT) for runner in RUNNERS for d in SCREW_DEPTHS]
    comp, body = add_part(space, carcass, parts, "Cabinet Left Side",
                          rect(0, t, 0, CARCASS_H), 0, CARCASS_D)
    holes_from_side(space, comp, "Pilot holes for runner screws", pilots, PILOT_DIA,
                    t - PILOT_DEPTH, t, body)
    comp, body = add_part(space, carcass, parts, "Cabinet Right Side",
                          rect(W - t, W, 0, CARCASS_H), 0, CARCASS_D)
    holes_from_side(space, comp, "Pilot holes for runner screws", pilots, PILOT_DIA,
                    W - t, W - t + PILOT_DEPTH, body)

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

    # Back: no skirt, stands on top of the base
    hooks = [(x1 + HOOK_IN, h1 + HOOK_UP), (x2 - HOOK_IN, h1 + HOOK_UP)]
    comp, body = add_part(space, box, parts, "Drawer Box Back",
                          rect(x1, x2, h2, top), BOX_L - t, BOX_L)
    holes_from_rear(space, comp, "Runner hook holes", hooks, HOOK_DIA, BOX_L - HOOK_DEPTH, BOX_L, body)

    # Base: in the front and side grooves, running out flush with the rear face
    e = g - BASE_PLAY
    comp, body = add_part(space, box, parts, "Drawer Box Base",
                          rect(x1 - e, x2 + e, h1, h2), t - e, BOX_L)
    holes_from_rear(space, comp, "Runner hook holes", hooks, HOOK_DIA, BOX_L - HOOK_DEPTH, BOX_L, body)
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
                          BOX_L - HOOK_DEPTH, NL - HOOK_PLATE_T)

    for group, centres in HOLE_GROUPS:
        holes_from_side(space, comp, group, centres, MOUNT_HOLE_DIA,
                        place(0), place(FLANGE_T), fixed)

    for body in (fixed, middle, drawer, plate, pin):
        parts.append((name, body))
    return comp


def build_cabinet(space, root, parts, W, drawers):
    """Build a drawer cabinet from its bottom left front corner, inside root."""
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
            space.shifted(T_CARCASS, h), root, parts, "Left"))
        place_part("Right", slot, lambda h: build_runner(
            space.shifted(W - T_CARCASS, h), root, parts, "Right"))

    # Faces: the first starts just above the underside of the cabinet
    faces = new_component(root, "Drawer Faces")
    drawn_faces = {}
    for slot, count, kind, _ in layout:
        bottom = FACE_REVEAL + slot * (FACE_H + FACE_GAP)
        if kind in drawn_faces:
            comp, first = drawn_faces[kind]
            faces.occurrences.addExistingComponent(comp, space.move(h=bottom - first))
        else:
            height = count * FACE_H + (count - 1) * FACE_GAP
            comp, _ = add_part(space, faces, parts, f"{kind} Drawer Face",
                               rect(FACE_REVEAL, W - FACE_REVEAL, bottom, bottom + height),
                               -T_FACE, 0)
            drawn_faces[kind] = (comp, bottom)

    build_legs(space, root, parts, W)


def build_legs(space, root, parts, W):
    left, front = LEG_INSET_SIDE, LEG_INSET_FRONT
    leg, _ = add_part(space, root, parts, "Leg",
                      rect(left, left + LEG_SIZE, -LEG_H, 0), front, front + LEG_SIZE)
    across = W - 2 * LEG_INSET_SIDE - LEG_SIZE
    back = CARCASS_D - LEG_INSET_BACK - LEG_SIZE - front
    for x, d in ((across, 0), (0, back), (across, back)):
        root.occurrences.addExistingComponent(leg, space.move(x, d))


def build_washing_machine(space, comp, parts, cavity):
    """The machine on the floor, centred, its door level with the drawer faces."""
    x0 = (cavity - WASHER_W) / 2
    front = WASHER_OVERALL_D - WASHER_D - T_FACE
    add_part(space, comp, parts, "Washing Machine Body",
             rect(x0, x0 + WASHER_W, 0, WASHER_H), front, front + WASHER_D)
    door = new_component(comp, "Washing Machine Door")
    body = holes_from_rear(space, door, "Washing Machine Door",
                           [(cavity / 2, WASHER_DOOR_UP)], WASHER_DOOR_DIA, -T_FACE, front)
    parts.append(("Washing Machine Door", body))


def build_dishwasher(space, comp, parts, cavity):
    """The machine raised to the worktop, with a front to match the drawer faces.

    There is no carcass: the machine is screwed to the spacers either side of it.
    """
    x0 = (cavity - DISHWASHER_W) / 2
    x1 = x0 + DISHWASHER_W
    top = LEG_H + CARCASS_H
    bottom = top - DISHWASHER_H
    machine, body = add_part(space, comp, parts, "Dishwasher Body",
                             rect(x0, x1, bottom, top), 0, DISHWASHER_D)
    section(space, machine, "Recess for toe kick",
            rect(x0, x1, bottom, bottom + DISHWASHER_RECESS_H), 0, DISHWASHER_RECESS_D, body)
    front_h = 4 * FACE_H + 3 * FACE_GAP
    add_part(space, comp, parts, "Dishwasher Front",
             rect(-DISHWASHER_FRONT_OVERLAP, cavity + DISHWASHER_FRONT_OVERLAP, LEG_H + FACE_REVEAL,
                   LEG_H + FACE_REVEAL + front_h), -T_FACE, 0)


def build_sink_cabinet(space, comp, parts, W):
    """The sink sits on top of the sides, which are cut down at the front for it."""
    t = T_CARCASS
    top = SINK_BASE
    sink_back = SINK_D - SINK_FRONT
    carcass = new_component(comp, "Sink Cabinet Carcass")
    for side, x in (("Left", 0), ("Right", W - t)):
        panel, body = add_part(space, carcass, parts, f"Sink Cabinet {side} Side",
                               rect(x, x + t, 0, CARCASS_H), 0, CARCASS_D)
        section(space, panel, "Cutout for sink", rect(x, x + t, top, CARCASS_H),
                0, sink_back + NOTCH_BEHIND, body)
    add_part(space, carcass, parts, "Sink Cabinet Base", rect(t, W - t, 0, t), 0, CARCASS_D)
    add_part(space, carcass, parts, "Sink Cabinet Back",
             rect(0, W, 0, CARCASS_H), CARCASS_D, CARCASS_D + T_BACK)
    # Part of a top, behind the sink: supports the worktop and ties the sides
    add_part(space, carcass, parts, "Sink Rear Top",
             rect(t, W - t, CARCASS_H - t, CARCASS_H), sink_back + NOTCH_BEHIND, CARCASS_D)
    rail = rect(t, W - t, top - RAIL_FACE, top)
    add_part(space, carcass, parts, "Sink Front Rail", rail, 0, t)
    add_part(space, carcass, parts, "Sink Back Rail", rail, sink_back - t, sink_back)

    doors = new_component(comp, "Sink Doors")
    door_h = top - SINK_DOOR_GAP
    middle = W / 2
    add_part(space, doors, parts, "Sink Left Door",
             rect(FACE_REVEAL, middle - FACE_GAP / 2, FACE_REVEAL, door_h), -T_FACE, 0)
    add_part(space, doors, parts, "Sink Right Door",
             rect(middle + FACE_GAP / 2, W - FACE_REVEAL, FACE_REVEAL, door_h), -T_FACE, 0)

    x0 = (W - SINK_W) / 2
    sink, body = add_part(space, comp, parts, "Belfast Sink",
                          rect(x0, x0 + SINK_W, top, top + SINK_H), -SINK_FRONT, sink_back)
    wall_x, wall_d = (SINK_W - BOWL_W) / 2, (SINK_D - BOWL_D) / 2
    bowl_floor = top + SINK_H - BOWL_H
    section(space, sink, "Bowl",
            rect(x0 + wall_x, x0 + SINK_W - wall_x, bowl_floor, top + SINK_H),
            wall_d - SINK_FRONT, sink_back - wall_d, body)
    hole_downwards(space, sink, "Waste", W / 2, sink_back - WASTE_FROM_BACK, WASTE_DIA,
                   top, bowl_floor, body)

    build_legs(space, comp, parts, W)


def build_worktop(space, root, parts, length, sinks):
    """One oak top over the whole run, cut through at the front for each sink.

    sinks holds the centre of each sink cabinet.
    """
    bottom = LEG_H + CARCASS_H
    comp, body = add_part(space, root, parts, "Worktop",
                          rect(-length, -WORKTOP_WALL_GAP, bottom, bottom + WORKTOP_T),
                          -WORKTOP_FRONT, WORKTOP_D - WORKTOP_FRONT)
    half = BOWL_W / 2 - SINK_LIP
    bowl_back = SINK_D - SINK_FRONT - (SINK_D - BOWL_D) / 2
    for centre in sinks:
        section(space, comp, "Cutout for sink",
                rect(centre - half, centre + half, bottom, bottom + WORKTOP_T),
                -WORKTOP_FRONT, bowl_back - SINK_LIP, body)


def build_toe_kick(space, root, parts, placed):
    """A board along the floor under everything except the washing machine."""
    stretches = []
    for name, left, right in placed:
        if name == "Washing Machine":
            continue
        if stretches and stretches[-1][1] == right:
            stretches[-1][1] = left
        else:
            stretches.append([right, left])
    front = TOE_KICK_SETBACK - WORKTOP_FRONT
    for right, left in stretches:
        add_part(space, root, parts, "Toe Kick", rect(left, right, 0, LEG_H - TOE_KICK_GAP),
                 front, front + TOE_KICK_T)


def build_room(space, root, parts, length):
    room = new_component(root, "Room")
    left = -length
    add_part(space, room, parts, "Right Wall",
             rect(0, WALL_T, 0, WALL_H), -FLOOR_FRONT, BACK_WALL + WALL_T)
    add_part(space, room, parts, "Back Wall",
             rect(left, 0, 0, WALL_H), BACK_WALL, BACK_WALL + WALL_T)
    add_part(space, room, parts, "Floor",
             rect(left, WALL_T, -WALL_T, 0), -FLOOR_FRONT, BACK_WALL + WALL_T)


def build_run(space, root, parts):
    """Build every unit in RUN. Returns [(name, left x, right x)]."""
    placed = []
    drawn = {}
    right = 0
    for kind, value in RUN:
        width = CABINET_W if kind == "cabinet" else value
        left = right - width
        name = {"cabinet": f"{value} Drawer Cabinet", "washing machine": "Washing Machine",
                "dishwasher": "Dishwasher", "spacer": "Dishwasher Spacer", "sink": "Sink Cabinet"}[kind]
        if (kind, value) in drawn:
            comp, first = drawn[(kind, value)]
            root.occurrences.addExistingComponent(comp, space.move(x=left - first))
        else:
            comp = new_component(root, name)
            drawn[(kind, value)] = (comp, left)
            if kind == "cabinet":
                build_cabinet(space.shifted(left, LEG_H), comp, parts, width, value)
            elif kind == "sink":
                build_sink_cabinet(space.shifted(left, LEG_H), comp, parts, width)
            elif kind == "spacer":
                add_part(space.shifted(left, LEG_H), comp, parts, "Dishwasher Spacer",
                         rect(0, width, 0, CARCASS_H), 0, CARCASS_D)
            elif kind == "dishwasher":
                build_dishwasher(space.shifted(left, 0), comp, parts, width)
            else:
                build_washing_machine(space.shifted(left, 0), comp, parts, width)
        placed.append((name, left, right))
        right = left
    sinks = [(left + right) / 2 for (name, left, right) in placed if name == "Sink Cabinet"]
    build_worktop(space, root, parts, -placed[-1][1], sinks)
    build_toe_kick(space, root, parts, placed)
    build_room(space, root, parts, -placed[-1][1])
    return placed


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
        placed = build_run(Space(z_up), design.rootComponent, parts)
        problem = paint_parts(app, design, parts)

        app.activeViewport.fit()
        units = "\n".join(f"{name}: {-right:g} to {-left:g} mm"
                          for name, left, right in placed)
        ui.messageBox(
            f"Kitchen built, {-placed[-1][1]:g} mm long.\n\n"
            f"Distance from the right-hand wall:\n{units}"
            + (f"\n\nAbout the finishes:\n{problem}" if problem else ""),
            "Kitchen")
    except Exception:
        if ui:
            ui.messageBox("Failed:\n{}".format(traceback.format_exc()))

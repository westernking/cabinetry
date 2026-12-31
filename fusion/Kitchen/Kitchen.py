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
change in all of them. The shallow drawer cabinet on the chimney breast is only here.
Run from Utilities > Add-ins > Scripts and Add-ins.
"""

import traceback

import adsk.core
import adsk.fusion

MM = 0.1  # the Fusion API works in centimetres

# --- What to build ----------------------------------------------------------
CABINET_W = 600         # outside width of a drawer cabinet (mm)

SPACER_T = 11.4         # "12 mm" ply, measured; the dishwasher front covers all but the reveal

# The units from the right-hand wall towards the left:
#   ("washing machine", width of the cavity)
#   ("cabinet", number of drawers: 3 or 4), with 550 runners
#   ("shallow cabinet", number of drawers): the same with 400 runners, against the chimney breast
#   ("dishwasher", width of the cavity)
#   ("spacer", thickness): a full-height panel fixed to the cabinet next to it
#   ("sink", outside width of the sink cabinet)
#   ("cupboard", outside width): full depth, a pair of doors and one shelf; stands in the firebox
RUN = [
    ("washing machine", 640),
    ("cabinet", 3),
    ("spacer", SPACER_T),   # plywood either side, for the dishwasher screws
    ("dishwasher", 600),
    ("spacer", SPACER_T),
    ("sink", 600),
    ("cabinet", 3),
    ("shallow cabinet", 4),
    ("cupboard", 600),
]

# --- Room (mm) --------------------------------------------------------------
BACK_WALL = 680         # front of the cabinet sides to the back wall
WALL_H = 1200           # how much of the walls to show
WALL_T = 50
WALL_FRONT = 600        # how far the right-hand wall comes ahead of the cabinets
FLOOR_FRONT = 1126      # how far the floor shows in front of the cabinets

# --- Floor tiles (mm) -------------------------------------------------------
TILE = 600
GROUT_W = 3             # width of the joints (assumed)
GROUT_DOWN = 2          # joints sit this far below the tiles
# Width of the first tile at the right-hand wall and of the first row at the back
# wall. Change these to match the real floor.
TILE_FIRST_X, TILE_FIRST_D = 600, 600

# --- Worktop: solid oak (mm) ------------------------------------------------
WORKTOP_T = 25
WORKTOP_D = 720
WORKTOP_WALL_GAP = 10   # expansion gap to the back wall and to the right-hand wall
WORKTOP_FRONT = WORKTOP_D + WORKTOP_WALL_GAP - BACK_WALL    # ahead of the cabinet sides: 50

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

# --- Toe kick (mm) ----------------------------------------------------------
TOE_KICK_T = 17
TOE_KICK_SETBACK = 100  # behind the front edge of the worktop
TOE_KICK_GAP = 3        # below the cabinets

# --- Sink: Butler & Rose 595 fluted Belfast, BR-FLUBUT01 (mm) ----------------
SINK_W, SINK_D, SINK_H = 595, 450, 220
BOWL_W, BOWL_D, BOWL_H = 551, 406, 198
SINK_FRONT = 50         # ahead of the cabinet sides, flush with the worktop edge
WASTE_FROM_BACK = 115   # centre of the waste to the back edge of the sink
WASTE_DIA = 90
OVERFLOW_DIA, OVERFLOW_DOWN = 35, 47    # centre below the rim, in the back wall

# Flutes on the front: a shallow hollow with a round top, running out at the bottom
FLUTES = 10
FLUTE_W, FLUTE_DEPTH = 22, 3.5
FLUTE_SPACING = 52.5    # 22 wide + 30.5 between
FLUTE_TOP = 45          # below the rim

# Rounding, scaled off the maker's drawing. The bowl is simplified: the real one
# tapers, with a rounder floor.
SINK_FRONT_CORNER_R = 28    # upright outside corners
SINK_BACK_CORNER_R = 20
SINK_BOTTOM_R = 8       # outside bottom edges
SINK_RIM_R = 8          # outside top edge
BOWL_CORNER_R = 10      # upright inside corners, and the worktop cutout to match
BOWL_FLOOR_R = 9        # inside bottom edges
BOWL_RIM_R = 4          # inside top edge

# --- Sink cabinet (mm); the rail size is a proposal --------------------------
NOTCH_BEHIND = 5        # sides are cut down to this far behind the sink
RAIL_FACE = 80          # height of the rails and bearers under the sink

# --- Carcass (mm) -----------------------------------------------------------
CARCASS_H = 725
SILICONE = 2            # joint between the sink rim and the worktop
SINK_BASE = CARCASS_H - SILICONE - SINK_H   # 503: the sides are cut down to this
CARCASS_D = 580         # inside depth; the back is fixed on behind
T_CARCASS = 17
T_BACK = 9              # fixed on behind the sides
SHALLOW_D = 417         # inside depth with 400 runners: 400 + 3 + box front (11.4) + shim (2) = 416.4
# Front of the cabinet sides to the chimney breast. Assumed: the shallow cabinet just
# fits, fixed through its back. MEASURE IT: the real chimney must not be any closer.
CHIMNEY_FRONT = SHALLOW_D + T_BACK      # 426
# Firebox: the old fireplace opening, which takes the cupboard. All assumed, to be measured.
FIREBOX_CLEAR = 20      # either side of the cupboard
FIREBOX_H = 1000        # floor to the top of the opening: must clear the worktop (900)
CHIMNEY_PAST = 300      # how much of the breast to show to the left of the opening

LEG_H = 150             # legs are placeholders
LEG_SIZE = 40
LEG_INSET_SIDE = 50
LEG_INSET_FRONT = 70
LEG_INSET_BACK = 50

# --- Cupboard shelf (mm): loose, half way up inside --------------------------
SHELF_PLAY = 1          # each end
SHELF_BACK = 20         # behind the front edge of the sides

# --- Drawer layout (mm) -----------------------------------------------------
RUNNERS = [0, 175, 350, 525]    # runner bottom edges above the cabinet base, lowest first
SINGLE_H, DOUBLE_H = 142, 317     # double = single + one runner spacing
LAYOUTS = {     # (runner used, counted from 0; faces' worth of height; box name; box height)
    4: [(0, 1, "Single", SINGLE_H), (1, 1, "Single", SINGLE_H),
        (2, 1, "Single", SINGLE_H), (3, 1, "Single", SINGLE_H)],
    3: [(0, 2, "Double", DOUBLE_H), (2, 1, "Single", SINGLE_H), (3, 1, "Single", SINGLE_H)],
}

# --- Drawer faces (mm): full overlay, all alike -----------------------------
# Change these two numbers to try other gaps: every front follows them.
SIDE_REVEAL = 8         # cabinet edge left showing at each side of the faces
FACE_GAP = 4            # between faces on one cabinet, above and below them, and under the sink
FACE_H = round((CARCASS_H - 5 * FACE_GAP) / 4)    # whole mm; any spare goes under the worktop.
                                                  # A double is two plus the gap
T_FACE = 17             # assumed: same plywood as the carcass

# --- Tongue-and-groove look and knobs (mm) ----------------------------------
# Only in this script so far. The grooves are decided, but switched off until all
# the kitchen components are modelled; set to True to put them back.
GROOVED_FRONTS = False
KNOBS = True
BOARD_W = 70            # wanted width; each front gets the whole number of boards nearest to it
FRONT_GROOVE_W = 3      # one saw kerf
FRONT_GROOVE_DEPTH = 3
KNOB_DOWN = 50          # centre below the top edge of the front
KNOB_DIA, KNOB_STEM_DIA, KNOB_OUT = 25, 12, 30     # placeholder: ball on a stem

# --- Drawer box (mm) --------------------------------------------------------
# Box sides are the runner length - 10 + box front (11.4) + shim (2), whole mm: see DEEP, SHALLOW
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
# 760H5500S and 760H4000S: nominal lengths 550 and 400, both with the same screw holes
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
REAR_HOLE_DEPTH = 329                       # optional extra screw, at LOWER_HEIGHT (550 only)
CABINET_PROFILE_START = 2                   # the fixed part; where it ends is in DEEP, SHALLOW
FLANGE_T, FLANGE_H = 2, 49

# --- Connector screws to the neighbouring carcass (mm) -----------------------
# SPAX 4 x 30 flat-head cabinet connectors (4 x 25 into an 11.4 spacer), driven from
# inside this cabinet through clearance holes, so the heads pull the sides tight.
# Only on sides with a carcass or spacer next to them, from RUN. One in each gap between a runner's flange and the next runner (or the top), centred.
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



class Size:
    """The dimensions that change with the length of the runners (mm)."""

    def __init__(self, nl, depth, box_l, profile_end, rear_hole):
        self.nl = nl                    # nominal length of the runners
        self.depth = depth              # inside depth of the cabinet
        self.box_l = box_l              # length of the drawer box sides
        self.profile_end = profile_end  # back end of the runner's fixed part, scaled off
        self.rear_hole = rear_hole      # has the optional rear screw hole


DEEP = Size(550, CARCASS_D, 553, 367, True)
SHALLOW = Size(400, SHALLOW_D, 403, 322, False)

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
WALL = "Wall"
SLATE = "Black slate-effect tile"
GROUT = "Medium grey grout"
BRASS = "Brass"

# Screen colours. Wevet No. 273 is an unofficial match (#ECEBE9), as Farrow & Ball
# does not publish one. The wood and slate colours are only used if none of the library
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
    SLATE: (45, 47, 50),
    GROUT: (140, 140, 138),
    BRASS: (201, 164, 92),
}
LIBRARY_FINISHES = {    # the first one found is used
    PLYWOOD: ["Plywood - Maple veneer - Satin varnish"],
    SLATE: ["Slate - Black", "Slate - Cut - Black", "Slate - Flooring - Dark Grey"],
    OAK: ["Oak - Semigloss", "Oak", "White Oak - Natural", "Wood - oak finished semigloss"],
    BRASS: ["Brass - Satin", "Brass - Polished", "Brass - Matte"],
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
    "Locking Device Shim": OAK,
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
    "Sink Left Bearer": WEVET,
    "Sink Right Bearer": WEVET,
    "Sink Left Door": WEVET,
    "Sink Right Door": WEVET,
    "Belfast Sink": CERAMIC,
    "Worktop": OAK,
    "Toe Kick": WEVET,
    "Cupboard Left Side": WEVET,
    "Cupboard Right Side": WEVET,
    "Cupboard Base": WEVET,
    "Cupboard Top": WEVET,
    "Cupboard Back": WEVET,
    "Cupboard Shelf": WEVET,
    "Cupboard Left Door": WEVET,
    "Cupboard Right Door": WEVET,
    "Chimney Breast": WALL,
    "Right Wall": WALL,
    "Back Wall": WALL,
    "Floor Tiles": SLATE,
    "Floor Grout": GROUT,
    "Knob": BRASS,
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

    def where(self, p):
        """The (x, d, h) in mm of a model point: the reverse of point()."""
        d, h = (p.y, p.z) if self.z_up else (-p.z, p.y)
        return p.x / MM - self.ox, d / MM - self.od, h / MM - self.oh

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
                    "Those parts have a plain colour without any texture.")
        return ""
    except Exception:
        return traceback.format_exc()


NOTES = []              # anything to report at the end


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


def draw_outline(sketch, pts):
    """Draw a closed outline through points in sketch space."""
    lines = sketch.sketchCurves.sketchLines
    first = lines.addByTwoPoints(pts[0], pts[1])
    last = first
    for p in pts[2:]:
        last = lines.addByTwoPoints(last.endSketchPoint, p)
    lines.addByTwoPoints(last.endSketchPoint, first.startSketchPoint)


def section(space, comp, name, outline, d0, d1, cut_from=None):
    """Extrude an (x, h) outline from depth d0 to d1."""
    sketch = comp.sketches.add(space.upright_plane(comp))
    pts = [sketch.modelToSketchSpace(space.point(x, -space.od, h)) for x, h in outline]
    draw_outline(sketch, pts)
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


def hole_downwards(space, comp, name, x, d, dia, h0, h1, cut_from):
    """A round vertical hole at (x, d), from height h0 to h1."""
    flat = comp.xYConstructionPlane if space.z_up else comp.xZConstructionPlane
    sketch = comp.sketches.add(flat)
    circles(sketch, [space.point(x, d, -space.oh)], dia)
    extrude(comp, sketch, name, space.point(0, 0, h0), space.point(0, 0, h1), cut_from)


def round_edges(space, comp, body, name, radius, wanted):
    """Fillet every edge for which wanted(start, end) is true, points as (x, d, h)."""
    edges = adsk.core.ObjectCollection.create()
    for edge in body.edges:
        if wanted(space.where(edge.startVertex.geometry), space.where(edge.endVertex.geometry)):
            edges.add(edge)
    try:
        fillets = comp.features.filletFeatures
        inp = fillets.createInput()
        inp.edgeSetInputs.addConstantRadiusEdgeSet(
            edges, adsk.core.ValueInput.createByReal(radius * MM), False)
        fillets.add(inp).name = name
    except Exception as error:
        NOTES.append(f"{name}: could not be rounded ({error}).")


def near(a, b):
    return abs(a - b) < 0.01


def upright_at(xs, ds):
    """Picks upright edges standing at any of the given x and depth positions."""
    return lambda a, b: (near(a[0], b[0]) and near(a[1], b[1]) and not near(a[2], b[2])
                         and any(near(a[0], x) for x in xs) and any(near(a[1], d) for d in ds))


def level_at(h):
    """Picks edges lying at one height."""
    return lambda a, b: near(a[2], h) and near(b[2], h)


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


def front_boards(x0, x1):
    """[left, right] of each board across a front, all the same width."""
    pitch = BOARD_W + FRONT_GROOVE_W
    count = max(1, round((x1 - x0 + FRONT_GROOVE_W) / pitch))
    width = (x1 - x0 - (count - 1) * FRONT_GROOVE_W) / count
    starts = [x0 + i * (width + FRONT_GROOVE_W) for i in range(count)]
    return [(x, x + width) for x in starts]


def build_knob(space, parent, parts, x, h):
    """A ball knob on the front of a face, centred at (x, h). Returns its component."""
    comp = new_component(parent, "Knob")
    flat = comp.xYConstructionPlane if space.z_up else comp.xZConstructionPlane
    plane_input = comp.constructionPlanes.createInput()
    offset = dot(space.point(0, 0, h), flat.geometry.normal)
    plane_input.setByOffset(flat, adsk.core.ValueInput.createByReal(offset))
    plane = comp.constructionPlanes.add(plane_input)
    plane.name = "Knob plane"
    plane.isLightBulbOn = False
    sketch = comp.sketches.add(plane)
    sketch.name = "Knob"

    def at(across, out):
        return sketch.modelToSketchSpace(space.point(x + across, -T_FACE - out, h))

    ball, stem = KNOB_DIA / 2, KNOB_STEM_DIA / 2
    middle = KNOB_OUT - ball                            # centre of the ball
    neck = middle - (ball ** 2 - stem ** 2) ** 0.5      # where the stem meets it
    lines = sketch.sketchCurves.sketchLines
    axis = lines.addByTwoPoints(at(0, 0), at(0, KNOB_OUT))
    foot = lines.addByTwoPoints(axis.startSketchPoint, at(stem, 0))
    side = lines.addByTwoPoints(foot.endSketchPoint, at(stem, neck))
    sketch.sketchCurves.sketchArcs.addByThreePoints(
        side.endSketchPoint, at(ball, middle), axis.endSketchPoint)

    revolves = comp.features.revolveFeatures
    inp = revolves.createInput(sketch.profiles.item(0), axis,
                               adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
    inp.setAngleExtent(False, adsk.core.ValueInput.createByString("360 deg"))
    feature = revolves.add(inp)
    feature.name = "Knob"
    sketch.isVisible = False
    body = feature.bodies.item(0)
    body.name = "Knob"
    parts.append(("Knob", body))
    return comp


def add_front(space, parent, parts, name, outline, knob_boards=(1, -2)):
    """A drawer face or door, with its grooves and knobs. Returns (component, body).

    knob_boards says which boards carry a knob, counted like a Python list: the
    default is the second board in from each end.
    """
    comp, body = add_part(space, parent, parts, name, outline, -T_FACE, 0)
    xs, hs = [x for x, _ in outline], [h for _, h in outline]
    boards = front_boards(min(xs), max(xs))
    if GROOVED_FRONTS and len(boards) > 1:
        sketch = comp.sketches.add(space.upright_plane(comp))
        for (_, left), (right, _) in zip(boards, boards[1:]):
            draw_outline(sketch, [sketch.modelToSketchSpace(space.point(x, 0, h))
                                  for x, h in rect(left, right, min(hs), max(hs))])
        extrude(comp, sketch, "Tongue-and-groove lines", space.point(0, -T_FACE, 0),
                space.point(0, -T_FACE + FRONT_GROOVE_DEPTH, 0), body)
    if KNOBS:
        try:
            centres = [sum(boards[i]) / 2 for i in knob_boards]
            knob = build_knob(space, comp, parts, centres[0], max(hs) - KNOB_DOWN)
            for x in centres[1:]:
                comp.occurrences.addExistingComponent(knob, space.move(x=x - centres[0]))
        except Exception as error:
            NOTES.append(f"{name}: knobs could not be added ({error}).")
    return comp, body


def connectors_for(neighbour):
    """(depth, height) of the connector screws on a side, for what stands next to it."""
    if neighbour not in ("sink", "spacer", "cabinet", "shallow cabinet", "cupboard"):
        return []           # nothing to fix to: a wall, an appliance or the end of the run
    heights = CONNECTOR_HEIGHTS
    if neighbour == "sink":     # the sink cabinet side is cut away above SINK_BASE
        heights = [h for h in heights if h < SINK_BASE - 10]
    return [(CONNECTOR_IN, h) for h in heights]


def build_carcass(space, root, parts, W, neighbours=None, size=DEEP):
    """neighbours: {"Left": kind, "Right": kind} of the units either side, from RUN."""
    carcass = new_component(root, "Cabinet Carcass")
    t = T_CARCASS
    neighbours = neighbours or {}
    # Two drawer cabinets side by side: screw from the right-hand one only
    if neighbours.get("Right") in ("cabinet", "shallow cabinet"):
        neighbours = {**neighbours, "Right": None}

    # Every side gets the screw holes for all four runner positions
    pilots = [(RUNNER_SETBACK + d, t + runner + SCREW_HEIGHT) for runner in RUNNERS for d in SCREW_DEPTHS]
    comp, body = add_part(space, carcass, parts, "Cabinet Left Side",
                          rect(0, t, 0, CARCASS_H), 0, size.depth)
    holes_from_side(space, comp, "Pilot holes for runner screws", pilots, PILOT_DIA,
                    t - PILOT_DEPTH, t, body)
    if connectors_for(neighbours.get("Left")):
        holes_from_side(space, comp, "Holes for connector screws",
                        connectors_for(neighbours.get("Left")), CONNECTOR_DIA, 0, t, body)
    comp, body = add_part(space, carcass, parts, "Cabinet Right Side",
                          rect(W - t, W, 0, CARCASS_H), 0, size.depth)
    holes_from_side(space, comp, "Pilot holes for runner screws", pilots, PILOT_DIA,
                    W - t, W - t + PILOT_DEPTH, body)
    if connectors_for(neighbours.get("Right")):
        holes_from_side(space, comp, "Holes for connector screws",
                        connectors_for(neighbours.get("Right")), CONNECTOR_DIA, W - t, W, body)

    add_part(space, carcass, parts, "Cabinet Base", rect(t, W - t, 0, t), 0, size.depth)
    add_part(space, carcass, parts, "Cabinet Top",
             rect(t, W - t, CARCASS_H - t, CARCASS_H), 0, size.depth)
    add_part(space, carcass, parts, "Cabinet Back",
             rect(0, W, 0, CARCASS_H), size.depth, size.depth + T_BACK)


def build_box(space, root, parts, name, inside, box_h, size=DEEP):
    """Build a drawer box, drawn from the runner origin of its left runner."""
    box = new_component(root, name)
    t, box_l = T_BOX, size.box_l
    x1, x2 = SIDE_SPACE, inside - SIDE_SPACE    # inside faces of the drawer sides
    x0, x3 = x1 - t, x2 + t                     # outside faces of the drawer sides
    h1 = BASE_HEIGHT                            # underside of the base
    h0 = h1 - SKIRT                             # bottom edge of the box
    h2 = h1 + T_BASE                            # top face of the base
    top = h0 + box_h
    g = GROOVE_DEPTH

    comp, body = add_part(space, box, parts, "Drawer Box Left Side",
                          rect(x0, x1, h0, top), 0, box_l)
    section(space, comp, "Groove for base", rect(x1 - g, x1, h1, h2), 0, box_l, body)

    comp, body = add_part(space, box, parts, "Drawer Box Right Side",
                          rect(x2, x3, h0, top), 0, box_l)
    section(space, comp, "Groove for base", rect(x2, x2 + g, h1, h2), 0, box_l, body)

    comp, body = add_part(space, box, parts, "Drawer Box Front",
                          rect(x1, x2, h0, top), 0, t)
    section(space, comp, "Groove for base", rect(x1, x2, h1, h2), t - g, t, body)

    # Back: no skirt, stands on top of the base. Panel sizes are rounded to whole mm.
    hooks = [(x1 + HOOK_IN, h1 + HOOK_UP), (x2 - HOOK_IN, h1 + HOOK_UP)]
    comp, body = add_part(space, box, parts, "Drawer Box Back",
                          rect(x1, x2, h2, h2 + round(top - h2)), box_l - t, box_l)
    holes_from_rear(space, comp, "Runner hook holes", hooks, HOOK_DIA, box_l - HOOK_DEPTH, box_l, body)

    # Base: in the front and side grooves, running out flush with the rear face
    e = g - BASE_PLAY
    comp, body = add_part(space, box, parts, "Drawer Box Base",
                          rect(x1 - e, x2 + e, h1, h2), box_l - round(box_l - t + e), box_l)
    holes_from_rear(space, comp, "Runner hook holes", hooks, HOOK_DIA, box_l - HOOK_DEPTH, box_l, body)

    # Shims behind the locking devices: below the base, on the back of the front
    for side, x in (("Left", x1), ("Right", x2 - SHIM_W)):
        add_part(space, box, parts, "Locking Device Shim", rect(x, x + SHIM_W, h0, h1), t, t + SHIM_T)
    return box


def build_runner(space, root, parts, side, size=DEEP):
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
    ]), CABINET_PROFILE_START, size.profile_end)

    middle = section(space, comp, "Middle profile", outline([
        (DRAWER_IN, HOUSING_LOW), (RAIL_OUT, HOUSING_LOW),
        (RAIL_OUT, RAIL_H), (DRAWER_IN, RAIL_H),
    ]), size.profile_end, size.nl)

    drawer = section(space, comp, "Drawer profile", outline([
        (DRAWER_IN, RAIL_H), (RAIL_OUT, RAIL_H), (RAIL_OUT, HOUSING_LOW),
        (HOUSING_OUT, HOUSING_LOW), (HOUSING_OUT, HOUSING_HIGH),
        (DRAWER_OUT, HOUSING_HIGH), (DRAWER_OUT, BASE_HEIGHT), (DRAWER_IN, BASE_HEIGHT),
    ]), DRAWER_PROFILE_START, size.nl)

    # Rear hook: plate behind the box, pin entering the back of the box
    plate = section(space, comp, "Rear hook plate", outline([
        (DRAWER_IN, BASE_HEIGHT), (DRAWER_OUT, BASE_HEIGHT),
        (DRAWER_OUT, BASE_HEIGHT + HOOK_PLATE_UP), (DRAWER_IN, BASE_HEIGHT + HOOK_PLATE_UP),
    ]), size.nl - HOOK_PLATE_T, size.nl)
    pin = holes_from_rear(space, comp, "Rear hook pin",
                          [(place(SIDE_SPACE + HOOK_IN), BASE_HEIGHT + HOOK_UP)], HOOK_DIA,
                          size.nl - 10 - HOOK_DEPTH, size.nl - HOOK_PLATE_T)

    for group, centres in HOLE_GROUPS:
        if "optional rear" in group and not size.rear_hole:
            continue
        holes_from_side(space, comp, group, centres, MOUNT_HOLE_DIA,
                        place(0), place(FLANGE_T), fixed)

    for body in (fixed, middle, drawer, plate, pin):
        parts.append((name, body))
    return comp


def build_cabinet(space, root, parts, W, drawers, neighbours=None, size=DEEP):
    """Build a drawer cabinet from its bottom left front corner, inside root."""
    inside = W - 2 * T_CARCASS
    layout = LAYOUTS[drawers]
    build_carcass(space, root, parts, W, neighbours, size)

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
            space.shifted(T_CARCASS, h), root, parts, f"{kind} Drawer Box", inside, box_h, size))
        place_part("Left", slot, lambda h: build_runner(
            space.shifted(T_CARCASS, h, RUNNER_SETBACK), root, parts, "Left", size))
        place_part("Right", slot, lambda h: build_runner(
            space.shifted(W - T_CARCASS, h, RUNNER_SETBACK), root, parts, "Right", size))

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
            comp, _ = add_front(space, faces, parts, f"{kind} Drawer Face",
                                rect(SIDE_REVEAL, W - SIDE_REVEAL, bottom, bottom + height))
            drawn_faces[kind] = (comp, bottom)

    build_legs(space, root, parts, W, size.depth)


def build_legs(space, root, parts, W, depth=CARCASS_D):
    left, front = LEG_INSET_SIDE, LEG_INSET_FRONT
    leg, _ = add_part(space, root, parts, "Leg",
                      rect(left, left + LEG_SIZE, -LEG_H, 0), front, front + LEG_SIZE)
    across = W - 2 * LEG_INSET_SIDE - LEG_SIZE
    back = depth - LEG_INSET_BACK - LEG_SIZE - front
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
    width = round(cavity + 2 * (SPACER_T - SIDE_REVEAL))      # whole mm, centred
    add_front(space, comp, parts, "Dishwasher Front",
              rect((cavity - width) / 2, (cavity + width) / 2, LEG_H + FACE_GAP,
                   LEG_H + FACE_GAP + front_h))


def cut_flutes(space, comp, body, centre, bottom, rim):
    """Cut the flutes with a round-nosed cutter shape, one revolve for each."""
    half = FLUTE_W / 2
    radius = (half ** 2 + FLUTE_DEPTH ** 2) / (2 * FLUTE_DEPTH)    # 19.04
    depth = -SINK_FRONT + FLUTE_DEPTH - radius      # cutter axis, in front of the sink
    shoulder = rim - FLUTE_TOP - half               # where the round nose starts
    foot = bottom - 5

    base = space.upright_plane(comp)
    plane_input = comp.constructionPlanes.createInput()
    offset = dot(space.point(0, depth, 0), base.geometry.normal)
    plane_input.setByOffset(base, adsk.core.ValueInput.createByReal(offset))
    plane = comp.constructionPlanes.add(plane_input)
    plane.name = "Flute cutter plane"
    plane.isLightBulbOn = False

    for i in range(FLUTES):
        x = centre + (i - (FLUTES - 1) / 2) * FLUTE_SPACING
        sketch = comp.sketches.add(plane)
        sketch.name = f"Flute {i + 1}"

        def at(across, h):
            return sketch.modelToSketchSpace(space.point(x + across, depth, h))

        lines = sketch.sketchCurves.sketchLines
        axis = lines.addByTwoPoints(at(0, foot), at(0, shoulder + radius))
        under = lines.addByTwoPoints(axis.startSketchPoint, at(radius, foot))
        side = lines.addByTwoPoints(under.endSketchPoint, at(radius, shoulder))
        diagonal = radius * 0.5 ** 0.5
        sketch.sketchCurves.sketchArcs.addByThreePoints(
            side.endSketchPoint, at(diagonal, shoulder + diagonal), axis.endSketchPoint)

        revolves = comp.features.revolveFeatures
        inp = revolves.createInput(sketch.profiles.item(0), axis,
                                   adsk.fusion.FeatureOperations.CutFeatureOperation)
        inp.setAngleExtent(False, adsk.core.ValueInput.createByString("360 deg"))
        inp.participantBodies = [body]
        revolves.add(inp).name = f"Flute {i + 1}"
        sketch.isVisible = False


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
    # Bearers inside the sides, so the whole of the sink's 22 mm rim is supported
    for side, x in (("Left", t), ("Right", W - 2 * t)):
        add_part(space, carcass, parts, f"Sink {side} Bearer",
                 rect(x, x + t, top - RAIL_FACE, top), t, sink_back - t)

    doors = new_component(comp, "Sink Doors")
    door_h = top - FACE_GAP
    middle = W / 2
    # One knob each, on the board next to the other door
    add_front(space, doors, parts, "Sink Left Door",
              rect(SIDE_REVEAL, middle - FACE_GAP / 2, FACE_GAP, door_h), knob_boards=(-1,))
    add_front(space, doors, parts, "Sink Right Door",
              rect(middle + FACE_GAP / 2, W - SIDE_REVEAL, FACE_GAP, door_h), knob_boards=(0,))

    x0 = (W - SINK_W) / 2
    sink, body = add_part(space, comp, parts, "Belfast Sink",
                          rect(x0, x0 + SINK_W, top, top + SINK_H), -SINK_FRONT, sink_back)
    x1, rim = x0 + SINK_W, top + SINK_H
    round_edges(space, sink, body, "Outside front corners", SINK_FRONT_CORNER_R,
                upright_at((x0, x1), (-SINK_FRONT,)))
    round_edges(space, sink, body, "Outside back corners", SINK_BACK_CORNER_R,
                upright_at((x0, x1), (sink_back,)))
    round_edges(space, sink, body, "Outside bottom edges", SINK_BOTTOM_R, level_at(top))
    round_edges(space, sink, body, "Outside rim", SINK_RIM_R, level_at(rim))

    wall_x, wall_d = (SINK_W - BOWL_W) / 2, (SINK_D - BOWL_D) / 2
    bowl_floor = top + SINK_H - BOWL_H
    section(space, sink, "Bowl",
            rect(x0 + wall_x, x0 + SINK_W - wall_x, bowl_floor, top + SINK_H),
            wall_d - SINK_FRONT, sink_back - wall_d, body)
    round_edges(space, sink, body, "Bowl corners", BOWL_CORNER_R,
                upright_at((x0 + wall_x, x1 - wall_x), (wall_d - SINK_FRONT, sink_back - wall_d)))
    round_edges(space, sink, body, "Bowl floor edges", BOWL_FLOOR_R, level_at(bowl_floor))
    in_bowl = x0 + wall_x - 0.01, x1 - wall_x + 0.01, wall_d - SINK_FRONT - 0.01, sink_back - wall_d + 0.01
    round_edges(space, sink, body, "Bowl rim", BOWL_RIM_R,
                lambda a, b: level_at(rim)(a, b) and all(
                    in_bowl[0] < p[0] < in_bowl[1] and in_bowl[2] < p[1] < in_bowl[3]
                    for p in (a, b)))
    hole_downwards(space, sink, "Waste", W / 2, sink_back - WASTE_FROM_BACK, WASTE_DIA,
                   top, bowl_floor, body)
    holes_from_rear(space, sink, "Overflow", [(W / 2, rim - OVERFLOW_DOWN)], OVERFLOW_DIA,
                    sink_back - wall_d, sink_back, body)
    try:
        cut_flutes(space, sink, body, W / 2, top, rim)
    except Exception as error:
        NOTES.append(f"Sink flutes: could not be cut ({error}).")

    build_legs(space, comp, parts, W)


def build_cupboard(space, comp, parts, W):
    """A standard-depth carcass with a pair of doors, level with the drawer faces."""
    t = T_CARCASS
    carcass = new_component(comp, "Cupboard Carcass")
    for name, outline in (
            ("Left Side", rect(0, t, 0, CARCASS_H)),
            ("Right Side", rect(W - t, W, 0, CARCASS_H)),
            ("Base", rect(t, W - t, 0, t)),
            ("Top", rect(t, W - t, CARCASS_H - t, CARCASS_H))):
        add_part(space, carcass, parts, f"Cupboard {name}", outline, 0, CARCASS_D)
    add_part(space, carcass, parts, "Cupboard Back", rect(0, W, 0, CARCASS_H),
             CARCASS_D, CARCASS_D + T_BACK)
    shelf = (CARCASS_H - t) / 2
    add_part(space, carcass, parts, "Cupboard Shelf",
             rect(t + SHELF_PLAY, W - t - SHELF_PLAY, shelf, shelf + t), SHELF_BACK, CARCASS_D)

    doors = new_component(comp, "Cupboard Doors")
    top = FACE_GAP + 4 * FACE_H + 3 * FACE_GAP
    middle = W / 2
    # One knob each, on the board next to the other door
    add_front(space, doors, parts, "Cupboard Left Door",
              rect(SIDE_REVEAL, middle - FACE_GAP / 2, FACE_GAP, top), knob_boards=(-1,))
    add_front(space, doors, parts, "Cupboard Right Door",
              rect(middle + FACE_GAP / 2, W - SIDE_REVEAL, FACE_GAP, top), knob_boards=(0,))
    build_legs(space, comp, parts, W)


def find_chimneys(placed):
    """[left, firebox left, firebox right, right] of the chimney breast, or no chimney.

    It starts at the right of the shallow cabinet and stands behind it. A cupboard
    next to that goes into the firebox; without one, both firebox figures are None.
    """
    chimneys = []
    for i, (name, left, right) in enumerate(placed):
        if not name.startswith("Shallow"):
            continue
        if i + 1 < len(placed) and placed[i + 1][0] == "Cupboard":
            fire_left = placed[i + 1][1] - FIREBOX_CLEAR
            chimneys.append([fire_left - CHIMNEY_PAST, fire_left, left + FIREBOX_CLEAR, right])
        else:
            chimneys.append([left, None, None, right])
    return chimneys


def build_chimney(space, room, parts, chimney):
    """The chimney breast, with the firebox open right through to the back wall."""
    left, fire_left, fire_right, right = chimney
    outline = rect(left, right, 0, WALL_H)
    if fire_left is not None:
        outline = [(left, 0), (fire_left, 0), (fire_left, FIREBOX_H), (fire_right, FIREBOX_H),
                   (fire_right, 0), (right, 0), (right, WALL_H), (left, WALL_H)]
    add_part(space, room, parts, "Chimney Breast", outline, CHIMNEY_FRONT, BACK_WALL)


def build_worktop(space, root, parts, length, sinks, chimneys):
    """One oak top over the whole run, cut through at the front for each sink.

    The cutout is flush with the inside of the bowl at the sides and back.

    sinks holds the centre of each sink cabinet; chimneys comes from find_chimneys().
    The back of the worktop steps around the breast and runs back into the firebox.
    """
    bottom = LEG_H + CARCASS_H
    length = round(length - WORKTOP_WALL_GAP) + WORKTOP_WALL_GAP     # whole mm
    comp, body = add_part(space, root, parts, "Worktop",
                          rect(-length, -WORKTOP_WALL_GAP, bottom, bottom + WORKTOP_T),
                          -WORKTOP_FRONT, WORKTOP_D - WORKTOP_FRONT)
    half = BOWL_W / 2
    bowl_back = SINK_D - SINK_FRONT - (SINK_D - BOWL_D) / 2
    for centre in sinks:
        section(space, comp, "Cutout for sink",
                rect(centre - half, centre + half, bottom, bottom + WORKTOP_T),
                -WORKTOP_FRONT, bowl_back, body)
        round_edges(space, comp, body, "Cutout corners", BOWL_CORNER_R,
                    upright_at((centre - half, centre + half), (bowl_back,)))
    gap = WORKTOP_WALL_GAP
    for left, _, fire_right, right in chimneys:
        left = left if fire_right is None else fire_right
        section(space, comp, "Step around chimney",
                rect(max(left - gap, -length), min(right + gap, -gap), bottom, bottom + WORKTOP_T),
                CHIMNEY_FRONT - gap, WORKTOP_D - WORKTOP_FRONT, body)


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
        left = right - round(right - left)      # whole mm
        add_part(space, root, parts, "Toe Kick", rect(left, right, 0, LEG_H - TOE_KICK_GAP),
                 front, front + TOE_KICK_T)


def tile_layout(length):
    """The tiles as (x0, x1, d0, d1), cut to fit at the walls and edges."""
    def cuts(first, total):
        """Start and end of each tile along one direction, from the wall."""
        start, end = 0, first
        while start < total:
            yield start, min(end, total)
            start = end + GROUT_W
            end = start + TILE

    return [(-x1, -x0, BACK_WALL - d1, BACK_WALL - d0)
            for d0, d1 in cuts(TILE_FIRST_D, BACK_WALL + FLOOR_FRONT)
            for x0, x1 in cuts(TILE_FIRST_X, length)]


def build_room(space, root, parts, length, chimneys):
    room = new_component(root, "Room")
    left = -length
    add_part(space, room, parts, "Right Wall",
             rect(0, WALL_T, 0, WALL_H), -WALL_FRONT, BACK_WALL + WALL_T)
    add_part(space, room, parts, "Back Wall",
             rect(left, 0, 0, WALL_H), BACK_WALL, BACK_WALL + WALL_T)
    for chimney in chimneys:
        build_chimney(space, room, parts, chimney)
    add_part(space, room, parts, "Floor Grout",
             rect(left, 0, -WALL_T, -GROUT_DOWN), -FLOOR_FRONT, BACK_WALL)

    # All the tiles come from one sketch, as separate bodies in one component
    tiles = new_component(room, "Floor Tiles")
    flat = tiles.xYConstructionPlane if space.z_up else tiles.xZConstructionPlane
    sketch = tiles.sketches.add(flat)
    for x0, x1, d0, d1 in tile_layout(length):
        draw_outline(sketch, [sketch.modelToSketchSpace(space.point(x, d, -space.oh))
                              for x, d in ((x0, d0), (x1, d0), (x1, d1), (x0, d1))])
    extrude(tiles, sketch, "Floor Tiles", space.point(0, 0, -GROUT_DOWN), space.point(0, 0, 0))
    for i in range(tiles.bRepBodies.count):
        body = tiles.bRepBodies.item(i)
        body.name = f"Tile {i + 1}"
        parts.append(("Floor Tiles", body))


def build_run(space, root, parts):
    """Build every unit in RUN. Returns [(name, left x, right x)]."""
    placed = []
    drawn = {}
    right = 0
    for i, (kind, value) in enumerate(RUN):
        is_cabinet = kind in ("cabinet", "shallow cabinet")
        width = CABINET_W if is_cabinet else value
        left = right - width
        name = {"cabinet": f"{value} Drawer Cabinet",
                "shallow cabinet": f"Shallow {value} Drawer Cabinet", "washing machine": "Washing Machine",
                "dishwasher": "Dishwasher", "spacer": "Dishwasher Spacer", "sink": "Sink Cabinet",
                "cupboard": "Cupboard"}[kind]
        # What stands either side (RUN goes from right to left): sets the connector screws
        neighbours = {"Right": RUN[i - 1][0] if i > 0 else None,
                      "Left": RUN[i + 1][0] if i + 1 < len(RUN) else None}
        key = (kind, value, tuple(sorted(neighbours.items()))) if is_cabinet else (kind, value)
        if key in drawn:
            comp, first = drawn[key]
            root.occurrences.addExistingComponent(comp, space.move(x=left - first))
        else:
            comp = new_component(root, name)
            drawn[key] = (comp, left)
            if is_cabinet:
                build_cabinet(space.shifted(left, LEG_H), comp, parts, width, value, neighbours,
                              SHALLOW if kind == "shallow cabinet" else DEEP)
            elif kind == "sink":
                build_sink_cabinet(space.shifted(left, LEG_H), comp, parts, width)
            elif kind == "cupboard":
                build_cupboard(space.shifted(left, LEG_H), comp, parts, width)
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
    chimneys = find_chimneys(placed)
    build_worktop(space, root, parts, -placed[-1][1], sinks, chimneys)
    build_toe_kick(space, root, parts, placed)
    room_left = min([placed[-1][1]] + [chimney[0] for chimney in chimneys])
    build_room(space, root, parts, -room_left, chimneys)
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

        NOTES.clear()
        parts = []      # (part name, body), for finishing at the end
        placed = build_run(Space(z_up), design.rootComponent, parts)
        problem = "\n".join(NOTES + [paint_parts(app, design, parts)]).strip()

        app.activeViewport.fit()
        units = "\n".join(f"{name}: {-right:g} to {-left:g} mm"
                          for name, left, right in placed)
        ui.messageBox(
            f"Kitchen built, {-placed[-1][1]:g} mm long.\n\n"
            f"Distance from the right-hand wall:\n{units}"
            + (f"\n\nPlease note:\n{problem}" if problem else ""),
            "Kitchen")
    except Exception:
        if ui:
            ui.messageBox("Failed:\n{}".format(traceback.format_exc()))

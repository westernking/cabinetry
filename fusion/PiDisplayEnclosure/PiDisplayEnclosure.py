"""Fusion 360 script: wall-mounted enclosure for the Raspberry Pi Touch Display 2 (7")
with a Raspberry Pi 5 on its back, hung on the wall in landscape. For 3D printing.

Two printed parts:
- Frame: the front lip over the edge of the glass and the four side walls, open at the back.
  Print it face down (the lip on the bed). No supports needed.
- Back cover: a flat plate with a skirt that slides into the frame. Four tall bosses reach
  forward to the display's own mounting brackets, and two keyholes hang it on the wall.
  Print it back face down. No supports needed.

The display is screwed to the cover with four M2.5 x 30 screws from the back, through the
bosses into its brackets. That pulls the glass against the frame's lip. The cover is held
into the frame by four M3 screws through the top and bottom walls into the skirt.

Dimensions are from Raspberry Pi's drawings: the Touch Display 2 7" product brief, page 4,
and the Raspberry Pi 5 mechanical drawing (see pi-display/enclosure.md). Raspberry Pi say
their drawings are approximate, so measure your display before printing.

Coordinates (mm): origin at the centre of the glass, on the frame's front face.
x along the display's long side (left to right in landscape seen from the back),
y across it (+y is up on the wall), z from the front face towards the wall.
+x is the end of the display with the wider border behind the glass; the Pi's USB and
Ethernet end points that way, and its USB-C and HDMI edge points down (-y).
Values marked "measure" are assumptions. Check them before printing.
Run from Utilities > Add-ins > Scripts and Add-ins. Builds in a new document.
"""

import math
import traceback

import adsk.core
import adsk.fusion

MM = 0.1                # the Fusion API works in centimetres

# --- Touch Display 2 (7"), from the product brief drawing --------------------
GLASS_L, GLASS_W = 189.32, 120.24   # cover glass, long and short sides
GLASS_R = 8                         # glass corner radius
GLASS_T = 0.7
TRAY_L, TRAY_W = 168.55, 99.71      # the metal back of the LCD module
TRAY_FROM_END = 6.45                # glass end (-x) to the tray
TRAY_BACK = 6.42                    # glass front to the back of the tray (14.92 - 8.5)
BRACKET_FACE = 9.42                 # glass front to the faces of the four mounting brackets
STANDOFF_END = 14.92                # glass front to the ends of the Pi standoffs
BRACKET_X, BRACKET_Y = 140 / 2, 70.71 / 2      # bracket holes: 140 x 70.71, centred on the glass
PI_HOLE_X = (-GLASS_L / 2 + TRAY_FROM_END + 68, -GLASS_L / 2 + TRAY_FROM_END + 126)
PI_HOLE_Y = 49 / 2

# --- Raspberry Pi 5, from its mechanical drawing -----------------------------
PI_L, PI_W, PI_T = 85, 56, 1.6
PI_PORT_H = 16.2        # tallest part above the board: the USB sockets
PI_PORT_OVERHANG = 3    # USB and Ethernet stand out past the board edge
PI_USBC_AT = 11.2       # USB-C power socket from the board's GPIO end

# --- Frame -----------------------------------------------------------------
FIT = 0.3               # gap round the glass, each side
WALL = 2.5
LIP_T = 1.6             # the lip in front of the glass
LIP_OVER = 5            # how far the lip covers the glass (the black border is 16 wide)
WIN_R = 3               # corner radius of the opening in the lip
CLEAR = 2.7             # space behind the tallest part of the Pi
VENT_W, VENT_PITCH, VENT_SPAN = 2.2, 6, 100     # slots in the top and bottom walls
VENT_Z = (14, 29)
NOTCH_W, NOTCH_H = 14, 12   # cable notch in the bottom wall, at the back edge
NOTCH_SHIFT = -18       # measured on the first print: the notch was 18 too far from the near end

# --- Back cover --------------------------------------------------------------
COVER_T = 3
SKIRT_H, SKIRT_T, SKIRT_FIT = 6, 2, 0.2
SCREW_X = 60            # M3 screws through the top and bottom walls into the skirt
SCREW_CLEAR, SCREW_PILOT = 3.4, 2.5     # measure: pilot for M3 self-tapping in your plastic
PAD_L, PAD_T = 10, 4    # thickening of the skirt behind each screw
BOSS_D, BOSS_HOLE = 7, 3.0
GLASS_GAP = 0.2         # bosses this much short, so the glass is never forced into the lip
CB_D, CB_DEPTH = 5.5, 2.5   # counterbore for the M2.5 screw heads, on the wall side
KEY_X = 83              # keyholes, either side of the centre
KEY_HEAD, KEY_SHANK = 9, 4.5    # measure: suit your wall screws
KEY_DROP = 10           # entry hole to where the screw sits (the screw ends up at +y)
KEY_PAD = 4             # extra thickness inside the cover round each keyhole
KEY_LIP = 2             # plastic left under the screw head
CABLE_HOLE = True       # a hole in the back for a cable coming out of the wall
CABLE_D = 16

# --- Derived ---------------------------------------------------------------
CAV_L, CAV_W, CAV_R = GLASS_L + 2 * FIT, GLASS_W + 2 * FIT, GLASS_R + FIT
OUT_L, OUT_W, OUT_R = CAV_L + 2 * WALL, CAV_W + 2 * WALL, CAV_R + WALL
WIN_L, WIN_W = GLASS_L - 2 * LIP_OVER, GLASS_W - 2 * LIP_OVER
PI_BACK = LIP_T + STANDOFF_END              # z of the Pi board's underside
PI_TOP = PI_BACK + PI_T + PI_PORT_H         # z of the tallest part of the Pi
FRAME_D = PI_TOP + CLEAR                    # frame depth; the cover's plate starts here
BACK = FRAME_D + COVER_T                    # the wall side of the cover
BOSS_Z = LIP_T + BRACKET_FACE + GLASS_GAP
PI_X0 = PI_HOLE_X[0] - 3.5                  # the Pi's GPIO end; its USB end is at +x
NOTCH_X = PI_X0 + PI_USBC_AT + NOTCH_SHIFT  # the cable notch lines up with the USB-C socket
SKIRT_L, SKIRT_W, SKIRT_R = CAV_L - 2 * SKIRT_FIT, CAV_W - 2 * SKIRT_FIT, CAV_R - SKIRT_FIT
SKIRT_Z = FRAME_D - SKIRT_H
SCREW_Z = FRAME_D - SKIRT_H / 2
CABLE_AT = (NOTCH_X, -45)
SCREW_LEN = (BACK - CB_DEPTH) - BOSS_Z + 3  # M2.5 screw: through the boss plus 3 into the bracket

FRAME, COVER, GLASS, PCB = "Frame", "Back cover", "Display (reference)", "Pi 5 (reference)"
COLOURS = {FRAME: (60, 60, 64), COVER: (150, 150, 155), GLASS: (20, 20, 24), PCB: (30, 110, 60)}


class Space:
    """Maps (x, y, z) in mm, z from the front face to the wall, to model cm."""

    def __init__(self, z_up):
        self.z_up = z_up

    def point(self, x, y, z):
        if self.z_up:
            return adsk.core.Point3D.create(x * MM, y * MM, z * MM)
        return adsk.core.Point3D.create(x * MM, z * MM, -y * MM)

    def face_plane(self, comp):
        """Seen from the front or back: outlines in (x, y), extruded along z."""
        return comp.xYConstructionPlane if self.z_up else comp.xZConstructionPlane

    def wall_plane(self, comp):
        """Seen from below: outlines in (x, z), extruded along y (through the long walls)."""
        return comp.xZConstructionPlane if self.z_up else comp.xYConstructionPlane


def dot(p, v):
    return p.x * v.x + p.y * v.y + p.z * v.z


def extrude(comp, sketch, name, start_pt, end_pt, op="new", target=None):
    """Extrude every profile in a sketch between the levels of two model points."""
    normal = sketch.xDirection.crossProduct(sketch.yDirection)
    lo, hi = sorted((dot(start_pt, normal), dot(end_pt, normal)))
    profiles = adsk.core.ObjectCollection.create()
    for i in range(sketch.profiles.count):
        profiles.add(sketch.profiles.item(i))
    ops = adsk.fusion.FeatureOperations
    kind = {"new": ops.NewBodyFeatureOperation, "cut": ops.CutFeatureOperation,
            "join": ops.JoinFeatureOperation}[op]
    extrudes = comp.features.extrudeFeatures
    inp = extrudes.createInput(profiles, kind)
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(
        adsk.core.ValueInput.createByReal(lo))
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(hi - lo))
    if target:
        inp.participantBodies = [target]
    feature = extrudes.add(inp)
    feature.name = name
    sketch.name = name
    sketch.isVisible = False
    if op != "new":
        return target
    body = feature.bodies.item(0)
    body.name = name
    return body


def end_near(arc, point):
    """The end of a sketch arc nearer a point (Fusion may store an arc either way round)."""
    a, b = arc.startSketchPoint, arc.endSketchPoint
    return a if a.geometry.distanceTo(point) < b.geometry.distanceTo(point) else b


def rounded_rect(sketch, pt, cx, cy, length, width, r):
    """A closed rectangle with rounded corners; pt maps (x, y) to sketch space."""
    x0, x1 = cx - length / 2, cx + length / 2
    y0, y1 = cy - width / 2, cy + width / 2
    k = r * (1 - math.sqrt(0.5))        # corner inset of the arc's midpoint
    sides = [((x0 + r, y0), (x1 - r, y0)), ((x1, y0 + r), (x1, y1 - r)),
             ((x1 - r, y1), (x0 + r, y1)), ((x0, y1 - r), (x0, y0 + r))]
    mids = [(x1 - k, y0 + k), (x1 - k, y1 - k), (x0 + k, y1 - k), (x0 + k, y0 + k)]
    lines = sketch.sketchCurves.sketchLines
    arcs = sketch.sketchCurves.sketchArcs
    first = None
    prev = None
    for i, (a, b) in enumerate(sides):
        line = lines.addByTwoPoints(prev if prev else pt(*a), pt(*b))
        first = first or line.startSketchPoint
        nxt = sides[(i + 1) % 4][0]
        if i < 3:
            arc = arcs.addByThreePoints(line.endSketchPoint, pt(*mids[i]), pt(*nxt))
            prev = end_near(arc, pt(*nxt))
        else:
            arcs.addByThreePoints(line.endSketchPoint, pt(*mids[i]), first)


def rect(sketch, pt, x0, y0, x1, y1):
    sketch.sketchCurves.sketchLines.addTwoPointRectangle(pt(x0, y0), pt(x1, y1))


def circle(sketch, pt, x, y, dia):
    sketch.sketchCurves.sketchCircles.addByCenterRadius(pt(x, y), dia / 2 * MM)


def new_sketch(comp, space, plane):
    """A sketch on the face or wall plane, with a mapping from model mm to sketch space."""
    if plane == "face":
        sketch = comp.sketches.add(space.face_plane(comp))
        return sketch, lambda x, y: sketch.modelToSketchSpace(space.point(x, y, 0))
    sketch = comp.sketches.add(space.wall_plane(comp))
    return sketch, lambda x, z: sketch.modelToSketchSpace(space.point(x, 0, z))


def new_component(root, name):
    comp = root.occurrences.addNewComponent(adsk.core.Matrix3D.create()).component
    comp.name = name
    return comp


def vent_positions():
    n = int(VENT_SPAN // VENT_PITCH)
    xs = [(i - n / 2) * VENT_PITCH for i in range(n + 1)]
    return [x for x in xs if abs(x - NOTCH_X) > NOTCH_W / 2 + 3]


def build_frame(space, root, parts):
    comp = new_component(root, FRAME)
    at = lambda z: space.point(0, 0, z)

    sketch, pt = new_sketch(comp, space, "face")
    rounded_rect(sketch, pt, 0, 0, OUT_L, OUT_W, OUT_R)
    body = extrude(comp, sketch, FRAME, at(0), at(FRAME_D))

    sketch, pt = new_sketch(comp, space, "face")
    rounded_rect(sketch, pt, 0, 0, CAV_L, CAV_W, CAV_R)
    extrude(comp, sketch, "Pocket for the glass", at(LIP_T), at(FRAME_D + 1), "cut", body)

    sketch, pt = new_sketch(comp, space, "face")
    rounded_rect(sketch, pt, 0, 0, WIN_L, WIN_W, WIN_R)
    extrude(comp, sketch, "Opening in the lip", at(-1), at(LIP_T + 1), "cut", body)

    # Through both long walls: vent slots, and clearance holes for the cover screws
    across = lambda y: space.point(0, y, 0)
    sketch, pt = new_sketch(comp, space, "wall")
    for x in vent_positions():
        rect(sketch, pt, x - VENT_W / 2, VENT_Z[0], x + VENT_W / 2, VENT_Z[1])
    for x in (-SCREW_X, SCREW_X):
        circle(sketch, pt, x, SCREW_Z, SCREW_CLEAR)
    extrude(comp, sketch, "Vents and cover screw holes", across(-OUT_W / 2 - 1),
            across(OUT_W / 2 + 1), "cut", body)

    # Cable notch in the bottom wall, open to the back edge
    sketch, pt = new_sketch(comp, space, "wall")
    rect(sketch, pt, NOTCH_X - NOTCH_W / 2, FRAME_D - NOTCH_H, NOTCH_X + NOTCH_W / 2, FRAME_D + 1)
    extrude(comp, sketch, "Cable notch", across(-OUT_W / 2 - 1), across(-CAV_W / 2 + 0.5),
            "cut", body)
    parts.append((FRAME, body))


def build_cover(space, root, parts):
    comp = new_component(root, COVER)
    at = lambda z: space.point(0, 0, z)
    across = lambda y: space.point(0, y, 0)

    sketch, pt = new_sketch(comp, space, "face")
    rounded_rect(sketch, pt, 0, 0, OUT_L, OUT_W, OUT_R)
    body = extrude(comp, sketch, COVER, at(FRAME_D), at(BACK))

    sketch, pt = new_sketch(comp, space, "face")
    rounded_rect(sketch, pt, 0, 0, SKIRT_L, SKIRT_W, SKIRT_R)
    extrude(comp, sketch, "Skirt", at(SKIRT_Z), at(FRAME_D), "join", body)
    sketch, pt = new_sketch(comp, space, "face")
    rounded_rect(sketch, pt, 0, 0, SKIRT_L - 2 * SKIRT_T, SKIRT_W - 2 * SKIRT_T, SKIRT_R - SKIRT_T)
    extrude(comp, sketch, "Inside of the skirt", at(SKIRT_Z - 1), at(FRAME_D), "cut", body)

    # Pads behind the cover screws, and the gap in the skirt at the cable notch
    inner = SKIRT_W / 2 - SKIRT_T
    sketch, pt = new_sketch(comp, space, "face")
    for x in (-SCREW_X, SCREW_X):
        for side in (-1, 1):
            rect(sketch, pt, x - PAD_L / 2, side * (inner + 0.5), x + PAD_L / 2,
                 side * (inner - PAD_T))
    extrude(comp, sketch, "Screw pads", at(SKIRT_Z), at(FRAME_D), "join", body)
    sketch, pt = new_sketch(comp, space, "wall")
    rect(sketch, pt, NOTCH_X - NOTCH_W / 2, SKIRT_Z - 1, NOTCH_X + NOTCH_W / 2, FRAME_D)
    extrude(comp, sketch, "Skirt gap at the cable notch", across(-SKIRT_W / 2 - 1),
            across(-inner + 0.5), "cut", body)
    sketch, pt = new_sketch(comp, space, "wall")
    for x in (-SCREW_X, SCREW_X):
        circle(sketch, pt, x, SCREW_Z, SCREW_PILOT)
    extrude(comp, sketch, "Cover screw pilots", across(-SKIRT_W / 2 - 1), across(SKIRT_W / 2 + 1),
            "cut", body)

    # Bosses to the display's brackets, drilled through, counterbored on the wall side
    bosses = [(sx * BRACKET_X, sy * BRACKET_Y) for sx in (-1, 1) for sy in (-1, 1)]
    sketch, pt = new_sketch(comp, space, "face")
    for x, y in bosses:
        circle(sketch, pt, x, y, BOSS_D)
    extrude(comp, sketch, "Display bosses", at(BOSS_Z), at(FRAME_D), "join", body)
    sketch, pt = new_sketch(comp, space, "face")
    for x, y in bosses:
        circle(sketch, pt, x, y, BOSS_HOLE)
    extrude(comp, sketch, "Display screw holes", at(BOSS_Z - 1), at(BACK + 1), "cut", body)
    sketch, pt = new_sketch(comp, space, "face")
    for x, y in bosses:
        circle(sketch, pt, x, y, CB_D)
    extrude(comp, sketch, "Counterbores", at(BACK - CB_DEPTH), at(BACK + 1), "cut", body)

    # Keyholes: enter at the bottom, the screw head ends up at the top behind a lip
    y0, y1 = -KEY_DROP / 2, KEY_DROP / 2
    sketch, pt = new_sketch(comp, space, "face")
    for sx in (-1, 1):
        rect(sketch, pt, sx * KEY_X - 8, y0 - 8, sx * KEY_X + 8, y1 + 8)
    extrude(comp, sketch, "Keyhole pads", at(FRAME_D - KEY_PAD), at(FRAME_D), "join", body)
    sketch, pt = new_sketch(comp, space, "face")
    for sx in (-1, 1):
        x = sx * KEY_X
        circle(sketch, pt, x, y0, KEY_HEAD)
        circle(sketch, pt, x, y1, KEY_SHANK)
        rect(sketch, pt, x - KEY_SHANK / 2, y0, x + KEY_SHANK / 2, y1)
    extrude(comp, sketch, "Keyholes", at(FRAME_D - KEY_PAD - 1), at(BACK + 1), "cut", body)
    sketch, pt = new_sketch(comp, space, "face")
    for sx in (-1, 1):
        x = sx * KEY_X
        circle(sketch, pt, x, y0, KEY_HEAD)
        circle(sketch, pt, x, y1, KEY_HEAD)
        rect(sketch, pt, x - KEY_HEAD / 2, y0, x + KEY_HEAD / 2, y1)
    extrude(comp, sketch, "Keyhole head channels", at(FRAME_D - KEY_PAD - 1), at(BACK - KEY_LIP),
            "cut", body)

    if CABLE_HOLE:
        sketch, pt = new_sketch(comp, space, "face")
        circle(sketch, pt, *CABLE_AT, CABLE_D)
        extrude(comp, sketch, "Cable hole", at(FRAME_D - 1), at(BACK + 1), "cut", body)
    parts.append((COVER, body))


def build_reference(space, root, parts):
    """Plain blocks for the display and the Pi, to check clearances. Not for printing."""
    comp = new_component(root, "Reference (do not print)")
    at = lambda z: space.point(0, 0, z)

    sketch, pt = new_sketch(comp, space, "face")
    rounded_rect(sketch, pt, 0, 0, GLASS_L, GLASS_W, GLASS_R)
    parts.append((GLASS, extrude(comp, sketch, "Glass", at(LIP_T), at(LIP_T + GLASS_T))))
    tray_x0 = -GLASS_L / 2 + TRAY_FROM_END
    sketch, pt = new_sketch(comp, space, "face")
    rect(sketch, pt, tray_x0, -TRAY_W / 2, tray_x0 + TRAY_L, TRAY_W / 2)
    parts.append((GLASS, extrude(comp, sketch, "LCD module", at(LIP_T + GLASS_T),
                                 at(LIP_T + TRAY_BACK))))

    sketch, pt = new_sketch(comp, space, "face")
    rect(sketch, pt, PI_X0, -PI_W / 2, PI_X0 + PI_L, PI_W / 2)
    parts.append((PCB, extrude(comp, sketch, "Pi 5 board", at(PI_BACK), at(PI_BACK + PI_T))))
    sketch, pt = new_sketch(comp, space, "face")       # USB and Ethernet block
    rect(sketch, pt, PI_X0 + 64, -PI_W / 2 + 1.5, PI_X0 + PI_L + PI_PORT_OVERHANG, PI_W / 2 - 1.5)
    parts.append((PCB, extrude(comp, sketch, "Pi 5 USB and Ethernet", at(PI_BACK + PI_T),
                               at(PI_TOP))))
    sketch, pt = new_sketch(comp, space, "face")       # standoffs
    for x in PI_HOLE_X:
        for y in (-PI_HOLE_Y, PI_HOLE_Y):
            circle(sketch, pt, x, y, 5)
    parts.append((PCB, extrude(comp, sketch, "Pi standoffs", at(LIP_T + TRAY_BACK), at(PI_BACK))))


def make_appearance(app, design, name, rgb):
    """A plain colour appearance, made in the design."""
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

        space = Space(z_up)
        parts = []
        build_frame(space, design.rootComponent, parts)
        build_cover(space, design.rootComponent, parts)
        build_reference(space, design.rootComponent, parts)
        problem = ""
        try:
            looks = {name: make_appearance(app, design, name, rgb) for name, rgb in COLOURS.items()}
            for name, body in parts:
                body.appearance = looks[name]
        except Exception:
            problem = "\n\nThe colours could not be applied:\n" + traceback.format_exc()

        app.activeViewport.fit()
        ui.messageBox(
            f"Enclosure built: {OUT_L:.1f} x {OUT_W:.1f} x {BACK:.1f} deep.\n"
            f"Frame {FRAME_D:.1f} deep; back cover {COVER_T:g} thick with a {SKIRT_H:g} skirt.\n\n"
            f"Display: 4 x M2.5 x {math.ceil(SCREW_LEN / 2) * 2:.0f} from the back, through the "
            f"bosses into its brackets.\n"
            f"Cover: 4 x M3 x 8 self-tapping through the top and bottom walls.\n"
            f"Keyholes {2 * KEY_X:.0f} apart, for screws with heads up to "
            f"\u00d8{KEY_HEAD - 1:g} and shanks up to \u00d8{KEY_SHANK - 0.5:g}." + problem,
            "Pi Display Enclosure")
    except Exception:
        if ui:
            ui.messageBox("Failed:\n{}".format(traceback.format_exc()))

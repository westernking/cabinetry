"""Fusion 360 script: Stratocaster headstock, '62 / 60s shape, with the end of the neck.

Outline traced from the vector paths of stratocaster/plans/Fenderheadstocks.pdf
page 8 ("62 av / 60s"), which is drawn full size: nut to tip 7.313", nut 1.650".
Tuner positions are Fender's standard (page 16): the first 1.650" from the nut
and 0.80" off the centreline, then 0.919" along the neck and 0.281" across, so
they lie on a 17 degree line 0.961" apart. The back carve line is the red '62
curve from the same page: where the carved neck meets the flat headstock back.

Built as for a '62 slab-board neck: the headstock face and the top of the neck
shaft are one flat plane (no angle, no scarf), the rosewood board is glued on the
shaft and ends at the nut. Headstock thickness from stratocaster/plans/Strat-Neck.pdf.

Coordinates: x along the neck (0 at the fingerboard side of the nut, + towards the
tip), d across (+ on the bass side, where the tuners are), h up (0 on the face).

The neck behind the nut is a square blank: the back carve is not modelled yet.
Values marked "measure" depend on parts you buy. Check them before cutting.
Run from Utilities > Add-ins > Scripts and Add-ins. Builds in a new document.
"""

import math
import traceback

import adsk.core
import adsk.fusion

MM = 0.1                # the Fusion API works in centimetres
INCH = 25.4

# --- Headstock --------------------------------------------------------------
HEAD_T = 13             # measure: suit your tuners (Strat-Neck.pdf: 13)
TIP_X = 7.313 * INCH    # nut to the far end of the headstock (the outline's own extent)

# --- Tuners (Fender standard) -----------------------------------------------
TUNER_FIRST = (1.650 * INCH, 0.80 * INCH)       # low E: along, across from the centreline
TUNER_STEP = (0.919 * INCH, -0.281 * INCH)      # to each next tuner
TUNER_DIA = 10          # measure: 10 for most modern tuners; 8.7 (11/32") for vintage press-in bushings

# --- String tree (Stratocaster-Guitar-Plan-01.pdf) --------------------------
TREE_AT = (64, -14.5)   # treble side, for the B and E strings
TREE_PILOT, TREE_DEPTH = 2.5, 10

# --- Neck, nut and fingerboard ----------------------------------------------
NUT_W = 1.650 * INCH    # neck width at the nut
NECK_TAPER = (1.710 - 1.650) / 2.0      # width gained per inch along the neck (page 8 shows 1.710 at 2")
STUB = 80               # how much neck to show behind the nut
SHAFT_T = 14.8          # neck shaft under the board near the nut: 0.82" at the 1st fret less the board
RAMP = 10               # the back steps up from the shaft to the headstock over this length
FB_T = 6                # fingerboard thickness at the centre (Strat-Neck.pdf: 19 - 13)
FB_RADIUS = 9.5 * INCH
NUT_L = 0.120 * INCH    # nut slot along the neck, as drawn
NUT_ABOVE_FB = 3.5      # placeholder nut height above the board

MAPLE = "Maple"
ROSEWOOD = "Rosewood"
BONE = "Bone"
COLOURS = {
    MAPLE: (232, 205, 150),
    ROSEWOOD: (75, 42, 30),
    BONE: (240, 234, 215),
}

HEAD_OUTLINE = [
    ('m', [(5.932, 20.954)]),
    ('c', [(10.056, 20.954), (13.923, 22.958), (16.303, 26.325)]),
    ('l', [(20.214, 31.859)]),
    ('c', [(21.999, 34.385), (24.9, 35.888), (27.993, 35.888)]),
    ('c', [(28.937, 35.888), (29.875, 35.748), (30.778, 35.471)]),
    ('l', [(167.908, -6.453)]),
    ('c', [(178.503, -9.693), (185.741, -19.474), (185.741, -30.553)]),
    ('c', [(185.741, -44.62), (174.324, -56.037), (160.241, -56.037)]),
    ('c', [(151.003, -56.037), (142.487, -51.041), (137.981, -42.977)]),
    ('l', [(135.005, -37.652)]),
    ('c', [(133.703, -35.323), (131.244, -33.88), (128.575, -33.88)]),
    ('c', [(128.359, -33.88), (128.142, -33.889), (127.927, -33.907)]),
    ('c', [(123.016, -34.341), (118.122, -34.949), (113.254, -35.729)]),
    ('c', [(111.036, -36.084), (108.83, -36.514), (106.64, -37.016)]),
    ('c', [(99.599, -38.63), (92.587, -40.364), (85.605, -42.217)]),
    ('c', [(74.02, -45.292), (62.14, -47.129), (50.167, -47.695)]),
    ('c', [(45.419, -35.42), (34.949, -26.259), (22.152, -23.182)]),
    ('c', [(16.037, -21.702), (9.769, -20.954), (3.477, -20.954)]),
    ('c', [(2.318, -20.954), (1.159, -20.903), (0.0, -20.955)]),
]

BACK_CARVE_LINE = [
    ('m', [(50.167, -47.695)]),
    ('c', [(43.681, -30.977), (31.381, -16.799), (15.683, -8.137)]),
    ('c', [(11.258, -5.585), (8.532, -0.866), (8.532, 4.24)]),
    ('c', [(8.532, 7.173), (9.434, 10.034), (11.116, 12.438)]),
    ('c', [(15.643, 18.903), (19.678, 25.703), (23.183, 32.775)]),
    ('c', [(24.331, 34.688), (26.398, 35.856), (28.627, 35.856)]),
    ('c', [(29.196, 35.856), (30.173, 35.664), (30.778, 35.471)]),
]


def neck_half_width(x):
    """Half the neck width at x (x negative behind the nut)."""
    return NUT_W / 2 + NECK_TAPER * (-x) / INCH


class Space:
    """Maps (x along, d across, h up) in mm to model cm, for either model orientation."""

    def __init__(self, z_up):
        self.z_up = z_up

    def _cm(self, x, d, h):
        if self.z_up:
            return x * MM, d * MM, h * MM
        return x * MM, h * MM, -d * MM

    def point(self, x, d, h):
        return adsk.core.Point3D.create(*self._cm(x, d, h))

    def flat_plane(self, comp):
        """The face plane: outlines in (x, d), extruded along h."""
        return comp.xYConstructionPlane if self.z_up else comp.xZConstructionPlane

    def side_plane(self, comp):
        """Looking at the edge: outlines in (x, h), extruded along d."""
        return comp.xZConstructionPlane if self.z_up else comp.xYConstructionPlane

    def end_plane(self, comp):
        """Looking down the neck: outlines in (d, h), extruded along x."""
        return comp.yZConstructionPlane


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
            "intersect": ops.IntersectFeatureOperation}[op]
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


def polygon(sketch, pts):
    """A closed outline of straight lines through sketch-space points."""
    lines = sketch.sketchCurves.sketchLines
    first = lines.addByTwoPoints(pts[0], pts[1])
    last = first
    for p in pts[2:]:
        last = lines.addByTwoPoints(last.endSketchPoint, p)
    lines.addByTwoPoints(last.endSketchPoint, first.startSketchPoint)


def bezier(p0, p1, p2, p3, t):
    s = 1 - t
    return tuple(s**3 * a + 3 * s * s * t * b + 3 * s * t * t * c + t**3 * e
                 for a, b, c, e in zip(p0, p1, p2, p3))


def draw_path(sketch, to_sketch, path, start_point=None):
    """Draw a path of ('m'|'l'|'c', points) segments, each joined to the last.
    Returns (first sketch point, last sketch point)."""
    curves = sketch.sketchCurves
    first = start_point
    prev = start_point
    prev_xy = None
    for op, pts in path:
        if op == "m":
            prev_xy = pts[0]
            if prev is None:
                prev = sketch.sketchPoints.add(to_sketch(*prev_xy))
                first = prev
            continue
        if op == "l":
            line = curves.sketchLines.addByTwoPoints(prev, to_sketch(*pts[0]))
            prev = line.endSketchPoint
        else:
            p0 = prev_xy
            spline = None
            try:    # a cubic Bezier is exactly a degree 3 spline on its 4 control points
                ctrl = [to_sketch(*p) for p in [p0] + list(pts)]
                spline = curves.sketchControlPointSplines.add(
                    ctrl, adsk.fusion.SplineDegrees.SplineDegreeThree)
                sketch.geometricConstraints.addCoincident(spline.startSketchPoint, prev)
            except Exception:   # older Fusion: a fitted spline through points on the curve
                if spline:
                    spline.deleteMe()
                fit = adsk.core.ObjectCollection.create()
                fit.add(prev)
                for i in range(1, 9):
                    fit.add(to_sketch(*bezier(p0, *pts, i / 8)))
                spline = curves.sketchFittedSplines.add(fit)
            prev = spline.endSketchPoint
        prev_xy = pts[-1]
    return first, prev


def tuner_centres():
    (x0, d0), (dx, dd) = TUNER_FIRST, TUNER_STEP
    return [(x0 + i * dx, d0 + i * dd) for i in range(6)]


def holes(space, comp, name, centres, dia, h0, h1, target):
    sketch = comp.sketches.add(space.flat_plane(comp))
    for x, d in centres:
        sketch.sketchCurves.sketchCircles.addByCenterRadius(
            sketch.modelToSketchSpace(space.point(x, d, 0)), dia / 2 * MM)
    extrude(comp, sketch, name, space.point(0, 0, h0), space.point(0, 0, h1), "cut", target)


def new_component(parent, name):
    comp = parent.occurrences.addNewComponent(adsk.core.Matrix3D.create()).component
    comp.name = name
    return comp


def build_neck(space, root, parts):
    comp = new_component(root, "Neck and headstock")

    # Plan: the headstock outline, closed by the end of the neck behind the nut
    sketch = comp.sketches.add(space.flat_plane(comp))
    to_sketch = lambda x, d: sketch.modelToSketchSpace(space.point(x, d, 0))
    first, last = draw_path(sketch, to_sketch, HEAD_OUTLINE)
    w = neck_half_width(-STUB)
    lines = sketch.sketchCurves.sketchLines
    a = lines.addByTwoPoints(last, to_sketch(-STUB, -w)).endSketchPoint
    b = lines.addByTwoPoints(a, to_sketch(-STUB, w)).endSketchPoint
    c = lines.addByTwoPoints(b, to_sketch(0, NUT_W / 2)).endSketchPoint
    lines.addByTwoPoints(c, first)
    body = extrude(comp, sketch, "Neck and headstock", space.point(0, 0, -SHAFT_T - 1),
                   space.point(0, 0, 0))

    # Side: the headstock is thinner than the shaft, keep only what lies inside both
    side = comp.sketches.add(space.side_plane(comp))
    polygon(side, [side.modelToSketchSpace(space.point(x, 0, h)) for x, h in (
        (-STUB - 1, 0), (TIP_X + 1, 0), (TIP_X + 1, -HEAD_T), (RAMP, -HEAD_T),
        (0, -SHAFT_T), (-STUB - 1, -SHAFT_T))])
    extrude(comp, side, "Headstock thickness", space.point(0, -80, 0), space.point(0, 80, 0),
            "intersect", body)

    holes(space, comp, "Tuner holes", tuner_centres(), TUNER_DIA, -HEAD_T - 1, 1, body)
    holes(space, comp, "String tree pilot", [TREE_AT], TREE_PILOT, -TREE_DEPTH, 1, body)
    parts.append((MAPLE, body))

    # Pencil lines on the back: where the neck carve stops ('62)
    back = comp.sketches.add(space.flat_plane(comp))
    back.name = "Back carve line ('62)"
    draw_path(back, lambda x, d: back.modelToSketchSpace(space.point(x, d, -HEAD_T)),
              BACK_CARVE_LINE)


def build_fingerboard(space, root, parts):
    comp = new_component(root, "Fingerboard")
    w0, w1 = neck_half_width(0), neck_half_width(-STUB)
    sketch = comp.sketches.add(space.flat_plane(comp))
    polygon(sketch, [sketch.modelToSketchSpace(space.point(x, d, 0)) for x, d in (
        (0, -w0), (0, w0), (-STUB, w1), (-STUB, -w1))])
    body = extrude(comp, sketch, "Fingerboard", space.point(0, 0, 0), space.point(0, 0, FB_T))

    # The 9.5" radius: cut away everything above the arc
    end = comp.sketches.add(space.end_plane(comp))
    pt = lambda d, h: end.modelToSketchSpace(space.point(0, d, h))
    half = w1 + 5
    centre_h = FB_T - FB_RADIUS
    edge_h = centre_h + math.sqrt(FB_RADIUS**2 - half**2)
    arc = end.sketchCurves.sketchArcs.addByThreePoints(
        pt(-half, edge_h), pt(0, FB_T), pt(half, edge_h))
    lines = end.sketchCurves.sketchLines
    p = lines.addByTwoPoints(arc.endSketchPoint, pt(half, FB_T + 5)).endSketchPoint
    p = lines.addByTwoPoints(p, pt(-half, FB_T + 5)).endSketchPoint
    lines.addByTwoPoints(p, arc.startSketchPoint)
    extrude(comp, end, "Fingerboard radius", space.point(-STUB - 1, 0, 0), space.point(1, 0, 0),
            "cut", body)
    parts.append((ROSEWOOD, body))


def build_nut(space, root, parts):
    comp = new_component(root, "Nut")
    sketch = comp.sketches.add(space.flat_plane(comp))
    polygon(sketch, [sketch.modelToSketchSpace(space.point(x, d, 0)) for x, d in (
        (0, -NUT_W / 2), (NUT_L, -NUT_W / 2), (NUT_L, NUT_W / 2), (0, NUT_W / 2))])
    body = extrude(comp, sketch, "Nut", space.point(0, 0, 0),
                   space.point(0, 0, FB_T + NUT_ABOVE_FB))
    parts.append((BONE, body))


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
        root = design.rootComponent
        build_neck(space, root, parts)
        build_fingerboard(space, root, parts)
        build_nut(space, root, parts)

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
        tuners = ", ".join(f"{x:.1f}/{d:+.1f}" for x, d in tuner_centres())
        ui.messageBox(
            f"Stratocaster headstock ('62) built: {TIP_X:.1f} from the nut to the tip, "
            f"{HEAD_T:g} thick, nut {NUT_W:.1f} wide.\n\n"
            f"Tuner holes \u00d8{TUNER_DIA:g} (along / across the centreline, from the nut):\n"
            f"{tuners}" + problem,
            "Stratocaster Headstock")
    except Exception:
        if ui:
            ui.messageBox("Failed:\n{}".format(traceback.format_exc()))

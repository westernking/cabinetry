"""Fusion 360 script: the Stratocaster neck blank, routed to shape from maple.

What is left after routing the outline of the whole neck and headstock from a flat
board of maple: full thickness all over, square edges, nothing carved. Only the neck bolt pilot
holes are drilled, in the heel from the back, to match the '62 body.
The headstock is not thinned, there is no truss rod channel, and the back is flat.

Headstock outline: the '62 / 60s shape traced from stratocaster/plans/Fenderheadstocks.pdf
page 8 (as in the Headstock script). Neck: 1.650" at the nut, tapering straight to 2.1875"
at the heel to fit the '62 body's 2.1875-2.200" neck pocket (about the 0.030" per inch
taper on the same page). Heel end to nut, and the heel's R127 end with R6.35 corners, are from
stratocaster/plans/Stratocaster-Guitar-Plan-01.pdf.

Marking-out sketches: the centreline and nut line on the face, the tuner and string tree
centres, and the '62 back carve line on the back.

Coordinates: x along the neck (0 at the fingerboard side of the nut, + towards the
headstock tip, - towards the heel), d across (+ on the bass side), h up (0 on the face).
Values marked "measure" are assumptions. Check them before cutting.
Run from Utilities > Add-ins > Scripts and Add-ins. Builds in a new document.
"""

import math
import traceback

import adsk.core
import adsk.fusion

MM = 0.1                # the Fusion API works in centimetres
INCH = 25.4

STOCK_T = 20            # measure: your maple board, planed (Plan-01: 20 at the heel)
NUT_W = 1.650 * INCH
NECK_L = 468.3          # heel end to the nut line (Plan-01). Check against your body's neck pocket
HEEL_W = 2.1875 * INCH  # at the heel end: the '62 neck pocket is 2.1875-2.200" wide
NECK_TAPER = (HEEL_W - NUT_W) / 2 / NECK_L     # each side, per unit length
HEEL_R = 127            # the heel end is an arc
HEEL_CORNER_R = 6.35
TIP_X = 7.313 * INCH

# Neck bolt pilot holes in the heel, matching the '62 body: rows 0.625" and 2.625" from the
# end of the neck pocket, 0.750" either side of the centreline (body holes 0.166" for #8 screws)
BOLT_ROWS = (0.625 * INCH, 2.625 * INCH)        # from the heel end
BOLT_ACROSS = 0.750 * INCH
BOLT_PILOT = 3.5        # measure: pilot for #8 neck screws in hard maple (try it in scrap)
BOLT_DEPTH = 16         # measure: into the heel from the back; leave the face side solid

TUNER_FIRST = (1.650 * INCH, 0.80 * INCH)
TUNER_STEP = (0.919 * INCH, -0.281 * INCH)
TREE_AT = (64, -14.5)

MAPLE = "Maple"
MAPLE_RGB = (232, 205, 150)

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


def half_width(x):
    """Half the neck width at x (x negative, towards the heel)."""
    return NUT_W / 2 + NECK_TAPER * (-x)


def heel_corner(side):
    """The R6.35 corner joining one edge of the neck to the R127 heel end.
    side = +1 bass, -1 treble. Returns (point on the edge, arc mid point, point on the end)."""
    centre = (-NECK_L + HEEL_R, 0.0)
    a = (0.0, side * NUT_W / 2)
    b = (-NECK_L, side * half_width(-NECK_L))
    ux, uy = b[0] - a[0], b[1] - a[1]
    length = math.hypot(ux, uy)
    ux, uy = ux / length, uy / length
    nx, ny = (uy, -ux) if side > 0 else (-uy, ux)       # unit normal pointing into the neck
    if nx * (centre[0] - a[0]) + ny * (centre[1] - a[1]) < 0:
        nx, ny = -nx, -ny
    r = HEEL_CORNER_R
    # corner centre: on the edge offset inwards by r, and R - r from the heel arc centre
    px, py = a[0] + nx * r, a[1] + ny * r
    fx, fy = px - centre[0], py - centre[1]
    bq = fx * ux + fy * uy
    cq = fx * fx + fy * fy - (HEEL_R - r) ** 2
    t = -bq + math.sqrt(bq * bq - cq)       # the far root: at the heel end, not mid-neck
    c = (px + t * ux, py + t * uy)
    on_edge = (c[0] - nx * r, c[1] - ny * r)
    k = HEEL_R / (HEEL_R - r)
    on_end = (centre[0] + (c[0] - centre[0]) * k, centre[1] + (c[1] - centre[1]) * k)
    mx, my = on_edge[0] + on_end[0] - 2 * c[0], on_edge[1] + on_end[1] - 2 * c[1]
    m = math.hypot(mx, my)
    mid = (c[0] + r * mx / m, c[1] + r * my / m)
    return on_edge, mid, on_end


def end_near(arc, point):
    """The end of a sketch arc nearer a point (Fusion may store an arc either way round)."""
    a, b = arc.startSketchPoint, arc.endSketchPoint
    return a if a.geometry.distanceTo(point) < b.geometry.distanceTo(point) else b


def bolt_centres():
    return [(-NECK_L + row, side * BOLT_ACROSS) for row in BOLT_ROWS for side in (-1, 1)]


def tuner_centres():
    (x0, d0), (dx, dd) = TUNER_FIRST, TUNER_STEP
    return [(x0 + i * dx, d0 + i * dd) for i in range(6)]


def build(space, root, parts):
    comp = root.occurrences.addNewComponent(adsk.core.Matrix3D.create()).component
    comp.name = "Neck blank"

    sketch = comp.sketches.add(space.flat_plane(comp))
    pt = lambda x, d: sketch.modelToSketchSpace(space.point(x, d, 0))
    first, last = draw_path(sketch, pt, HEAD_OUTLINE)       # ends at the treble side of the nut
    lines = sketch.sketchCurves.sketchLines
    arcs = sketch.sketchCurves.sketchArcs
    t_edge, t_mid, t_end = heel_corner(-1)
    b_edge, b_mid, b_end = heel_corner(+1)
    p = lines.addByTwoPoints(last, pt(*t_edge)).endSketchPoint
    corner = arcs.addByThreePoints(p, pt(*t_mid), pt(*t_end))
    end = arcs.addByThreePoints(end_near(corner, pt(*t_end)), pt(-NECK_L, 0), pt(*b_end))
    corner = arcs.addByThreePoints(end_near(end, pt(*b_end)), pt(*b_mid), pt(*b_edge))
    near = end_near(corner, pt(*b_edge))
    p = lines.addByTwoPoints(near, pt(0, NUT_W / 2)).endSketchPoint
    lines.addByTwoPoints(p, first)
    body = extrude(comp, sketch, "Neck blank", space.point(0, 0, -STOCK_T), space.point(0, 0, 0))
    parts.append((MAPLE, body))

    # Neck bolt pilot holes, drilled into the heel from the back
    bolts = comp.sketches.add(space.flat_plane(comp))
    for x, d in bolt_centres():
        bolts.sketchCurves.sketchCircles.addByCenterRadius(
            bolts.modelToSketchSpace(space.point(x, d, 0)), BOLT_PILOT / 2 * MM)
    extrude(comp, bolts, "Neck bolt pilot holes", space.point(0, 0, -STOCK_T - 1),
            space.point(0, 0, -STOCK_T + BOLT_DEPTH), "cut", body)

    # Marking out on the face
    face = comp.sketches.add(space.flat_plane(comp))
    face.name = "Marking out (face)"
    fpt = lambda x, d: face.modelToSketchSpace(space.point(x, d, 0.01))
    centre = face.sketchCurves.sketchLines.addByTwoPoints(fpt(-NECK_L - 10, 0), fpt(TIP_X + 10, 0))
    centre.isConstruction = True
    face.sketchCurves.sketchLines.addByTwoPoints(fpt(0, -NUT_W / 2), fpt(0, NUT_W / 2))
    for x, d in tuner_centres() + [TREE_AT]:
        face.sketchPoints.add(fpt(x, d))

    # The '62 back carve line, for when the headstock is thinned and the back carved
    back = comp.sketches.add(space.flat_plane(comp))
    back.name = "Back carve line ('62)"
    draw_path(back, lambda x, d: back.modelToSketchSpace(space.point(x, d, -STOCK_T - 0.01)),
              BACK_CARVE_LINE)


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

        parts = []
        build(Space(z_up), design.rootComponent, parts)
        problem = ""
        try:
            maple = make_appearance(app, design, MAPLE, MAPLE_RGB)
            for _, body in parts:
                body.appearance = maple
        except Exception:
            problem = "\n\nThe colour could not be applied:\n" + traceback.format_exc()

        app.activeViewport.fit()
        ui.messageBox(
            f"Neck blank built: {NECK_L + TIP_X:.1f} long ({NECK_L:g} heel to nut, "
            f"{TIP_X:.1f} nut to tip), {STOCK_T:g} thick.\n"
            f"Neck {NUT_W:.1f} wide at the nut, {2 * half_width(-NECK_L):.1f} at the heel. "
            f"The headstock needs a board {35.9 + 56.0:.0f} wide.\n\n"
            f"Neck bolt pilots \u00d8{BOLT_PILOT:g} x {BOLT_DEPTH:g} deep, "
            f"{BOLT_ROWS[0]:.1f} and {BOLT_ROWS[1]:.1f} from the heel end, "
            f"{2 * BOLT_ACROSS:.1f} apart across." + problem,
            "Neck Blank")
    except Exception:
        if ui:
            ui.messageBox("Failed:\n{}".format(traceback.format_exc()))

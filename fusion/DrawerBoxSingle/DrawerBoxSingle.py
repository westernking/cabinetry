"""Fusion 360 script: single drawer box for Blum MOVENTO 760H5500S runners.

Builds the box in a new document, one named and coloured component per part:
    Drawer Box Left Side    red
    Drawer Box Right Side   blue
    Drawer Box Front        yellow
    Drawer Box Back         green
    Drawer Box Base         magenta
    Drawer Box Shim Left    brown: 2 mm oak behind each locking device
    Drawer Box Shim Right   brown

Left and right are as you face the front of the cabinet.

Origin:
    across  inside face of the LEFT cabinet side
    depth   front edge of the cabinet side (the front of the box)
    height  bottom edge of the runner
Insert MoventoRunnerLeft 13 mm further back: the locking devices screw into the
box front through a 2 mm oak shim, so the runners are set back by the front and
the shim (Blum's inner drawer layout) and the drawer works without its face.

The base sits in grooves in the front and sides. At the rear it runs out flush
with the box, and the back stands on top of it, so the back has no skirt.

All dimensions follow base-cabinet-design.md in this repository.
Run from Utilities > Add-ins > Scripts and Add-ins.
"""

import traceback

import adsk.core
import adsk.fusion

MM = 0.1  # the Fusion API works in centimetres

# --- Drawer box (mm) --------------------------------------------------------
BOX_H = 142             # height of sides and front; the back is SKIRT + T_BASE less
BOX_L = 553             # box sides: 550 - 10 + box front (11.4) + shim (2), whole mm
SHIM_T = 2              # solid oak, glued to the back of the box front
SHIM_W = 75             # in from the inside of each box side: where the locking device sits
T_BOX = 11.4            # sides, front and back: "12 mm" ply, measured
T_BASE = 11.4           # base panel: "12 mm" ply, measured
SKIRT = 14              # bottom edge of the box to underside of the base
GROOVE_DEPTH = 6
BASE_PLAY = 1           # gap between the base edge and the bottom of the groove

# --- Holes for the runner hooks: they straddle the joint of back and base (mm)
HOOK_IN = 7             # hole centre in from the inside of each side
HOOK_UP = 11            # hole centre above the underside of the base
HOOK_DIA, HOOK_DEPTH = 6, 10

# --- Fit in the cabinet (mm) ------------------------------------------------
T_CARCASS = 17
SIDE_SPACE = 21         # cabinet side to inside of drawer side
BASE_HEIGHT = 28.5      # runner bottom to underside of the base

COLOURS = {
    "Drawer Box Left Side": (255, 30, 30),
    "Drawer Box Right Side": (0, 110, 255),
    "Drawer Box Front": (255, 225, 0),
    "Drawer Box Back": (0, 200, 60),
    "Drawer Box Base": (255, 0, 200),
    "Drawer Box Shim Left": (139, 69, 19),
    "Drawer Box Shim Right": (139, 69, 19),
}


class Space:
    """Maps cabinet coordinates (x across, d depth, h up; mm) to model cm."""

    def __init__(self, z_up):
        self.z_up = z_up

    def point(self, x, d, h):
        if self.z_up:
            return adsk.core.Point3D.create(x * MM, d * MM, h * MM)
        return adsk.core.Point3D.create(x * MM, h * MM, -d * MM)

    def upright_plane(self, comp):
        """The plane facing the front of the cabinet."""
        return comp.xZConstructionPlane if self.z_up else comp.xYConstructionPlane


def dot(p, v):
    return p.x * v.x + p.y * v.y + p.z * v.z


def extrude(space, comp, sketch, name, d0, d1, cut_from=None):
    """Extrude everything in an upright sketch from depth d0 to d1."""
    normal = sketch.xDirection.crossProduct(sketch.yDirection)
    lo, hi = sorted((dot(space.point(0, d0, 0), normal), dot(space.point(0, d1, 0), normal)))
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
    return feature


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
    return extrude(space, comp, sketch, name, d0, d1, cut_from)


def holes(space, comp, name, centres, dia, d0, d1, cut_from):
    """Cut round holes at (x, h) centres from depth d0 to d1."""
    sketch = comp.sketches.add(space.upright_plane(comp))
    for x, h in centres:
        sketch.sketchCurves.sketchCircles.addByCenterRadius(
            sketch.modelToSketchSpace(space.point(x, 0, h)), dia / 2 * MM)
    return extrude(space, comp, sketch, name, d0, d1, cut_from)


def rect(x0, x1, h0, h1):
    return [(x0, h0), (x1, h0), (x1, h1), (x0, h1)]


def add_part(space, root, name, outline, d0, d1):
    """A new component holding one panel. Returns (component, body)."""
    comp = root.occurrences.addNewComponent(adsk.core.Matrix3D.create()).component
    comp.name = name
    body = section(space, comp, "Panel", outline, d0, d1).bodies.item(0)
    body.name = name
    return comp, body


def build_box(space, root, inside):
    """Build the box for an inside cabinet width. Returns the bodies by name."""
    t = T_BOX
    x1, x2 = SIDE_SPACE, inside - SIDE_SPACE    # inside faces of the drawer sides
    x0, x3 = x1 - t, x2 + t                     # outside faces of the drawer sides
    h1 = BASE_HEIGHT                            # underside of the base
    h0 = h1 - SKIRT                             # bottom edge of the box
    h2 = h1 + T_BASE                            # top face of the base
    top = h0 + BOX_H
    g = GROOVE_DEPTH
    bodies = {}

    name = "Drawer Box Left Side"
    comp, body = add_part(space, root, name, rect(x0, x1, h0, top), 0, BOX_L)
    section(space, comp, "Groove for base", rect(x1 - g, x1, h1, h2), 0, BOX_L, body)
    bodies[name] = body

    name = "Drawer Box Right Side"
    comp, body = add_part(space, root, name, rect(x2, x3, h0, top), 0, BOX_L)
    section(space, comp, "Groove for base", rect(x2, x2 + g, h1, h2), 0, BOX_L, body)
    bodies[name] = body

    name = "Drawer Box Front"
    comp, body = add_part(space, root, name, rect(x1, x2, h0, top), 0, t)
    section(space, comp, "Groove for base", rect(x1, x2, h1, h2), t - g, t, body)
    bodies[name] = body

    # Back: no skirt, stands on top of the base. Panel sizes are rounded to whole mm.
    hooks = [(x1 + HOOK_IN, h1 + HOOK_UP), (x2 - HOOK_IN, h1 + HOOK_UP)]
    name = "Drawer Box Back"
    comp, body = add_part(space, root, name, rect(x1, x2, h2, h2 + round(top - h2)), BOX_L - t, BOX_L)
    holes(space, comp, "Runner hook holes", hooks, HOOK_DIA, BOX_L - HOOK_DEPTH, BOX_L, body)
    bodies[name] = body

    # Base: in the front and side grooves, running out flush with the rear face
    name = "Drawer Box Base"
    e = g - BASE_PLAY
    comp, body = add_part(space, root, name, rect(x1 - e, x2 + e, h1, h2), BOX_L - round(BOX_L - t + e), BOX_L)
    holes(space, comp, "Runner hook holes", hooks, HOOK_DIA, BOX_L - HOOK_DEPTH, BOX_L, body)
    bodies[name] = body


    # Shims behind the locking devices: below the base, on the back of the front
    for side, x in (("Left", x1), ("Right", x2 - SHIM_W)):
        name = f"Drawer Box Shim {side}"
        bodies[name] = add_part(space, root, name, rect(x, x + SHIM_W, h0, h1), t, t + SHIM_T)[1]

    return bodies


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


def paint_parts(app, design, parts):
    """Colour (part name, body) pairs. Returns "" or a description of the problem."""
    try:
        made = {}
        for name, body in parts:
            if name not in made:
                made[name] = make_appearance(app, design, name + " colour", COLOURS[name])
            body.appearance = made[name]
            if body.appearance.name != made[name].name:
                return f"{name} did not keep its colour (it shows {body.appearance.name})."
        return ""
    except Exception:
        return traceback.format_exc()


def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface

        value, cancelled = ui.inputBox(
            f"Cabinet outside width (mm), with {T_CARCASS} mm sides", "Single drawer box", "600")
        if cancelled:
            return
        try:
            width = float(value)
        except ValueError:
            ui.messageBox(f"'{value}' is not a number.")
            return
        inside = width - 2 * T_CARCASS
        if inside < 200:
            ui.messageBox("That width is too narrow for this drawer box.")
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

        bodies = build_box(Space(z_up), design.rootComponent, inside)

        problem = paint_parts(app, design, bodies.items())

        app.activeViewport.fit()
        between = inside - 2 * SIDE_SPACE
        in_groove = GROOVE_DEPTH - BASE_PLAY
        ui.messageBox(
            f"Single drawer box built for a {width:g} mm cabinet.\n\n"
            f"Sides (2): {BOX_L} x {BOX_H}\n"
            f"Front: {between:g} x {BOX_H}\n"
            f"Back: {between:g} x {round(BOX_H - SKIRT - T_BASE)}\n"
            f"Base: {between + 2 * in_groove:g} x {round(BOX_L - T_BOX + in_groove)}"
            + (f"\n\nColouring failed:\n{problem}" if problem else ""),
            "Single drawer box")
    except Exception:
        if ui:
            ui.messageBox("Failed:\n{}".format(traceback.format_exc()))

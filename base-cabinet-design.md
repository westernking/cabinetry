# Kitchen Base Cabinets: Design Parameters

## Materials
| Item | Spec |
|---|---|
| Carcass | "18 mm" plywood, **actually 17 mm** (carcasses built at 17). All formulas use 17. |
| Back | 9 mm board |
| Drawer boxes | 12 mm plywood (nominal; actual thickness to be measured) |
| Drawer bottoms | 12 mm plywood (nominal; actual thickness to be measured) |
| Sheet size | 2440 × 1220 mm |
| Saw kerf | 3 mm |
| Finish: carcass and drawer faces | Farrow & Ball Wevet (No. 273) |
| Finish: drawer boxes | clear varnish |

## Heights
| Item | mm |
|---|---|
| Finished height (top of worktop) | 900 |
| Worktop thickness | 25 |
| Legs | 150 |
| **Carcass height** | **725** |

## Depths
| Item | mm |
|---|---|
| Carcass inside depth (sides, base, top) | **580** (fixed, 2026-12-21) |
| Back panel (fixed on behind the sides) | 9 |
| **Carcass overall** | **589** |
| Worktop depth | 720 |
| Gap between worktop and wall | 10 |
| **Wall to front of worktop** | **730** |

### Front-to-back layout (overhang proposed, not yet confirmed)
| Zone | mm |
|---|---|
| Worktop overhang past doors | 30 |
| Door + hinge gap | 20 |
| Carcass + back | 589 |
| Gap from back panel to wall (services; worktop supported on a wall batten at 875 mm) | 91 |
| **Wall to front of worktop** | **730** |

Two sides fit across a 1220 sheet (580 + 580 + 3 kerf = 1163).

## Carcass construction
- Sides are full height; the top and base fit between them.
- Full solid top (no rails). The sink cabinet may omit the top or use rails instead.
- Legs fix to the underside of the base.

## Panel formulas (cabinet width W)
| Panel | Qty | Size (mm) | Material |
|---|---|---|---|
| Side | 2 | 725 × 580 | 17 ply |
| Base | 1 | (W − 34) × 580 | 17 ply |
| Top | 1 | (W − 34) × 580 | 17 ply |
| Back | 1 | W × 725 | 9 mm |

Clear inside width = W − 34. Clear inside height = 725 − 34 = 691. Clear inside depth = 580.

## Drawers
- All base cabinets are drawer units only (no doors, no shelves).
### Runner: Blum MOVENTO 760H5500S
Source: Blum catalogue 2027/2028, pp. 420–421 (`blum/`).

| Item | Value |
|---|---|
| Nominal length (NL) | 550 mm |
| Dynamic load | 40 kg |
| Type | Concealed full extension, BLUMOTION S soft-close (TIP-ON BLUMOTION / SERVO-DRIVE compatible) |
| Min. clear cabinet depth | NL + 3 = 553 (+1 if runners fitted before carcass assembly; +12 with side stabilisation). 580 available ✔ |
| Locking devices | **T51.7601**, ordered separately (left and right) |
| Side stabilisation set (optional, wide drawers) | ZS7M600MU, for cabinet widths up to 1400 |
| Drilling template | T65.1000.02 |

### Drawer box rules
| Item | Formula | For cabinet width W |
|---|---|---|
| Internal cabinet width (LW) | W − 34 (17 mm sides) | |
| **Internal drawer width (SKW)** | LW − 42 (tolerance +0 / −1.5) | **W − 76** |
| **Drawer box length (SKL)** | NL − 10 | **540** |
| Drawer side thickness | max 16 (16 reduces side adjustment) | **12 mm ply** |
| Drawer bottom recess (side bottom edge → underside of bottom) | 12–15 | **14** (the "skirt") |
| Runner bottom edge → underside of drawer bottom | min 28.5 | **28.5**: the bottom rests on the runner and the skirt hangs beside it, so side bottom edge = runner + 14.5 |
| Runner bottom edge → fixing screws | min 38 | **38** |
| Fixing screws from the front edge of the cabinet side (NL 550) | **19, 37, 69, 243, 261, 293** | chipboard screws Ø3.5 × 15 (609.1500), pilot Ø2.7. Optional extra at about 329, 26 above the runner bottom, for best stability (scaled off the drawing: mark from the runner). The runner has 18 holes in all; the rest are spares. Sources: Blum catalogue 2024/2025, p. 428; data sheet TD-132/1, p. 13 |
| Clearance above drawer box | min 7 (to next runner or cabinet top) | |
| Lowest runner | may sit on the base panel (+1 mm if runners fitted before carcass assembly) | |
| Outside drawer width | SKW + 2 × 12 | **W − 52** |
| Space for the locking device, under the box behind its front | 75 in from the inside of each side | |
| Clearance for the runner at the back of the box | 75 in from the inside of each side (125 with TIP-ON BLUMOTION) | **no skirt on the back**, so nothing to notch |
| Rear holes for the runner hooks | Ø6, 10 deep, drilled into the rear face of the box | centre 7 in from the inside of the side, 11 above the underside of the bottom (= **25** above the bottom edge of the sides). The hole straddles the joint: about two thirds in the bottom, the rest in the back. Drill after the bottom is glued and screwed to the back; keep screws clear of it |

### Drawer box parts (cabinet width W, box height H to be set per drawer)
Front and back fit between the sides. The bottom sits in a 6 mm deep groove in the front and sides, 14 up from their bottom edge. **At the rear the bottom runs out flush with the back of the box, and the back stands on top of it** (decided 2026-12-21): no groove, skirt or notches in the back.

| Part | Qty | Size (mm) | Material |
|---|---|---|---|
| Box side | 2 | 540 × H | 12 ply |
| Box front | 1 | (W − 76) × H | 12 ply |
| Box back | 1 | (W − 76) × (H − 26) | 12 ply |
| Box bottom | 1 | (W − 66) × 533 | 12 ply |

Bottom size assumes a 6 mm groove with 1 mm clearance at the front and side edges: (W − 76) + 2 × 5 by (540 − 12) + 5.
Widths based on 17 mm carcass sides. For W = 600: box front **524 × H**, back **524 × (H − 26)** (116 single, 291 double), outside box width **548**, bottom **534 × 533**.
**Groove:** 12 mm wide × 6 mm deep, from 14 to 26 mm up from the bottom edge, in the front and both sides (full length). Cut the width to the measured ply thickness.

## Standard base cabinet: 4 equal drawer faces (decided 2026-12-21)
All single drawer faces are the same height, and the runners are evenly spaced, **175** apart, so the boxes are evenly spaced too (33 between boxes). Every cabinet side is marked out the same way, and can be fitted as:
- **4 drawers:** four singles, or
- **3 drawers:** one double at the bottom plus two singles. Leave out runner 2.

### Drawer faces
Full overlay, **597** wide on a 600 cabinet (W − 3). Bottom face level with the underside of the carcass, 3 between faces, 4 under the worktop: 4 × 178 + 3 × 3 + 4 = 725.

| Face | Height | Bottom edge, from the bottom of the side |
|---|---|---|
| Single | **178** | 0, 181, 362, 543 |
| Double (bottom) | **359** | 0 |

- Thickness 17 (assumed: same plywood as the carcass; to be confirmed).
- Proposed: one pull per drawer, centred across the width, the same distance (50) down from the top edge on every face. Fix each face with four screws from inside the box front, through oversized holes for adjustment.

### Runners
| Runner | Bottom edge above base (= spacer height) | Screw line above base | Screw line from bottom edge of side |
|---|---|---|---|
| 4 (top) | 525 | 563 | 580 |
| 3 | 350 | 388 | 405 |
| 2 | 175 | 213 | 230 |
| 1 (bottom) | 0 (on base) | 38 | 55 |

Runner 4 must stay above the top edge of face 3 (540 from the bottom of the side), or it catches that face when opened; at 175 spacing its bottom edge is at 542. Runners are fitted into assembled carcasses, so no +1 mm on the bottom runner.

### Drawer boxes
Stack per drawer, from the runner bottom edge up: 28.5 to the underside of the box bottom, then 12 bottom, so the top face of the bottom = runner + 40.5. The 14 skirt hangs down beside the runner, so the box bottom edge = runner + 14.5.

**Clear height** = top face of the box bottom to the next runner's bottom edge, or to the underside of the carcass top. No allowance for sag or adjustment.

| Drawer | Clear height | Max box height (7 clearance above) | Box height |
|---|---|---|---|
| 4 (top) | **125.5** | 144.5 | **142** |
| 3 | 134.5 | 153.5 | **142** |
| 2 | 134.5 | 153.5 | **142** |
| 1 (bottom) | 134.5 | 153.5 | **142** |
| Double (in place of 1 and 2) | **309.5** | 328.5 | **317** (142 + 175, so its top edge lines up with single box 2) |

Box front and sides are the same height; the back is 26 less with its top edge level (116 single, 291 double).

## Sink cabinet
### Sink: Butler & Rose fluted fireclay Belfast, 595 × 450 (BR-FLUBUT01)
Source: tapwarehouse.com product page and technical drawing.

| Item | mm |
|---|---|
| Overall width × depth × height | 595 × 450 × 220 |
| Bowl (inside) | 551 × 406 × 198 deep |
| Front wall (bowl to outer front face) | 22 |
| Waste | centred in width, centre 115 from the back edge |
| Overflow | Ø35 in the back wall, centre 47 below the rim (integral overflow) |
| Fluted front apron | flutes 22 wide × 3.5 deep, starting 45 below the rim |
| Ceramic tolerance | ±3% (up to ≈ ±18 on width): measure the actual sink before cutting anything |

Sit-on mounting; no tap holes (tap mounted in the worktop behind the sink); waste and pipework sold separately. Capacity 28.1 L.

### Sink position (decided)
- Rim immediately below the worktop: rim at 875 from the floor (= 725, carcass top level); sink base at **655 from the floor = 505 above the bottom of the carcass**.
- Fluted front overhangs the cabinet and is flush with the worktop front edge: 50 ahead of the carcass front, ≈ 33 proud of the drawer/door fronts. Sink back edge 400 behind the carcass front.
- Worktop cut right through at the front: it wraps the sides and back of the sink; the fluted rim is exposed at the front.

### Sink cabinet construction (decided 2026-12-10: sink between full-height sides)
Replaces option A (notched sides). Reason: the dishwasher fixes with screws driven from inside the machine out into the neighbouring cabinet sides, and the notch left nothing to screw into at the top front.
- Both sides **full height (725) and full depth**, no notch. The sink sits **between** the sides.
- Inside width = **measured sink width + ≈ 4** (≈ 2 each side). Outside width = inside + 34. Nominal: 600 inside → **634** wide, i.e. 34 wider than the standard cabinets.
- ±3% tolerance means a real sink could be up to ≈ 613 wide: **measure the sink, then build this cabinet last.**
- Sink base at **505** above the carcass bottom (655 from the floor), on a **front rail** and a **back rail** between the sides (tops at 505) plus bearers on the inside of the sides.
- No carcass top panel. Base panel, back and legs as standard.
- The worktop ends either side of the sink bear on the full-height sides.
- Doors below the sink: **pair of doors**; front plane as the drawer fronts; height ≈ 505 minus a gap under the sink. Hinges to be designed.

## Fusion 360 model
`fusion/BaseCabinet4Drawer` and `fusion/BaseCabinet3Drawer` each build a complete cabinet: carcass with pilot holes for the runner screws, drawer boxes, faces, runners and legs. Always 600 wide; the two scripts differ only in `DRAWERS`, so change both together. `BaseCabinet4DrawerRealistic` and `BaseCabinet3DrawerRealistic` are the same cabinets in their real finishes; keep them in step too. The faces are grouped in one component so they can be hidden together. The sink cabinet is not modelled.

`fusion/MoventoRunnerLeft` and `fusion/MoventoRunnerRight` each build a space model of one runner with all 18 mounting holes, to insert once per drawer at the heights above. Origin: inside face of the cabinet side, its front edge, runner bottom edge. The six main screw positions are catalogue values; the spare holes and the profile shape are scaled off Blum's drawings (about ±1 mm).

`fusion/DrawerBoxSingle` builds the single drawer box, one coloured component per part, on the same origin as the left runner.

## Run layout decisions
- All carcasses 600 wide, **except the sink cabinet** (≈ 634: measured sink + ≈ 4 + 34; see above).
- Built-in dishwasher next to the sink cabinet, needs a 600 cavity. **No dishwasher carcass:** the cavity is the 600 gap between the sink cabinet side and the next cabinet's side (or an end panel). Dishwasher front = 597, same as every other front.
- Dishwasher is to the **right of the sink cabinet**. It is fixed by **screws from inside the machine out into the cabinet sides on both sides** (no brackets). Both walls are full-height 17 mm sides.
  - The fluted apron stands 33 proud of the dishwasher door and is contained within the sink cabinet width, so no clash.
  - Fit the dishwasher's moisture strip under the worktop.
- Dishwasher model: not yet known (needed for cavity height range, screw positions, door panel limits).

## Fronts and doors (working assumptions)
- Full overlay, 3 mm gap between neighbouring fronts/doors → overlay 17 − 1.5 = **15.5** per side; front width = cabinet width − 3.
- Sink cabinet (634 nominal): pair of doors, (634 − 3 − 3) / 2 = **314** wide each, ≈ 502 high (3 mm gap under the sink). The only odd front size; recalculate from the final cabinet width.
- No shared partitions: every cabinet has its own sides, so no hinges on both faces of one panel.
- Hinge side: Blum specifies a minimum gap (door thickness / overlay / cup boring distance) to avoid binding; see the hinge section below.

### Hinge: Blum CLIP top BLUMOTION 110°, overlay, screw-on boss: **71B3550**
Source: Blum catalogue 2027/2028, pp. 70–71 (`blum/page0074.pdf`, `page0075.pdf`).
- Mounting plates sold separately (catalogue p. 144, not yet in `blum/`).
- Overlay FA vs cup drilling distance TB (edge of door to edge of the Ø35 cup hole), mounting plate spacing MD = 0: **FA = 11 + TB**, TB 3–7 → FA 14–18. (MD 3 gives FA 11–15.)
- For FA 15.5 on MD 0: **TB = 4.5**.
- Minimum gap F, 16 / 18 mm front, any TB: 0.5 / 0.8 mm (+0.2 / +0.4 if using +2 mm side adjustment). The planned 3 mm gap is ample for 17 mm doors.
- Cup: Ø35, screw-on; "min 13" in the screw-on drawing (cup depth/front thickness); 17 mm doors are fine.
- Adjustment: depth (spiral screw), side ±2 mm, height per the mounting plate.
- Toe-kick (proposed, not confirmed): plinth face 100 behind the worktop edge (50 behind the carcass front); front legs move back to ≈ 70.

## Where we left off (2026-12-21)
Next topic: **pulls**, and the material for the drawer faces.

Then: **Blum door hinges for the sink cabinet.** Hinge pages received (71B3550, TB 4.5 on a 0 mm plate for 15.5 overlay). Still to do: choose the mounting plate (needs catalogue p. 144), hinge positions on the 314 × 502 doors.

Also raised and still open: keeping cabinet widths uniform across the run. Approach discussed: standard 600 cabinets; sink cabinet sized to the **measured** sink (+3–4 mm) and built last; any leftover length goes into one filler or one odd cabinet at a run end/corner. Needs: wall lengths, corners, appliances and widths, sink position.

## Open items
- [ ] Confirm the worktop overhang (30 mm, which puts the cabinet backs 91 mm from the wall)
- [ ] Confirm toe-kick/plinth position and plinth thickness
- [ ] Run layout: wall lengths, corners, appliances, sink position
- [ ] Measure the actual sink, then fix the sink cabinet width
- [ ] Hinge choice and positions (needs Blum pages)
- [ ] Choose the pulls and confirm their position; confirm face thickness
- [ ] Fronts: cut from the same plywood, or bought in?
- [ ] Fusion: model the sink cabinet

# Kitchen Base Cabinets: Design Parameters

## Materials
| Item | Spec |
|---|---|
| Carcass | "18 mm" plywood, **actually 17 mm** (carcasses built at 17). All formulas use 17. |
| Back | 9 mm board |
| Drawer boxes | "12 mm" plywood, **measured 11.4** (2026-12-22) |
| Drawer bottoms | "12 mm" plywood, **measured 11.4** |
| Sheet size | 2440 × 1220 mm |
| Saw kerf | 3 mm |
| Finish: carcass and drawer faces | Farrow & Ball Wevet (No. 273) |
| Finish: drawer boxes | clear varnish |
| Floor (existing) | 600 × 600 black slate-effect tiles, medium grey grout |

## Heights
| Item | mm |
|---|---|
| Finished height (top of worktop) | 900 |
| Worktop thickness (solid oak) | 25 |
| Legs | 150 |
| **Carcass height** | **725** |

## Depths
| Item | mm |
|---|---|
| Carcass inside depth (sides, base, top) | **580** (fixed, 2026-12-21) |
| Back panel (fixed on behind the sides) | 9 |
| **Carcass overall** | **589** |
| Worktop depth | 720 |
| Expansion gap between worktop and wall (back wall; the same assumed at the right-hand wall) | 10 |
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
- All base cabinets are drawer units, except the sink cabinet and the cupboard at the left end.
### Runner: Blum MOVENTO 760H5500S
Source: Blum catalogue 2027/2028, pp. 420–421 (`blum/`).

| Item | Value |
|---|---|
| Nominal length (NL) | 550 mm |
| Dynamic load | 40 kg |
| Type | Concealed full extension, BLUMOTION S soft-close (TIP-ON BLUMOTION / SERVO-DRIVE compatible) |
| Min. clear cabinet depth | NL + 3 + box front + shim (inner drawer) = 566.4 (+1 if runners fitted before carcass assembly; +12 with side stabilisation). 580 available ✔ |
| Locking devices | **T51.7601**, ordered separately (left and right) |
| Side stabilisation set (optional, wide drawers) | ZS7M600MU, for cabinet widths up to 1400 |
| Drilling template | T65.1000.02 |

### Drawer box rules
| Item | Formula | For cabinet width W |
|---|---|---|
| Internal cabinet width (LW) | W − 34 (17 mm sides) | |
| **Internal drawer width (SKW)** | LW − 42 (tolerance +0 / −1.5) | **W − 76** |
| **Drawer box length (SKL)** | NL − 10, behind the box front | **540** behind the shim, so the box sides are 540 + 11.4 + 2 = **553** (whole mm) |
| **Runner setback** (decided 2026-12-22) | runner front edge behind the front edge of the cabinet side | **13** (11.4 box front + 2 shim, whole mm). The locking devices screw into the box front through a **2 mm solid oak shim** (decided 2026-12-22, in place of Blum's T59.K010M spacer for thin fronts), so the drawer works without its face: Blum's inner drawer layout (ISKL = SKL + X) |
| Drawer side thickness | max 16 (16 reduces side adjustment) | **11.4 ply** |
| Drawer bottom recess (side bottom edge → underside of bottom) | 12–15 | **14** (the "skirt") |
| Runner bottom edge → underside of drawer bottom | min 28.5 | **28.5**: the bottom rests on the runner and the skirt hangs beside it, so side bottom edge = runner + 14.5 |
| Runner bottom edge → fixing screws | min 38 | **38** |
| Fixing screws from the front edge of the runner (NL 550) | **19, 37, 69, 243, 261, 293**; from the front edge of the cabinet side, with the 13 setback: **32, 50, 82, 256, 274, 306** | chipboard screws Ø3.5 × 15 (609.1500), pilot Ø2.7. Optional extra at about 329, 26 above the runner bottom, for best stability (scaled off the drawing: mark from the runner). The runner has 18 holes in all; the rest are spares. Sources: Blum catalogue 2024/2025, p. 428; data sheet TD-132/1, p. 13 |
| Clearance above drawer box | min 7 (to next runner or cabinet top) | |
| Lowest runner | may sit on the base panel (+1 mm if runners fitted before carcass assembly) | |
| Outside drawer width | SKW + 2 × 11.4 | **W − 53.2** |
| Locking devices T51.7601 L and R | 75 in from the inside of each side (template T65.1000.02) | **Screwed into the back face of the box front**, two screws each at a fixed angle, the device flat against the underside of the box bottom. Pilot Ø2.5 × 10 deep using the template; Blum specifies #6 × 5/8" (606N / 606P). **Bought (2026-12-22): Goldscrew PZ double-countersunk 3.5 × 16, Screwfix 12656**; 40 needed (4 per drawer, 10 drawers since 2026-12-31; was 28). Test one through a device, shim and offcut first: head flush, device flat. Blum: fronts of 12–13 need the spacer **T59.K010M**; ours are 11.4, so a 2 mm oak shim goes between each device and the front. Glue it on and drill the pilots through it. Shim modelled as **75 × 14 × 2** (the locking device zone, 75 in from the side, in the 14 skirt); check against the real device. Source: Blum MOVENTO brochure (2019, US), pp. 7 and 26. |
| Clearance for the runner at the back of the box | 75 in from the inside of each side (125 with TIP-ON BLUMOTION) | **no skirt on the back**, so nothing to notch |
| Rear holes for the runner hooks | Ø6, 10 deep, drilled into the rear face of the box | centre 7 in from the inside of the side, 11 above the underside of the bottom (= **25** above the bottom edge of the sides). The hole straddles the joint: about two thirds in the bottom, the rest in the back. Drill after the bottom is glued and screwed to the back; keep screws clear of it |

### Drawer box parts (cabinet width W, box height H to be set per drawer)
Front and back fit between the sides. The bottom sits in a 6 mm deep groove in the front and sides, 14 up from their bottom edge. **At the rear the bottom runs out flush with the back of the box, and the back stands on top of it** (decided 2026-12-21): no groove, skirt or notches in the back.

| Part | Qty | Size (mm) | Material |
|---|---|---|---|
| Box side | 2 | 553 × H | 11.4 ply |
| Box front | 1 | (W − 76) × H | 11.4 ply |
| Box back | 1 | (W − 76) × (H − 25), rounded | 11.4 ply |
| Box bottom | 1 | (W − 66) × 547 | 11.4 ply |

Bottom size assumes a 6 mm groove with 1 mm clearance at the front and side edges: (W − 76) + 2 × 5 by (553 − 11.4) + 5, whole mm.
Widths based on 17 mm carcass sides. For W = 600: box front **524 × H**, back **524 × 117** single, **524 × 292** double, outside box width **546.8**, bottom **534 × 547**.
**All panel sizes are whole millimetres** (decided 2026-12-22). The back stands 0.4 above the sides: sand it flush. The bottom is flush at the back, leaving 0.6 play in the front groove.
**Groove:** 11.4 mm wide × 6 mm deep, from 14 to 25.4 mm up from the bottom edge, in the front and both sides (full length). Cut the width to the measured ply thickness.

## Standard base cabinet: 4 equal drawer faces (decided 2026-12-21)
All single drawer faces are the same height, and the runners are evenly spaced, **175** apart, so the boxes are evenly spaced too (33 between boxes). Every cabinet side is marked out the same way, and can be fitted as:
- **4 drawers:** four singles, or
- **3 drawers:** one double at the bottom plus two singles. Leave out runner 2.

### Drawer faces
**Reveal: 8 at each side, 4 everywhere else** (decided 2026-12-21): 8 of each cabinet side edge shows; 4 above, below and between faces. Faces are **584** wide on a 600 cabinet (W − 16), so neighbouring cabinets have 16 between their faces. Heights: 4 + 4 × 176 + 3 × 4 + 5 = 725 (whole-mm faces, so the gap under the worktop is 5). In `fusion/Kitchen` these are `SIDE_REVEAL` and `FACE_GAP`.

| Face | Height | Bottom edge, from the bottom of the side |
|---|---|---|
| Single | **176** | 4, 184, 364, 544 |
| Double (bottom) | **356** | 4 |

- Thickness 17 (assumed: same plywood as the carcass; to be confirmed).
- **Two knobs per drawer face** (chosen 2026-12-21; knob itself not yet chosen), on the second board in from each end (108.6 from each edge of a 584 face), centred 50 down from the top edge on every face. Not one central pull: with 8 boards a groove runs down the middle. Fix each face with four screws from inside the box front, through oversized holes for adjustment.

### Runners
| Runner | Bottom edge above base (= spacer height) | Screw line above base | Screw line from bottom edge of side |
|---|---|---|---|
| 4 (top) | 525 | 563 | 580 |
| 3 | 350 | 388 | 405 |
| 2 | 175 | 213 | 230 |
| 1 (bottom) | 0 (on base) | 38 | 55 |

Runner 4 must stay above the top edge of face 3 (540 from the bottom of the side), or it catches that face when opened; at 175 spacing its bottom edge is at 542. Runners are fitted into assembled carcasses, so no +1 mm on the bottom runner.

### Drawer boxes
Stack per drawer, from the runner bottom edge up: 28.5 to the underside of the box bottom, then 11.4 bottom, so the top face of the bottom = runner + 39.9. The 14 skirt hangs down beside the runner, so the box bottom edge = runner + 14.5.

**Clear height** = top face of the box bottom to the next runner's bottom edge, or to the underside of the carcass top. No allowance for sag or adjustment.

| Drawer | Clear height | Max box height (7 clearance above) | Box height |
|---|---|---|---|
| 4 (top) | **126.1** | 144.5 | **142** |
| 3 | 135.1 | 153.5 | **142** |
| 2 | 135.1 | 153.5 | **142** |
| 1 (bottom) | 135.1 | 153.5 | **142** |
| Double (in place of 1 and 2) | **310.1** | 328.5 | **317** (142 + 175, so its top edge lines up with single box 2) |

Box front and sides are the same height; the back is **117** (single) or **292** (double), standing on the bottom; its top is 0.4 above the sides.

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

Confirmed as the sink being used (2026-12-21). Rounding, scaled off the drawing: upright outside corners ≈ 28 front, 20 back; outside top and bottom edges ≈ 8; upright bowl corners ≈ 10 at the rim. 10 flutes at 52.5 centres, running out at the bottom edge. The underside is hollow: the sink stands on a rim about 22 wide.

Sit-on mounting; no tap holes (tap mounted in the worktop behind the sink); waste and pipework sold separately. Capacity 28.1 L.

### Sink position (decided)
- Rim **2 below the top of the carcass** (decided 2026-12-21), the gap to the worktop filled with silicone: rim at 873 from the floor; sink base at **653 from the floor = 503 above the bottom of the carcass**.
- Fluted front overhangs the cabinet and is flush with the worktop front edge: 50 ahead of the carcass front, ≈ 33 proud of the drawer/door fronts. Sink back edge 400 behind the carcass front.
- Worktop cut right through at the front: it wraps the sides and back of the sink; the fluted rim is exposed at the front. The cutout is **flush with the inside of the bowl** at both sides and the back (decided 2026-12-21): 551 wide × 428 deep from the front edge at the nominal sink size; mark it from the real sink. Tap hole position to be decided.
- Solid oak moves across its 720 depth with the seasons. Hold it firmly near the front, so the edge stays flush with the sink and the movement goes to the wall gap; use slotted fixings further back.

### Sink cabinet construction (decided 2026-12-21: 600 wide, sink on cut-down sides)
Replaces the 634 wide version with full-height sides.
- **600 wide**, like the drawer cabinets.
- Both sides cut down to **503** (653 from the floor) from the front edge back to **405**, just behind the sink; full height (725) behind that.
- The sink sits on the top edges of the sides (they overlap it by 14.5 each side at the nominal 595) plus a **front rail** and a **back rail** between the sides, tops at 503. Rails proposed: 17 ply, 80 high.
- **Bearers** (decided 2026-12-21): one on the inside of each side, 17 ply, 366 × 80, top at 503, fitted between the rails, glued and screwed. The sides alone give only about 6.5 flat bearing because of the rounded bottom edge; side + bearer (34) carries the full 22 wide rim.
- ±3% tolerance means a real sink could be up to ≈ 613 wide, which would overhang into the dishwasher cavity: **measure the sink before building.**
- **Part top panel directly behind the sink** (decided 2026-12-21): 17 ply, 566 × 175, top edge level with the sides, from the cutout (405) to the back (580). Any tap goes through this and the worktop (42 together). Base panel, back and legs as standard.
- Doors below the sink: **pair of doors**, front plane as the drawer faces, 3 gap under the sink.
- Consequence: no cabinet side for the dishwasher's top front screws on this side; see run layout decisions.

## Fusion 360 model
`fusion/BaseCabinet4Drawer` and `fusion/BaseCabinet3Drawer` each build a complete cabinet: carcass with pilot holes for the runner screws, drawer boxes, faces, runners and legs. Always 600 wide; the two scripts differ only in `DRAWERS`, so change both together. `BaseCabinet4DrawerRealistic` and `BaseCabinet3DrawerRealistic` are the same cabinets in their real finishes; keep them in step too. The faces are grouped in one component so they can be hidden together. The sink cabinet is not modelled.

`fusion/MoventoRunnerLeft` and `fusion/MoventoRunnerRight` each build a space model of one runner with all 18 mounting holes, to insert once per drawer at the heights above. Origin: inside face of the cabinet side, its front edge, runner bottom edge. The six main screw positions are catalogue values; the spare holes and the profile shape are scaled off Blum's drawings (about ±1 mm).

`fusion/DrawerBoxSingle` builds the single drawer box, one coloured component per part, on the same origin as the left runner.

## Run layout, from the right-hand wall towards the left (in progress)
| # | Unit | Width | From the wall |
|---|---|---|---|
| 1 | Washing machine cavity | 640 | 0–640 |
| 2 | 3-drawer cabinet | 600 | 640–1240 |
| 3 | Spacer | 11.4 | 1240–1251.4 |
| 4 | Dishwasher cavity | 600 | 1251.4–1851.4 |
| 5 | Spacer | 11.4 | 1851.4–1862.8 |
| 6 | Sink cabinet | 600 | 1862.8–2462.8 |
| 7 | 3-drawer cabinet (decided 2026-12-31; was 4 drawers) | 600 | 2462.8–3062.8 |
| 8 | Shallow 4-drawer cabinet, on the chimney breast | 600 | 3062.8–3662.8 |
| 9 | Cupboard, full depth, pair of doors | 600 | 3662.8–4262.8 |

`fusion/Kitchen` models the whole run from the `RUN` list at the top of the script. Dishwasher front 607 × 716, level with the drawer faces top and bottom.

### Dishwasher: Lamona LAM8607 (Howdens), fully integrated
Source: Howdens installation guide, pp. 6–14, and data sheet.
- 598 wide × 550 deep × 818 high, + up to 100 on its feet. Niche 820–920 high (ours 875), **600 (+1) wide**, at least 570 deep.
- Raise it until it touches the underside of the worktop at the front, dead level.
- **Timber worktop: fix through the top brackets up into the worktop** (4 screws, 3.5 × 14), **plus one 4 × 36 screw through each side** near the top front.
- Sink side: the 4 × 36 screw goes into the 11.4 mm spacer with the sink directly behind. Measure how far it projects and **use a shorter screw so it cannot reach the sink**. Drawer side: 28.4 of ply, runners behind.
- **Condensation protection strip under the timber worktop is required.**
- Standard door height 716 with a 2 gap at the top; ours is 716 with a 5 gap. Check that it clears the toe kick when opening.

### Shallow 4-drawer cabinet, on the chimney breast (decided 2026-12-31)
Replaces the 450 bin cupboard. **The same as a standard 600 wide 4-drawer cabinet in every way except its depth**, which is the least that takes 380 runners: Blum MOVENTO **760H3800S** (changed from 400 on 2027-01-01: there is 420 at most from the cabinet fronts to the chimney, and 400 runners need 426 with the back), 4 pairs, with the same T51.7601 locking devices and 2 mm shims.

| Item | mm |
|---|---|
| Least inside depth | 380 + 3 + 11.4 box front + 2 shim = 396.4 |
| **Inside depth (sides, base, top)** | **397** |
| **Outside depth, with the 9 back** | **406**, leaving **14** to the chimney |
| Runner setback and screws | as the 550 runners: 13; **32, 50, 82, 256, 274, 306** from the front edge of the side. Same heights. No optional rear screw. Source: Blum data sheet TD-132/1, p. 13 (NL 380–480) |
| Drawer box sides | **383** × 142 (380 − 10 + 11.4 + 2) |
| Drawer box bottom | 534 × **377** |
| Drawer box front, back; faces | as the other single drawers: 524 × 142, 524 × 117; 584 × 176 |

Parts: sides 2 at 725 × 397; base and top 566 × 397 each; back 600 × 725. Drawer boxes: 8 sides, 4 fronts, 4 backs, 4 bottoms. See the note at the top of `cut-list-drawer-boxes.md`.

- No service gap: fixed through its back to the chimney breast, with packers in the 14 behind it (which also take up a chimney that is out of plumb). Side stabilisation would need 12 more depth.
- Front level with the other cabinets, and the chimney face is **420 behind the cabinet fronts** (given by the owner 2027-01-01 as the most there is).
- The breast runs on to the left, behind the cupboard, which stands in the firebox. Its **right-hand side** must be at least **3063** from the right-hand wall (plus the 10 worktop gap), as the full-depth 3-drawer cabinet runs past it.
- Worktop here is 460 deep (50 overhang + 420 − 10 gap to the chimney). It steps back to 720 with a 10 gap at the right-hand side of the chimney, and again inside the firebox. The whole worktop is now **4253** long.
- In `fusion/Kitchen`: `("shallow cabinet", 4)` in `RUN`; `SHALLOW_D`, `CHIMNEY_FRONT` and `SHALLOW`. It has no separate cabinet script.

### Cupboard, in the firebox of the old chimney (provisional, 2026-12-31)
The design at this end of the run is **not settled yet**.
- 600 wide, standard depth (580 inside, 589 with the back), carcass as the drawer cabinets: solid top, sides 725 × 580, base and top 566 × 580, back 600 × 725.
- Stands in the old fireplace opening, so it can be full depth: its back is 169 behind the face of the breast. The owner says it fits comfortably. Measure the opening: more than 600 wide, at least 169 deep, and **higher than 900** if the worktop is to run back into it as modelled; also whether the hearth is level with the floor. The model assumes 640 wide, 1000 high and open to the back wall (`FIREBOX_CLEAR`, `FIREBOX_H`).
- A **pair of doors, 290 × 716** each, level with the drawer faces, one knob each on the board next to the other door (as the sink doors). **One shelf**, 17 ply, 564 × 560, half way up (337 clear below and above).
- `("cupboard", 600)` in `RUN`.

### Toe kick
- 17 mm ply, front face **100 behind the worktop edge** (decided 2026-12-21): 50 behind the cabinet fronts, 67 behind the drawer faces. 147 high (3 gap under the cabinets).
- The recess in the base of the dishwasher must be at least **67** deep from the front of the machine to clear it. The maker gives no figure: **measure it.**
- Runs under everything except the washing machine: 3623 long so far, so it needs a join (sheets are 2440).

### Washing machine: Samsung WW90T534DAN, graphite
Source: Samsung user manual (WW9\*T\*\*4\*\*\*), pp. 17 and 68.
- 600 wide × 850 high × 550 deep; 635 deep overall with the door shut, 1072 with it open.
- Minimum clearances: sides **25**, top **25**, rear **50**.
- Sides: the cavity is **fixed at 640** (decided), which gives 20 each side, 5 under the minimum. Centre the machine and level it carefully.
- Top: 875 to the worktop − 850 = exactly 25, so the feet must stay at their lowest.
- Rear: with the door level with the drawer faces there is 62 behind the machine.

## Run layout decisions
- All carcasses 600 wide, including the sink cabinet, the shallow cabinet and the cupboard.
- Built-in dishwasher next to the sink cabinet, in a clear 600 cavity between two **"12 mm" plywood spacers (11.4 measured)** (decided 2026-12-21), 725 × 580, one fixed to the 3-drawer cabinet and one to the sink cabinet. No dishwasher carcass.
- Dishwasher is to the **right of the sink cabinet**, fixed to the worktop by its brackets and by one screw each side into the spacers. The sink-side screw position is where the sink cabinet side is cut away, so that spacer is needed.
  - Sink-side spacer: glue and screw it to the sink cabinet side below the cutout (503) and behind it (from 405 back), as the area beside the sink is unsupported.
  - Spacers are **flush with the carcasses** (decided 2026-12-21). The dishwasher front is **607 wide**, centred: it covers about 3.5 of each spacer and leaves about the same 8 reveal as a cabinet side, so the gap to the neighbouring faces is 16. It passes 10.5 from the side of the sink at its nominal 595 width.
  - The fluted apron stands 33 proud of the dishwasher door and is contained within the sink cabinet width, so no clash.
  - Fit the dishwasher's moisture strip under the worktop.
- Dishwasher details: see the Lamona LAM8607 above.

### Joining carcasses side to side (decided 2026-12-24)
SPAX TX flat-head self-drilling cabinet connector screws (Screwfix 878VA), **driven from inside the drawer cabinets**, heads on the inside face of the side between the runners.
- **4 × 30** into a 17 carcass side (13 into it, leaving 4). **4 × 25** into an 11.4 dishwasher spacer (8 into it, leaving 3.4): a 30 would come through into the dishwasher cavity.
- Drill a **4.5 clearance hole** through the drawer cabinet side, so the head pulls the sides tight and closes any bow. Clamp the front edges flush first.
- **50 back from the front edge.** One screw centred in each gap between a runner's flange (49 high) and the next runner or the carcass top: **129, 304, 479 and 649.5** up from the bottom of the side. They clear the runner flanges and are 69.5 or more from the runner screw lines.

| Joint | Screws |
|---|---|
| 3-drawer (left of the sink) → shallow 4-drawer | 4 × 4 × 30: 129, 304, 479, 649.5, driven from the full-depth cabinet |
| Shallow 4-drawer → cupboard | 4 × 4 × 30: 129, 304, 479, 649.5 |
| 3-drawer (left of the sink) → sink cabinet | 3 × 4 × 30: 129, 304, 479. **No screw at 649.5**: the sink cabinet side is cut away above 503 and the sink is right behind it |
| 3-drawer (by the washing machine) → dishwasher spacer | 4 × 4 × 25: 129, 304, 479, 649.5 |
| 3-drawer (by the washing machine), washing machine side | none |

The separate cabinet scripts drill all four holes in both sides, as they don't know the neighbours; `fusion/Kitchen` drills only the sides with a carcass or spacer next to them (from `RUN`) and leaves out the top hole next to the sink. Settings: `CONNECTOR_IN`, `CONNECTOR_HEIGHTS`.

## Fronts and doors (working assumptions)
- 8 mm reveal at each side → overlay 17 − 8 = **9** per side; front width = cabinet width − 16.
- Sink cabinet (600): pair of doors, (600 − 8 − 8 − 4) / 2 = **290** wide each, 503 − 4 − 4 = **495** high (4 gap under the sink).
- No shared partitions: every cabinet has its own sides, so no hinges on both faces of one panel.
- Hinge side: Blum specifies a minimum gap (door thickness / overlay / cup boring distance) to avoid binding; see the hinge section below.

### Tongue-and-groove look (decided 2026-12-21)
Vertical grooves cut with the saw kerf in every drawer face and door: 3 wide × 3 deep, whole boards of equal width across each front.

| Front | Width | Boards | Board width | Knobs |
|---|---|---|---|---|
| Drawer faces | 584 | 8 | 70.4 | 2, second board in from each end |
| Sink and cupboard doors (each) | 290 | 4 | 70.25 | 1, on the board next to the other door |
| Dishwasher | 607 | 8 | 73.25 | 2, as the drawer faces |

- Groove one tall panel per cabinet, then crosscut it into faces, so the lines run through the stack.
- The first groove is about 70 in, clear of the hinge cups (about 40 in).
- Knob screws: at 50 down, the sink door knobs are in front of the sink's front rail, and the dishwasher door's screws are in front of the machine. Countersink the screw heads into the back of the doors, or move the sink knobs at least 80 down.
- In `fusion/Kitchen`: `GROOVED_FRONTS` (**off for now**, until all the kitchen components are modelled) and `KNOBS` (on; 25 ball knobs as placeholders). Not yet in the separate cabinet scripts.

### Hinge: Blum CLIP top BLUMOTION 110°, overlay, screw-on boss: **71B3550**
Source: Blum catalogue 2027/2028, pp. 70–71 (`blum/page0074.pdf`, `page0075.pdf`).
- Mounting plates sold separately (catalogue p. 144, not yet in `blum/`).
- Overlay FA vs cup drilling distance TB (edge of door to edge of the Ø35 cup hole), mounting plate spacing MD = 0: **FA = 11 + TB**, TB 3–7 → FA 14–18. (MD 3 gives FA 11–15.)
- **Not settled:** the overlay is now 9, below what this hinge reaches on a 0 mm (14–18) or 3 mm (11–15) plate. Needs a thicker mounting plate or a half-overlay hinge; check Blum p. 144 and the half-overlay page.
- Minimum gap F, 16 / 18 mm front, any TB: 0.5 / 0.8 mm (+0.2 / +0.4 if using +2 mm side adjustment). The planned gap is ample for 17 mm doors.
- Cup: Ø35, screw-on; "min 13" in the screw-on drawing (cup depth/front thickness); 17 mm doors are fine.
- Adjustment: depth (spiral screw), side ±2 mm, height per the mounting plate.
- Front legs set back to 70, 3 behind the toe kick. Allow for the leg clips when buying legs.

## Where we left off (2026-12-21)
Next topic: **pulls**, and the material for the drawer faces.

Then: **Blum door hinges for the sink cabinet.** Hinge pages received (71B3550, but the 9 overlay is out of its range). Still to do: choose a thicker mounting plate or a half-overlay hinge (needs catalogue p. 144), hinge positions on the 290 × 495 doors.

Also raised and still open: keeping cabinet widths uniform across the run. Approach discussed: standard 600 cabinets; sink cabinet also 600; any leftover length goes into one filler or one odd cabinet at a run end/corner. Needs: wall lengths, corners, appliances and widths, sink position.

## Open items
- [ ] Measure the chimney breast: its right-hand side at least 3063 from the right-hand wall
- [ ] Measure the firebox opening: width, height, depth, hearth level, and where it starts from the right-hand wall (model: 3643)
- [ ] Settle the design at the chimney end; hinges for the cupboard doors (as the sink cabinet)
- [ ] Check the wall is long enough for the 4263 run
- [ ] Cut list for the 15 extra drawer box parts (see `cut-list-drawer-boxes.md`)
- [ ] Confirm the worktop overhang (30 mm, which puts the cabinet backs 91 mm from the wall)
- [ ] Check the dishwasher door clears the toe kick when opening
- [ ] Run layout: wall lengths, corners, appliances, sink position
- [ ] Measure the actual sink (must be no wider than 600)
- [ ] Measure the recess in the base of the dishwasher (needs 67 for the toe kick)
- [ ] Hinge choice and positions (needs Blum pages)
- [ ] Choose the pulls and confirm their position; confirm face thickness
- [ ] Fronts: cut from the same plywood, or bought in?
- [ ] Fusion: model the sink cabinet
- [ ] Fusion: switch the grooves back on once all components are modelled, and add grooves and knobs to the separate cabinet scripts
- [ ] Choose the knobs (size, finish), then replace the placeholders

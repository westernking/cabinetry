# Kitchen Base Cabinets: Design Parameters

## Materials
| Item | Spec |
|---|---|
| Carcass | "18 mm" plywood, **actually 17 mm** (carcasses built at 17). Formulas below still use 18; to be reworked. |
| Back | 9 mm board |
| Drawer boxes | 12 mm plywood (nominal; actual thickness to be measured) |
| Drawer bottoms | 9 mm plywood (nominal; actual thickness to be measured) |
| Sheet size | 2440 × 1220 mm |
| Saw kerf | 3 mm |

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
| Carcass (sides) | 600 |
| Back panel (fixed on behind the sides) | 9 |
| **Carcass overall** | **609** |
| Worktop depth | 720 |
| Gap between worktop and wall | 10 |
| **Wall to front of worktop** | **730** |

### Front-to-back layout (overhang proposed, not yet confirmed)
| Zone | mm |
|---|---|
| Worktop overhang past doors | 30 |
| Door + hinge gap | 20 |
| Carcass + back | 609 |
| Gap from back panel to wall (services; worktop supported on a wall batten at 875 mm) | 71 |
| **Wall to front of worktop** | **730** |

Carcass depth is kept at 600 so two sides fit across a 1220 sheet (600 + 600 + 3 kerf = 1203).

## Carcass construction
- Sides are full height; the top and base fit between them.
- Full solid top (no rails). The sink cabinet may omit the top or use rails instead.
- Legs fix to the underside of the base.

## Panel formulas (cabinet width W)
| Panel | Qty | Size (mm) | Material |
|---|---|---|---|
| Side | 2 | 725 × 600 | 18 ply |
| Base | 1 | (W − 36) × 600 | 18 ply |
| Top | 1 | (W − 36) × 600 | 18 ply |
| Back | 1 | W × 725 | 9 mm |

Clear inside width = W − 36. Clear inside height = 725 − 36 = 689. Clear inside depth = 600.

## Drawers
- All base cabinets are drawer units only (no doors, no shelves).
### Runner: Blum MOVENTO 760H5500S
Source: Blum catalogue 2027/2028, pp. 420–421 (`blum/`).

| Item | Value |
|---|---|
| Nominal length (NL) | 550 mm |
| Dynamic load | 40 kg |
| Type | Concealed full extension, BLUMOTION S soft-close (TIP-ON BLUMOTION / SERVO-DRIVE compatible) |
| Min. clear cabinet depth | NL + 3 = 553 (+1 if runners fitted before carcass assembly; +12 with side stabilisation). 600 available ✔ |
| Locking devices | **T51.7601**, ordered separately (left and right) |
| Side stabilisation set (optional, wide drawers) | ZS7M600MU, for cabinet widths up to 1400 |
| Drilling template | T65.1000.02 |

### Drawer box rules
| Item | Formula | For cabinet width W |
|---|---|---|
| Internal cabinet width (LW) | W − 36 | |
| **Internal drawer width (SKW)** | LW − 42 (tolerance +0 / −1.5) | **W − 78** |
| **Drawer box length (SKL)** | NL − 10 | **540** |
| Drawer side thickness | max 16 (16 reduces side adjustment) | **12 mm ply** |
| Drawer bottom recess (side bottom edge → underside of bottom) | 12–15 | **13** |
| Runner bottom edge → underside of drawer bottom | min 28.5 | so side bottom edge = runner + 15.5 |
| Runner bottom edge → runner fixing screw | ≈ 38 | |
| Clearance above drawer box | min 7 (to next runner or cabinet top) | |
| Lowest runner | may sit on the base panel (+1 mm if runners fitted before carcass assembly) | |
| Outside drawer width | SKW + 2 × 12 | **W − 54** |
| Locking device position | 75 mm from the front of the box (125 with TIP-ON BLUMOTION) | |
| Rear hole for the runner hook | Ø6, 10 deep, in the back of each side (positions per the catalogue drawing) | |

### Drawer box parts (cabinet width W, box height H to be set per drawer)
Front and back fit between the sides. The bottom sits in a 6 mm deep groove in all four parts, raised off the bottom edge of the sides to clear the runners and locking devices.

| Part | Qty | Size (mm) | Material |
|---|---|---|---|
| Box side | 2 | 540 × H | 12 ply |
| Box front / back | 2 | (W − 78) × H | 12 ply |
| Box bottom | 1 | (W − 68) × 526 | 9 ply |

Bottom size assumes a 6 mm groove with 1 mm clearance at each edge: (W − 78) + 2 × 5 by (540 − 2 × 12) + 2 × 5.
**Groove:** 9 mm wide × 6 mm deep, from 13 to 22 mm up from the bottom edge, in all four box parts.

## Standard base cabinet: 3 drawers
Defined by **clear height**: from the top face of a drawer's bottom panel to the lowest point above it (the next runner's bottom edge, or the underside of the carcass top). That is the tallest item that can stand in the drawer. Exact values, no allowance for runner sag or adjustment.

Heights are measured from the **bottom edge of the cabinet side**: carcass 725, 17 mm ply, base top at 17, top panel underside at 708, clear inside height 691. Same for every cabinet width.

Stack per drawer, from the runner bottom edge up: 28.5 to the underside of the box bottom, then 9 bottom, so the top face of the bottom = runner + 37.5. Box side bottom edge = runner + 15.5.

| Drawer | Runner bottom edge | Box side bottom edge | Top face of bottom panel | Clear height | Limited by | Max box height H (7 mm clearance) |
|---|---|---|---|---|---|---|
| 3 (top) | 546.25 | 561.75 | 583.75 | **124.25** | carcass top at 708 | 139.25 |
| 2 | 384.5 | 400 | 422 | **124.25** | runner 3 at 546.25 | 139.25 |
| 1 (bottom) | 17 (on base) | 32.5 | 54.5 | **330** | runner 2 at 384.5 | 345 |

- Bottom drawer: pans, bottles, tall items. Upper drawers: a 400 g tin (~110 mm) stands upright.
- Runners fitted into assembled carcasses, so no +1 mm on the bottom runner.
- Fitting: runner spacer heights above the base panel = **0 (on base), 367.5, 529.25**.
- Runner fixing screws ≈ 38 above each runner bottom edge; confirm against the runner itself.
- Rule: clear height = next runner (or 708) − (runner + 37.5). Box H ≤ (next runner or 708) − 7 − (runner + 15.5).
- To decide: box heights and drawer fronts (heights, gaps, alignment with runners).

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

### Sink cabinet construction (option A: sides cut down)
- Width 600 (final value after measuring the actual sink).
- Both sides notched at the top front: cut down to **505** from the front edge back to just behind the sink (≈ 405); full height (725) behind that to the back.
- Sink sits on the side top edges at 505, plus a **front rail** and a **back rail** fixed between the sides with their tops at 505. The rails matter: a narrower-than-nominal sink bears on less of the side edges.
- No carcass top panel. Base panel, back and legs as standard.
- Doors below the sink: **pair of doors**; front plane as the drawer fronts; height ≈ 505 minus a gap under the sink. Hinges to be designed.

## Fusion 360 model
`fusion/BaseCabinet/BaseCabinet.py` builds the cabinet (asks for the width). **Out of date:** it still builds the earlier 4-drawer, 18 mm design; update it once the 3-drawer boxes and fronts are settled.

## Run layout decisions
- All carcasses 600 wide.
- Built-in dishwasher next to the sink cabinet, needs a 600 cavity. **No dishwasher carcass:** the cavity is the 600 gap between the sink cabinet side and the next cabinet's side (or an end panel). Dishwasher front = 597, same as every other front.
- Dishwasher is to the **right of the sink cabinet**. Its left wall is the sink cabinet side, which is cut down for the sink (front ≈ 405, from 655 to 875 above the floor), so there the wall is the sink itself. Consequences:
  - Fix the dishwasher with **top brackets to the worktop underside** (plus side brackets into the right-hand cabinet); left side brackets only low down or behind the notch.
  - The sink must not overhang into the cavity: any extra sink width must not go on the dishwasher side. Measure the sink first.
  - Seal the cut edges of the side notch against steam; fit the dishwasher's moisture strip under the worktop.
  - The fluted apron stands 33 proud of the dishwasher door; no clash as long as the sink stays out of the cavity width.
- Dishwasher model: not yet known (needed for fixing method, cavity height range, door panel limits).

## Fronts and doors (working assumptions)
- Full overlay, 3 mm gap between neighbouring fronts/doors → overlay 17 − 1.5 = **15.5** per side; front width = cabinet width − 3.
- Sink cabinet (600): pair of doors, (600 − 3 − 3) / 2 = **297** wide each, ≈ 502 high (3 mm gap under the sink).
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

## Where we left off (2026-12-09)
Next topic: **Blum door hinges for the sink cabinet.** Hinge pages received (71B3550, TB 4.5 on a 0 mm plate for 15.5 overlay). Still to do: choose the mounting plate (needs catalogue p. 144), hinge positions on the 297 × 502 doors.

Also raised and still open: keeping cabinet widths uniform across the run. Approach discussed: standard 600 cabinets; sink cabinet sized to the **measured** sink (+3–4 mm) and built last; any leftover length goes into one filler or one odd cabinet at a run end/corner. Needs: wall lengths, corners, appliances and widths, sink position.

## Open items
- [ ] Confirm the worktop overhang (30 mm, which puts the cabinet backs 71 mm from the wall)
- [ ] Confirm toe-kick/plinth position and plinth thickness
- [ ] Run layout: wall lengths, corners, appliances, sink position
- [ ] Measure the actual sink, then fix the sink cabinet width
- [ ] Hinge choice and positions (needs Blum pages)
- [ ] Drawer box heights and drawer front heights for the 3-drawer cabinet
- [ ] Fronts: cut from the same plywood, or bought in?
- [ ] Update the Fusion script (3 drawers, 17 mm carcass, sink cabinet)

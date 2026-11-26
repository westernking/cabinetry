# Kitchen Base Cabinets: Design Parameters

## Materials
| Item | Spec |
|---|---|
| Carcass | 18 mm plywood |
| Back | 9 mm board |
| Drawer boxes | 12 mm plywood |
| Drawer bottoms | 9 mm plywood |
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

## Standard base cabinet: 4 drawers
Four equal drawers: identical fronts and identical boxes.
Assumptions: full-overlay fronts; 3 mm gaps between fronts, 4 mm below the worktop; bottom front flush with the underside of the carcass. Heights are measured from the **bottom edge of the cabinet side** (carcass 725, base top at 18, top panel underside at 707). Same for every cabinet width.

| Drawer | Front (bottom → top) | Runner bottom edge | Box side bottom edge | Box top | Clearance above |
|---|---|---|---|---|---|
| 4 (top) | 543 → 721 | 543 | 558.5 | 693.5 | 13.5 to top panel |
| 3 | 362 → 540 | 362 | 377.5 | 512.5 | 30.5 to runner 4 |
| 2 | 181 → 359 | 181 | 196.5 | 331.5 | 30.5 to runner 3 |
| 1 (bottom) | 0 → 178 | 19 (on base + 1) | 34.5 | 169.5 | 11.5 to runner 2 |

- **Fronts:** 4 × 178 high, (W − 3) wide (1.5 mm gap each side; adjust to suit adjacent cabinets).
- **Boxes:** all H = 135. Usable inside depth 135 − 13 − 9 = 113.
- The bottom drawer sets the box height: its runner sits on the base panel, 19 above its front's bottom edge, leaving max H = 139.5. 135 keeps 11.5 clearance.
- Runners 2–4: bottom edge level with the bottom edge of their front, so each runner is hidden behind its own front.
- Fitting: runner spacer heights above the base panel = **1, 163, 344, 525**. Rest each runner on a spacer cut to that height.
- Runner fixing screws ≈ 38 above each runner bottom edge (≈ 57, 219, 400, 581 from the bottom of the side); confirm against the runner itself.
- Rule for other layouts: H ≤ (next runner − 7) − (runner + 15.5).

## Fusion 360 model
`fusion/BaseCabinet/BaseCabinet.py` builds this cabinet (asks for the width). Its constants mirror this file; update both together.

## Open items
- [ ] Confirm the worktop overhang (30 mm, which puts the cabinet backs 71 mm from the wall)
- [ ] Cabinet list: widths and number of drawers in each (with front heights), and which one is the sink unit
- [ ] Drawer front width/gap at the sides and between adjacent cabinets
- [ ] Drawer fronts: full overlay? Gap between fronts? Cut from the same plywood, or bought in?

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
| Drawer side thickness | 12–15 mm; 16 max (reduces side adjustment) | **12 mm ply** |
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

Bottom size assumes a 6 mm groove with 1 mm clearance at each edge: (W − 78) + 2 × 5 by (540 − 2 × 12) + 2 × 5. Set the groove height from the bottom edge to suit the Movento locking devices (check the catalogue drawing / "More technical details", p. 724).

Vertical clearances, from the "Space requirement in cabinet" drawing: min 7 mm above the drawer box, min 38 mm (+1 if runners pre-fitted) below. Check these against the drawing when setting drawer heights.

## Open items
- [ ] Confirm the worktop overhang (30 mm, which puts the cabinet backs 71 mm from the wall)
- [ ] Cabinet list: widths and number of drawers in each (with front heights), and which one is the sink unit
- [ ] Confirm drawer bottom groove height for the locking devices
- [ ] Drawer fronts: full overlay? Gap between fronts? Cut from the same plywood, or bought in?

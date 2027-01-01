# Cut list: drawer boxes (6 single, 1 double)

"12 mm" plywood, measured 11.4. Sizes in mm, from `base-cabinet-design.md` (600 cabinets, MOVENTO 760H5500S set back 13, box sides 553).

## Changed 2026-12-31: read before finishing the single boxes

The kitchen now has **two full-depth 3-drawer cabinets** and one **shallow 4-drawer cabinet** (380 runners since 2027-01-01): 10 boxes. The plan below was for one 3-drawer and one 4-drawer cabinet and has not been redone.

- **Only 4 full-depth single boxes are needed, not 6.** Keep the parts of the other two for the shallow cabinet: trim 4 single sides from 553 to **383** and 1 bottom from 547 to **377** (534 stays). Their fronts and backs are used as they are. Don't assemble these two at full depth.
- Before trimming, check that the 380 runners can be bought, and that this end of the kitchen is settled.
- **Still to cut, 15 parts, not covered by the plan below:**

| For | Part | Size | Qty |
|---|---|---|---|
| Second double | Side | 553 × 317 | 2 |
| | Front | 524 × 317 | 1 |
| | Back | 524 × 292 | 1 |
| Shallow singles | Side | 383 × 142 | 4 |
| | Front | 524 × 142 | 2 |
| | Back | 524 × 117 | 2 |
| Shallow singles | Bottom | 377 × 534 | 3 |

(The second double uses one of the seven 547 × 534 bottoms already in the plan.) Fronts and backs: 524 or 523, as measured below.

## Parts (final sizes)

| Part | Size | Single (× 6) | Double (× 1) | Total |
|---|---|---|---|---|
| Side | 553 × 142 | 2 each | | **12** |
| Front | 524 × 142 | 1 each | | **6** |
| Back | 524 × 117 | 1 each | | **6** |
| Side | 553 × 317 | | 2 | **2** |
| Front | 524 × 317 | | 1 | **1** |
| Back | 524 × 292 | | 1 | **1** |
| Bottom | 547 × 534 | 1 each | 1 | **7** |

35 parts, 4.47 m². Sizes checked against the drawer boxes built by the Fusion scripts.

`fusion/CutListDrawerBoxes` shows this plan in Fusion 360: every part on the ply, coloured and labelled. Change the plan in both places.

## Method (decided 2026-12-22)

- **Track saw, rough:** every part is cut **4 mm oversize in width**; its length is the 560 strip, trimmed later (sides 7 over, bottoms 13, fronts and backs 36). Track saw kerf 2.5. The longest cut is 1220, inside the 1300 track limit.
- **MFT, final:** every part is trimmed to its final size, about 2 mm off each edge.
- **One batch per setting:** each stop is set once and every part of that size is cut before moving on.

Stock: the offcut 1695 × 1220, plus **one** full sheet 2440 × 1220.

Every piece of ply is first cut into **strips 560 wide**, straight across the sheet (a 1220 cut). Each strip is then ripped into rough parts along its 560 length, widest first. If the face grain runs along the sheet's length, it runs along the drawer sides and front to back on the bottoms: check the offcut.

## Plan

Rough widths across each strip, in the order they come off from the straight reference edge; "spare" is what is left of the 1220.

### Offcut, 1695 × 1220: 3 strips, about 7 left over

| Strip | Rough parts across the 1220 | Spare |
|---|---|---|
| 1 | Bottom 538 · Bottom 538 · Single back 121 | 18 |
| 2 | Bottom 538 · Bottom 538 · Single back 121 | 18 |
| 3 | Bottom 538 · Bottom 538 · Single back 121 | 18 |

### Full sheet, 2440 × 1220: 4 strips, 190 × 1220 left over

| Strip | Rough parts across the 1220 | Spare |
|---|---|---|
| 4 | Bottom 538 · Double back 296 · Single back 121 × 3 | 13 |
| 5 | Double side 321 · Single side 146 × 6 | 8 |
| 6 | Double side 321 · Single side 146 × 6 | 8 |
| 7 | Double front 321 · Single front 146 × 6 | 8 |

```
 Strips 1-3                                           Strips 5-7
 ← 1220 ───────────────────────────────────→          ← 1220 ──────────────────────────────────────→
┌────────────────┬────────────────┬─────┬──┐ ↑       ┌──────────┬────┬────┬────┬────┬────┬────┬─┐ ↑
│ Bottom 538     │ Bottom 538     │Back │  │ 560     │ Double   │146 │146 │146 │146 │146 │146 │ │ 560
│                │                │ 121 │  │ ↓       │ 321      │    │    │    │    │    │    │ │ ↓
└────────────────┴────────────────┴─────┴──┘         └──────────┴────┴────┴────┴────┴────┴────┴─┘
```

## Measure before the final cuts (checked 2026-12-26)

The rough cuts (R2 to R6) are safe to make now. Two final sizes depend on the real parts:

- **Fronts and backs (M10):** Blum allows the inside width of the box to be the cabinet's inside width − 42, **+0 / −1.5**. 524 is the very top of that for a 566 cabinet. Measure the inside of both cabinets at each runner height, front and back:

| Every reading is between | Cut fronts and backs to |
|---|---|
| 565 and 566.5 | **523** |
| 566 and 567.5 | **524** |
| Neither | stop and work it out again |

  If both rows fit, use 523.
  The 534 bottoms suit both: 1 play each side at 524, 0.5 at 523.
- **Backs (M4, M6):** 117 and 292 are for 11.4 ply. Measure this ply: back height = side height − 14 − ply thickness, to the nearest mm.

Strips 5, 6 and 7 have only 5.5 to spare after the last saw cut, so don't take more than about 3 off to straighten the first edge.

## Order of work

### Track saw: rough cuts

| Setup | Cut | Pieces | Strips |
|---|---|---|---|
| R1 | Strips **560** across the 1220 (decided 2026-12-22: uses up the offcut) | 7 strips | offcut 1–3, sheet 4–7 |
| R2 | Rip **538** | 7 | 1, 2, 3 (two each), 4 |
| R3 | Rip **321** | 3 | 5, 6, 7 |
| R4 | Rip **296** | 1 | 4 |
| R5 | Rip **146** | 18 | 5, 6, 7 (six each) |
| R6 | Rip **121** | 6 | 1, 2, 3, 4 (three) |

Every rough part is 560 long (the strip width), so sides are 7 over length; fronts, backs and bottoms are shortened on the MFT.

### MFT: final sizes

| Setup | Cut | Pieces |
|---|---|---|
| M1 | Clean up one long edge of every part, about 2 mm | 35 |
| M2 | Width **534** | 7 bottoms |
| M3 | Width **317** | 2 double sides, 1 double front |
| M4 | Width **292** | 1 double back |
| M5 | Width **142** | 12 single sides, 6 single fronts |
| M6 | Width **117** | 6 single backs |
| M7 | Square one end of every part, about 3 mm | 35 |
| M8 | Length **553** | 14 sides |
| M9 | Length **547** | 7 bottoms |
| M10 | Length **524** | 15 fronts and backs |

Before R1: check the stock is "12 mm" (11.4) and flat, and choose the better face for the outside of the drawers.

After M10: label every part (drawer number, side, inside face), then groove the sides and fronts, 11.4 wide × 6 deep, 14 to 25.4 up from the bottom edge, as one more batch. Set the groove width from an offcut of this ply.

## Left over

- Offcut: about 7 × 1220 (all used).
- Sheet: **190 × 1220**, useful for later small parts.

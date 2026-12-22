# Cut list: drawer boxes (6 single, 1 double)

"12 mm" plywood, measured 11.4. Sizes in mm, from `base-cabinet-design.md` (600 cabinets, MOVENTO 760H5500S set back 13, box sides 553).

## Parts

| Part | Size | Single (× 6) | Double (× 1) | Total |
|---|---|---|---|---|
| Side | 553 × 142 | 2 each | | **12** |
| Front | 524 × 142 | 1 each | | **6** |
| Back | 524 × 117 | 1 each | | **6** |
| Side | 553 × 317 | | 2 | **2** |
| Front | 524 × 317 | | 1 | **1** |
| Back | 524 × 292 | | 1 | **1** |
| Bottom | 547 × 534 | 1 each | 1 | **7** |

35 parts, 4.39 m².

Also **14 shims, 75 × 14 × 2**, from solid oak construction veneer, not the ply: two per drawer, glued to the back of the box front behind each locking device. Run the grain along the 75. Size to check against the locking devices.

`fusion/CutListDrawerBoxes` shows this plan in Fusion 360: every part on the ply, coloured and labelled. Change the plan in both places.

## Stock and the 1300 cut limit

- Offcut 1695 × 1220, plus **one** full sheet 2440 × 1220.
- Every piece is first cut into a **strip 553 long × 1220 wide**, by cutting straight across the sheet: a 1220 cut.
- Each strip is then cut into parts along its 553 length: **no cut is longer than 1220.**
- Every part has its long side (524–553) along the strip, so if the face grain runs along the sheet's length, it runs along the drawer sides and front to back on the bottoms. Check the grain direction on the offcut before you start.

## Plan

Kerf 3. Parts across each strip are listed in the order they come off, from the straight reference edge; "spare" is what is left of the 1220.

### Offcut, 1695 × 1220: 3 strips, 27 left over

| Strip | Parts across the 1220 | Spare |
|---|---|---|
| 1 | Bottom 534 · Bottom 534 · Single side 142 | 4 |
| 2 | Bottom 534 · Bottom 534 · Single side 142 | 4 |
| 3 | Bottom 534 · Bottom 534 · Single side 142 | 4 |

```
 ← 1220 ──────────────────────────────────────────────→
┌──────────────────┬──────────────────┬──────┬─┐  ↑
│ Bottom 547 × 534 │ Bottom 547 × 534 │ Side │ │ 553   × 3 strips
│                  │                  │ 142  │ │  ↓
└──────────────────┴──────────────────┴──────┴─┘
```

**Only 4 spare across these strips**: measure the offcut first. If it is under 1219 wide after cleaning up a damaged edge, leave out the side from these strips and cut those 3 sides from the 216 spare at the end of the full sheet. Their grain will then run across them.

### Full sheet, 2440 × 1220: 4 strips, 216 × 1220 left over

| Strip | Parts across the 1220 | Spare |
|---|---|---|
| 4 | Bottom 534 · Double back 292 · Single side 142 · Single back 117 × 2 | 6 |
| 5 | Double side 317 × 2 · Single side 142 × 3 · Single back 117 | 28 |
| 6 | Double front 317 · Single side 142 × 5 · Single back 117 | 58 |
| 7 | Single front 142 × 6 · Single back 117 × 2 | 113 |

## Order of work: one setup at a time

Every size is cut in a single batch, so each fence stop is set once (decided 2026-12-22). Within every strip the parts come off widest first, which is the same order as the setups below, so a strip is never needed for an earlier setting again.

| Setup | Cut | Pieces | Strips | Notes |
|---|---|---|---|---|
| 1 | Strips **553** across the 1220 | 7 strips | offcut 1–3, sheet 4–7 | Every strip 553, including strip 7 |
| 2 | Rip **534** | 7 | 1, 2, 3 (two each), 4 | Bottoms |
| 3 | Rip **317** | 3 | 5 (two), 6 | Double sides and double front |
| 4 | Rip **292** | 1 | 4 | Double back |
| 5 | Rip **142** | 18 | 1–7 | 12 single sides, 6 single fronts |
| 6 | Rip **117** | 6 | 4 (two), 5, 6, 7 (two) | Single backs |
| 7 | Trim to **547** long | 7 | | Bottoms, 553 → 547 |
| 8 | Trim to **524** long | 15 | | All fronts and backs, 553 → 524 |

After setup 6 each strip has only its spare left (4 to 113): set that aside.

The 553 parts (all sides) need no trimming: their length is the strip width from setup 1.

Before setup 1: check the stock is "12 mm" (11.4) and flat, choose the better face for the outside of the drawers, and straighten one long edge of each piece if the factory edge is damaged. It is the reference edge for setup 1.

After setup 8: label every part (drawer number, side, inside face), then groove the sides and fronts, 11.4 wide × 6 deep, 14 to 25.4 up from the bottom edge, as one more batch. Set the groove width from an offcut of this ply.

## Left over

- Offcut: 27 × 1220.
- Sheet: **216 × 1220**, useful for later small parts.

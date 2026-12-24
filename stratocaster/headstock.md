# Stratocaster headstock ('62 / 60s shape)

Modelled by `fusion/Headstock`. The outline is traced from the vector drawing in
`plans/Fenderheadstocks.pdf` page 8 ("62 av / 60s"), which is drawn full size.
Tuner positions are Fender's standard, from page 16 of the same file.

All measurements are from the nut line (the fingerboard side of the nut) along the neck, and
from the neck centreline across it. "+" is the bass side, where the tuners are.

## Outline

| | mm | inches |
|---|---|---|
| Nut line to the far tip | 185.8 | 7.313 |
| Neck width at the nut | 41.9 | 1.650 |
| Nut slot along the neck | 3.0 | 0.120 |
| Widest point across the headstock | 91.9 | 3.62 |
| Top (bass) edge | straight, at 17° to the centreline, parallel to the tuner line | |
| Thickness | 13 (measure your tuners) | |

The headstock face is flat and level with the top of the neck shaft, so the neck comes out
of one board with no scarf joint. The rosewood board stops at the nut.

## Tuner holes

| Tuner | Along | Across |
|---|---|---|
| 1 (low E) | 41.9 | +20.3 |
| 2 | 65.3 | +13.2 |
| 3 | 88.6 | +6.0 |
| 4 | 111.9 | −1.1 |
| 5 | 135.3 | −8.2 |
| 6 (high E) | 158.6 | −15.4 |

The holes are 23.34 apart along the neck and 7.14 across it: a 17° line with 24.41 between
centres. The model drills Ø10, which suits most modern tuners. Vintage press-in bushings need
8.7 (11/32"). Drill to suit the tuners you buy: a Ø10 hole leaves 6.2 mm of wood to the
top edge.

## Other

- **String tree:** a pilot hole 64 along and 14.5 on the treble side (from Plan-01).
- **Back carve line:** the red '62 curve on page 8, shown as a sketch on the back of the model.
  It is where the carved neck meets the flat back of the headstock. It comes nearest the nut
  on the centreline, at 8.5, and runs out to both edges at about 30 to 50 from the nut.

## Neck blank (`fusion/NeckBlank`)

This is the whole neck and headstock routed from flat maple, before anything else is done.

| | mm |
|---|---|
| Stock thickness | 20 (measure your board) |
| Overall length | 654.1 (468.3 heel end to nut, 185.8 nut to tip) |
| Width at the nut | 41.9 (1.650") |
| Width at the heel | 55.6 (2.1875"), to fit the '62 neck pocket of 2.1875–2.200" |
| Width at the 12th fret | 51.4 |
| Heel end | an R127 arc, with R6.35 corners |
| Smallest board for the blank | 92 wide (set by the headstock) × 660 long × 20 |

The heel-to-nut length comes from Plan-01. It is 18 7/16", the length usually quoted for
21-fret Strat necks (18 3/8" is also common). Checked against the '62 body drawing (2026-12-24):
- The bridge screw line is 6.813" from the end of the neck pocket.
- So the 25.5" scale point falls 25.5 − 18.4375 − 6.813 = 0.25" behind the screw line.
- The 21st fret is 455.2 from the nut, which leaves 13 mm of neck beyond it.

Fit the neck before drilling the bridge holes. Then set the bridge from the real nut:
the high E saddle must be able to reach 25.5" from the nut, with travel left behind it for intonation.

**Neck bolt pilot holes:** four holes, Ø3.5 × 16 deep, drilled into the heel from the back.
They match the '62 body: rows 0.625" (15.9) and 2.625" (66.7) from the heel end, and 0.750"
(19.05) each side of the centreline. That leaves 4 mm of solid wood under the face and about
6 mm to the sides. With 1¾" screws through the 1⅛" of body under the pocket, a screw goes
about 13 mm into the neck. Longer screws need deeper holes, and 16 is about the limit in
20 mm stock. The safest way to drill is through the body's holes with the neck clamped in
the pocket, so the holes line up exactly.

The headstock is not thinned and there is no truss rod channel yet. The model shows the
tuner and string tree centres as marking-out points, and the back carve line on the back.

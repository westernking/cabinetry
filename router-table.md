# Router table for the MFT

A plywood router table that hangs off one 742 end of the Benchdogs ULTRA MFT Workstation, for the DeWalt D26200 fixed-base router. Its first job is the groove for the drawer box bottoms (see `base-cabinet-design.md`). `fusion/RouterTable` builds it; change both together.

## How it works
- **Top:** 900 × 760. The back 290 lies on the MFT, and the other 470 overhangs the end of the workstation. Three rows of 20 mm holes on the 96 grid line up with the MFT's dog holes. Push dogs through both tops to locate it, and hold it down with two dog-hole clamps at the back row. The holes also take dogs and hold-downs when you're using the table.
- **Aprons:** 80 deep under the overhang, stiffening it. The back apron butts against the end of the workstation, which squares the table to the MFT. The aprons stop 100 short of each end, so clamps can grip the top there.
- **Router:** hangs under the overhang, bit centre 140 beyond the end of the MFT and centred along the table. A 102 pocket, 10 deep, under the top takes the router's base, leaving 7 of ply above it so the bit can reach higher.
- **Fence:** an L-shaped face and base, 900 long, clamped at both ends with F-clamps. A 50 × 30 notch round the bit opens into a dust hood with a Ø36 port.

The table top stands 17 above the MFT surface, so nothing on the workstation has to change.

## Parts: "18 mm" plywood (measures 17)

| Part | Qty | Size (mm) | Machining |
|---|---|---|---|
| Top | 1 | 900 × 760 | 24 dog holes Ø20; bit opening Ø40; pocket Ø102 × 10 deep from underneath; 4 screw holes Ø4.5, countersunk from the top |
| Front and back apron | 2 | 700 × 80 | |
| Side apron | 2 | 436 × 80 | |
| Fence face | 1 | 900 × 80 | Notch 50 wide × 30 high, centred, at the bottom edge |
| Fence base | 1 | 900 × 120 | Opening 50 × 83, centred, at the front edge |
| Hood side | 2 | 100 × 63 | |
| Hood back | 1 | 50 × 63 | Ø36 port, centred |
| Hood lid | 1 | 117 × 84 | |

It all fits in a 1220 × 1220 piece. Every cut is 1220 or shorter on the track saw, or under 600 on the MFT. Glue and screw the aprons into a frame, then glue and screw the frame to the underside of the top. Fix the fence face to the base, then add the hood.

**Dog holes in the top:** centres 114 + 96n along the table (n = 0 to 7), at 35, 131 and 227 from the back apron. Drill them through the top while it's clamped on the MFT, using the MFT's own holes to guide the drill, so they line up exactly.

## Fitting the router
- Take off the router's plastic sub-base. Mark its four screw holes on the underside of the top, centred on the bit opening, and drill them through from underneath.
- Countersink the holes from the top, so the screw heads sit below the surface.
- Screw the base up into the pocket. You'll need longer countersunk machine screws in the same thread as the sub-base screws: the ply above the pocket is 7 thick.

## Cutting the groove
The groove is 11.4 wide × 6 deep, from 14 to 25.4 up from the bottom edge of each side and front.

1. Fit an 8 mm straight bit. Set the fence face 18 from the bit centre, so the bit's near edge is 14 from the fence.
2. Set the bit height to 3 for the first pass. Lay the part face down, with its bottom edge against the fence, and feed it **right to left**. Cut every part, then raise the bit to 6 and cut them all again.
3. Put a **3.4 mm spacer** strip between the fence and each part, and cut every part again at 6 deep. This widens the groove to 25.4. Check the width against a piece of the drawer-bottom ply on an offcut before doing the real parts.
4. The grooves run the full length of each part, so the fence alone guides the cut. Use a featherboard in the dog holes to hold each part against the fence.

## Measure before cutting
- The thickness of the "18 mm" ply (the model uses 17).
- **The D26200's base screw pattern.** The model uses 61 mm square, from DeWalt's figure for the DWP611 (the same router sold in the US). Also measure the base diameter (the model uses 100).
- The dog-hole positions on your MFT top. The model assumes the first holes are 35 from the edges.
- Whether the workstation's frame stands proud of the end of the top. If it does, set `BACK_APRON_GAP` in the script so the back apron still butts against it.
- Your extractor hose, to size the dust port.

## Sources
- Benchdogs ULTRA MFT Workstation top, 1126 × 742 × 18, 20 mm holes on a 96 grid: https://benchdogs.co.uk/products/ultra-mft-workstation-replacement-top-medite-mr-mdf
- DeWalt DWP611 base screw spacing: https://support.dewalt.com/hc/en-us/articles/16793675114125-DWP611-Hole-Spacing-Dimension
- DeWalt D26200 specifications: https://www.dewalt.co.uk/en-gb/product/d26200-lx/900w-14-fixed-base-router

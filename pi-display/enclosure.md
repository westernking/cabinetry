# Wall enclosure for a Raspberry Pi Touch Display 2 (7") and Pi 5

A 3D-printed case that hangs on the wall in landscape. The Pi 5 is screwed to the back of the
display on its own standoffs, as Raspberry Pi intend. Modelled by `fusion/PiDisplayEnclosure`.

Sources (Raspberry Pi's own drawings, which they say are approximate):
- Touch Display 2 7" product brief, page 4 ("Physical specification"):
  <https://pip-assets.raspberrypi.com/categories/1083-raspberry-pi-touch-display-2/documents/RP-010429-MM-3-touch-display-2-7-inch-product-brief.pdf>
- Raspberry Pi 5 mechanical drawing:
  <https://datasheets.raspberrypi.com/rpi5/raspberry-pi-5-mechanical-drawing.pdf>

## The display and the Pi

| | mm |
|---|---|
| Cover glass | 189.32 × 120.24 × 0.7, R8 corners |
| Visible window | 155.36 × 87.74, centred on the glass |
| LCD module behind the glass | 168.55 × 99.71; 6.45 from one end of the glass, 14.32 from the other, centred across |
| Back of the LCD module | 6.42 behind the glass front |
| Four mounting brackets | holes 140 × 70.71 apart, centred on the glass; faces 9.42 behind the glass front |
| Pi standoffs | holes 58 × 49, Ø5; ends 14.92 behind the glass front |
| Pi 5 board | 85 × 56 × 1.6; the USB sockets stand 16.2 above it, USB and Ethernet 3 past its end |

The Pi's holes are 68 and 126 from the near end of the LCD module, so the Pi sits towards the
end with the wider border. The model puts its USB and Ethernet end towards that end, and its
USB-C and HDMI edge facing down. That keeps the ribbon cable short.

## The enclosure

Overall **194.9 × 125.8 × 40.0 deep**. Two printed parts:

**Frame** (37.0 deep): a 1.6 lip in front of the glass, covering 5 mm of the black border, and
2.5 walls with 0.3 clearance round the glass. Vent slots in the top and bottom walls let air
rise through the case. A cable notch in the bottom wall, open to the back edge, lines up with the
Pi's USB-C socket. Print it face down. It needs no supports.

**Back cover** (3 thick): a flat plate with a 6 mm skirt that slides into the frame.
- Four Ø7 bosses reach forward to the display's brackets.
- Two keyholes 166 apart hang it on the wall. Enter at the bottom and drop down, so the screw
  ends up at the top of the slot. They suit screws with heads up to Ø8 and shanks up to Ø4.
- A Ø16 hole sits behind the cable notch, for a cable that comes out of the wall
  (`CABLE_HOLE = False` leaves it out).

Print the cover back face down. It needs no supports.

## Assembly

1. Fit the Pi to the display's standoffs with the kit's M2.5 screws. Connect the ribbon cable
   and the power lead.
2. Lay the display face down in the frame.
3. Slide the cover's skirt into the frame. Screw the display to the cover with four
   **M2.5 × 30** screws from the back, through the bosses into the brackets. The bosses are
   0.2 short, so the screws never force the glass into the lip.
4. Fix the cover with four **M3 × 8** self-tapping screws through the top and bottom walls
   into the skirt.

## Changes after the first print (2026-12-26)

- **Cable notch moved 18 mm** towards the nearer short end (to x = −30.5 from the centre), so it
  lines up with the USB-C socket. The cover's cable hole and the gap in its skirt moved with it.
  The drawings put the socket 18 mm further from that end, so the Pi itself may sit differently
  from the reference block in the model. Nothing else was wrong with the frame.

## Check before printing

- **The bracket holes.** The model assumes they are threaded for M2.5. Measure them, and the
  140 × 70.71 spacing, on your display.
- **Depth.** The model allows for the tallest part of a bare Pi 5 (the USB sockets) plus 2.7.
  The official Active Cooler should be lower than the USB sockets, but measure it. A HAT on the GPIO header does not:
  increase `CLEAR`.
- **Heat.** The Pi 5 runs hot in a closed box. Fit the Active Cooler; the vents are top and
  bottom so warm air rises out.
- **The microSD card** can't be reached without taking the cover off. Boot from USB or set it
  up before assembly.
- **Your wall screws.** Change `KEY_HEAD` and `KEY_SHANK` to suit.
- **Print bed.** The parts are 195 × 126, so any bed 200 × 200 or larger takes them.

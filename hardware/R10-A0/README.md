# MedPhoto • Canon EOS R10 • A0

First fit study, 30 December 2026. Hardware only. No camera firmware, SDK, clinic app or Linux software changes. No patient images. Prior evidence in ../../log/2026-12-29-usb-bench.md applies to a Mac. Linux camera transfers remain unproven.

## Start here

1. Open fit.svg in a browser. Print on Letter at actual size with headers and footers off. Check the 50 mm line with a ruler. Cut out the upper shape. Mark the camera socket centre through the solid cross. With the camera supported, align from underneath, lens forward, grip on the photographer's right. Do not put anything into the camera socket.
2. Trace the full battery/card door swing and latch, rubber feet and flat bearing surfaces. Record signed offsets from the socket centre to the door, USB port, lens and shell edges. Photograph the base straight on with a ruler in plane, door closed and open. Repeat with the user's tripod plate held in position. Transfer the plate footprint, screw projection and tool access. Verify again with calipers before cutting metal.
3. If the door intersects, first shorten the grip end or move the electronics toward the USB side. If the 65 mm board then crosses the edge, stop and change the layout. Do not accept removing the accessory for battery changes.
4. Print top.stl, spacer.stl and bottom.stl flat, one each in mm, 0.2 mm layers, no supports. Tape the spacer between plates for a dry mock-up. Its side walls start 5 mm from each end, flush along the long body's left and right edges. The divider sits 21–23 mm back from the lens-facing edge. Align the small top witness hole over the lower tripod mark and the 7 mm top opening over the 14 mm tool opening. Tape externally. Use a card dummy for the Pi. No fastening, hanging, tripod loads or powered operation inside this mock-up.
5. Check hand comfort in portrait and landscape with the clinic lens and flash trigger. Open the screen fully, rotate it, unplug USB, change the card and battery and set the body down. Record each interference. Require 2 mm provisional clearance around moving parts plus the actual plug bend envelope. A full-width 18 mm foam block also works for a first check.

## Geometry and industrial design

The original rendering shows a dark rounded base, subtle white wordmark, three small front lights, recessed side control, short right-angle cable, contact strips, separate screw and tripod insert. Preserve the free hot shoe. Use matte charcoal polymer around the antenna, a wipeable seam and replaceable non-marking traction pads. Check cleaning compatibility with the clinic's actual wipes. Pair recessed light pipes with power, camera and transfer symbols. Avoid colour-only error cues and light spill onto the subject. Leave the strap eye and quick-release rail out until load and clamp testing.

A0 is a mechanical envelope. Edit model.py and run python3 model.py to rebuild the three meshes. fit.svg is a fixed A0 drawing. Origin at front left looking down from the photographer's position. X toward grip, Y toward screen. All dimensions in mm.

| Feature | A0 assumption | Next decision |
|---|---|---|
| Body | 90 × 56 × 18, R5, 2 mm skins | Compare 16 and 20 mm foam samples |
| Camera axis | (49,11), Ø7 clearance | Check against R10 and head size |
| Lower mount | (28,11), 21 mm offset | Check plate, door, balance and lens axis |
| Rear cavity | 86 × 33 × 14 | Verify actual connector overhang, insulation and standoffs |
| Front cavity | 86 × 21 × 14 | Reserve for continuous metal bridge and screw access |

A1 concept uses a captive 1/4-20 camera screw and separate blind 1/4-20 tripod thread in one CNC 6061-T6 bridge with exposed top and bottom bearing lands. The bridge bypasses the plastic skins. Set screw protrusion from the camera's permitted engagement and compressed pad stack. Confirm no bottoming at both interfaces. Compare a coaxial captive adapter if the offset affects tripod balance. Use a camera-specific replaceable top pad and anti-rotation feature only on measured hard surfaces. Test on a dummy mass before mounting equipment. No threads, bridge, button, light pipes, pads, cable retainer or internal cell are included in A0 CAD.

## Electrical bench, outside the shell

| Qty | Part specification | USD allowance |
|---|---|---:|
| 1 | Raspberry Pi Zero 2 W, bare header | 20 |
| 1 | 32 GB high-endurance microSD for the Pi | 14 |
| 1 set | Micro-USB OTG host to USB-A female plus short USB-A to right-angle USB-C data cable | 14 |
| 1 | External protected power bank, 18.5 Wh nominal, verified 5 V at ≥2.5 A on the selected output with appropriate micro-USB power lead | 25 |
| 1 set | Print, tape and dummy stock | 15 |
| | Materials before yield | 88 |

Allow another $15–35 for an inline logging USB power meter if needed. Use a known regulated Pi supply first. Confirm cable ratings and measure voltage at load. Put the meter on the power input, separate from the USB data path. Feed PWR IN only. Use the Pi USB OTG port as host to the R10 digital terminal. Leave the Canon battery installed and independently charged. Do not assume camera charging. Measure any host VBUS load. No Y cables. Test pack idle shutoff, boot peaks and orderly shutdown before disconnecting.

The bare Pi exposes both connectors on a long edge. A0 leaves the rear open for stock plugs. Try low-profile elbows and route toward the camera's USB side, with strain relief on the base and a small slack loop. Measure the route before selecting a custom harness. If it obstructs the display, A1 needs a different board orientation or carrier. The rendering's flush side outlet is a design target.

For A1 evaluate a current-limited host switch with fault indication, USB ESD protection, a monitored shutdown button, three current-limited indicators and a fuel gauge. Keep the antenna clear of metal and compare signal and transfer times on and off camera. For integrated power require a qualified pack, matched charger with power path, temperature sensing, protected 5 V conversion and shutdown reserve. Have the pack supplier and electrical engineer review ratings, enclosure clearances and faults. No bare cell experiments. An internal battery requires a new volume study.

## Bench acceptance

Use a blank test card and objects only. Keep camera originals. No upload to third parties. Log counts, watts, times and temperatures only. The Pi USB transport is a separate software dependency. The Mac launcher cannot validate a Pi.

- Establish baseline on open bench. Measure boot, 30 minutes idle, 50 single JPEGs, 10 RAW and 10 RAW + JPEG shots. Expect 60 JPEGs and 20 RAW files with 10 pairs. Verify each against the card. Record shutter-to-local-file median and 95th percentile, queue drain time and dropped files. Repeat over local 2.4 GHz with the trigger firing. Check for interference.
- Keep one live session throughout each shooting run. Check a five-minute LAN outage and recovery for duplicates and missing files. Verify the card remains intact. Only perform power tests after ending the session.
- Record DC Wh over a representative hour, peak current and minimum voltage. Run a full shift to confirm the estimate. Require eight hours plus 15% reserve, no undervoltage, resets or thermal throttling. Log surface and board temperature at ambient and under repeated transfers. Repeat in a secured engineering enclosure after thermal review.
- In planner.html change duty cycle and loads. At 85% conversion and 15% reserve, 18.5 Wh yields 13.37 usable Wh. Eight hours permits 1.67 W average. At 2 W allow 22.15 Wh nominal. The camera battery remains a separate limit.

## Production path

Open planner.html locally. Prices are planning allowances, no supplier quotes. A0 excludes labour. Pilot estimates include assembly and test. At 95% yield the 100-unit model is $132.63 each and 1,000 is $84.21 before one-time costs. A hypothetical $20,000 in tooling and engineering adds $200 or $20 respectively. Compare against a no-tooling quote at each quantity.

1. Make three fit revisions as needed. Freeze only verified datums. Keep prototype prints off the load path.
2. Request itemized quotes for 10 and 100 units with printed nylon shells, machined bridge, inserts, finish, cable and test fixtures. Run torque, slip, repeated mounting, drop, cable fatigue, wipe and RF tests on sacrificial fixtures. Establish rated load and test factors with a mechanical engineer.
3. At 1,000 units quote injection moulding plus machined bridge versus continued nylon. Require draft, wall, rib and tolerance review, first articles and tooling ownership terms. Compare a custom board only after throughput and power pass. Budget radio/EMC, battery transport documentation and applicable product safety review separately.
4. Pilot with synthetic subjects. Track serial and revision, inspect thread depth with gauges and test current, USB, wireless, indicators and shutdown on every unit. No clinical deployment from this revision.

## Reference data

- [Canon EOS R10 specifications](https://cam.start.canon/en/C006/manual/html/UG-11_Reference_0090.html) • USB Type-C, USB 2.0.
- [Pi Zero documentation](https://www.raspberrypi.com/documentation/computers/zero.html) and [Zero 2 W product brief](https://pip-assets.raspberrypi.com/categories/584-raspberry-pi-zero-2-w/documents/RP-008359-DS-1-raspberry-pi-zero-2-w-product-brief.pdf) • 65 × 30 mm, 2.4 GHz, USB OTG and supply sizing.

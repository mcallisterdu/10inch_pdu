# 10-Inch 1U Rack Low-Voltage DC PDU (v4 Dual OONO D-1384)

A parametric **10-inch 1U rack-mount low-voltage DC Power Distribution Unit (PDU)** cage and faceplate designed in [`build123d`](https://github.com/gumyr/build123d) for support-free flat-bed 3D printing on a **Bambu Lab X1C**.

Powered entirely by an external **UL/ETL-listed 12V DC power adapter** via a front-panel **XT60-M4** connector—eliminating all 120V AC wiring from the 3D-printed PETG enclosure.

![Isometric Preview](pdu_preview_iso.svg)

## Overview & Dimensions

- **Form Factor:** 10" 1U standard (`254.0 mm` W × `170.0 mm` D × `44.45 mm` H)
- **Rack Mounting:** 4× horizontal M6 stadium slots (`236.5 mm` × `31.75 mm` pitch)
- **Internal Mounting:** M3 heat-set threaded inserts (`4.2 mm` bores), 4-side alignment cradles, and 22-point flush floor zip-tie anchor grid

## Supported Internal Hardware

1. **12V DC Input (Front-Left):** XT60-M4 square panel mount (`38 × 38 mm` flange, 4× M3 heat-set inserts; verify cutout diameter & hole pitch in `pdu_10inch_1u.py` with calipers before printing)
2. **12V DC Master Switch (Front-Center-Left):** **KCD1-5** `20 mm` round snap-in SPST rocker switch (`20.3 mm` bore + `-X` anti-rotation keyway + `2.2 mm` rear snap-clip relief pocket)
3. **12V Fuse Block (Left):** **OONO / CZH-LABS D-1384 VER: 1.0** 6-position ATC/ATO blade fuse module (`47.8 × 93.5 × 37.5 mm`, `99.5 mm` M3 slot pitch) tucked close to the left tray wall (`X = -79.5 mm, Y = 92.0 mm`) with `DC INPUT` facing front (`-Y`) and 12 output screw terminals (`V1/V- .. V6/V-`) facing right (`+X`)
4. **12V-to-5V Buck Converter (Center-Front):** **TOBSUN EA50-5V** (`X = -7.5 mm, Y = 36.0..88.9 mm`) oriented with all 4 screw terminals (`12V IN+/IN-`, `5V OUT-/OUT+`) facing the front faceplate (`-Y`)
5. **5V Fuse Block (Right):** **OONO / CZH-LABS D-1384 VER: 1.0** 6-position ATC/ATO blade fuse module (`X = +56.5 mm, Y = 92.0 mm`) parallel and identically oriented to the 12V block, with a `24.6 mm` wiring corridor on its right (`+X`) for protruding 5V output leads
6. **Rear Bulkhead Device Output Slots:** Two 3-slot groups shifted right (`+X`) to align with the right-hand output corridors of both fuse blocks (`[-63.5, -46.0, -28.5 mm]` for 12V and `[+60.0, +77.5, +95.0 mm]` for 5V), each with paired zip-tie strain-relief loops

## 3D Printing (Bambu Lab X1C)

Use **`pdu_10inch_1u_x1c.3mf`** to open the ready-to-print project in **Bambu Studio** with the applied slicing settings pre-configured:

- **Printer:** Bambu Lab X1C
- **Build Plate:** Textured PEI Plate
- **Nozzle:** 0.4 mm Hardened Steel
- **Material:** PETG
- **Orientation:** Flat on bed (support-free)

## Repository Files

| File | Description |
| :--- | :--- |
| `pdu_10inch_1u.py` | Parametric `build123d` CAD source script |
| `pdu_10inch_1u_x1c.3mf` | Bambu Studio project file with X1C slicing settings (Textured PEI, 0.4mm hardened nozzle, PETG) |
| `pdu_10inch_1u.3mf` / `.step` / `.stl` | Raw exported 3D CAD / mesh geometry |
| `bambu_x1c_petg_project_settings.json` | Exported Bambu Studio PETG project settings reference |
| `pdu_preview_iso.svg` | Isometric vector preview |
| [`WIRING.md`](WIRING.md) | 12V/5V DC wiring schematic, wire gauges, OONO D-1384 fuse assignments, and device connector guide |
| [`pcb/PCB_DESIGN.md`](pcb/PCB_DESIGN.md) | Prototype integrated power PCB reference |

## Regenerating CAD Exports

```zsh
.venv/bin/python pdu_10inch_1u.py
```

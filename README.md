# 10-Inch 1U Rack Low-Voltage DC PDU (v5 Dual OONO + ZFC39 Fan Controller)

A parametric **10-inch 1U rack-mount low-voltage DC Power Distribution Unit (PDU)** cage and faceplate designed in [`build123d`](https://github.com/gumyr/build123d) for support-free flat-bed 3D printing on a **Bambu Lab X1C**.

Powered entirely by an external **UL/ETL-listed 12V DC power adapter** via a front-panel **Amass XT60E-M** flush-mount connector—eliminating all 120V AC wiring from the 3D-printed PETG enclosure while integrating fused 12V/5V distribution and 3-channel temperature-controlled PWM rack cooling.

![Isometric Preview](pdu_preview_iso.svg)

## Overview & Dimensions

- **Form Factor:** 10" 1U standard (`254.0 mm` W × `170.0 mm` D × `44.45 mm` H)
- **Rack Mounting:** 4× horizontal M6 stadium slots (`236.5 mm` × `31.75 mm` pitch)
- **Internal Mounting:** Stepped M3 heat-set threaded insert bores (`4.2 mm` melt zone + `4.55 mm` self-centering lead-in), 4-side alignment cradles, and 23-point flush floor zip-tie anchor grid

## Supported Internal Hardware

1. **12V DC Input (Front-Left, `X = -75.0 mm`):** **Amass XT60E-M (`XT60E1-M`)** flush panel mount (`27.10 × 8.10 mm` flange with integrated captive M2.5 nuts—no heat-set inserts required; rear-mounted in a `1.0 mm` 45°-flared pocket so its `3.00 mm` shroud sits flush with the front faceplate and mates with an `XT60 Female` PSU plug / `XT-005` `DC 5.5×2.1` adapter)
2. **12V DC Master Switch (Front-Center-Left, `X = -42.0 mm`):** **KCD1-5** `20 mm` round snap-in SPST rocker switch (`20.3 mm` bore + `-X` anti-rotation keyway + `2.2 mm` rear snap-clip relief pocket), positioned in the open corridor (`X = -55.6` to `-32.6 mm`) between the 12V fuse block and the buck converter so rear spade leads clear the buck converter
3. **12V Fuse Block (Left):** **OONO / CZH-LABS D-1384 VER: 1.0** 6-position ATC/ATO blade fuse module (`47.8 × 93.5 × 37.5 mm`, `99.5 mm` M3 slot pitch) tucked close to the left tray wall (`X = -79.5 mm, Y = 92.0 mm`) with `DC INPUT` facing front (`-Y`) and 12 output screw terminals (`V1/V- .. V6/V-`) facing right (`+X`)
4. **12V-to-5V Buck Converter (Center-Front):** **TOBSUN EA50-5V** (`X = -7.5 mm, Y = 36.0..88.9 mm`) oriented with all 4 screw terminals (`12V IN+/IN-`, `5V OUT-/OUT+`) facing the front faceplate (`-Y`)
5. **5V Fuse Block (Right):** **OONO / CZH-LABS D-1384 VER: 1.0** 6-position ATC/ATO blade fuse module (`X = +56.5 mm, Y = 92.0 mm`) parallel and identically oriented to the 12V block, with a `24.6 mm` wiring corridor on its right (`+X`) for protruding 5V output leads
6. **3-Channel PWM Fan Controller (Center-Rear):** **ZHIYU ZFC39 V1.2** (`50.0 × 43.0 mm` PCB at `X = -1.0 mm, Y = 123.5 mm`, behind the buck converter and between the 12V/5V fuse blocks) on 4× `5.0 mm` tapered M3 heat-set standoffs (`44.0 × 37.0 mm` pitch), oriented so `-12V+` faces the 12V fuse block (`-X`) and `FAN1..FAN3` face the rear bulkhead (`+Y`)
7. **Rear-Bulkhead Speaker / Alarm Buzzer (`X = +15.75 mm`):** Centered between the 12V and 5V rear cable cutouts with an exterior 3-slot acoustic grill, compliant `Ø12.0 × 9.5 mm` active buzzer U-cradle, rear axial preload fingers, and 2× flanking M3 heat-set insert bosses (`22.0 mm` pitch) + optional bolt-on retainer strap (`pdu_buzzer_clamp.stl`)
8. **Rear Bulkhead Cable Exit Slots:** Two 3-slot groups shifted right (`+X`) (`[-63.5, -46.0, -28.5 mm]` for 12V / PWM fan / dangling NTC temperature probe leads and `[+60.0, +77.5, +95.0 mm]` for 5V leads), each with paired zip-tie strain-relief loops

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
| `pdu_10inch_1u.3mf` / `.step` / `.stl` | Main PDU chassis 3D CAD / mesh geometry |
| `pdu_buzzer_clamp.step` / `.stl` | Optional M3 bolt-down speaker retainer strap (fastens to rear speaker cradle M3 heat-set inserts) |
| `bambu_x1c_petg_project_settings.json` | Exported Bambu Studio PETG project settings reference |
| `pdu_preview_iso.svg` | Isometric vector preview |
| [`WIRING.md`](WIRING.md) | 12V/5V DC + ZFC39 PWM fan controller wiring schematic, fuse assignments, and connector guide |
| [`pcb/PCB_DESIGN.md`](pcb/PCB_DESIGN.md) | Prototype integrated power PCB reference |

## Regenerating CAD Exports

```zsh
.venv/bin/python pdu_10inch_1u.py
```

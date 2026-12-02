# Wiring Guide — 10-Inch 1U Low-Voltage DC PDU (v4 Dual OONO D-1384)

This guide documents the **100% low-voltage 12V/5V DC** input wiring, **OONO / CZH-LABS D-1384** 6-position ATC/ATO fuse block channel assignments, recommended wire gauges, and connector pinouts for powering the 10" rack devices from this PDU.

> **Safety Note:** By moving AC-to-DC conversion to an external **UL/ETL-listed 12V DC power brick** (zero 120V AC inside the 3D-printed PETG enclosure), mains shock and fire hazards are eliminated from the rack tray. Each OONO D-1384 fuse block integrates dedicated `V+` / `V-` input screw terminals, per-channel blown-fuse indicator LEDs, and paired `Vn` / `V-` output screw terminals—eliminating loose inline fuse holders and separate bus bars.

---

## External Power Supply & Power Budget

* **Recommended External PSU (UL/ETL-Listed, Fanless, 24/7 Rated):**
  * **Mean Well GST60A12-P1J** (`12V DC, 5A / 60W`) — ideal for current rack load
  * **Mean Well GST90A12-P1M** (`12V DC, 7.5A / 90W`) — extra headroom for future expansion
* **DC Input Connector:** Front-panel **XT60-M4** square panel mount (`38 × 38 mm` flange)
* **Estimated Combined Draw:** ~15–16W typical (`~1.3A @ 12V`) / ~45W peak (`~3.8A @ 12V`, including buck converter loss)

| Device | Block & Channel | Typical / Peak Draw | ATC Blade Fuse | Wire Gauge | Connector & Polarity |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **TOBSUN EA50-5V Buck Input** | **12V Block (Left) — `V1 / V-`** | ~4W / 9.5W (0.8A) | **3A** | **18 AWG** | Bootlace ferrules (`12V IN+` / `IN-`) |
| **ODROID-N2+** | **12V Block (Left) — `V2 / V-`** | ~6W / 18W (1.5A) | **3A** | **18 AWG** | `5.5 × 2.1 mm` male (`DC5521`), Center `+` |
| **Netgear GS308** | **12V Block (Left) — `V3 / V-`** | ~3W / 12W (1.0A) | **2A** | **20 AWG** | `5.5 × 2.1 mm` male (`DC5521`), Center `+` |
| **Cooling Fans (120mm + 80mm PWM)** | **12V Block (Left) — `V4 / V-`** | ~2–3W / 6W (0.5A) | **1A** | **22 AWG** | 4-pin PWM / 2-wire power (`+12V` / `GND`) |
| *Spare 12V Outputs* | **12V Block (Left) — `V5..V6`** | — | *Unpopulated* | — | Reserved for future 12V rack devices |
| **Philips Hue Bridge (v2)** | **5V Block (Right) — `V1 / V-`** | ~2W / 5W (1.0A) | **2A** | **20 AWG** | `5.5 × 2.5 mm` male (`DC5525`), Center `+` |
| **Lutron Caséta Hub** | **5V Block (Right) — `V2 / V-`** | ~1.5W / 2.8W (0.55A) | **1A** | **22 AWG** | Micro-USB male 2-wire pigtail (`Pin 1 +5V`, `Pin 5 GND`) |
| *Spare 5V Outputs* | **5V Block (Right) — `V3..V6`** | — | *Unpopulated* | — | Reserved for future 5V USB / hub devices |

> **Connector Note:** Do not use `5.5 × 2.5 mm` (`DC5525`) plugs on `5.5 × 2.1 mm` (`DC5521`) jacks (ODROID-N2+ and Netgear GS308)—the oversized center bore makes loose contact and can cause intermittent reboots.

---

## Wiring Schematic

```mermaid
flowchart LR
    subgraph EXT["Front Panel 12V Input"]
        BRICK["UL/ETL-Listed 12V DC Brick<br/>(Mean Well GST60A12 / GST90A12)"]
        XT60["XT60-M4 Panel Mount<br/>(Front-Left, X = -70)"]
        SW["KCD1-5 Master Switch<br/>(Front-Center-Left, X = -23)"]
        BRICK -->|"12V DC"| XT60
        XT60 -->|"12V+ (Red, 16 AWG)"| SW
    end

    subgraph FB1["Left Fuse Block — 12V (OONO D-1384, X = -79.5, Y = 92.0)"]
        FB1_IN["DC INPUT<br/>(V+ / V- Facing Front)"]
        FB1_V1["Ch 1 (V1 / V-) — 3A Fuse"]
        FB1_V2["Ch 2 (V2 / V-) — 3A Fuse"]
        FB1_V3["Ch 3 (V3 / V-) — 2A Fuse"]
        FB1_V4["Ch 4 (V4 / V-) — 1A Fuse"]
        FB1_SP["Ch 5–6 (V5..V6) — Spare 12V"]
        FB1_IN --> FB1_V1 & FB1_V2 & FB1_V3 & FB1_V4 & FB1_SP
    end

    SW -->|"Switched 12V+ (16 AWG)"| FB1_IN
    XT60 -->|"0V GND (Black, 16 AWG)"| FB1_IN

    subgraph BUCK_GRP["Center-Front Buck Converter (X = -7.5)"]
        BUCK["TOBSUN EA50-5V<br/>(Terminals Facing Front: + - - +)"]
    end

    FB1_V1 -->|"12V IN+ / IN- (18 AWG)"| BUCK

    subgraph FB2["Right Fuse Block — 5V (OONO D-1384, X = +56.5, Y = 92.0)"]
        FB2_IN["DC INPUT<br/>(V+ / V- Facing Front)"]
        FB2_V1["Ch 1 (V1 / V-) — 2A Fuse"]
        FB2_V2["Ch 2 (V2 / V-) — 1A Fuse"]
        FB2_SP["Ch 3–6 (V3..V6) — Spare 5V"]
        FB2_IN --> FB2_V1 & FB2_V2 & FB2_SP
    end

    BUCK -->|"5V OUT+ / OUT- (16–18 AWG)"| FB2_IN

    FB1_V2 --> ODROID["ODROID-N2+ (12V, DC5521)"]
    FB1_V3 --> NETGEAR["Netgear GS308 (12V, DC5521)"]
    FB1_V4 --> FANS["Cooling Fans (12V PWM)"]

    FB2_V1 --> HUE["Philips Hue Bridge (5V, DC5525)"]
    FB2_V2 --> LUTRON["Lutron Caséta Hub (5V, Micro-USB)"]
```

---

## Physical Routing & Terminal Layout

1. **Both OONO D-1384 Fuse Blocks (`Y = 92.0 mm`):**
   - Oriented vertically and parallel to each other: **`DC INPUT` (`V+, V+, V-, V-` M3 screw terminals, `7.62 mm` pitch)** faces the **front faceplate (`-Y`)**, the **6 ATC/ATO blade fuses** sit on the **left (`-X`)**, and the **12 output M2.5 screw terminals (`V1, V- .. V6, V-`, `5.0 mm` pitch)** exit to the **right (`+X`)**.
2. **TOBSUN EA50-5V Buck Converter (`X = -7.5 mm, Y = 36.0..88.9 mm`):**
   - Mounted with its 4 screw terminals facing the **front faceplate (`-Y`)** (`left-to-right` viewing from front/top: `12V IN+`, `12V IN-`, `5V OUT-`, `5V OUT+`).
   - Connect **Fuse Block 1 `V1` (`+12V`) & `V-` (`GND`)** (the frontmost output pair on the left fuse block) down to **TOBSUN `IN+` & `IN-`**.
   - Connect **TOBSUN `OUT+` (`+5V`) & `OUT-` (`GND`)** right into **Fuse Block 2 `DC INPUT` (`V+` & `V-`)**.
3. **Device Pigtails & Shifted Rear Bulkhead Exits:**
   - **12V Pigtails (`V2/V- .. V6/V-`)** protrude into the `23.0 mm` corridor to the right of Fuse Block 1 (`X = -55.6..-32.6 mm`), strap down along the `X = -44.0 mm` floor zip-tie anchors, and exit through the shifted left rear U-slots (`X = -63.5, -46.0, -28.5 mm`).
   - **5V Pigtails (`V1/V- .. V6/V-`)** protrude into the `24.6 mm` corridor between Fuse Block 2 and the right wall (`X = +80.4..+105.0 mm`), strap down along the `X = +93.0 mm` floor zip-tie anchors, and exit through the shifted right rear U-slots (`X = +60.0, +77.5, +95.0 mm`).

---

## Recommended Wire Gauges & Terminations

| Segment | Recommended Gauge | Insulation / Color | Recommended Terminations |
| :--- | :---: | :--- | :--- |
| **12V Main Feed** (`XT60` → `KCD1-5 Switch` → `Fuse Block 1 DC INPUT`) | **16 AWG** (or **14 AWG** if using a 10A brick) | Stranded copper silicone or UL 1015 (Red = `+12V`, Black = `GND`) | **`4.8 × 0.8 mm` (`#187`) insulated female spades** at KCD1-5 switch; **bootlace ferrules** at OONO `DC INPUT` (`26–10 AWG` rated) |
| **12V Buck Input** (`Fuse Block 1 V1/V-` → `TOBSUN IN+/IN-`) | **18 AWG** | Red = `+12V`, Black = `GND` | Bootlace ferrules at OONO `V1/V-` (`26–12 AWG` rated) and TOBSUN screw terminals |
| **5V Buck Output** (`TOBSUN OUT+/OUT-` → `Fuse Block 2 DC INPUT`) | **16 AWG** or **18 AWG** | Red/Yellow = `+5V`, Black = `GND` | Bootlace ferrules at TOBSUN and OONO `DC INPUT` terminals |
| **12V ODROID-N2+ Lead (`V2/V-`)** | **18 AWG** | Red = `+12V`, Black = `GND` | Bootlace ferrules at OONO terminals; `5.5 × 2.1 mm` male plug (`Center +`) |
| **12V Netgear (`V3/V-`) & 5V Hue (`V1/V-`)** | **20 AWG** | Red/Yellow = `+`, Black = `GND` | Bootlace ferrules at OONO terminals; `DC5521` (Netgear) / `DC5525` (Hue) |
| **12V Fans (`V4/V-`) & 5V Lutron (`V2/V-`)** | **22 AWG** | Red/Yellow = `+`, Black = `GND` | Bootlace ferrules at OONO terminals; PWM fan header / Micro-USB pigtail |

---

## Pre-Power Assembly & Verification Checklist

1. **XT60 Polarity Verification:** Confirm with a multimeter before connecting to Fuse Block 1 that the XT60 flat side (`+` / Red lead) carries `+12V` and the beveled/chamfered side (`-` / Black lead) carries `0V (GND)`.
2. **Switch Placement:** Wire the KCD1-5 Master Switch on the `+12V` positive leg between the XT60 input and Fuse Block 1 `DC INPUT V+` so flipping it OFF de-energizes both the 12V and 5V fuse blocks.
3. **TOBSUN Terminal Order Check:** With TOBSUN terminals pointing toward the front faceplate, double-check the molded silkscreen (`+  -  -  +` left-to-right: `12V/24V +`, `12V/24V -`, `5V -`, `5V +`) before tightening screws.
4. **Label Every Output Plug:** Clearly label every rear pigtail near the device connector (`12V - ODROID`, `12V - NETGEAR`, `12V - FANS`, `5V - HUE`, `5V - LUTRON`) so a 12V plug is never accidentally plugged into a 5V bridge.
5. **No-Load Voltage & Polarity Test:** Populate the ATC fuses, power on with all devices disconnected, confirm no red blown-fuse LEDs illuminate, and verify with a multimeter:
   - **Fuse Block 1 active outputs (`V2..V4` to `V-`):** `~12.0V DC`
   - **Fuse Block 2 active outputs (`V1..V2` to `V-`):** `~5.0V DC`
   - **Each output connector:** Correct voltage and polarity (`Center +` for barrel plugs, `Pin 1 +5V` for Micro-USB) matching its label.

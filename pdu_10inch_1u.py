"""
10-Inch 1U Rack Low-Voltage DC Power Distribution Unit (PDU) Cage & Faceplate (v5 Dual OONO + ZFC39 Fan Controller)
Designed in build123d for Bambu Lab X1C (PETG, support-free flat bed orientation)

Coordinate System:
  X: Width  (-127.0 mm Left to +127.0 mm Right; 254.0 mm = 10" standard)
  Y: Depth  (0.0 mm Front Faceplate to +170.0 mm Rear Bulkhead)
  Z: Height (0.0 mm Tray Floor Bottom to +44.45 mm 1U Top)

Supported Internal Hardware (v5 12V/5V DC-Only Architecture + Integrated PWM Fan Controller):
  1. Front-Left 12V DC Input (Amass XT60E-M / XT60E1-M Flush Panel Mount, 27.10 x 8.10 mm flange):
     - Rear-mounted at X = -75.0 mm (mates with PSU XT60 Female plug / XT-005 DC 5.5x2.1 -> XT60 adapter)
     - 15.85 x 8.45 mm rounded-rectangle shroud cutout + 2x Ø2.95 mm M2.5 screw through-holes at 20.50 mm pitch (uses integrated captive M2.5 hex nuts; zero heat-set inserts)
     - 1.0 mm deep 45-deg self-supporting rear flange pocket thins faceplate locally to 3.0 mm so the 3.00 mm XT60 shroud nose sits flush at Y = 0.0 mm
  2. Front-Center-Left 12V DC Master Power Switch (KCD1-5 20mm Round Snap-In Rocker):
     - Positioned at X = -42.0 mm (shifted 19.0 mm left into the open X in [-55.6, -32.625] corridor between Left 12V Fuse Block and TOBSUN Buck Converter so rear spade cables miss the buck converter)
     - Cutout: 20.3 mm bore + left (-X) anti-rotation keyway notch (2.5 mm wide, 10.9 mm radial reach for 2.1 mm tab; hidden under 23.0 mm bezel, orients 'I' ON at top / 'O' OFF at bottom)
     - Rear Snap-Clip Relief: 45-deg self-supporting conical counterbore (24.0 mm dia at Y = 2.2 mm -> 27.6 mm at Y = 4.0 mm) thinning faceplate locally to 2.2 mm so KCD1-5 spring clips latch positively
  3. Left 12V Fuse Block (OONO / CZH-LABS D-1384 VER: 1.0 — 6-Position ATC/ATO Blade Fuse Module):
     - Footprint: 47.8 mm (W along X) x 93.5 mm (body L along Y; 99.5 mm M3 slot pitch; 105.2 mm overall tab L) x 37.5 mm (H with fuses)
     - Oriented vertically along Y: DC INPUT (V+, V+, V-, V-) facing Front (-Y), 6x ATC fuses on Left (-X), 12x output terminals (V1/V-..V6/V-) facing Right (+X)
     - Tucked close to left tray wall at X = -79.5 mm (X in [-103.4, -55.6], 1.6 mm from left inner wall) and Y = 92.0 mm to maximize wire exit room on its right (+X)
     - Mounting: 1.0 mm coplanar endcap support pads (Z_top = 4.5 mm -> max height 42.0 mm < 44.45 mm 1U) + 2x M3 heat-set inserts at 99.5 mm Y-pitch + 4-side square alignment stops
  4. Center-Front 12V-to-5V Buck Converter (TOBSUN EA50-5V):
     - Body: 50.25 mm (W along X; 56.5 mm ear hole X-pitch) x 52.9 mm (L along Y) x 20.0 mm (H)
     - Centered at X = -7.5 mm, front terminal face at Y = 36.0 mm (Y in [36.0, 88.9]) with all 4 screw terminals (12V IN+/IN-, 5V OUT-/OUT+) pointing towards the front faceplate (-Y)
     - Mounting: 2.0 mm proud M3 heat-set insert bosses at X = -35.75 & +20.75 mm, Y = 69.9 mm + front leveling pads + rear alignment backstops
  5. Right 5V Fuse Block (OONO / CZH-LABS D-1384 VER: 1.0 — 6-Position ATC/ATO Blade Fuse Module):
     - Parallel and identical vertical orientation to Left Fuse Block: DC INPUT facing Front (-Y), 6x ATC fuses on Left (-X), 12x output terminals (V1/V-..V6/V-) facing Right (+X)
     - Placed at X = +56.5 mm (X in [+32.6, +80.4]), Y = 92.0 mm, leaving a dedicated 24.6 mm wiring corridor on its right (X in [+80.4, +105.0]) for protruding 5V output leads
  6. Center-Rear 3-Channel PWM Fan Controller (ZHIYU ZFC39 V1.2, 50.0 x 43.0 mm PCB):
     - Placed at X = -1.0 mm (X in [-26.0, +24.0]), Y = 123.5 mm (Y in [102.0, 145.0]) behind the TOBSUN buck converter and between the 12V and 5V fuse blocks
     - Oriented 180 deg so -12V+ screw terminal faces Left (-X) directly toward Left 12V Fuse Block, and 3x 4-pin PWM fan headers (FAN1..FAN3) face Rear (+Y)
     - Mounting: 4x 5.0 mm tall tapered standoffs (44.0 x 37.0 mm pitch, Z_top = 8.5 mm) with stepped Voron/CNC-Kitchen M3 heat-set threaded insert bores
  7. Rear-Bulkhead Speaker / Active Buzzer Mount (Ø12.0 x 9.5 mm TMB12A12):
     - Centered on the rear bulkhead at X = +15.75 mm (exact midpoint between 12V rear cutouts [-63.5..-28.5] and 5V rear cutouts [+60.0..+95.0]), Z = 13.5 mm
     - Exterior 3-slot acoustic grill + Ø11.6 mm bezel recess on rear face; interior snug U-cradle with compliant grip ribs & rear axial preload fingers
     - Flanked by 2x M3 heat-set threaded insert bosses (22.0 mm X-pitch, Z_top = 18.0 mm) + companion printable M3 bolt-down speaker retainer clamp (`pdu_buzzer_clamp.stl`)
  8. Rear Bulkhead Cable Exit Slots & Strain-Relief Loops (Shifted Right to Align with +X Wire Corridors):
     - Left 12V / Fan / NTC Group (3x U-slots): X = -63.5, -46.0, -28.5 mm (shifted +16.5 mm right)
     - Right 5V Group (3x U-slots): X = +60.0, +77.5, +95.0 mm (shifted +15.0 mm right)
"""

import re
import tempfile
import zipfile
from pathlib import Path
from build123d import *

# ==============================================================================
# 1. PARAMETERS & DIMENSIONS (mm)
# ==============================================================================

# 10" 1U Rack Faceplate Standard
FACEPLATE_W = 254.0          # 10.00 inches
FACEPLATE_H = 44.45          # 1U standard height (1.75 inches)
FACEPLATE_T = 4.0            # Front panel thickness (mm)
FACEPLATE_FILLET = 5.5       # Outer corner fillet radius

# M6 Rack Mounting Slots (4x Horizontal Stadium Slots)
MOUNT_X_PITCH = 236.5        # 10" standard mounting hole center-to-center (X = +-118.25)
MOUNT_Z_PITCH = 31.75        # 1U standard vertical hole spacing (Z = 22.225 +- 15.875)
MOUNT_SLOT_W = 10.0          # Stadium slot overall width
MOUNT_SLOT_H = 6.8           # Stadium slot height for M6 screw clearance

# Cage / Tray Envelope
CAGE_OUTER_W = 216.0         # X in [-108.0, +108.0], clears 222.25 mm rack rails & M6 slots
CAGE_DEPTH = 170.0           # Total depth from Y = 0 (front face) to Y = 170.0 (rear face)
WALL_T = 3.0                 # Side & rear wall thickness (inner X in [-105.0, +105.0] = 210.0 mm)
FLOOR_T = 3.5                # Floor thickness (Z in [0.0, 3.5])
SIDE_WALL_H = 30.0           # Side wall height (Z in [0.0, 30.0])
REAR_WALL_H = 28.0           # Rear bulkhead height (Z in [0.0, 28.0])

# M3 Heat-Set Threaded Insert Parameters (Standard + Stepped CNC-Kitchen/Voron Profile)
M3_INSERT_ID = 4.2           # Melt bore diameter for standard M3 heat-set insert
M3_INSERT_ENTRY_DIA = 4.55   # Self-centering top lead-in step diameter
M3_INSERT_ENTRY_DEPTH = 0.55 # Lead-in step depth
M3_INSERT_RELIEF_DIA = 3.4   # Bottom relief diameter for displaced plastic & M3 screw tip
M3_BOSS_OD = 9.5             # Outer diameter of standard mounting standoff boss
BUCK_BOSS_H = 2.0            # Standoff height above floor for Buck Converter (Z_top = 5.5 mm)
FUSE_BOSS_H = 1.0            # Low-profile coplanar plinth for 37.5 mm tall OONO D-1384 blocks (Z_top = 4.5 + 37.5 = 42.0 < 44.45 mm)

# Component 1: 12V DC Input — Amass XT60E-M (XT60E1-M) Flush Panel Mount (Front-Left, Rear-Mounted)
# Mates with PSU XT60 Female plug (e.g. XT-005 DC 5.5x2.1 -> XT60 adapter); uses integrated captive M2.5 nuts (no heat-set inserts).
XT60_X = -75.0               # Center X on faceplate (27.10 mm flange spans X in [-88.55, -61.45])
XT60_Z = FACEPLATE_H / 2.0   # Center Z (22.225 mm; 8.10 mm flange spans Z in [18.175, 26.275])
XT60_NOSE_CUT_W = 15.85      # 15.50 mm shroud nose width + 0.35 mm FDM clearance (reversible polarity fit)
XT60_NOSE_CUT_H = 8.45       # 8.10 mm shroud nose height + 0.35 mm FDM clearance
XT60_NOSE_CUT_FILLET = 0.80  # Corner fillet radius for shroud nose through-cutout
XT60_MOUNT_PITCH = 20.50     # 20.50 +- 0.20 mm center-to-center M2.5 screw pitch (integrated hex nuts)
XT60_SCREW_DIA = 2.95        # ISO 273 M2.5 normal clearance through-hole (2.9 mm + 0.05 mm vertical FDM wall allowance)
XT60_FLANGE_W = 27.10        # Amass XT60E-M mounting flange overall width
XT60_FLANGE_H = 8.10         # Amass XT60E-M mounting flange height (4-R1.50 corners)
XT60_POCKET_CLEAR = 0.35     # Per-side XZ FDM clearance around rear flange seating face (27.80 x 8.80 mm)
XT60_POCKET_FILLET = 1.60    # Corner radius for rear flange pocket (clears 4-R1.50 flange corners)
XT60_PANEL_T = 3.0           # Local clamping thickness (1.0 mm rear pocket so 3.00 mm shroud nose sits flush at Y = 0)

# Component 2: Front-Panel 12V DC Master Power Switch — KCD1-5 20mm Round Rocker (Front-Center-Left)
# Shifted 19.0 mm left (from -23.0 to -42.0 mm) into the open corridor [-55.6, -32.625] so rear wires clear TOBSUN buck converter.
SWITCH_X = -42.0             # Center X on faceplate (9.375 mm left of TOBSUN left edge at X = -32.625)
SWITCH_Z = FACEPLATE_H / 2.0 # Center Z (22.225 mm)
SWITCH_SHAPE = "round"       # "round" (KCD1-5 20 mm snap-in rocker) or "rect" (snap-in rectangular)
SWITCH_CUT_DIA = 20.3        # 20.0 mm body + 0.3 mm FDM clearance (covered by 23.0 mm front bezel)
SWITCH_KEY_W = 2.5           # 2.1 mm anti-rotation tab width + 0.4 mm FDM clearance
SWITCH_KEY_R = 10.9          # Radial reach from center (10.5 mm tab reach + 0.4 mm clearance; < 11.5 mm bezel radius)
SWITCH_KEY_ANGLE = 180.0     # 180 deg (-X Left) places 'I' (ON) at Top (+Z) and 'O' (OFF) at Bottom (-Z)
SWITCH_PANEL_T = 2.2         # Local clamping wall thickness (KCD1-5 clips require <= 3.0 mm panel to latch)
SWITCH_CBORE_DIA = 24.0      # Rear counterbore inner dia at Y = 2.2 mm for 5.2 mm top/bottom snap-clip expansion
SWITCH_CUT_W = 19.2          # Used when SWITCH_SHAPE == "rect"
SWITCH_CUT_H = 13.0          # Used when SWITCH_SHAPE == "rect"
SWITCH_CUT_FILLET = 0.8      # Corner radius when SWITCH_SHAPE == "rect"

# Components 3 & 5: 2x OONO D-1384 VER: 1.0 6-Position ATC/ATO Fuse Blocks (12V Left & 5V Right)
# Both oriented identically along Y: DC INPUT facing Front (-Y), 6x fuses on Left (-X), 12x outputs facing Right (+X)
OONO_W = 47.8                # Carrier width along X across front/rear molded endcaps
OONO_BODY_L = 93.5           # Carrier body length along Y (outer endcap face to outer endcap face)
OONO_HOLE_PITCH = 99.5       # Center-to-center M3 mounting slot pitch along Y (+-49.75 mm)
OONO_TOTAL_L = 105.2         # Overall length including front/rear mounting ears (+-52.60 mm)
OONO_SLOT_W = 3.4            # Mounting tab slot width (fits M3 hardware cleanly)
OONO_H = 37.5                # Overall height including installed ATC blade fuses
OONO_ENDCAP_L = 10.5         # Y-depth of coplanar endcap support bar under each molded endcap
OONO_CLEAR = 0.40            # Per-side XY FDM clearance around 47.8 x 93.5 mm endcaps

FUSE1_X = -79.5              # Left 12V Block: spans X in [-103.4, -55.6] (1.6 mm from -105.0 left wall)
FUSE2_X = 56.5               # Right 5V Block: spans X in [+32.6, +80.4] (24.6 mm wire exit corridor on right before +105.0 right wall)
FUSE_Y = 92.0                # Parallel central depth: body Y in [45.25, 138.75], M3 holes at Y = 42.25 & 141.75, tabs in [39.4, 144.6]

# Component 4: 12V-to-5V Buck Converter (TOBSUN EA50-5V, Center-Front with Terminals Facing Front -Y)
BUCK_BODY_X = 50.25          # Body width along X (excluding left/right mounting ears)
BUCK_BODY_Y = 52.9           # Depth along Y (from front terminal face to flat rear back edge)
BUCK_H = 20.0                # Height
BUCK_MOUNT_PITCH = 56.5      # Center-to-center X distance between left & right mounting ears (+-28.25 mm)
BUCK_HOLE_FROM_BACK = 19.0   # Y distance forward from rear (+Y) back edge to mounting ear hole line
BUCK_X = -7.5                # Body spans X in [-32.625, +17.625]; ear holes at X = -35.75 & +20.75
BUCK_FRONT_Y = 36.0          # Front screw terminal face at Y = 36.0 (clears KCD1-5 spades; open front wiring corridor)
BUCK_BACK_Y = BUCK_FRONT_Y + BUCK_BODY_Y          # 88.90 mm
BUCK_CENTER_Y = BUCK_FRONT_Y + BUCK_BODY_Y / 2.0  # 62.45 mm
BUCK_HOLE_Y = BUCK_BACK_Y - BUCK_HOLE_FROM_BACK   # 69.90 mm

# Component 6: ZHIYU ZFC39 V1.2 3-Channel PWM Fan Controller (Center-Rear behind Buck Converter)
# Oriented 180 deg so -12V+ screw terminal faces Left (-X) toward 12V Fuse Block, and FAN1..FAN3 face Rear (+Y)
ZFC_PCB_W = 50.0             # PCB width along X
ZFC_PCB_D = 43.0             # PCB depth along Y
ZFC_HOLE_DX = 44.0           # 4x M3 corner hole X spacing (+-22.0 mm)
ZFC_HOLE_DY = 37.0           # 4x M3 corner hole Y spacing (+-18.5 mm)
ZFC_STANDOFF_H = 5.0         # Clears bottom through-hole leads & fits 6.2 mm deep stepped M3 insert bore (Z_top = 8.5 mm)
ZFC_STANDOFF_TOP_OD = 8.0    # Ø8.0 mm top face (1.9 mm wall around Ø4.2 mm insert)
ZFC_STANDOFF_BASE_OD = 9.6   # Tapered Ø9.6 mm base for maximum shear strength
ZFC_X = -1.0                 # PCB spans X in [-26.0, +24.0]; standoffs at X = -23.0 & +21.0
ZFC_Y = 123.5                # PCB spans Y in [102.0, 145.0]; standoffs at Y = 105.0 & 142.0

# Component 7: Rear-Bulkhead Speaker / Active Buzzer Mount (Ø12.0 x 9.5 mm TMB12A12 + 2x M3 Heat-Set Bosses)
REAR_PORT_PITCH = 17.5       # Center-to-center spacing within each 3-slot group
REAR_LEFT_CENTER_X = -46.0   # Shifted +16.5 mm right -> slots at [-63.5, -46.0, -28.5]
REAR_RIGHT_CENTER_X = 77.5   # Shifted +15.0 mm right -> slots at [+60.0, +77.5, +95.0]

BUZZER_DIA = 12.0
BUZZER_LEN = 9.5
BUZZER_X = 0.5 * ((REAR_LEFT_CENTER_X + REAR_PORT_PITCH) + (REAR_RIGHT_CENTER_X - REAR_PORT_PITCH))  # +15.75 mm (exact center!)
BUZZER_CZ = 13.5             # Cylinder Z in [7.5, 19.5], well below 28.0 mm rear bulkhead top
BUZZER_CRADLE_CLEAR_R = 6.12 # Ø12.24 mm base pocket with 2x 0.20 mm compliant side grip ribs -> Ø11.84 mm snug fit
BUZZER_BOSS_PITCH = 22.0     # 2x M3 heat-set insert bosses at BUZZER_X +- 11.0 mm (+4.75 & +26.75 mm)
BUZZER_BOSS_OD = 8.8         # Solid Ø8.8 mm boss columns flanking the speaker cradle
BUZZER_BOSS_Z_TOP = 18.0     # Top of M3 retainer bosses (1.5 mm below Ø12.0 speaker top at Z = 19.5 mm)


# ==============================================================================
# 2. HELPER PRIMITIVES
# ==============================================================================

def make_stepped_m3_insert_cutter(x: float, y: float, z_top: float, total_depth: float, melt_depth: float) -> Part:
    """Stepped CNC-Kitchen / Voron-style M3 heat-set threaded insert bore opening downward from z_top."""
    r_entry = M3_INSERT_ENTRY_DIA / 2.0
    r_bore = M3_INSERT_ID / 2.0
    r_relief = M3_INSERT_RELIEF_DIA / 2.0
    z1 = z_top - M3_INSERT_ENTRY_DEPTH
    z2 = z1 - melt_depth
    z_bot = z_top - total_depth
    eps = 0.4

    with BuildPart() as p:
        with BuildSketch(Plane.XZ):
            with BuildLine():
                Line((0.0, z_bot), (r_relief, z_bot))
                Line((r_relief, z_bot), (r_relief, z2 - 0.3))
                Line((r_relief, z2 - 0.3), (r_bore, z2))
                Line((r_bore, z2), (r_bore, z1))
                Line((r_bore, z1), (r_entry, z_top))
                Line((r_entry, z_top), (r_entry + 0.3, z_top + eps))
                Line((r_entry + 0.3, z_top + eps), (0.0, z_top + eps))
                Line((0.0, z_top + eps), (0.0, z_bot))
            make_face()
        revolve(axis=Axis.Z)
    return Pos(x, y, 0.0) * p.part


# ==============================================================================
# 3. BUILD PDU CHASSIS GEOMETRY
# ==============================================================================

def build_pdu() -> Part:
    with BuildPart() as pdu:
        # ----------------------------------------------------------------------
        # A. FRONT FACEPLATE (Y in [0.0, 4.0])
        # ----------------------------------------------------------------------
        with BuildSketch(Plane.XZ) as fp_sk:
            Rectangle(FACEPLATE_W, FACEPLATE_H, align=(Align.CENTER, Align.MIN))
            fillet(fp_sk.vertices(), radius=FACEPLATE_FILLET)

            # 4x M6 Rack Mounting Slots
            for sx in (-MOUNT_X_PITCH / 2.0, MOUNT_X_PITCH / 2.0):
                for sz in (FACEPLATE_H / 2.0 - MOUNT_Z_PITCH / 2.0, FACEPLATE_H / 2.0 + MOUNT_Z_PITCH / 2.0):
                    with Locations((sx, sz)):
                        SlotOverall(MOUNT_SLOT_W, MOUNT_SLOT_H, mode=Mode.SUBTRACT)

        extrude(amount=-FACEPLATE_T)  # Plane.XZ normal is -Y, so -FACEPLATE_T extrudes into +Y [0, +4.0]

        # Cut the XT60E-M flush-mount nose & 2x M2.5 screw pass-throughs + Master Switch cutout cleanly through faceplate
        with BuildSketch(Plane.XZ.offset(0.1)):
            with Locations((XT60_X, XT60_Z)):
                RectangleRounded(XT60_NOSE_CUT_W, XT60_NOSE_CUT_H, XT60_NOSE_CUT_FILLET)
            for dx in (-XT60_MOUNT_PITCH / 2.0, XT60_MOUNT_PITCH / 2.0):
                with Locations((XT60_X + dx, XT60_Z)):
                    Circle(XT60_SCREW_DIA / 2.0)
            with Locations((SWITCH_X, SWITCH_Z)):
                if SWITCH_SHAPE == "round":
                    Circle(SWITCH_CUT_DIA / 2.0)
                    # Anti-rotation keyway slot (180 deg = -X Left -> 'I' ON at Top, 'O' OFF at Bottom)
                    with Locations(Rotation(0, 0, SWITCH_KEY_ANGLE)):
                        Rectangle(SWITCH_KEY_R, SWITCH_KEY_W, align=(Align.MIN, Align.CENTER))
                else:
                    RectangleRounded(SWITCH_CUT_W, SWITCH_CUT_H, SWITCH_CUT_FILLET)
        extrude(amount=-(FACEPLATE_T + 0.6), mode=Mode.SUBTRACT)

        # Rear 45-deg self-supporting flange pocket (Y in [3.0, 4.0]) so XT60E-M 3.00 mm nose sits flush at Y = 0.0
        if XT60_PANEL_T < FACEPLATE_T:
            xt60_pocket_depth = (FACEPLATE_T + 0.1) - XT60_PANEL_T
            xt60_pw = XT60_FLANGE_W + 2.0 * XT60_POCKET_CLEAR
            xt60_ph = XT60_FLANGE_H + 2.0 * XT60_POCKET_CLEAR
            with BuildSketch(Plane.XZ.offset(-XT60_PANEL_T)):
                with Locations((XT60_X, XT60_Z)):
                    RectangleRounded(xt60_pw, xt60_ph, XT60_POCKET_FILLET)
            with BuildSketch(Plane.XZ.offset(-(FACEPLATE_T + 0.1))):
                with Locations((XT60_X, XT60_Z)):
                    RectangleRounded(
                        xt60_pw + 2.0 * xt60_pocket_depth,
                        xt60_ph + 2.0 * xt60_pocket_depth,
                        XT60_POCKET_FILLET + xt60_pocket_depth,
                    )
            loft(mode=Mode.SUBTRACT)

        # Rear 45-deg conical snap-clip relief counterbore so KCD1-5 clips latch onto a 2.2 mm wall
        if SWITCH_SHAPE == "round" and SWITCH_PANEL_T < FACEPLATE_T:
            cbore_depth = (FACEPLATE_T + 0.1) - SWITCH_PANEL_T
            with BuildSketch(Plane.XZ.offset(-SWITCH_PANEL_T)):
                with Locations((SWITCH_X, SWITCH_Z)):
                    Circle(SWITCH_CBORE_DIA / 2.0)
            with BuildSketch(Plane.XZ.offset(-(FACEPLATE_T + 0.1))):
                with Locations((SWITCH_X, SWITCH_Z)):
                    Circle(SWITCH_CBORE_DIA / 2.0 + cbore_depth)
            loft(mode=Mode.SUBTRACT)

        # ----------------------------------------------------------------------
        # B. CAGE FLOOR & PERIMETER WALLS (X in [-108, +108], Y in [4.0, 170.0])
        # ----------------------------------------------------------------------
        # Floor plate (Z in [0.0, FLOOR_T])
        with BuildSketch(Plane.XY):
            with Locations((0.0, FACEPLATE_T)):
                Rectangle(CAGE_OUTER_W, CAGE_DEPTH - FACEPLATE_T, align=(Align.CENTER, Align.MIN))
        extrude(amount=FLOOR_T)

        # Left & Right Side Walls (X = +-106.5 center, Y in [4.0, 170.0], Z in [0.0, SIDE_WALL_H])
        for side_x in (-CAGE_OUTER_W / 2.0 + WALL_T / 2.0, CAGE_OUTER_W / 2.0 - WALL_T / 2.0):
            with BuildSketch(Plane.XY):
                with Locations((side_x, FACEPLATE_T)):
                    Rectangle(WALL_T, CAGE_DEPTH - FACEPLATE_T, align=(Align.CENTER, Align.MIN))
            extrude(amount=SIDE_WALL_H)

        # Front-to-Side-Wall Full-Height Buttress Pillars at Y in [4.0, 18.0] (Z in [30.0, 44.45])
        for side_x in (-CAGE_OUTER_W / 2.0 + WALL_T / 2.0, CAGE_OUTER_W / 2.0 - WALL_T / 2.0):
            with BuildSketch(Plane.YZ.offset(side_x - WALL_T / 2.0)):
                Polygon(
                    (FACEPLATE_T, SIDE_WALL_H),
                    (FACEPLATE_T, FACEPLATE_H),
                    (FACEPLATE_T + 14.0, SIDE_WALL_H),
                    align=None,
                )
            extrude(amount=WALL_T)

        # Lateral Wing Gussets tying the 254 mm faceplate ears (behind X in [108, 112.5]) to the cage walls
        for sign in (-1.0, 1.0):
            for gz in (0.0, FACEPLATE_H - WALL_T):
                with BuildSketch(Plane.XY.offset(gz)):
                    Polygon(
                        (sign * (CAGE_OUTER_W / 2.0), FACEPLATE_T),
                        (sign * (CAGE_OUTER_W / 2.0 + 4.5), FACEPLATE_T),
                        (sign * (CAGE_OUTER_W / 2.0), FACEPLATE_T + 9.0),
                        align=None,
                    )
                extrude(amount=WALL_T)

        # Rear Bulkhead Wall (Y in [167.0, 170.0], Z in [0.0, REAR_WALL_H])
        with BuildSketch(Plane.XY):
            with Locations((0.0, CAGE_DEPTH - WALL_T)):
                Rectangle(CAGE_OUTER_W, WALL_T, align=(Align.CENTER, Align.MIN))
        extrude(amount=REAR_WALL_H)

        # ----------------------------------------------------------------------
        # C. COMPONENT MOUNTING BOSSES & COPLANAR PLINTHS (M3 Heat-Set Inserts)
        # ----------------------------------------------------------------------
        # 1. TOBSUN EA50-5V Buck Converter (2.0 mm proud bosses, Z_top = 5.5 mm, terminals facing Front -Y)
        buck_boss_coords = [
            (BUCK_X - BUCK_MOUNT_PITCH / 2.0, BUCK_HOLE_Y),
            (BUCK_X + BUCK_MOUNT_PITCH / 2.0, BUCK_HOLE_Y),
        ]
        buck_support_pads = [
            (BUCK_X - BUCK_BODY_X / 2.0 + 5.5, BUCK_FRONT_Y + 6.0),
            (BUCK_X + BUCK_BODY_X / 2.0 - 5.5, BUCK_FRONT_Y + 6.0),
        ]

        with BuildSketch(Plane.XY.offset(FLOOR_T)):
            for bx, by in buck_boss_coords:
                with Locations((bx, by)):
                    Circle(M3_BOSS_OD / 2.0)
            for px, py in buck_support_pads:
                with Locations((px, py)):
                    Circle(4.0)
        extrude(amount=BUCK_BOSS_H)

        # 2. Dual OONO D-1384 Fuse Blocks (1.0 mm proud coplanar endcap support bars + M3 ear bosses, Z_top = 4.5 mm)
        fuse_boss_coords = [
            (FUSE1_X, FUSE_Y - OONO_HOLE_PITCH / 2.0),
            (FUSE1_X, FUSE_Y + OONO_HOLE_PITCH / 2.0),
            (FUSE2_X, FUSE_Y - OONO_HOLE_PITCH / 2.0),
            (FUSE2_X, FUSE_Y + OONO_HOLE_PITCH / 2.0),
        ]

        with BuildSketch(Plane.XY.offset(FLOOR_T)):
            for fx in (FUSE1_X, FUSE2_X):
                for sign_y in (-1.0, 1.0):
                    endcap_cy = FUSE_Y + sign_y * (OONO_BODY_L / 2.0 - OONO_ENDCAP_L / 2.0)
                    hole_y = FUSE_Y + sign_y * (OONO_HOLE_PITCH / 2.0)
                    with Locations((fx, endcap_cy)):
                        RectangleRounded(OONO_W + 2.0 * OONO_CLEAR, OONO_ENDCAP_L, 2.0)
                    with Locations((fx, (endcap_cy + hole_y) / 2.0)):
                        Rectangle(M3_BOSS_OD, abs(hole_y - endcap_cy))
                    with Locations((fx, hole_y)):
                        Circle(M3_BOSS_OD / 2.0)
        extrude(amount=FUSE_BOSS_H)

        # 3. ZFC39 V1.2 Fan Controller 4x Tapered M3 Heat-Set Standoffs (Z_top = 8.5 mm, 44.0 x 37.0 mm pitch)
        zfc_standoff_coords = [
            (ZFC_X - ZFC_HOLE_DX / 2.0, ZFC_Y - ZFC_HOLE_DY / 2.0),
            (ZFC_X + ZFC_HOLE_DX / 2.0, ZFC_Y - ZFC_HOLE_DY / 2.0),
            (ZFC_X - ZFC_HOLE_DX / 2.0, ZFC_Y + ZFC_HOLE_DY / 2.0),
            (ZFC_X + ZFC_HOLE_DX / 2.0, ZFC_Y + ZFC_HOLE_DY / 2.0),
        ]
        zfc_top_z = FLOOR_T + ZFC_STANDOFF_H  # 8.5 mm

        for sx, sy in zfc_standoff_coords:
            with BuildSketch(Plane.XY.offset(FLOOR_T - 0.2)):
                with Locations((sx, sy)):
                    Circle(ZFC_STANDOFF_BASE_OD / 2.0)
            with BuildSketch(Plane.XY.offset(zfc_top_z)):
                with Locations((sx, sy)):
                    Circle(ZFC_STANDOFF_TOP_OD / 2.0)
            loft()

        # Cut M3 heat-set insert blind bores into TOBSUN bosses (with self-centering top chamfer)
        for bx, by in buck_boss_coords:
            add(make_stepped_m3_insert_cutter(bx, by, FLOOR_T + BUCK_BOSS_H, total_depth=4.3, melt_depth=3.3), mode=Mode.SUBTRACT)

        # Cut M3 heat-set insert blind bores into OONO fuse block bosses (with self-centering top chamfer)
        for bx, by in fuse_boss_coords:
            add(make_stepped_m3_insert_cutter(bx, by, FLOOR_T + FUSE_BOSS_H, total_depth=3.5, melt_depth=2.6), mode=Mode.SUBTRACT)

        # Cut stepped M3 heat-set insert bores into the 4x ZFC39 standoffs (6.3 mm deep -> 2.2 mm solid floor below)
        for sx, sy in zfc_standoff_coords:
            add(make_stepped_m3_insert_cutter(sx, sy, zfc_top_z, total_depth=6.3, melt_depth=4.2), mode=Mode.SUBTRACT)

        # ----------------------------------------------------------------------
        # D. REAR-BULKHEAD SPEAKER / BUZZER CRADLE, ACOUSTIC GRILL & M3 BOSSES
        # ----------------------------------------------------------------------
        # Centered at X = +15.75 mm between the 12V and 5V rear cable cutouts
        inner_rear_y = CAGE_DEPTH - WALL_T            # 167.0 mm
        cradle_len = BUZZER_LEN + 0.15                # 9.65 mm pocket before rear preload fingers
        cradle_y_back = inner_rear_y - cradle_len     # 157.35 mm
        cradle_hw = 7.2                               # Central cradle body half-width
        cradle_top_z = BUZZER_CZ + 4.5                # 18.0 mm (coplanar with M3 retainer bosses)
        buzzer_boss_y = 0.5 * (cradle_y_back + inner_rear_y)  # 162.175 mm
        buzzer_boss_xs = (BUZZER_X - BUZZER_BOSS_PITCH / 2.0, BUZZER_X + BUZZER_BOSS_PITCH / 2.0)

        # 1. Extrude solid speaker cradle block + flanking M3 heat-set insert columns bonded to rear bulkhead
        with BuildSketch(Plane.XY.offset(FLOOR_T)):
            # Central cradle block bonded into rear wall
            with Locations((BUZZER_X, 0.5 * (cradle_y_back + inner_rear_y + 0.4))):
                Rectangle(BUZZER_BOSS_PITCH, inner_rear_y - cradle_y_back + 0.4)
            # Flanking Ø8.8 mm M3 boss columns + rear wall tie-in webs
            for bbx in buzzer_boss_xs:
                with Locations((bbx, buzzer_boss_y)):
                    Circle(BUZZER_BOSS_OD / 2.0)
                with Locations((bbx, 0.5 * (buzzer_boss_y + inner_rear_y + 0.4))):
                    Rectangle(BUZZER_BOSS_OD, inner_rear_y - buzzer_boss_y + 0.4)
        extrude(amount=BUZZER_BOSS_Z_TOP - FLOOR_T)

        # 2. Carve snug U-shaped Ø12.0 mm speaker saddle + top lead-in chamfer + 2x compliant side grip ribs
        r_c = BUZZER_CRADLE_CLEAR_R
        with BuildSketch(Plane.XZ.offset(-(cradle_y_back - 1.0))):
            with Locations((BUZZER_X, BUZZER_CZ)):
                Circle(r_c)
            u_h = (cradle_top_z - 0.8) - BUZZER_CZ
            with Locations((BUZZER_X, BUZZER_CZ + u_h / 2.0)):
                Rectangle(2.0 * r_c, u_h)
            Polygon(
                (BUZZER_X - r_c, cradle_top_z - 0.85),
                (BUZZER_X + r_c, cradle_top_z - 0.85),
                (BUZZER_X + r_c + 0.6, cradle_top_z + 0.5),
                (BUZZER_X - r_c - 0.6, cradle_top_z + 0.5),
                align=None,
            )
            # 2x compliant side grip ribs protruding 0.20 mm inward -> Ø11.84 mm snug interference fit
            for sign in (-1.0, 1.0):
                with Locations((BUZZER_X + sign * (r_c + 0.20), BUZZER_CZ + 0.4)):
                    Circle(0.40, mode=Mode.SUBTRACT)
        extrude(amount=-(cradle_len + 1.0), mode=Mode.SUBTRACT)

        # 3. Add twin flexible rear axial keeper fingers (1.3 mm thick) with 5.4 mm central wire slot & 0.30 mm preload nubs
        rear_wall_t = 1.3
        rear_z_top = BUZZER_CZ + 3.2  # 16.7 mm
        with BuildSketch(Plane.XY.offset(FLOOR_T)):
            with Locations((BUZZER_X, cradle_y_back - rear_wall_t / 2.0)):
                Rectangle(2.0 * cradle_hw, rear_wall_t)
                Rectangle(5.4, rear_wall_t + 1.0, mode=Mode.SUBTRACT)
        extrude(amount=rear_z_top - FLOOR_T)

        for sign in (-1.0, 1.0):
            finger_cx = BUZZER_X + sign * 4.4
            with BuildSketch(Plane.YZ.offset(finger_cx - 1.0)):
                Polygon(
                    (cradle_y_back, rear_z_top - 3.8),
                    (cradle_y_back + 0.30, rear_z_top - 1.5),
                    (cradle_y_back, rear_z_top),
                    align=None,
                )
            extrude(amount=2.0)

        # 4. Cut stepped M3 heat-set threaded insert bores into both flanking speaker retainer bosses
        for bbx in buzzer_boss_xs:
            add(make_stepped_m3_insert_cutter(bbx, buzzer_boss_y, BUZZER_BOSS_Z_TOP, total_depth=8.0, melt_depth=4.5), mode=Mode.SUBTRACT)

        # 5. Cut exterior Ø11.6 mm bezel recess + 3-slot vertical stadium acoustic grill through rear bulkhead
        with BuildSketch(Plane.XZ.offset(-(CAGE_DEPTH - 0.45))):
            with Locations((BUZZER_X, BUZZER_CZ)):
                Circle(5.8)
        extrude(amount=-1.5, mode=Mode.SUBTRACT)

        with BuildSketch(Plane.XZ.offset(-(inner_rear_y - 0.5))):
            for dx, slot_h in ((-2.8, 5.4), (0.0, 7.6), (2.8, 5.4)):
                with Locations((BUZZER_X + dx, BUZZER_CZ)):
                    SlotOverall(slot_h, 1.6, rotation=90)
        extrude(amount=-(WALL_T + 1.5), mode=Mode.SUBTRACT)

        # ----------------------------------------------------------------------
        # E. SQUARE ALIGNMENT GUIDE RIBS FOR BUCK CONVERTER & DUAL FUSE BLOCKS
        # ----------------------------------------------------------------------
        # 1. TOBSUN Buck Converter rear (+Y) backstop ribs (registers back edge at Y = 88.90 mm so terminals point straight -Y)
        with BuildSketch(Plane.XY.offset(FLOOR_T)):
            for gx in (BUCK_X - 14.0, BUCK_X + 14.0):
                with Locations((gx, BUCK_BACK_Y + 0.35 + 0.9)):
                    Rectangle(10.0, 1.8)
        extrude(amount=BUCK_BOSS_H + 1.8)

        # 2. OONO D-1384 4-Side Endcap Alignment Cradles (1.8 mm proud above Z = 4.5 mm mounting plane)
        inner_left_wall_x = -CAGE_OUTER_W / 2.0 + WALL_T  # -105.0 mm
        f1_left_gap = (FUSE1_X - OONO_W / 2.0 - OONO_CLEAR) - inner_left_wall_x

        with BuildSketch(Plane.XY.offset(FLOOR_T)):
            for sign_y in (-1.0, 1.0):
                endcap_cy = FUSE_Y + sign_y * (OONO_BODY_L / 2.0 - OONO_ENDCAP_L / 2.0)
                y_stop = FUSE_Y + sign_y * (OONO_BODY_L / 2.0 + OONO_CLEAR + 0.9)

                if f1_left_gap > 0.4:
                    with Locations((inner_left_wall_x + f1_left_gap / 2.0, endcap_cy)):
                        Rectangle(f1_left_gap, OONO_ENDCAP_L)
                with Locations((FUSE1_X + OONO_W / 2.0 + OONO_CLEAR + 0.9, endcap_cy)):
                    Rectangle(1.8, OONO_ENDCAP_L)

                for sign_x in (-1.0, 1.0):
                    with Locations((FUSE2_X + sign_x * (OONO_W / 2.0 + OONO_CLEAR + 0.9), endcap_cy)):
                        Rectangle(1.8, OONO_ENDCAP_L)

                for fx in (FUSE1_X, FUSE2_X):
                    for dx in (-15.0, 15.0):
                        with Locations((fx + dx, y_stop)):
                            Rectangle(10.0, 1.8)
        extrude(amount=FUSE_BOSS_H + 1.8)

        # ----------------------------------------------------------------------
        # F. BOTTOM FLOOR VENTILATION SLOTS & FLUSH ZIP-TIE ANCHOR BRIDGES
        # ----------------------------------------------------------------------
        # 1. Ventilation slots under TOBSUN Buck Converter, Dual OONO Fuse Blocks, & ZFC39 Fan Controller
        with BuildSketch(Plane.XY):
            # Under TOBSUN potted body
            for vy in (BUCK_CENTER_Y - 11.0, BUCK_CENTER_Y + 2.0, BUCK_CENTER_Y + 15.0):
                with Locations((BUCK_X, vy)):
                    SlotOverall(22.0, 5.5, rotation=0)
            # Under central raised channel of Left & Right OONO Fuse Blocks
            for fx in (FUSE1_X, FUSE2_X):
                for vy in (FUSE_Y - 20.0, FUSE_Y, FUSE_Y + 20.0):
                    with Locations((fx, vy)):
                        SlotOverall(24.0, 5.5, rotation=0)
            # Under ZFC39 Fan Controller PCB center
            for vy in (ZFC_Y - 11.0, ZFC_Y, ZFC_Y + 11.0):
                with Locations((ZFC_X, vy)):
                    SlotOverall(22.0, 5.0, rotation=0)
        extrude(amount=FLOOR_T, mode=Mode.SUBTRACT)

        # 2. Flush Zip-Tie Anchor Bridges for Organized Cable Management
        #    rot == 0  -> strap runs along X (clamps front-to-back Y wires)
        #    rot == 90 -> strap runs along Y (clamps left-to-right X wires)
        rear_left_xs = [
            REAR_LEFT_CENTER_X - REAR_PORT_PITCH,
            REAR_LEFT_CENTER_X,
            REAR_LEFT_CENTER_X + REAR_PORT_PITCH,
        ]
        rear_right_xs = [
            REAR_RIGHT_CENTER_X - REAR_PORT_PITCH,
            REAR_RIGHT_CENTER_X,
            REAR_RIGHT_CENTER_X + REAR_PORT_PITCH,
        ]

        ziptie_anchors = [
            # A. Front 12V Input (XT60E-M + Master Switch -> Left 12V Fuse Block DC INPUT)
            (-88.0, 24.0, 0),    # 12V+ / 0V feed into Fuse Block 1 DC INPUT (left pair)
            (-72.0, 24.0, 0),    # 12V+ / 0V feed into Fuse Block 1 DC INPUT (right pair)
            (-57.0, 20.0, 90),   # Cross-tie between XT60E-M (-75) and Master Switch (-42)

            # B. 12V Feed from Fuse Block 1 (V1/V-) -> TOBSUN Buck Converter (IN+/IN-)
            (-44.0, 52.0, 0),    # Corridor guide forward from Fuse Block 1 V1/V-
            (-18.0, 22.0, 0),    # Entry tie ahead of TOBSUN 12V IN+ / IN- terminals

            # C. 5V Feed from TOBSUN Buck Converter (OUT-/OUT+) -> Right 5V Fuse Block DC INPUT
            (4.0, 22.0, 0),      # Exit tie ahead of TOBSUN 5V OUT- / OUT+ terminals
            (28.0, 24.0, 90),    # Horizontal bridge over to Fuse Block 2
            (50.0, 26.0, 0),     # 5V+ / 5V- feed into Fuse Block 2 DC INPUT (left)
            (66.0, 26.0, 0),     # 5V+ / 5V- feed into Fuse Block 2 DC INPUT (right)

            # D. Left 12V Fuse Block Right-Side Corridor & ZFC39 -12V+ / Fan / NTC Harness
            (-44.0, 96.0, 0),
            (-44.0, 118.0, 0),
            (-44.0, 136.0, 0),
            (-10.0, 156.0, 0),   # Strain-relief anchor behind ZFC39 FAN1..3 & dangling NTC probe -> Rear Slot 3
            (rear_left_xs[0], 156.0, 0),
            (rear_left_xs[1], 156.0, 0),
            (rear_left_xs[2], 156.0, 0),

            # E. Right 5V Fuse Block Right-Side Output Corridor (X = +93.0) -> Shifted Right Rear Slots
            (93.0, 76.0, 0),
            (93.0, 98.0, 0),
            (93.0, 120.0, 0),
            (93.0, 138.0, 0),
            (rear_right_xs[0], 156.0, 0),
            (rear_right_xs[1], 156.0, 0),
            (rear_right_xs[2], 156.0, 0),
        ]

        # Cut the pair of vertical zip-tie entry/exit slots all the way through the floor
        with BuildSketch(Plane.XY):
            for zx, zy, rot in ziptie_anchors:
                with Locations((zx, zy)):
                    if rot == 0:
                        with Locations((-4.0, 0.0), (4.0, 0.0)):
                            Rectangle(2.4, 5.0)
                    else:
                        with Locations((0.0, -4.0), (0.0, 4.0)):
                            Rectangle(5.0, 2.4)
        extrude(amount=FLOOR_T, mode=Mode.SUBTRACT)

        # Cut the underside recessed channel (Z in [0.0, 1.5]) bridging between each slot pair
        with BuildSketch(Plane.XY):
            for zx, zy, rot in ziptie_anchors:
                with Locations((zx, zy)):
                    if rot == 0:
                        Rectangle(10.4, 5.0)
                    else:
                        Rectangle(5.0, 10.4)
        extrude(amount=1.5, mode=Mode.SUBTRACT)

        # ----------------------------------------------------------------------
        # G. SIDE-WALL AIRFLOW WINDOWS (Support-Free Stadium Slots, Left & Right Walls Only)
        # ----------------------------------------------------------------------
        for wall_x in (-CAGE_OUTER_W / 2.0 + WALL_T / 2.0, CAGE_OUTER_W / 2.0 - WALL_T / 2.0):
            with BuildSketch(Plane.YZ.offset(wall_x)):
                for wy in (30.0, 55.0, 80.0, 105.0, 130.0, 154.0):
                    with Locations((wy, 16.5)):
                        SlotOverall(16.0, 12.0, rotation=90)
            extrude(amount=WALL_T, both=True, mode=Mode.SUBTRACT)

        # ----------------------------------------------------------------------
        # H. REAR BULKHEAD PASS-THROUGHS & STRAIN-RELIEF LOOPS (Y in [167, 170])
        # ----------------------------------------------------------------------
        rear_port_xs = rear_left_xs + rear_right_xs

        with BuildSketch(Plane.XZ.offset(-CAGE_DEPTH)):
            for px in rear_port_xs:
                with Locations((px, 21.5)):
                    SlotOverall(15.0, 8.0, rotation=90)
                with Locations((px - 5.8, 10.0), (px + 5.8, 10.0)):
                    Rectangle(2.4, 5.0)
        extrude(amount=WALL_T + 1.0, mode=Mode.SUBTRACT)

    return pdu.part


# ==============================================================================
# 4. COMPANION M3 BOLT-DOWN SPEAKER RETAINER CLAMP (FOR OPEN-TOP TRAY)
# ==============================================================================

def build_buzzer_clamp() -> Part:
    """Optional M3 bolt-on retainer strap that locks the Ø12.0 mm speaker into its cradle via the 2x M3 heat-set inserts."""
    clamp_w = BUZZER_BOSS_PITCH + BUZZER_BOSS_OD  # 30.8 mm
    clamp_d = 8.4                                  # Along Y
    boss_z = BUZZER_BOSS_Z_TOP                     # 18.0 mm
    top_z = BUZZER_CZ + BUZZER_DIA / 2.0 + 2.6     # 22.1 mm (2.6 mm arch thickness above Ø12.0 speaker top)

    with BuildPart() as clamp:
        with BuildSketch(Plane.XY.offset(boss_z)):
            RectangleRounded(clamp_w, clamp_d, 3.2)
        extrude(amount=top_z - boss_z)

        # Carve snug concave R=6.05 mm saddle underneath to kiss top of Ø12.0 mm speaker
        with BuildSketch(Plane.XZ.offset(clamp_d)):
            with Locations((0.0, BUZZER_CZ - boss_z + boss_z)):
                Circle(BUZZER_DIA / 2.0 + 0.05)
        extrude(amount=2.0 * clamp_d, mode=Mode.SUBTRACT)

        # Cut 2x Ø3.4 mm M3 clearance holes at +-11.0 mm
        with BuildSketch(Plane.XY.offset(boss_z - 0.5)):
            for sx in (-BUZZER_BOSS_PITCH / 2.0, BUZZER_BOSS_PITCH / 2.0):
                with Locations((sx, 0.0)):
                    Circle(1.7)
        extrude(amount=10.0, mode=Mode.SUBTRACT)

    # Rotate 90 deg around X so its flat front/back face sits directly on Z = 0 build plate with zero bridges/supports!
    placed = Rot(90, 0, 0) * Pos(0.0, 0.0, -boss_z) * clamp.part
    bb = placed.bounding_box()
    return Pos(0.0, -bb.min.Y, -bb.min.Z) * placed


def export_bambu_3mf(shape: Part, out_path: str) -> None:
    """Export a BambuStudio-compatible 3MF project with X1C PETG config & centered build plate placement."""
    with tempfile.NamedTemporaryFile(suffix=".3mf", delete=False) as tmp:
        tmp_path = Path(tmp.name)

    mesher = Mesher()
    mesher.add_shape(shape)
    mesher.write(str(tmp_path))

    with zipfile.ZipFile(tmp_path, "r") as zin:
        raw_model = zin.read("3D/3dmodel.model").decode("utf-8")
    tmp_path.unlink(missing_ok=True)

    mesh_match = re.search(r"<mesh>.*?</mesh>", raw_model, flags=re.DOTALL)
    if not mesh_match:
        raise RuntimeError("Could not find <mesh> in generated 3MF")

    bb = shape.bounding_box()
    cx = (bb.min.X + bb.max.X) / 2.0
    cy = (bb.min.Y + bb.max.Y) / 2.0
    cz = (bb.min.Z + bb.max.Z) / 2.0
    half_z = bb.size.Z / 2.0

    def _shift_vertex(m: re.Match) -> str:
        vx = float(m.group(1)) - cx
        vy = float(m.group(2)) - cy
        vz = float(m.group(3)) - cz
        return f'<vertex x="{vx:.6f}" y="{vy:.6f}" z="{vz:.6f}"/>'

    centered_mesh = re.sub(
        r'<vertex\s+x="([^"]+)"\s+y="([^"]+)"\s+z="([^"]+)"\s*/>',
        _shift_vertex,
        mesh_match.group(0),
    )
    face_count = len(re.findall(r"<triangle\s+", centered_mesh))

    plate_x, plate_y, plate_z = 128.0, 140.0, half_z

    object_1_model = f"""<?xml version="1.0" encoding="UTF-8"?>
<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p">
 <metadata name="BambuStudio:3mfVersion">1</metadata>
 <resources>
  <object id="1" p:UUID="00010000-81cb-4c03-9d28-80fed5dfa1dc" type="model">
   {centered_mesh}
  </object>
 </resources>
 <build/>
</model>
"""

    root_model = f"""<?xml version="1.0" encoding="UTF-8"?>
<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p">
 <metadata name="Application">BambuStudio-02.08.02.61</metadata>
 <metadata name="BambuStudio:3mfVersion">1</metadata>
 <metadata name="CreationDate">2026-11-29</metadata>
 <metadata name="ModificationDate">2026-12-18</metadata>
 <metadata name="Title">10-Inch 1U Rack DC PDU v5 (Dual OONO + ZFC39)</metadata>
 <resources>
  <object id="2" p:UUID="00000001-61cb-4c03-9d28-80fed5dfa1dc" type="model">
   <components>
    <component p:path="/3D/Objects/object_1.model" objectid="1" p:UUID="00010000-b206-40ff-9872-83e8017abed1" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>
   </components>
  </object>
 </resources>
 <build p:UUID="2c7c17d8-22b5-4d84-8835-1976022ea369">
  <item objectid="2" p:UUID="00000002-b1ec-4553-aec9-835e5b724bb4" transform="1 0 0 0 1 0 0 0 1 {plate_x:.4f} {plate_y:.4f} {plate_z:.4f}" printable="1"/>
 </build>
</model>
"""

    model_settings = f"""<?xml version="1.0" encoding="UTF-8"?>
<config>
  <object id="2">
    <metadata key="name" value="pdu_10inch_1u"/>
    <metadata key="extruder" value="1"/>
    <metadata face_count="{face_count}"/>
    <part id="1" subtype="normal_part" uuid="de9f429a-2a02-44ab-b7a8-a7c954651ab5">
      <metadata key="name" value="pdu_10inch_1u"/>
      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>
      <metadata key="source_file" value="pdu_10inch_1u.3mf"/>
      <metadata key="source_object_id" value="0"/>
      <metadata key="source_volume_id" value="0"/>
      <metadata key="source_offset_x" value="{cx:.4f}"/>
      <metadata key="source_offset_y" value="{cy:.4f}"/>
      <metadata key="source_offset_z" value="{cz:.4f}"/>
      <mesh_stat face_count="{face_count}" edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/>
    </part>
  </object>
  <plate>
    <metadata key="plater_id" value="1"/>
    <metadata key="plater_name" value=""/>
    <metadata key="locked" value="false"/>
    <metadata key="filament_map_mode" value="Auto For Flush"/>
    <metadata key="filament_maps" value="1"/>
    <metadata key="filament_volume_maps" value="1 0"/>
    <model_instance>
      <metadata key="object_id" value="2"/>
      <metadata key="instance_id" value="0"/>
      <metadata key="identify_id" value="210"/>
    </model_instance>
  </plate>
  <assemble>
   <assemble_item object_id="2" instance_id="0" transform="1 0 0 0 1 0 0 0 1 {plate_x:.4f} {plate_y:.4f} {plate_z:.4f}" offset="0 0 0" />
   <assemble_item object_id="2" volume_id="0" transform="1 0 0 0 1 0 0 0 1 0 0 0" />
  </assemble>
</config>
"""

    slice_info = """<?xml version="1.0" encoding="UTF-8"?>
<config>
  <header>
    <header_item key="X-BBL-Client-Type" value="slicer"/>
    <header_item key="X-BBL-Client-Version" value="02.08.02.61"/>
  </header>
</config>
"""

    cut_info = """<?xml version="1.0" encoding="UTF-8"?>
<objects>
 <object id="1">
  <cut_id id="0" check_sum="1" connectors_cnt="0"/>
 </object>
</objects>
"""

    content_types = """<?xml version="1.0" encoding="UTF-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
 <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
 <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>
 <Default Extension="png" ContentType="image/png"/>
 <Default Extension="gcode" ContentType="text/x.gcode"/>
</Types>
"""

    root_rels = """<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
 <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>
</Relationships>
"""

    model_rels = """<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
 <Relationship Target="/3D/Objects/object_1.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>
</Relationships>
"""

    proj_cfg_path = Path(__file__).resolve().parent / "bambu_x1c_petg_project_settings.json"
    proj_cfg_bytes = proj_cfg_path.read_bytes()

    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zout:
        zout.writestr("[Content_Types].xml", content_types)
        zout.writestr("_rels/.rels", root_rels)
        zout.writestr("3D/3dmodel.model", root_model)
        zout.writestr("3D/_rels/3dmodel.model.rels", model_rels)
        zout.writestr("3D/Objects/object_1.model", object_1_model)
        zout.writestr("Metadata/project_settings.config", proj_cfg_bytes)
        zout.writestr("Metadata/model_settings.config", model_settings)
        zout.writestr("Metadata/slice_info.config", slice_info)
        zout.writestr("Metadata/cut_information.xml", cut_info)
        zout.writestr("Metadata/filament_sequence.json", '{"plate_1":{"nozzle_sequence":[],"optimal_assignment":[],"sequence":[]}}')


if __name__ == "__main__":
    part = build_pdu()
    clamp = build_buzzer_clamp()
    bb = part.bounding_box()
    part_valid = part.is_valid() if callable(part.is_valid) else part.is_valid
    clamp_valid = clamp.is_valid() if callable(clamp.is_valid) else clamp.is_valid
    print(f"PDU v5 (Dual OONO D-1384 + ZFC39 Fan Controller) Model Built Successfully!")
    print(f"Valid Solid:      {part_valid} (Clamp Valid: {clamp_valid})")
    print(f"Bounding Box Min: ({bb.min.X:.2f}, {bb.min.Y:.2f}, {bb.min.Z:.2f}) mm")
    print(f"Bounding Box Max: ({bb.max.X:.2f}, {bb.max.Y:.2f}, {bb.max.Z:.2f}) mm")
    print(f"Overall Size:     {bb.size.X:.2f} W x {bb.size.Y:.2f} D x {bb.size.Z:.2f} H mm")
    print(f"Part Volume:      {part.volume / 1000.0:.2f} cm^3")

    export_step(part, "pdu_10inch_1u.step")
    export_stl(part, "pdu_10inch_1u.stl")
    export_bambu_3mf(part, "pdu_10inch_1u.3mf")
    export_bambu_3mf(part, "pdu_10inch_1u_x1c.3mf")

    export_step(clamp, "pdu_buzzer_clamp.step")
    export_stl(clamp, "pdu_buzzer_clamp.stl")

    # Export isometric SVG preview
    try:
        visible, hidden = part.project_to_viewport((220, -240, 180))
        max_dim = max(*Compound(children=visible + hidden).bounding_box().size)
        exporter = ExportSVG(scale=800 / max_dim)
        exporter.add_layer("Visible", line_weight=0.35, line_color=(30, 41, 59))
        exporter.add_layer("Hidden", line_weight=0.15, line_color=(148, 163, 184), line_type=LineType.HIDDEN)
        exporter.add_shape(visible, layer="Visible")
        exporter.add_shape(hidden, layer="Hidden")
        exporter.write("pdu_preview_iso.svg")
        print("Exported isometric preview pdu_preview_iso.svg")
    except Exception as exc:
        print(f"Skipped SVG preview export ({exc})")

    # Push to standalone OCP CAD Viewer (http://127.0.0.1:3939/viewer) if running
    try:
        try:
            from ocp_viewer import Camera, set_port, show
        except ImportError:
            from ocp_vscode import Camera, set_port, show
        set_port(3939)
        show(part, names=["pdu_10inch_1u"], port=3939, reset_camera=Camera.RESET)
        print("Pushed model to OCP CAD Viewer at http://127.0.0.1:3939/viewer")
    except Exception as exc:
        print(f"OCP CAD Viewer not active ({exc}); start it with: .venv/bin/python -m ocp_viewer")

    print("Exported pdu_10inch_1u.{step,stl,3mf}, pdu_10inch_1u_x1c.3mf, and pdu_buzzer_clamp.{step,stl}")

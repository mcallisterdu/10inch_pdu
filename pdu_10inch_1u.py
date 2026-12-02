"""
10-Inch 1U Rack Low-Voltage DC Power Distribution Unit (PDU) Cage & Faceplate (v4 Dual OONO D-1384 Layout)
Designed in build123d for Bambu Lab X1C (PETG, support-free flat bed orientation)

Coordinate System:
  X: Width  (-127.0 mm Left to +127.0 mm Right; 254.0 mm = 10" standard)
  Y: Depth  (0.0 mm Front Faceplate to +170.0 mm Rear Bulkhead)
  Z: Height (0.0 mm Tray Floor Bottom to +44.45 mm 1U Top)

Supported Internal Hardware (v4 12V/5V DC-Only Architecture — Zero 120V AC):
  1. Front-Left 12V DC Input (XT60-M4 Square Panel Mount, 38x38 mm flange):
     - Placeholder circular rear barrel cutout (25.0 mm dia) + 4x M3 heat-set insert holes (29.0 mm square pitch)
     - Verify barrel diameter and corner hole pitch with calipers before final print
  2. Front-Center-Left 12V DC Master Power Switch (KCD1-5 20mm Round Snap-In Rocker):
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
  6. Rear Bulkhead Cable Exit Slots & Strain-Relief Loops (Shifted Right to Align with +X Wire Corridors):
     - Left 12V Group (3x U-slots): X = -63.5, -46.0, -28.5 mm (shifted +16.5 mm right to align with Fuse Block 1's right-side wire corridor)
     - Right 5V Group (3x U-slots): X = +60.0, +77.5, +95.0 mm (shifted +15.0 mm right to align with Fuse Block 2's right-side wire corridor)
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

# M3 Heat-Set Threaded Insert Parameters
M3_INSERT_ID = 4.2           # Bore diameter for standard M3 heat-set insert
M3_BOSS_OD = 9.5             # Outer diameter of mounting standoff boss
BUCK_BOSS_H = 2.0            # Standoff height above floor for Buck Converter (Z_top = 5.5 mm)
FUSE_BOSS_H = 1.0            # Low-profile coplanar plinth for 37.5 mm tall OONO D-1384 blocks (Z_top = 4.5 + 37.5 = 42.0 < 44.45 mm)

# Component 1: 12V DC Input — XT60-M4 Square Panel Mount (38x38 mm flange, Front-Left)
# NOTE: Verify XT60_CUT_DIA and XT60_MOUNT_PITCH with calipers before final print.
XT60_X = -70.0               # Center X on faceplate (flange spans X in [-89.0, -51.0])
XT60_Z = FACEPLATE_H / 2.0   # Center Z (22.225 mm; 38 mm flange spans Z in [3.225, 41.225])
XT60_CUT_DIA = 25.0          # TODO: Verify rear barrel OD + 0.5 mm clearance
XT60_MOUNT_PITCH = 29.0      # TODO: Verify 4-corner square hole pitch (center-to-center)

# Component 2: Front-Panel 12V DC Master Power Switch — KCD1-5 20mm Round Rocker (Front-Center-Left)
SWITCH_X = -23.0             # Center X on faceplate (16.5 mm bezel-to-flange gap from XT60 at X = -51.0)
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

FUSE1_X = -79.5              # Left 12V Block: spans X in [-103.4, -55.6] (1.6 mm from -105.0 left wall; 23.0 mm wire corridor on right)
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

# Component 6: Rear Bulkhead Device Output Cable Slots (Shifted +X Right to Match Wire Exit Corridors)
REAR_PORT_PITCH = 17.5       # Center-to-center spacing within each 3-slot group
REAR_LEFT_CENTER_X = -46.0   # Shifted +16.5 mm right from -62.5 -> slots at [-63.5, -46.0, -28.5]
REAR_RIGHT_CENTER_X = 77.5   # Shifted +15.0 mm right from +62.5 -> slots at [+60.0, +77.5, +95.0]


# ==============================================================================
# 2. BUILD MODEL GEOMETRY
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

            # 4x M3 Heat-Set Insert Mounting Holes for XT60-M4 Panel Mount (square pitch)
            for dx in (-XT60_MOUNT_PITCH / 2.0, XT60_MOUNT_PITCH / 2.0):
                for dz in (-XT60_MOUNT_PITCH / 2.0, XT60_MOUNT_PITCH / 2.0):
                    with Locations((XT60_X + dx, XT60_Z + dz)):
                        Circle(M3_INSERT_ID / 2.0, mode=Mode.SUBTRACT)

        extrude(amount=-FACEPLATE_T)  # Plane.XZ normal is -Y, so -FACEPLATE_T extrudes into +Y [0, +4.0]

        # Rear reinforcement bosses on faceplate for XT60-M4 M3 heat-set inserts (Y in [4.0, 6.0])
        with BuildSketch(Plane.XZ.offset(-FACEPLATE_T)):
            for dx in (-XT60_MOUNT_PITCH / 2.0, XT60_MOUNT_PITCH / 2.0):
                for dz in (-XT60_MOUNT_PITCH / 2.0, XT60_MOUNT_PITCH / 2.0):
                    with Locations((XT60_X + dx, XT60_Z + dz)):
                        Circle(M3_BOSS_OD / 2.0)
                        Circle(M3_INSERT_ID / 2.0, mode=Mode.SUBTRACT)
        extrude(amount=-2.0)

        # Cut the XT60-M4 circular rear barrel pass-through & Master Switch cutout cleanly through faceplate
        with BuildSketch(Plane.XZ.offset(0.1)):
            with Locations((XT60_X, XT60_Z)):
                Circle(XT60_CUT_DIA / 2.0)
            with Locations((SWITCH_X, SWITCH_Z)):
                if SWITCH_SHAPE == "round":
                    Circle(SWITCH_CUT_DIA / 2.0)
                    # Anti-rotation keyway slot (180 deg = -X Left -> 'I' ON at Top, 'O' OFF at Bottom)
                    with Locations(Rotation(0, 0, SWITCH_KEY_ANGLE)):
                        Rectangle(SWITCH_KEY_R, SWITCH_KEY_W, align=(Align.MIN, Align.CENTER))
                else:
                    RectangleRounded(SWITCH_CUT_W, SWITCH_CUT_H, SWITCH_CUT_FILLET)
        extrude(amount=-(FACEPLATE_T + 2.6), mode=Mode.SUBTRACT)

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
        # Flat leveling support pads under unbolted front terminal corners (Z_top = 5.5 mm, no hole)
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
                # Coplanar support bars directly under the front & rear 47.8 mm-wide molded endcaps
                for sign_y in (-1.0, 1.0):
                    endcap_cy = FUSE_Y + sign_y * (OONO_BODY_L / 2.0 - OONO_ENDCAP_L / 2.0)
                    hole_y = FUSE_Y + sign_y * (OONO_HOLE_PITCH / 2.0)
                    with Locations((fx, endcap_cy)):
                        RectangleRounded(OONO_W + 2.0 * OONO_CLEAR, OONO_ENDCAP_L, 2.0)
                    # Seamless bridge from endcap bar out to the M3 mounting ear boss
                    with Locations((fx, (endcap_cy + hole_y) / 2.0)):
                        Rectangle(M3_BOSS_OD, abs(hole_y - endcap_cy))
                    with Locations((fx, hole_y)):
                        Circle(M3_BOSS_OD / 2.0)
        extrude(amount=FUSE_BOSS_H)

        # Cut M3 heat-set insert blind bores into TOBSUN bosses (from Z = 5.5 down to Z = 1.2)
        with BuildSketch(Plane.XY.offset(FLOOR_T + BUCK_BOSS_H)):
            for bx, by in buck_boss_coords:
                with Locations((bx, by)):
                    Circle(M3_INSERT_ID / 2.0)
        extrude(amount=-4.3, mode=Mode.SUBTRACT)

        # Cut M3 heat-set insert blind bores into OONO fuse block bosses (from Z = 4.5 down to Z = 1.0)
        with BuildSketch(Plane.XY.offset(FLOOR_T + FUSE_BOSS_H)):
            for bx, by in fuse_boss_coords:
                with Locations((bx, by)):
                    Circle(M3_INSERT_ID / 2.0)
        extrude(amount=-3.5, mode=Mode.SUBTRACT)

        # ----------------------------------------------------------------------
        # D. SQUARE ALIGNMENT GUIDE RIBS FOR BUCK CONVERTER & DUAL FUSE BLOCKS
        # ----------------------------------------------------------------------
        # 1. TOBSUN Buck Converter rear (+Y) backstop ribs (registers back edge at Y = 88.90 mm so terminals point straight -Y)
        with BuildSketch(Plane.XY.offset(FLOOR_T)):
            for gx in (BUCK_X - 14.0, BUCK_X + 14.0):
                with Locations((gx, BUCK_BACK_Y + 0.35 + 0.9)):
                    Rectangle(10.0, 1.8)
        extrude(amount=BUCK_BOSS_H + 1.8)

        # 2. OONO D-1384 4-Side Endcap Alignment Cradles (1.8 mm proud above Z = 4.5 mm mounting plane)
        inner_left_wall_x = -CAGE_OUTER_W / 2.0 + WALL_T  # -105.0 mm
        f1_left_gap = (FUSE1_X - OONO_W / 2.0 - OONO_CLEAR) - inner_left_wall_x  # 1.20 mm rib bonded to left wall

        with BuildSketch(Plane.XY.offset(FLOOR_T)):
            for sign_y in (-1.0, 1.0):
                endcap_cy = FUSE_Y + sign_y * (OONO_BODY_L / 2.0 - OONO_ENDCAP_L / 2.0)
                y_stop = FUSE_Y + sign_y * (OONO_BODY_L / 2.0 + OONO_CLEAR + 0.9)

                # Left Fuse Block (-X side bonded into left wall; +X side standalone guide)
                if f1_left_gap > 0.4:
                    with Locations((inner_left_wall_x + f1_left_gap / 2.0, endcap_cy)):
                        Rectangle(f1_left_gap, OONO_ENDCAP_L)
                with Locations((FUSE1_X + OONO_W / 2.0 + OONO_CLEAR + 0.9, endcap_cy)):
                    Rectangle(1.8, OONO_ENDCAP_L)

                # Right Fuse Block (-X and +X standalone side guides)
                for sign_x in (-1.0, 1.0):
                    with Locations((FUSE2_X + sign_x * (OONO_W / 2.0 + OONO_CLEAR + 0.9), endcap_cy)):
                        Rectangle(1.8, OONO_ENDCAP_L)

                # Front & Rear (+-Y) endcap stops on both blocks (placed outboard of the central mounting ears)
                for fx in (FUSE1_X, FUSE2_X):
                    for dx in (-15.0, 15.0):
                        with Locations((fx + dx, y_stop)):
                            Rectangle(10.0, 1.8)
        extrude(amount=FUSE_BOSS_H + 1.8)

        # ----------------------------------------------------------------------
        # E. BOTTOM FLOOR VENTILATION SLOTS & FLUSH ZIP-TIE ANCHOR BRIDGES
        # ----------------------------------------------------------------------
        # 1. Ventilation slots under TOBSUN Buck Converter & both OONO D-1384 Fuse Blocks
        with BuildSketch(Plane.XY):
            # Under TOBSUN potted body
            for vy in (BUCK_CENTER_Y - 11.0, BUCK_CENTER_Y + 2.0, BUCK_CENTER_Y + 15.0):
                with Locations((BUCK_X, vy)):
                    SlotOverall(22.0, 5.5, rotation=0)
            # Under central raised channel of Left & Right OONO Fuse Blocks (clear of front/rear endcaps)
            for fx in (FUSE1_X, FUSE2_X):
                for vy in (FUSE_Y - 20.0, FUSE_Y, FUSE_Y + 20.0):
                    with Locations((fx, vy)):
                        SlotOverall(24.0, 5.5, rotation=0)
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
            # A. Front 12V Input (XT60 + Master Switch -> Left 12V Fuse Block DC INPUT)
            (-86.0, 24.0, 0),    # 12V+ / 0V feed into Fuse Block 1 DC INPUT (left pair)
            (-68.0, 24.0, 0),    # 12V+ / 0V feed into Fuse Block 1 DC INPUT (right pair)
            (-45.0, 20.0, 90),   # Cross-tie between XT60 (-70) and Master Switch (-23)

            # B. 12V Feed from Fuse Block 1 (V1/V-) -> TOBSUN Buck Converter (IN+/IN-)
            (-44.0, 52.0, 0),    # Corridor guide forward from Fuse Block 1 V1/V-
            (-18.0, 22.0, 0),    # Entry tie ahead of TOBSUN 12V IN+ / IN- terminals

            # C. 5V Feed from TOBSUN Buck Converter (OUT-/OUT+) -> Right 5V Fuse Block DC INPUT
            (4.0, 22.0, 0),      # Exit tie ahead of TOBSUN 5V OUT- / OUT+ terminals
            (28.0, 24.0, 90),    # Horizontal bridge over to Fuse Block 2
            (50.0, 26.0, 0),     # 5V+ / 5V- feed into Fuse Block 2 DC INPUT (left)
            (66.0, 26.0, 0),     # 5V+ / 5V- feed into Fuse Block 2 DC INPUT (right)

            # D. Left 12V Fuse Block Right-Side Output Corridor (X = -44.0) -> Shifted Left Rear Slots
            (-44.0, 96.0, 0),
            (-44.0, 118.0, 0),
            (-44.0, 136.0, 0),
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
        # F. SIDE-WALL AIRFLOW WINDOWS (Support-Free Stadium Slots, Left & Right Walls Only)
        # ----------------------------------------------------------------------
        for wall_x in (-CAGE_OUTER_W / 2.0 + WALL_T / 2.0, CAGE_OUTER_W / 2.0 - WALL_T / 2.0):
            with BuildSketch(Plane.YZ.offset(wall_x)):
                for wy in (30.0, 55.0, 80.0, 105.0, 130.0, 154.0):
                    with Locations((wy, 16.5)):
                        SlotOverall(16.0, 12.0, rotation=90)
            extrude(amount=WALL_T, both=True, mode=Mode.SUBTRACT)

        # ----------------------------------------------------------------------
        # G. REAR BULKHEAD PASS-THROUGHS & STRAIN-RELIEF LOOPS (Y in [167, 170])
        # ----------------------------------------------------------------------
        # Shifted right (+X) to align with the right-hand output corridors of Fuse Block 1 & Fuse Block 2
        rear_port_xs = rear_left_xs + rear_right_xs

        with BuildSketch(Plane.XZ.offset(-CAGE_DEPTH)):
            for px in rear_port_xs:
                # Top U-channel cable exit slot (8.0 mm wide, from Z = 14.0 to Z = 28.0)
                with Locations((px, 21.5)):
                    SlotOverall(15.0, 8.0, rotation=90)
                # Paired zip-tie strain-relief slots on either side of the cable exit (Z = 10.0)
                with Locations((px - 5.8, 10.0), (px + 5.8, 10.0)):
                    Rectangle(2.4, 5.0)
        extrude(amount=WALL_T + 1.0, mode=Mode.SUBTRACT)

    return pdu.part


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
 <metadata name="ModificationDate">2026-12-02</metadata>
 <metadata name="Title">10-Inch 1U Rack DC PDU v4 (Dual OONO D-1384)</metadata>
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
    bb = part.bounding_box()
    print(f"PDU v4 (Dual OONO D-1384) Model Built Successfully!")
    print(f"Bounding Box Min: ({bb.min.X:.2f}, {bb.min.Y:.2f}, {bb.min.Z:.2f}) mm")
    print(f"Bounding Box Max: ({bb.max.X:.2f}, {bb.max.Y:.2f}, {bb.max.Z:.2f}) mm")
    print(f"Overall Size:     {bb.size.X:.2f} W x {bb.size.Y:.2f} D x {bb.size.Z:.2f} H mm")
    print(f"Part Volume:      {part.volume / 1000.0:.2f} cm^3")

    export_step(part, "pdu_10inch_1u.step")
    export_stl(part, "pdu_10inch_1u.stl")
    export_bambu_3mf(part, "pdu_10inch_1u.3mf")
    export_bambu_3mf(part, "pdu_10inch_1u_x1c.3mf")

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

    print("Exported pdu_10inch_1u.step, pdu_10inch_1u.stl, pdu_10inch_1u.3mf, and pdu_10inch_1u_x1c.3mf")

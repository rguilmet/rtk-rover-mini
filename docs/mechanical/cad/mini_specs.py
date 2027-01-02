"""Single-source-of-truth parametric dimensions for RTK_Rover_Mini CAD v2.1.0.

Coordinate system (millimeters, right-handed Z-up, front portrait view, USB-C down):
  X: centered [-30.0, +30.0] (+X right, -X left)
  Y: bottom-to-top [0.0, 84.0] (+Y top RF crown, Y = 0.0 bottom dual USB-C & battery door)
  Z: Z = 0.00 at front display glass outer face, -Z backward into chassis

Architecture (7-piece modular 100% support-free PETG enclosure):
  1A. Top_Dress_Cover         (Z =  0.00 ..  -5.40, SW1 cap tab to -7.00, face-down)
  1B. Waveshare_Support_Frame (Z = -5.40 .. -13.00, 4 corner M2 through-holes, back-down)
  2.  Mid_Electronics_Box     (Z = -13.00 .. -25.50, bare UM980 centered, back-down)
  3.  Battery_Ring            (Z = -25.50 .. -37.00, interior guide walls + ribs, back-down)
  4.  Battery_Door_Bottom     (Y =  0.00 .. 14.80, L-hook + shelf + 1x M2 CSK, upright)
  5.  Battery_Back_Cover_*    (Flat / Pole 1/4"-20 / Clip + Belt_Clip_Arm)
  6.  Side_Actuators          (Captive RESET plunger, BOOT plunger, SW1 slide shuttle)
"""

import os

__filename__ = os.path.basename(__file__)
__version__ = "v2.1.0"

# ==============================================================================
# Global Outer Envelope & Wall Standards
# ==============================================================================
CASE_W = 60.00
CASE_H = 84.00
CORNER_R = 4.50

WALL_SIDE = 2.50
WALL_TOP = 2.50
WALL_BOT = 2.50
X_IN = CASE_W / 2.0 - WALL_SIDE       # 27.50
Y_IN_MIN = WALL_BOT                   # 2.50
Y_IN_MAX = CASE_H - WALL_TOP          # 81.50
CAVITY_W = CASE_W - 2.0 * WALL_SIDE   # 55.00
CAVITY_H = CASE_H - WALL_TOP - WALL_BOT  # 79.00

# Standard tolerances & clearances (PETG 0.4 mm nozzle)
FIT_CLEAR = 0.25
TAB_CLEAR = 0.20
HOLE_CLEAR_M2 = 2.30
M2_CSK_HEAD_D = 4.10

# Ruthex heat-set insert pocket specs (matched to RTK_Rover rover_specs.py)
RUTHEX_M2_OD = 3.20
RUTHEX_M2_DEPTH = 5.00
RUTHEX_M2_BOSS = 6.00      # 1.40 mm radial wall >= 1.30 mm min

RUTHEX_Q20_OD = 8.00
RUTHEX_Q20_DEPTH = 13.70
RUTHEX_Q20_BOSS = 16.00    # 4.00 mm radial wall >= 3.30 mm min

# ==============================================================================
# Z-Axis Stack-Up (Z = 0.00 front glass face, -Z into chassis)
# ==============================================================================
Z_FRONT_OUTER = 0.00
Z_GLASS_BACK = -1.70
Z_LIP_AIR_GAP = 0.45
Z_LIP_TOP = Z_GLASS_BACK - Z_LIP_AIR_GAP          # -2.15 (zero adhesive pressure)
Z_LIP_CORBEL_H = 1.70
Z_LIP_THROAT_TOP = Z_LIP_TOP - Z_LIP_CORBEL_H     # -3.85
Z_LIP_THROAT_BOT = Z_LIP_THROAT_TOP - 0.40        # -4.25
Z_SPLIT_DRESS = -5.40                             # Top_Dress_Cover / Support_Frame seam
Z_WS_POST_BOT = -11.27                            # 1.70 glass + 9.57 behind glass
Z_SPLIT_12 = -13.00                               # Support_Frame / Mid_Electronics seam

# Captive outer skirt / inner upward lip joining Top_Dress_Cover & Support_Frame
DRESS_SKIRT_THK = 1.30                            # Outer skirt on dress cover (Z=-4.25..-5.40)
DRESS_LIP_THK = 1.00                              # Upward lip on support frame (0.20 mm radial clear)
DRESS_LIP_H = 0.95                                # Z = -5.40 .. -4.45 (0.20 mm below throat)
DRESS_LIP_SKIP_SD = (27.00, 43.50)                # Omit lip across right-wall MicroSD slot
DRESS_LIP_SKIP_SW1 = (14.20, 22.80)               # Omit lip across right-wall SW1 cap tab
DRESS_LIP_SKIP_USBC = (-7.50, 7.50)               # Omit lip across bottom 2.8B USB-C slot
SW1_CAP_TAB_CLEAR = 0.20                          # Side clearance for drop-in SW1 cap tab

Z_MID_FLOOR_TOP = -23.50                          # 10.50 mm internal electronics bay
Z_MID_FLOOR_THK = 2.00
Z_SPLIT_23 = Z_MID_FLOOR_TOP - Z_MID_FLOOR_THK    # -25.50 Piece 2 / Piece 3 seam

BAT_RING_H = 11.50                                # 11.00 LiPo + 0.50 EVA foam
Z_SPLIT_34 = Z_SPLIT_23 - BAT_RING_H              # -37.00 Piece 3 / Piece 4 seam

COVER_FLAT_THK = 2.50
Z_REAR_OUTER_FLAT = Z_SPLIT_34 - COVER_FLAT_THK   # -39.50 (total base depth 39.50 mm)

# ==============================================================================
# Inter-Deck Alignment Tabs (Upward +Z from Piece 2 -> 1 and Piece 3 -> 2)
# ==============================================================================
TAB_THK = 1.00
TAB_H = 1.20
TAB_RECESS_DEPTH = 1.40
TAB_INSET_FROM_OUTER = 0.90  # Centered at wall midpoint (offset 0.90..1.90 from outer)

# ==============================================================================
# Waveshare ESP32-S3-Touch-LCD-2.8B (Shifted down to align USB-C w/ UM980_Bare)
# ==============================================================================
WS_CX = 0.00
WS_CY = 40.50

WS_GLASS_W = 52.90
WS_GLASS_H = 71.30
WS_GLASS_THK = 1.70
WS_GLASS_R = 2.50

WS_ACTIVE_W = 43.20
WS_ACTIVE_H = 57.60

WS_PCBA_W = 47.90
WS_PCBA_H = 66.70
WS_PCBA_THK = 1.60
WS_PCBA_Z_TOP = -5.60
WS_PCBA_Z_BOT = WS_PCBA_Z_TOP - WS_PCBA_THK         # -7.20
WS_PCBA_Y_TOP = WS_CY + WS_PCBA_H / 2.0           # 73.85
WS_PCBA_Y_BOT = WS_CY - WS_PCBA_H / 2.0           # 7.15

# Glass drop-in pocket & 45-deg corbelled zero-pressure under-screen lip
WS_GLASS_POCKET_CLEAR = 0.30
WS_GLASS_POCKET_W = WS_GLASS_W + 2.0 * WS_GLASS_POCKET_CLEAR  # 53.50
WS_GLASS_POCKET_H = WS_GLASS_H + 2.0 * WS_GLASS_POCKET_CLEAR  # 71.90
WS_LIP_OPEN_W = WS_GLASS_POCKET_W - 2.0 * Z_LIP_CORBEL_H      # 50.10 (> 47.90 PCBA)
WS_LIP_OPEN_H = WS_GLASS_POCKET_H - 2.0 * Z_LIP_CORBEL_H      # 68.50 (> 66.70 PCBA)

# 4 x M2 threaded brass posts (Dia 4.00 mm, 40.90 x 59.70 mm) -- ALL 4 FREE!
WS_POST_DX = 40.90
WS_POST_DY = 59.70
WS_POST_DIA = 4.00
WS_POST_COLLAR_ID = 4.40
WS_POST_COLLAR_OD = 6.20
WS_POST_COLLAR_H = 0.90

M2_POST_X = WS_POST_DX / 2.0                      # 20.45
M2_POST_Y_TOP = WS_CY + WS_POST_DY / 2.0          # 70.35
M2_POST_Y_BOT = WS_CY - WS_POST_DY / 2.0          # 10.65

M2_POST_TL = (-M2_POST_X, M2_POST_Y_TOP)
M2_POST_TR = (+M2_POST_X, M2_POST_Y_TOP)
M2_POST_BL = (-M2_POST_X, M2_POST_Y_BOT)
M2_POST_BR = (+M2_POST_X, M2_POST_Y_BOT)
M2_POSTS_ALL = [M2_POST_TL, M2_POST_TR, M2_POST_BL, M2_POST_BR]
M2_POSTS_STACK = M2_POSTS_ALL                     # All 4 through-stack M2 x 30 mm!

# Left-side connectors (-X, reference geometry for clearance checks)
WS_J7_X0 = -WS_PCBA_W / 2.0 + 3.72                # -20.23
WS_J7_W = 5.08
WS_J7_H = 30.48
WS_J7_Y1 = WS_PCBA_Y_TOP - 8.81                   # 65.04
WS_J7_Y0 = WS_J7_Y1 - WS_J7_H                     # 34.56
WS_J7_Z_BOT = -15.70                              # Unplugged female header bottom

WS_J9_Y = WS_PCBA_Y_TOP - 42.00                   # 31.85 (SH1.0-2P RTC)
WS_J2_Y = WS_PCBA_Y_TOP - 49.50                   # 24.35 (MX1.25-2P BAT)

# Right-side cutouts (+X, Support_Frame & Dress_Cover)
WS_RESET_Y = WS_PCBA_Y_TOP - 14.50                # 59.35
WS_BOOT_Y = WS_PCBA_Y_TOP - 24.50                 # 49.35
WS_BTN_Z_CTR = -8.70                              # ~7.00 behind glass back
WS_BTN_BORE_DIA = 4.00

WS_SD_Y0 = WS_PCBA_Y_BOT + 21.20                  # 28.35
WS_SD_Y1 = WS_SD_Y0 + 13.50                       # 41.85
WS_SD_Z_CTR = -4.70                               # ~3.00 behind glass back
WS_SD_H = 2.20                                    # -3.60 .. -5.80

WS_SW1_Y_ON = WS_PCBA_Y_TOP - 53.50               # 20.35
WS_SW1_Y_OFF = WS_PCBA_Y_TOP - 57.50              # 16.35
WS_SW1_Y_CTR = (WS_SW1_Y_ON + WS_SW1_Y_OFF) / 2.0 # 18.35
WS_SW1_SLOT_W = 7.70                              # 14.50 .. 22.20 (clear of BR ledge 14.05)
WS_SW1_SLOT_H = 3.40                              # -7.00 .. -10.40
WS_SW1_Z_CTR = -8.70

# Bottom-edge 2.8B USB-C cutout (-Y, Support_Frame, aligned X=0.00 w/ UM980_Bare)
WS_USBC_X = 0.00
WS_USBC_W = 13.00
WS_USBC_H = 6.40                                  # -5.50 .. -11.90
WS_USBC_Z_CTR = -8.70

# ==============================================================================
# Mid_Electronics_Box Hardware (Z = -13.00 .. -25.50, Floor = -23.50 .. -25.50)
# ==============================================================================
# Bare UM980 w/ Heatsink (REF_UM980_Bare_w-HeatSink.step, centered X=0.00)
UM_W = 25.40                                      # X = -12.70 .. +12.70 (4.75 clear of BL/BR)
UM_PCB_H = 36.40
UM_USBC_OVERHANG = 1.50                           # USB-C overhangs PCB by 1.50 mm toward -Y
UM_H = UM_PCB_H + UM_USBC_OVERHANG                # 37.90 overall
UM_CX = 0.00                                      # Aligned X = 0.00 w/ 2.8B USB-C!
UM_Y0 = WALL_BOT                                  # 2.50 (USB-C front flush at inner bottom wall)
UM_PCB_Y0 = UM_Y0 + UM_USBC_OVERHANG              # 4.00
UM_PCB_CY = UM_PCB_Y0 + UM_PCB_H / 2.0            # 22.20 (PCB Y = 4.00 .. 40.40)
UM_STANDOFF_H = 1.50                              # Clears -1.00 mm underside coax stub by 0.50 mm
UM_STANDOFF_OD = 5.20
UM_Z_PCB_BOT = Z_MID_FLOOR_TOP + UM_STANDOFF_H    # -22.00 (heatsink -13.30, IPEX tower -11.00)
UM_HOLE_DX = 20.00                                # Exact STEP hole pitch (X = +/-10.00)
UM_HOLE_DY = 31.00                                # Exact STEP hole pitch (Y = 6.70 & 37.70)
UM_USBC_W = 12.50
UM_USBC_H = 6.50
UM_USBC_Z_CTR = -18.00                            # 9.30 mm vertical pitch below 2.8B USB-C (-8.70)

# TPS63020 Buck-Boost module (Upper-Right landscape 26 x 18 mm, elevated 1.0 mm cradle)
TPS_W = 26.00                                     # X = +0.50 .. +26.50
TPS_H = 18.00                                     # Y = 45.50 .. 63.50
TPS_Z_THK = 5.00
TPS_CX = 13.50
TPS_CY = 54.50
TPS_CRADLE_H = 1.00
TPS_Z_BOT = Z_MID_FLOOR_TOP + TPS_CRADLE_H        # -22.50
TPS_Z_TOP = TPS_Z_BOT + TPS_Z_THK                 # -17.50

# CR2032 Wrapped Coin Cell (Upper-Left, split C-clip matching REF-coin-cell.step)
RTC_CELL_DIA = 21.50
RTC_CELL_H = 4.00
RTC_CX = -15.20
RTC_CY = 53.50
RTC_CRADLE_ID = 22.30
RTC_CRADLE_OD = 24.30                             # 1.00 mm radial clip wall
RTC_CRADLE_H = 3.80
RTC_BOOT_ROT_DEG = -15.0                          # Tail points down-left into open left bay
RTC_GAP_ANGLE_DEG = 255.0                         # 270 - 15 deg opening for shrink-boot tail
RTC_GAP_WIDTH = 13.00                             # 0.75 mm/side around 11.50 mm shrink-boot

# BAT_SLOT (vertical pass-through slot in open bottom-left bay -> bottom wire bay)
BAT_SLOT_CX = -15.10                              # X = -17.20 .. -13.00
BAT_SLOT_CY = 9.50                                # Y = 4.75 .. 14.25
BAT_SLOT_W = 4.20
BAT_SLOT_H = 9.50

# Top-Center SMA-F Bulkhead (X = 0.00, Y = 84.00; round hole w/ bottom -Z D-flat)
SMA_X = 0.00
SMA_Z = -18.25
SMA_BORE_DIA = 6.60
SMA_FLAT = 5.98                                   # Across-flat to bore center offset
SMA_PAD_W = 14.00                                 # Local thickened pad (-7.0 .. +7.0)
SMA_PAD_THK = 3.50                                # Y = 80.50 .. 84.00

# ==============================================================================
# Battery_Ring (Z = -25.50 .. -37.00) & Option A Bottom Slide-Out Battery Door
# ==============================================================================
BAT_CELL_W = 36.00
BAT_CELL_H = 66.00
BAT_CELL_THK = 11.00
BAT_BAY_W = 36.40                                 # X = -18.20 .. +18.20 slide channel
BAT_BAY_Y0 = 15.25                                # Wire bay Y = 4.50..15.25 inside door
BAT_BAY_Y1 = Y_IN_MAX                             # 81.50 (66.25 mm for 66.0 mm cell)
BAT_BAY_CY = (BAT_BAY_Y0 + BAT_BAY_Y1) / 2.0      # 48.375
BAT_BAY_Z_BOT = Z_SPLIT_34                        # -37.00
BAT_GUIDE_WALL_THK = 1.60                         # Interior side guide walls (|X| = 18.20..19.80)
BAT_GUIDE_RIB_Y = 40.50                           # Mid-span lateral stiffening rib center Y

# Option A Bottom (-Y) Slide-Out Battery Door (Battery_Door_Bottom)
DOOR_OPEN_X0 = -18.20
DOOR_OPEN_X1 = 25.20                              # Leaves 4.80 mm right corner frame inside R4.5
DOOR_CLEAR = 0.20
DOOR_THK = 2.50                                   # Outer face flush at Y = 0.00
DOOR_Z_MIN = Z_SPLIT_34 + DOOR_CLEAR              # -36.80
DOOR_Z_MAX = Z_SPLIT_23 - DOOR_CLEAR              # -25.70 (11.10 mm tall, upright print)
DOOR_INSERT_X = 22.20                             # Horizontal M2 Ruthex insert (2.0 clear of BR)
DOOR_INSERT_Z = (Z_SPLIT_23 + Z_SPLIT_34) / 2.0   # -31.25
DOOR_CATCH_X0 = -20.70                            # Left interior catch pocket
DOOR_CATCH_Y1 = 4.50
DOOR_SHELF_X0 = -10.00                            # Clear of BAT_SLOT (-17.20..-13.00) on left
DOOR_SHELF_X1 = 14.00                             # 24.00 mm wide partial-height retention shelf
DOOR_SHELF_Y1 = 14.80                             # 0.57 mm clear of LiPo (Y = 15.37)
DOOR_SHELF_H = 3.60                               # Z=-36.80..-33.20 (7.70 mm upper wire bay)

# ==============================================================================
# Interchangeable Rear Covers (Piece 5A Flat, 5B Pole 1/4"-20, 5C Clip + Arm)
# ==============================================================================
POLE_BOSS_W = 16.00
POLE_BOSS_H = 31.00
POLE_BOSS_CY = 37.50                              # Y = 22.00 .. 53.00
POLE_BOSS_PROTRUDE = 13.00                        # Total depth 15.50 mm (Z = -37.00 .. -52.50)
POLE_Q20_Y = 45.00
POLE_ANTIROT_Y = 30.00                            # 15.00 mm below 1/4"-20 center
POLE_ANTIROT_DIA = 4.00
POLE_ANTIROT_DEPTH = 6.00

CLIP_SPINE_W = 16.00
CLIP_SPINE_H = 36.00
CLIP_SPINE_CY = 40.00                             # Y = 22.00 .. 58.00
CLIP_SPINE_PROTRUDE = 3.50                        # Total depth 6.00 mm (Z = -37.00 .. -43.00)
CLIP_M2_Y_BOT = 28.00
CLIP_M2_Y_TOP = 52.00                             # 24.00 mm pitch

ARM_W = 14.00
ARM_BASE_THK = 3.00
ARM_LEAF_THK = 2.60

# ==============================================================================
# Piece 6 Side_Actuators (Captive RESET, BOOT plungers + SW1 slide shuttle)
# ==============================================================================
PLUNGER_SHAFT_DIA = 3.50
PLUNGER_FLANGE_DIA = 5.40
PLUNGER_TIP_DIA = 2.80
PLUNGER_PROUD = 0.80

SW1_SHUTTLE_FLANGE_Y = 4.60
SW1_SHUTTLE_FLANGE_Z = 4.80                       # -6.30 .. -11.10 (0.17 mm clear of BR shelf)
SW1_SHUTTLE_STEM_Y = 3.60
SW1_SHUTTLE_STEM_Z = 2.85                         # 0.275 mm clear in 3.40 mm slot
SW1_SHUTTLE_FORK_W = 1.90                         # Embraces onboard ~1.6 mm switch nub
SW1_SHUTTLE_PROUD = 1.00


if __name__ == "__main__":
    print(f"=== {__filename__} {__version__} ===")
    print(f"Envelope: {CASE_W:.1f} x {CASE_H:.1f} x {abs(Z_REAR_OUTER_FLAT):.1f} mm")
    print(f"WS_CY={WS_CY:.2f}, Posts Y={M2_POST_Y_BOT:.2f}/{M2_POST_Y_TOP:.2f}, all 4 M2 stack-through!")
    print(f"UM980_Bare CX={UM_CX:.2f}, PCB Y=[{UM_PCB_Y0:.2f},{UM_PCB_Y0+UM_PCB_H:.2f}], "
          f"USB-C aligned at X=0.00")

"""Generate parametric 3D STEP/STL CAD models and 2D DXF drawings for RTK_Rover_Mini.

6-Piece Modular Support-Free PETG Enclosure (60.0 x 84.0 x 39.5 mm flat envelope):
  1A. Top_Dress_Cover         : Flush 2.8B bezel (Z=0..-5.40, prints face-down),
                                zero-pressure under-screen lip (0.45 mm air gap),
                                1.30 mm outer alignment skirt, MicroSD U-notch + scoop.
  1B. Waveshare_Support_Frame : Structural M2 frame (Z=-5.40..-13.00, prints back-down),
                                4 corner standoff ledges flat on bed, brass-post collars,
                                BR M2 flat-head CSK, upward inner lip, right-wall
                                RESET/BOOT/SW1 (+Z roof gables), bottom USB-C U-notch.
  2.  Mid_Electronics_Box     : 2.0 mm spine housing MJRTK-UM980 (flush bottom USB-C cutout,
                                4x M2 CSK floor mounts, locating rails clear of IPEX),
                                TPS63020 elevated cradle, CR2032 C-clip cradle, BAT_SLOT,
                                top-center SMA-F bulkhead w/ +Z anti-rotation D-flat.
  3.  Battery_Ring            : 11.5 mm perimeter ring for 3000 mAh 1S LiPo (36.4x66.5 bay),
                                D-profile TL/TR bores, BL bore, BR M2 Ruthex insert pocket.
  4.  Battery_Back_Cover_*    : Interchangeable Flat, Pole (1/4"-20 Ruthex + anti-rotation),
                                and Clip (2x M2 Ruthex spine + separate Belt_Clip_Arm).
  5.  Side_Actuators          : Captive RESET plunger, BOOT plunger, SW1 slide shuttle.
"""

import math
import os
from pathlib import Path

import cadquery as cq
import ezdxf

import mini_specs as S

__filename__ = os.path.basename(__file__)
__version__ = "v2.1.0"

CAD_DIR = Path(__file__).resolve().parent
STEP_DIR = CAD_DIR / "step"
STL_DIR = CAD_DIR / "stl"
DXF_DIR = CAD_DIR / "dxf"

REF_FILES = {
    "coin_cell": STEP_DIR / "REF-coin-cell.step",
    "sma": STEP_DIR / "REF-sma-female-gnss-connector.step",
    "um980": STEP_DIR / "REF_UM980_Bare_w-HeatSink.step",
    "helix": STEP_DIR / "REF_GPS_Helix_Antenna.step",
}


# ==============================================================================
# Primitive & Support-Free Feature Helpers
# ==============================================================================
def make_rounded_box(width: float, height: float, depth: float, radius: float,
                     cx: float = 0.0, cy: float = 0.0, z_min: float = 0.0) -> cq.Workplane:
    """Create a vertical rounded-rectangle prism spanning [z_min, z_min + depth]."""
    wp = (
        cq.Workplane("XY")
        .workplane(offset=z_min)
        .center(cx, cy)
        .rect(width, height)
        .extrude(depth)
    )
    if radius > 0.05:
        wp = wp.edges("|Z").fillet(min(radius, min(width, height) / 2.0 - 0.05))
    return wp


def make_stadium_slot(cx: float, cy: float, width: float, height: float,
                      z_min: float, depth: float) -> cq.Workplane:
    """Create a vertical stadium/rounded-slot prism spanning [z_min, z_min + depth]."""
    r = min(width, height) / 2.0 - 0.05
    return make_rounded_box(width, height, depth, radius=max(0.2, r), cx=cx, cy=cy, z_min=z_min)


def make_csk_cone_through(cx: float, cy: float, z_min: float, plate_thk: float,
                          hole_d: float, head_d: float,
                          cone_at_z_min: bool = True) -> cq.Workplane:
    """Create a 45-degree conical countersunk hole cutter (support-free FDM)."""
    cyl = (
        cq.Workplane("XY")
        .workplane(offset=z_min - 0.5)
        .center(cx, cy)
        .circle(hole_d / 2.0)
        .extrude(plate_thk + 1.0)
    )
    cone_h = max(0.35, (head_d - hole_d) / 2.0)
    if cone_at_z_min:
        cone = (
            cq.Workplane("XY")
            .workplane(offset=z_min - 0.05)
            .center(cx, cy)
            .circle(head_d / 2.0 + 0.05)
            .workplane(offset=cone_h + 0.05)
            .circle(hole_d / 2.0)
            .loft(combine=True)
        )
    else:
        z_top = z_min + plate_thk
        cone = (
            cq.Workplane("XY")
            .workplane(offset=z_top + 0.05)
            .center(cx, cy)
            .circle(head_d / 2.0 + 0.05)
            .workplane(offset=-(cone_h + 0.05))
            .circle(hole_d / 2.0)
            .loft(combine=True)
        )
    return cyl.union(cone)


def make_teardrop_x_bore(x_start: float, x_len: float, cy: float, z_ctr: float,
                         dia: float, peak_at_plus_z: bool = False,
                         truncate_tip: float = 0.0) -> cq.Workplane:
    """Create a horizontal X-axis circular bore with 45-deg teardrop roof gable.

    peak_at_plus_z=True points the roof toward +Z_asm (UP when printing back-down).
    truncate_tip clips the sharp apex by truncate_tip mm to keep outer wall margin
    while leaving only a tiny (< 0.9 mm) support-free bridge at the top.
    """
    r = dia / 2.0
    sign = 1.0 if peak_at_plus_z else -1.0
    bore = (
        cq.Workplane("YZ")
        .workplane(offset=x_start)
        .center(cy, z_ctr)
        .circle(r)
        .extrude(x_len)
    )
    d = r / math.sqrt(2.0)
    tip = r * math.sqrt(2.0)
    pts = [
        (cy - d, z_ctr + sign * d),
        (cy, z_ctr + sign * tip),
        (cy + d, z_ctr + sign * d),
    ]
    peak = (
        cq.Workplane("YZ")
        .workplane(offset=x_start)
        .polyline(pts)
        .close()
        .extrude(x_len)
    )
    if truncate_tip > 0.0:
        clip_h = truncate_tip + 0.5
        if peak_at_plus_z:
            clip = (
                cq.Workplane("YZ")
                .workplane(offset=x_start - 0.1)
                .center(cy, z_ctr + tip - truncate_tip + clip_h / 2.0)
                .rect(dia + 1.0, clip_h)
                .extrude(x_len + 0.2)
            )
        else:
            clip = (
                cq.Workplane("YZ")
                .workplane(offset=x_start - 0.1)
                .center(cy, z_ctr - tip + truncate_tip - clip_h / 2.0)
                .rect(dia + 1.0, clip_h)
                .extrude(x_len + 0.2)
            )
        peak = peak.cut(clip)
    return bore.union(peak)


def make_gabled_x_slot(x_start: float, x_len: float, cy: float, w_y: float,
                       z_ctr: float, h_z: float, peak_at_plus_z: bool = False) -> cq.Workplane:
    """Create a horizontal X-axis rectangular slot with 45-deg roof bevels."""
    sign = 1.0 if peak_at_plus_z else -1.0
    hy = w_y / 2.0
    hz = h_z / 2.0
    # Chamfer top corners at 45 deg for support-free bridging
    cham = min(0.85, hy * 0.45, hz * 0.65)
    if sign > 0:
        pts = [
            (cy - hy, z_ctr - hz),
            (cy + hy, z_ctr - hz),
            (cy + hy, z_ctr + hz - cham),
            (cy + hy - cham, z_ctr + hz),
            (cy - hy + cham, z_ctr + hz),
            (cy - hy, z_ctr + hz - cham),
        ]
    else:
        pts = [
            (cy - hy, z_ctr + hz),
            (cy + hy, z_ctr + hz),
            (cy + hy, z_ctr - hz + cham),
            (cy + hy - cham, z_ctr - hz),
            (cy - hy + cham, z_ctr - hz),
            (cy - hy, z_ctr - hz + cham),
        ]
    return (
        cq.Workplane("YZ")
        .workplane(offset=x_start)
        .polyline(pts)
        .close()
        .extrude(x_len)
    )


def make_gabled_y_slot(cx: float, w_x: float, y_start: float, y_len: float,
                       z_ctr: float, h_z: float, peak_at_plus_z: bool = False) -> cq.Workplane:
    """Create a horizontal Y-axis rectangular slot with 45-deg roof chamfers."""
    sign = 1.0 if peak_at_plus_z else -1.0
    hx = w_x / 2.0
    hz = h_z / 2.0
    cham = min(1.0, hx * 0.4, hz * 0.5)
    if sign > 0:
        pts = [
            (cx - hx, z_ctr - hz),
            (cx + hx, z_ctr - hz),
            (cx + hx, z_ctr + hz - cham),
            (cx + hx - cham, z_ctr + hz),
            (cx - hx + cham, z_ctr + hz),
            (cx - hx, z_ctr + hz - cham),
        ]
    else:
        pts = [
            (cx - hx, z_ctr + hz),
            (cx + hx, z_ctr + hz),
            (cx + hx, z_ctr - hz + cham),
            (cx + hx - cham, z_ctr - hz),
            (cx - hx + cham, z_ctr - hz),
            (cx - hx, z_ctr - hz + cham),
        ]
    return (
        cq.Workplane("XZ")
        .workplane(offset=-y_start)
        .polyline(pts)
        .close()
        .extrude(-y_len)
    )


def make_sma_dflat_y_bore(cx: float, y_start: float, y_len: float, z_ctr: float,
                          dia: float, flat_dist: float,
                          flat_at_plus_z: bool = True) -> cq.Workplane:
    """Create a Y-axis circular bore truncated by an anti-rotation D-flat.

    flat_at_plus_z=True places the flat at +Z_asm (support-free back-down print).
    """
    r = dia / 2.0
    sign = 1.0 if flat_at_plus_z else -1.0
    bore = (
        cq.Workplane("XZ")
        .workplane(offset=-y_start)
        .center(cx, z_ctr)
        .circle(r)
        .extrude(y_len)
    )
    # Keep material outside flat_dist from opposite side of circle:
    # chord offset from center = flat_dist - r
    flat_offset = flat_dist - r
    if flat_at_plus_z:
        z_cut = z_ctr + flat_offset
        cut_box = (
            cq.Workplane("XZ")
            .workplane(offset=-y_start - 0.1)
            .center(cx, z_cut + r)
            .rect(dia + 2.0, 2.0 * r)
            .extrude(y_len + 0.2)
        )
    else:
        z_cut = z_ctr - flat_offset
        cut_box = (
            cq.Workplane("XZ")
            .workplane(offset=-y_start - 0.1)
            .center(cx, z_cut - r)
            .rect(dia + 2.0, 2.0 * r)
            .extrude(y_len + 0.2)
        )
    return bore.cut(cut_box)


def _tab_specs_12() -> list[tuple[float, float, float, float]]:
    """Alignment tabs (cx, cy, wx, wy) on Piece 2 top mating into Piece 1 bottom."""
    x_tab = S.CASE_W / 2.0 - S.TAB_INSET_FROM_OUTER - S.TAB_THK / 2.0  # 28.60
    y_bot = S.TAB_INSET_FROM_OUTER + S.TAB_THK / 2.0                   # 1.40
    y_top = S.CASE_H - S.TAB_INSET_FROM_OUTER - S.TAB_THK / 2.0        # 82.60
    return [
        (-x_tab, 42.00, S.TAB_THK, 40.00),   # Left wall
        (+x_tab, 68.50, S.TAB_THK,  9.00),   # Right wall upper (clear of RESET)
        (+x_tab,  9.00, S.TAB_THK,  9.00),   # Right wall lower (clear of SW1)
        (-14.50, y_top, 11.00, S.TAB_THK),   # Top wall left of SMA
        (+14.50, y_top, 11.00, S.TAB_THK),   # Top wall right of SMA
        (-14.00, y_bot, 11.00, S.TAB_THK),   # Bottom wall left of centered USB-C
        (+14.00, y_bot, 11.00, S.TAB_THK),   # Bottom wall right of centered USB-C
    ]


def _tab_specs_23() -> list[tuple[float, float, float, float]]:
    """Alignment tabs (cx, cy, wx, wy) on Piece 3 top mating into Piece 2 bottom."""
    x_tab = S.CASE_W / 2.0 - S.TAB_INSET_FROM_OUTER - S.TAB_THK / 2.0  # 28.60
    y_bot = S.TAB_INSET_FROM_OUTER + S.TAB_THK / 2.0                   # 1.40
    y_top = S.CASE_H - S.TAB_INSET_FROM_OUTER - S.TAB_THK / 2.0        # 82.60
    return [
        (-x_tab, 42.00, S.TAB_THK, 38.00),   # Left wall
        (+x_tab, 42.00, S.TAB_THK, 38.00),   # Right wall
        (  0.00, y_top, 26.00, S.TAB_THK),   # Top wall
        (-23.50, y_bot,  5.00, S.TAB_THK),   # Bottom-left only (clear of slide-out door)
    ]


# ==============================================================================
# Piece 1A: Top_Dress_Cover (Z = 0.00 .. -5.40, prints FACE-DOWN on Z = 0.00)
# ==============================================================================
def build_top_dress_cover() -> cq.Workplane:
    h_dress = abs(S.Z_SPLIT_DRESS)  # 5.40
    body = make_rounded_box(S.CASE_W, S.CASE_H, h_dress, S.CORNER_R,
                            cx=0.0, cy=S.CASE_H / 2.0, z_min=S.Z_SPLIT_DRESS)

    # Outer front edge micro-chamfer for clean hand feel (0.4 mm)
    body = body.faces(">Z").edges().chamfer(0.40)

    # 1. Glass drop-in pocket (Z = 0.00 .. -2.15, leaves 0.45 mm air gap under glass)
    glass_pocket = make_rounded_box(
        S.WS_GLASS_POCKET_W, S.WS_GLASS_POCKET_H, abs(S.Z_LIP_TOP) + 0.5,
        S.WS_GLASS_R + 0.2, cx=S.WS_CX, cy=S.WS_CY, z_min=S.Z_LIP_TOP,
    )
    body = body.cut(glass_pocket)

    # 2. 45-deg corbelled zero-pressure under-screen lip (Z = -2.15 .. -3.85)
    #    In face-down print orientation (-Z UP), narrowing upward is 45-deg support-free.
    corbel = (
        cq.Workplane("XY")
        .workplane(offset=S.Z_LIP_TOP)
        .center(S.WS_CX, S.WS_CY)
        .rect(S.WS_GLASS_POCKET_W, S.WS_GLASS_POCKET_H)
        .workplane(offset=-S.Z_LIP_CORBEL_H)
        .rect(S.WS_LIP_OPEN_W, S.WS_LIP_OPEN_H)
        .loft(combine=True)
    )
    body = body.cut(corbel)

    # 3. Lip throat (Z = -3.85 .. -4.25, 50.10 x 68.50)
    throat = make_rounded_box(
        S.WS_LIP_OPEN_W, S.WS_LIP_OPEN_H, S.Z_LIP_THROAT_TOP - S.Z_LIP_THROAT_BOT + 0.05,
        radius=1.2, cx=S.WS_CX, cy=S.WS_CY, z_min=S.Z_LIP_THROAT_BOT,
    )
    body = body.cut(throat)

    # 4. Lower skirt rabbet interior (Z = -5.40 .. -4.25, leaves 1.30 mm outer skirt)
    rabbet_w = S.CASE_W - 2.0 * S.DRESS_SKIRT_THK   # 57.40
    rabbet_h = S.CASE_H - 2.0 * S.DRESS_SKIRT_THK   # 81.40
    rabbet_r = max(0.5, S.CORNER_R - S.DRESS_SKIRT_THK)  # 3.20
    rabbet = make_rounded_box(
        rabbet_w, rabbet_h, abs(S.Z_SPLIT_DRESS - S.Z_LIP_THROAT_BOT) + 0.5,
        radius=rabbet_r, cx=0.0, cy=S.CASE_H / 2.0, z_min=S.Z_SPLIT_DRESS - 0.5,
    )
    body = body.cut(rabbet)

    # 5. Right-wall open-bottom MicroSD U-notch (Y = 30.50..44.00, Z = -5.60..-3.60)
    sd_cy = (S.WS_SD_Y0 + S.WS_SD_Y1) / 2.0
    sd_wy = S.WS_SD_Y1 - S.WS_SD_Y0
    sd_z_top = S.WS_SD_Z_CTR + S.WS_SD_H / 2.0   # -3.60
    sd_z_bot = S.Z_SPLIT_DRESS - 0.20            # -5.60 (open bottom on dress cover)
    sd_cut = (
        cq.Workplane("XY")
        .workplane(offset=sd_z_bot)
        .center((S.WS_PCBA_W / 2.0 + 0.5 + S.CASE_W / 2.0 + 0.5) / 2.0, sd_cy)
        .rect(S.CASE_W / 2.0 - S.WS_PCBA_W / 2.0, sd_wy)
        .extrude(sd_z_top - sd_z_bot)
    )
    body = body.cut(sd_cut)

    #    Outer MicroSD fingernail scoop on +X wall (support-free shallow arc)
    sd_scoop = (
        cq.Workplane("YZ")
        .workplane(offset=S.CASE_W / 2.0 - 0.85)
        .center(sd_cy, -4.20)
        .ellipse(sd_wy / 2.0 - 0.5, 1.30)
        .extrude(1.50)
    )
    body = body.cut(sd_scoop)

    # 6. Vertical drop-in SW1 closing cap tab (closes Support_Frame U-notch w/ ZERO bridging)
    sw1_tab_wy = S.WS_SW1_SLOT_W - 2.0 * S.SW1_CAP_TAB_CLEAR   # 7.60 (Y = 16.70 .. 24.30)
    sw1_tab_z_bot = S.WS_SW1_Z_CTR + S.WS_SW1_SLOT_H / 2.0     # -7.00 (1.60 below Z_SPLIT_DRESS)
    sw1_cap_tab = (
        cq.Workplane("XY")
        .workplane(offset=sw1_tab_z_bot)
        .center(S.X_IN + S.WALL_SIDE / 2.0, S.WS_SW1_Y_CTR)
        .rect(S.WALL_SIDE, sw1_tab_wy)
        .extrude(S.Z_LIP_THROAT_BOT - sw1_tab_z_bot + 0.05)
    )
    body = body.union(sw1_cap_tab)

    return body


# ==============================================================================
# Piece 1B: Waveshare_Support_Frame (Z = -5.40 .. -13.00, prints BACK-DOWN)
# ==============================================================================
def build_waveshare_support_frame() -> cq.Workplane:
    h_frame = abs(S.Z_SPLIT_12 - S.Z_SPLIT_DRESS)  # 7.60
    body = make_rounded_box(S.CASE_W, S.CASE_H, h_frame, S.CORNER_R,
                            cx=0.0, cy=S.CASE_H / 2.0, z_min=S.Z_SPLIT_12)

    cav_r = max(0.5, S.CORNER_R - S.WALL_SIDE)
    cavity = make_rounded_box(
        S.CAVITY_W, S.CAVITY_H, h_frame + 1.0,
        radius=cav_r, cx=0.0, cy=S.CASE_H / 2.0, z_min=S.Z_SPLIT_12 - 0.5,
    )
    body = body.cut(cavity)

    # 1. Upward inner alignment lip (Z = -5.40 .. -4.45) telescoping into Top_Dress_Cover
    lip_outer_w = S.CASE_W - 2.0 * (S.DRESS_SKIRT_THK + S.TAB_CLEAR)  # 57.00
    lip_outer_h = S.CASE_H - 2.0 * (S.DRESS_SKIRT_THK + S.TAB_CLEAR)  # 81.00
    lip_outer_r = max(0.5, S.CORNER_R - S.DRESS_SKIRT_THK - S.TAB_CLEAR)  # 3.00
    lip_ring = make_rounded_box(
        lip_outer_w, lip_outer_h, S.DRESS_LIP_H + 0.05,
        radius=lip_outer_r, cx=0.0, cy=S.CASE_H / 2.0, z_min=S.Z_SPLIT_DRESS - 0.05,
    )
    lip_cav = make_rounded_box(
        S.CAVITY_W, S.CAVITY_H, S.DRESS_LIP_H + 0.50,
        radius=cav_r, cx=0.0, cy=S.CASE_H / 2.0, z_min=S.Z_SPLIT_DRESS - 0.10,
    )
    lip = lip_ring.cut(lip_cav)
    # Omit lip across right-wall MicroSD, SW1 cap tab, and bottom 2.8B USB-C openings
    sd_lip_cut = (
        cq.Workplane("XY")
        .workplane(offset=S.Z_SPLIT_DRESS - 0.20)
        .center(28.0, (S.DRESS_LIP_SKIP_SD[0] + S.DRESS_LIP_SKIP_SD[1]) / 2.0)
        .rect(6.0, S.DRESS_LIP_SKIP_SD[1] - S.DRESS_LIP_SKIP_SD[0])
        .extrude(S.DRESS_LIP_H + 0.60)
    )
    sw1_lip_cut = (
        cq.Workplane("XY")
        .workplane(offset=S.Z_SPLIT_DRESS - 0.20)
        .center(28.0, (S.DRESS_LIP_SKIP_SW1[0] + S.DRESS_LIP_SKIP_SW1[1]) / 2.0)
        .rect(6.0, S.DRESS_LIP_SKIP_SW1[1] - S.DRESS_LIP_SKIP_SW1[0])
        .extrude(S.DRESS_LIP_H + 0.60)
    )
    usbc_lip_cut = (
        cq.Workplane("XY")
        .workplane(offset=S.Z_SPLIT_DRESS - 0.20)
        .center(S.WS_USBC_X, 2.0)
        .rect(S.DRESS_LIP_SKIP_USBC[1] - S.DRESS_LIP_SKIP_USBC[0], 6.0)
        .extrude(S.DRESS_LIP_H + 0.60)
    )
    body = body.union(lip.cut(sd_lip_cut).cut(sw1_lip_cut).cut(usbc_lip_cut))

    # 2. Four corner standoff landing ledges (Z = -13.00 .. -11.27, FLAT on print bed!)
    shelf_thk = S.Z_WS_POST_BOT - S.Z_SPLIT_12  # 1.73
    for px, py in S.M2_POSTS_ALL:
        sx = 1.0 if px > 0 else -1.0
        sy = 1.0 if py > S.WS_CY else -1.0
        x_in = px - sx * 3.40
        x_out = sx * (S.X_IN + 0.60)
        y_in = py - sy * 3.40
        y_out = S.Y_IN_MAX + 0.60 if sy > 0 else S.Y_IN_MIN - 0.60
        ledge = (
            cq.Workplane("XY")
            .workplane(offset=S.Z_SPLIT_12)
            .center((x_in + x_out) / 2.0, (y_in + y_out) / 2.0)
            .rect(abs(x_out - x_in), abs(y_out - y_in))
            .extrude(shelf_thk)
        )
        boss = (
            cq.Workplane("XY")
            .workplane(offset=S.Z_SPLIT_12)
            .center(px, py)
            .circle(3.40)
            .extrude(shelf_thk)
        )
        collar = (
            cq.Workplane("XY")
            .workplane(offset=S.Z_WS_POST_BOT)
            .center(px, py)
            .circle(S.WS_POST_COLLAR_OD / 2.0)
            .extrude(S.WS_POST_COLLAR_H)
        )
        body = body.union(ledge).union(boss).union(collar)

    # Re-trim any ledge overhang outside outer perimeter
    outer_clip = make_rounded_box(S.CASE_W, S.CASE_H, h_frame + S.DRESS_LIP_H + 1.0,
                                  S.CORNER_R, cx=0.0, cy=S.CASE_H / 2.0,
                                  z_min=S.Z_SPLIT_12 - 0.5)
    body = body.intersect(outer_clip)

    # Cut post-collar ID bores (Dia 4.40 mm for Dia 4.00 mm brass posts)
    for px, py in S.M2_POSTS_ALL:
        id_bore = (
            cq.Workplane("XY")
            .workplane(offset=S.Z_WS_POST_BOT - 0.05)
            .center(px, py)
            .circle(S.WS_POST_COLLAR_ID / 2.0)
            .extrude(S.WS_POST_COLLAR_H + 0.50)
        )
        body = body.cut(id_bore)

    # All 4 corners (TL, TR, BL, BR): plain Dia 2.30 mm M2 through-stack holes!
    for px, py in S.M2_POSTS_ALL:
        hole = (
            cq.Workplane("XY")
            .workplane(offset=S.Z_SPLIT_12 - 0.5)
            .center(px, py)
            .circle(S.HOLE_CLEAR_M2 / 2.0)
            .extrude(shelf_thk + 1.5)
        )
        body = body.cut(hole)

    # 3. Right-wall cutouts (+X; pure round button bores, open-top SW1 U-notch)
    #    RESET & BOOT pure round Dia 4.00 mm horizontal bores (no teardrop)
    for by in (S.WS_RESET_Y, S.WS_BOOT_Y):
        btn_bore = (
            cq.Workplane("YZ")
            .workplane(offset=S.X_IN - 0.5)
            .center(by, S.WS_BTN_Z_CTR)
            .circle(S.WS_BTN_BORE_DIA / 2.0)
            .extrude(S.WALL_SIDE + 1.5)
        )
        body = body.cut(btn_bore)

    #    Shallow open-top MicroSD bottom skim U-notch (Z = -5.80 .. -5.40)
    sd_cy = (S.WS_SD_Y0 + S.WS_SD_Y1) / 2.0
    sd_wy = S.WS_SD_Y1 - S.WS_SD_Y0
    sd_z_bot = S.WS_SD_Z_CTR - S.WS_SD_H / 2.0  # -5.80
    sd_rim_cut = (
        cq.Workplane("XY")
        .workplane(offset=sd_z_bot)
        .center(S.X_IN + S.WALL_SIDE / 2.0, sd_cy)
        .rect(S.WALL_SIDE + 1.5, sd_wy)
        .extrude(S.Z_SPLIT_DRESS - sd_z_bot + 0.40)
    )
    body = body.cut(sd_rim_cut)

    #    Onboard SW1 open-top U-notch (Z = -10.40 .. -5.40, closed by Top_Dress_Cover cap tab)
    sw1_z_bot = S.WS_SW1_Z_CTR - S.WS_SW1_SLOT_H / 2.0  # -10.40
    sw1_cut = (
        cq.Workplane("XY")
        .workplane(offset=sw1_z_bot)
        .center(S.X_IN + S.WALL_SIDE / 2.0, S.WS_SW1_Y_CTR)
        .rect(S.WALL_SIDE + 1.5, S.WS_SW1_SLOT_W)
        .extrude(S.Z_SPLIT_DRESS - sw1_z_bot + 0.40)
    )
    body = body.cut(sw1_cut)

    # 4. Bottom-wall 2.8B USB-C open-top U-notch (-Y; Z = -11.90 .. -5.40)
    usbc_z_bot = S.WS_USBC_Z_CTR - S.WS_USBC_H / 2.0  # -11.90
    usbc_cut = (
        cq.Workplane("XY")
        .workplane(offset=usbc_z_bot)
        .center(S.WS_USBC_X, S.WALL_BOT / 2.0)
        .rect(S.WS_USBC_W, S.WALL_BOT + 1.5)
        .extrude(S.Z_SPLIT_DRESS - usbc_z_bot + 0.40)
    )
    body = body.cut(usbc_cut)

    # 5. Inter-deck alignment step recesses on Z = -13.00 (receiving Piece 2 upward tabs)
    for cx, cy, wx, wy in _tab_specs_12():
        rec = (
            cq.Workplane("XY")
            .workplane(offset=S.Z_SPLIT_12 - 0.05)
            .center(cx, cy)
            .rect(wx + 2.0 * S.TAB_CLEAR, wy + 2.0 * S.TAB_CLEAR)
            .extrude(S.TAB_RECESS_DEPTH + 0.05)
        )
        body = body.cut(rec)

    return body


# ==============================================================================
# Piece 2: Mid_Electronics_Box (Z = -13.00 .. -25.50, prints back-down)
# ==============================================================================
def build_mid_electronics_box() -> cq.Workplane:
    h_box = S.Z_SPLIT_12 - S.Z_SPLIT_23  # 12.50
    body = make_rounded_box(S.CASE_W, S.CASE_H, h_box, S.CORNER_R,
                            cx=0.0, cy=S.CASE_H / 2.0, z_min=S.Z_SPLIT_23)

    # Cut open electronics bay (Z = -23.50 .. -13.00), leaving 2.00 mm solid floor
    cav_r = max(0.5, S.CORNER_R - S.WALL_SIDE)
    cavity = make_rounded_box(
        S.CAVITY_W, S.CAVITY_H, S.Z_SPLIT_12 - S.Z_MID_FLOOR_TOP + 0.5,
        radius=cav_r, cx=0.0, cy=S.CASE_H / 2.0, z_min=S.Z_MID_FLOOR_TOP,
    )
    body = body.cut(cavity)

    # 1. Local thickened top-center SMA-F bulkhead pad (X = -7..+7, Y = 80.5..84.0)
    sma_pad = (
        cq.Workplane("XY")
        .workplane(offset=S.Z_MID_FLOOR_TOP)
        .center(S.SMA_X, S.CASE_H - S.SMA_PAD_THK / 2.0)
        .rect(S.SMA_PAD_W, S.SMA_PAD_THK)
        .extrude(S.Z_SPLIT_12 - S.Z_MID_FLOOR_TOP)
    )
    body = body.union(sma_pad)

    # 2. All FOUR full-height M2 stack through-pillars (TL, TR, BL, BR)
    for px, py in S.M2_POSTS_ALL:
        pillar = (
            cq.Workplane("XY")
            .workplane(offset=S.Z_MID_FLOOR_TOP)
            .center(px, py)
            .circle(S.RUTHEX_M2_BOSS / 2.0)
            .extrude(S.Z_SPLIT_12 - S.Z_MID_FLOOR_TOP)
        )
        sx = 1.0 if px > 0 else -1.0
        sy = 1.0 if py > S.WS_CY else -1.0
        wx_web = abs(sx * S.X_IN - px) + 1.5
        wy_web = abs((S.Y_IN_MAX if sy > 0 else S.Y_IN_MIN) - py) + 1.5
        web_x = (
            cq.Workplane("XY")
            .workplane(offset=S.Z_MID_FLOOR_TOP)
            .center((px + sx * S.X_IN) / 2.0, py)
            .rect(wx_web, S.RUTHEX_M2_BOSS * 0.85)
            .extrude(S.Z_SPLIT_12 - S.Z_MID_FLOOR_TOP)
        )
        web_y = (
            cq.Workplane("XY")
            .workplane(offset=S.Z_MID_FLOOR_TOP)
            .center(px, (py + (S.Y_IN_MAX if sy > 0 else S.Y_IN_MIN)) / 2.0)
            .rect(S.RUTHEX_M2_BOSS * 0.85, wy_web)
            .extrude(S.Z_SPLIT_12 - S.Z_MID_FLOOR_TOP)
        )
        body = body.union(pillar).union(web_x).union(web_y)

    # 3. Bare UM980 4 x floor standoffs (1.50 mm tall, OD 5.20 mm, 20 x 31 mm exact pitch)
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            hx = S.UM_CX + sx * S.UM_HOLE_DX / 2.0
            hy = S.UM_PCB_CY + sy * S.UM_HOLE_DY / 2.0
            so = (
                cq.Workplane("XY")
                .workplane(offset=S.Z_MID_FLOOR_TOP)
                .center(hx, hy)
                .circle(S.UM_STANDOFF_OD / 2.0)
                .extrude(S.UM_STANDOFF_H)
            )
            body = body.union(so)

    # 4. TPS63020 landscape elevated cradle (Upper-Right, 26 x 18 mm) + 4 corner nubs
    tps_pad = (
        cq.Workplane("XY")
        .workplane(offset=S.Z_MID_FLOOR_TOP)
        .center(S.TPS_CX, S.TPS_CY)
        .rect(S.TPS_W - 2.4, S.TPS_H - 2.4)
        .extrude(S.TPS_CRADLE_H)
    )
    body = body.union(tps_pad)
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            nx = S.TPS_CX + sx * (S.TPS_W / 2.0 - 2.50)
            ny = S.TPS_CY + sy * (S.TPS_H / 2.0 + 0.75)
            nub_y = (
                cq.Workplane("XY")
                .workplane(offset=S.Z_MID_FLOOR_TOP)
                .center(nx, ny)
                .rect(3.80, 1.00)
                .extrude(S.TPS_CRADLE_H + 2.20)
            )
            body = body.union(nub_y)

    # 5. CR2032 split C-clip retaining cradle (Upper-Left, gap at 255 deg for tail)
    c_outer = (
        cq.Workplane("XY")
        .workplane(offset=S.Z_MID_FLOOR_TOP)
        .center(S.RTC_CX, S.RTC_CY)
        .circle(S.RTC_CRADLE_OD / 2.0)
        .extrude(S.RTC_CRADLE_H)
    )
    c_inner = (
        cq.Workplane("XY")
        .workplane(offset=S.Z_MID_FLOOR_TOP - 0.1)
        .center(S.RTC_CX, S.RTC_CY)
        .circle(S.RTC_CRADLE_ID / 2.0)
        .extrude(S.RTC_CRADLE_H + 0.5)
    )
    c_ring = c_outer.cut(c_inner)
    gap = (
        cq.Workplane("XY")
        .workplane(offset=S.Z_MID_FLOOR_TOP - 0.1)
        .center(S.RTC_CX, S.RTC_CY)
        .transformed(rotate=(0, 0, S.RTC_GAP_ANGLE_DEG))
        .center(S.RTC_CRADLE_OD / 2.0, 0.0)
        .rect(10.0, S.RTC_GAP_WIDTH)
        .extrude(S.RTC_CRADLE_H + 0.5)
    )
    body = body.union(c_ring.cut(gap))

    # 6. Upward alignment tabs (Z = -13.00 .. -11.80) mating into Piece 1 recesses
    for cx, cy, wx, wy in _tab_specs_12():
        tab = (
            cq.Workplane("XY")
            .workplane(offset=S.Z_SPLIT_12 - 0.05)
            .center(cx, cy)
            .rect(wx, wy)
            .extrude(S.TAB_H + 0.05)
        )
        body = body.union(tab)

    # Trim outer envelope before cutouts
    outer_clip = make_rounded_box(S.CASE_W, S.CASE_H, h_box + S.TAB_H + 1.0, S.CORNER_R,
                                  cx=0.0, cy=S.CASE_H / 2.0, z_min=S.Z_SPLIT_23)
    body = body.intersect(outer_clip)

    # 7. Centered UM980_Bare USB-C cutout (-Y, aligned X = 0.00 below 2.8B USB-C!)
    body = body.cut(
        make_gabled_y_slot(S.UM_CX, S.UM_USBC_W, -0.5, S.WALL_BOT + 1.5,
                           S.UM_USBC_Z_CTR, S.UM_USBC_H, peak_at_plus_z=True)
    )

    # 8. UM980 4 x M2 floor + standoff mounting holes (45-deg CSK from underside)
    total_um_thk = S.Z_MID_FLOOR_THK + S.UM_STANDOFF_H
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            hx = S.UM_CX + sx * S.UM_HOLE_DX / 2.0
            hy = S.UM_PCB_CY + sy * S.UM_HOLE_DY / 2.0
            body = body.cut(
                make_csk_cone_through(hx, hy, S.Z_SPLIT_23, total_um_thk,
                                      S.HOLE_CLEAR_M2, S.M2_CSK_HEAD_D,
                                      cone_at_z_min=True)
            )

    # 9. Vertical BAT_SLOT floor pass-through (4.20 x 9.50 mm in open bottom-left bay)
    body = body.cut(
        make_stadium_slot(S.BAT_SLOT_CX, S.BAT_SLOT_CY,
                          S.BAT_SLOT_W, S.BAT_SLOT_H,
                          S.Z_SPLIT_23 - 0.5, S.Z_MID_FLOOR_THK + 1.0)
    )

    # 10. Top-Center SMA-F bulkhead bore w/ bottom (-Z) anti-rotation D-flat (round, no teardrop)
    body = body.cut(
        make_sma_dflat_y_bore(S.SMA_X, S.CASE_H + 0.5, S.SMA_PAD_THK + 1.5,
                              S.SMA_Z, S.SMA_BORE_DIA, S.SMA_FLAT,
                              flat_at_plus_z=False)
    )

    # 11. All FOUR M2 stack through-bores (TL, TR, BL, BR)
    for px, py in S.M2_POSTS_ALL:
        bore = (
            cq.Workplane("XY")
            .workplane(offset=S.Z_SPLIT_23 - 0.5)
            .center(px, py)
            .circle(S.HOLE_CLEAR_M2 / 2.0)
            .extrude(h_box + S.TAB_H + 1.0)
        )
        body = body.cut(bore)

    # 12. Bottom rim alignment recesses on Z = -25.50 (receiving Piece 3 upward tabs)
    for cx, cy, wx, wy in _tab_specs_23():
        rec = (
            cq.Workplane("XY")
            .workplane(offset=S.Z_SPLIT_23 - 0.05)
            .center(cx, cy)
            .rect(wx + 2.0 * S.TAB_CLEAR, wy + 2.0 * S.TAB_CLEAR)
            .extrude(1.10 + 0.05)
        )
        body = body.cut(rec)

    return body


# ==============================================================================
# Piece 3: Battery_Ring (Z = -25.50 .. -37.00, prints back-down on Z = -37.00)
# ==============================================================================
def build_battery_ring() -> cq.Workplane:
    h_ring = S.BAT_RING_H  # 11.50
    body = make_rounded_box(S.CASE_W, S.CASE_H, h_ring, S.CORNER_R,
                            cx=0.0, cy=S.CASE_H / 2.0, z_min=S.Z_SPLIT_23 - h_ring)

    cav_r = max(0.5, S.CORNER_R - S.WALL_SIDE)
    cavity = make_rounded_box(
        S.CAVITY_W, S.CAVITY_H, h_ring + 1.0, radius=cav_r,
        cx=0.0, cy=S.CASE_H / 2.0, z_min=S.Z_SPLIT_34 - 0.5,
    )
    body = body.cut(cavity)

    # Corner posts inside ring (ALL 4 use flat inner D-profile at |X| = 18.20 for slide-out)
    for px, py in S.M2_POSTS_ALL:
        boss = (
            cq.Workplane("XY")
            .workplane(offset=S.Z_SPLIT_34)
            .center(px, py)
            .circle(S.RUTHEX_M2_BOSS / 2.0)
            .extrude(h_ring)
        )
        sx = 1.0 if px > 0 else -1.0
        sy = 1.0 if py > S.WS_CY else -1.0
        wx_web = abs(sx * S.X_IN - px) + 1.5
        wy_web = abs((S.Y_IN_MAX if sy > 0 else S.Y_IN_MIN) - py) + 1.5
        web_x = (
            cq.Workplane("XY")
            .workplane(offset=S.Z_SPLIT_34)
            .center((px + sx * S.X_IN) / 2.0, py)
            .rect(wx_web, S.RUTHEX_M2_BOSS * 0.85)
            .extrude(h_ring)
        )
        web_y = (
            cq.Workplane("XY")
            .workplane(offset=S.Z_SPLIT_34)
            .center(px, (py + (S.Y_IN_MAX if sy > 0 else S.Y_IN_MIN)) / 2.0)
            .rect(S.RUTHEX_M2_BOSS * 0.85, wy_web)
            .extrude(h_ring)
        )
        body = body.union(boss).union(web_x).union(web_y)

    # Right-side horizontal M2 Ruthex insert anchor block (X = 18.20..28.00, Y = 2.00..7.50)
    ins_blk = (
        cq.Workplane("XY")
        .workplane(offset=S.Z_SPLIT_34)
        .center((S.BAT_BAY_W / 2.0 + 28.00) / 2.0, (2.00 + 7.50) / 2.0)
        .rect(28.00 - S.BAT_BAY_W / 2.0, 5.50)
        .extrude(h_ring)
    )
    body = body.union(ins_blk)

    # Continuous interior side guide walls (prevent 3000 mAh LiPo twisting on removal)
    #   Left starts at Y = DOOR_CATCH_Y1 (4.50) behind catch pocket; right starts at Y = 2.50.
    half_bay = S.BAT_BAY_W / 2.0                                # 18.20
    gw_thk = S.BAT_GUIDE_WALL_THK                               # 1.60
    gw_left = (
        cq.Workplane("XY")
        .workplane(offset=S.Z_SPLIT_34)
        .center(-half_bay - gw_thk / 2.0, (S.DOOR_CATCH_Y1 + S.Y_IN_MAX) / 2.0)
        .rect(gw_thk, S.Y_IN_MAX - S.DOOR_CATCH_Y1)
        .extrude(h_ring)
    )
    gw_right = (
        cq.Workplane("XY")
        .workplane(offset=S.Z_SPLIT_34)
        .center(half_bay + gw_thk / 2.0, (S.WALL_BOT + S.Y_IN_MAX) / 2.0)
        .rect(gw_thk, S.Y_IN_MAX - S.WALL_BOT)
        .extrude(h_ring)
    )
    body = body.union(gw_left).union(gw_right)

    # Mid-span lateral stiffening ribs connecting guide walls to outer perimeter walls
    rib_x_out = S.X_IN + 0.20
    rib_x_in = half_bay + gw_thk - 0.20
    rib_w = rib_x_out - rib_x_in
    rib_cx = (rib_x_in + rib_x_out) / 2.0
    for sx in (-1.0, 1.0):
        rib = (
            cq.Workplane("XY")
            .workplane(offset=S.Z_SPLIT_34)
            .center(sx * rib_cx, S.BAT_GUIDE_RIB_Y)
            .rect(rib_w, gw_thk)
            .extrude(h_ring)
        )
        body = body.union(rib)

    # Upward alignment tabs (Z = -25.50 .. -24.60, 0.90 mm tall)
    for cx, cy, wx, wy in _tab_specs_23():
        tab = (
            cq.Workplane("XY")
            .workplane(offset=S.Z_SPLIT_23 - 0.05)
            .center(cx, cy)
            .rect(wx, wy)
            .extrude(0.90 + 0.05)
        )
        body = body.union(tab)

    # Trim outer envelope
    outer_clip = make_rounded_box(S.CASE_W, S.CASE_H, h_ring + 1.5, S.CORNER_R,
                                  cx=0.0, cy=S.CASE_H / 2.0, z_min=S.Z_SPLIT_34)
    body = body.intersect(outer_clip)

    # Full-length slide-out LiPo tunnel (X = -18.20..+18.20, Y = -0.50..81.50)
    #   Creates flat D-profile inner faces on ALL 4 corner posts for bottom-exit swap!
    slide_tunnel = (
        cq.Workplane("XY")
        .workplane(offset=S.Z_SPLIT_34 - 0.5)
        .center(0.0, (S.Y_IN_MAX - 0.50) / 2.0)
        .rect(S.BAT_BAY_W, S.Y_IN_MAX + 0.50)
        .extrude(h_ring + 2.0)
    )
    body = body.cut(slide_tunnel)

    # Bottom door outer rabbet opening (X = -18.20..+25.20, Y = -0.50..2.50)
    door_cut = (
        cq.Workplane("XY")
        .workplane(offset=S.Z_SPLIT_34 - 0.5)
        .center((S.DOOR_OPEN_X0 + S.DOOR_OPEN_X1) / 2.0, 1.00)
        .rect(S.DOOR_OPEN_X1 - S.DOOR_OPEN_X0, 3.00)
        .extrude(h_ring + 2.0)
    )
    body = body.cut(door_cut)

    # Left interior catch pocket for Battery_Door_Bottom L-hook (X = -20.70..-18.20, Y = 2.50..4.50)
    catch_cut = (
        cq.Workplane("XY")
        .workplane(offset=S.Z_SPLIT_34 - 0.5)
        .center((S.DOOR_CATCH_X0 + S.DOOR_OPEN_X0) / 2.0, (S.WALL_BOT + S.DOOR_CATCH_Y1) / 2.0)
        .rect(S.DOOR_OPEN_X0 - S.DOOR_CATCH_X0, S.DOOR_CATCH_Y1 - S.WALL_BOT)
        .extrude(h_ring + 2.0)
    )
    body = body.cut(catch_cut)

    # Horizontal M2 Ruthex insert bore along +Y (Dia 3.20 x 5.00 mm at X=+22.20, Z=-31.25)
    ins_bore = (
        cq.Workplane("XZ")
        .workplane(offset=-2.40)
        .center(S.DOOR_INSERT_X, S.DOOR_INSERT_Z)
        .circle(S.RUTHEX_M2_OD / 2.0)
        .extrude(-5.10)
    )
    body = body.cut(ins_bore)

    # ALL FOUR corner posts: plain Dia 2.30 mm M2 through-stack bores
    for px, py in S.M2_POSTS_ALL:
        bore = (
            cq.Workplane("XY")
            .workplane(offset=S.Z_SPLIT_34 - 0.5)
            .center(px, py)
            .circle(S.HOLE_CLEAR_M2 / 2.0)
            .extrude(h_ring + 2.0)
        )
        body = body.cut(bore)

    return body


# ==============================================================================
# Piece 4: Battery_Door_Bottom (Option A field-swappable slide-out door)
# ==============================================================================
def build_battery_door_bottom() -> cq.Workplane:
    """Bottom (-Y) door w/ left L-hook, partial-height shelf, right guide tab, & 1x M2 CSK."""
    h_door = S.DOOR_Z_MAX - S.DOOR_Z_MIN  # 11.10 (prints upright on Z = -36.80)
    x0 = S.DOOR_OPEN_X0 + S.DOOR_CLEAR    # -18.00
    x1 = S.DOOR_OPEN_X1 - S.DOOR_CLEAR    # +25.00
    pts = [
        (x0, 0.00),
        (x1, 0.00),
        (x1, S.DOOR_THK),
        (18.00, S.DOOR_THK),
        (18.00, 4.20),
        (16.20, 4.20),
        (16.20, S.DOOR_THK),
        (-16.20, S.DOOR_THK),
        (-16.20, 4.30),
        (-20.40, 4.30),
        (-20.40, 2.70),
        (x0, 2.70),
    ]
    door = (
        cq.Workplane("XY")
        .workplane(offset=S.DOOR_Z_MIN)
        .polyline(pts)
        .close()
        .extrude(h_door)
    )
    # Partial-height retention shelf (Z = -36.80..-33.20, flat on bed -> support-free).
    # Leaves 7.70 mm vertical headroom (-33.20..-25.50) and full left corner open
    # beneath BAT_SLOT for the Waveshare extension cable & mated inline connector.
    shelf_y0 = S.DOOR_THK - 0.10
    shelf = (
        cq.Workplane("XY")
        .workplane(offset=S.DOOR_Z_MIN)
        .center((S.DOOR_SHELF_X0 + S.DOOR_SHELF_X1) / 2.0,
                (shelf_y0 + S.DOOR_SHELF_Y1) / 2.0)
        .rect(S.DOOR_SHELF_X1 - S.DOOR_SHELF_X0, S.DOOR_SHELF_Y1 - shelf_y0)
        .extrude(S.DOOR_SHELF_H)
    )
    door = door.union(shelf)

    # Horizontal M2 CSK bore along +Y at (X=+22.20, Z=-31.25), cone widening at Y=0.00
    cyl = (
        cq.Workplane("XZ")
        .workplane(offset=0.50)
        .center(S.DOOR_INSERT_X, S.DOOR_INSERT_Z)
        .circle(S.HOLE_CLEAR_M2 / 2.0)
        .extrude(-(S.DOOR_THK + 1.0))
    )
    cone_h = (S.M2_CSK_HEAD_D - S.HOLE_CLEAR_M2) / 2.0
    cone = (
        cq.Workplane("XZ")
        .workplane(offset=0.05)
        .center(S.DOOR_INSERT_X, S.DOOR_INSERT_Z)
        .circle(S.M2_CSK_HEAD_D / 2.0 + 0.05)
        .workplane(offset=-(cone_h + 0.05))
        .circle(S.HOLE_CLEAR_M2 / 2.0)
        .loft(combine=True)
    )
    return door.cut(cyl.union(cone))


# ==============================================================================
# Piece 4: Interchangeable Battery_Back_Cover Variants + Belt_Clip_Arm
# ==============================================================================
def _add_cover_csk_holes(plate: cq.Workplane, z_outer: float, thk: float) -> cq.Workplane:
    """Cut 4 symmetric 45-deg M2 CSK bores matching 40.9 x 59.7 mm grid."""
    for px, py in S.M2_POSTS_ALL:
        plate = plate.cut(
            make_csk_cone_through(px, py, z_outer, thk,
                                  S.HOLE_CLEAR_M2, S.M2_CSK_HEAD_D,
                                  cone_at_z_min=True)
        )
    return plate


def build_battery_cover_flat() -> cq.Workplane:
    """4A: Clean 2.50 mm flat rear cover (prints flat on Z = -39.50)."""
    plate = make_rounded_box(S.CASE_W, S.CASE_H, S.COVER_FLAT_THK, S.CORNER_R,
                             cx=0.0, cy=S.CASE_H / 2.0, z_min=S.Z_REAR_OUTER_FLAT)
    plate = plate.faces("<Z").edges().chamfer(0.50)
    return _add_cover_csk_holes(plate, S.Z_REAR_OUTER_FLAT, S.COVER_FLAT_THK)


def build_battery_cover_pole() -> cq.Workplane:
    """4B: Pole cover w/ 1/4"-20 Ruthex boss + anti-rotation pin bore (prints face-down)."""
    plate = make_rounded_box(S.CASE_W, S.CASE_H, S.COVER_FLAT_THK, S.CORNER_R,
                             cx=0.0, cy=S.CASE_H / 2.0, z_min=S.Z_REAR_OUTER_FLAT)
    plate = _add_cover_csk_holes(plate, S.Z_REAR_OUTER_FLAT, S.COVER_FLAT_THK)

    # Reinforced stadium boss protruding -Z from Z = -39.50 to -52.50
    boss = make_stadium_slot(0.0, S.POLE_BOSS_CY,
                             S.POLE_BOSS_W, S.POLE_BOSS_H,
                             S.Z_REAR_OUTER_FLAT - S.POLE_BOSS_PROTRUDE,
                             S.POLE_BOSS_PROTRUDE + 0.1)
    # 45-deg base flare where boss meets rear plate for structural stiffness
    flare = (
        cq.Workplane("XY")
        .workplane(offset=S.Z_REAR_OUTER_FLAT + 0.05)
        .center(0.0, S.POLE_BOSS_CY)
        .rect(S.POLE_BOSS_W + 2.4, S.POLE_BOSS_H + 2.4)
        .workplane(offset=-1.25)
        .rect(S.POLE_BOSS_W - 0.6, S.POLE_BOSS_H - 0.6)
        .loft(combine=True)
    )
    body = plate.union(boss).union(flare)

    # 1/4"-20 Ruthex pocket (Dia 8.00 x 13.70 mm) open to rear face (-Z)
    z_boss_outer = S.Z_REAR_OUTER_FLAT - S.POLE_BOSS_PROTRUDE  # -52.50
    q20_pocket = (
        cq.Workplane("XY")
        .workplane(offset=z_boss_outer - 0.1)
        .center(0.0, S.POLE_Q20_Y)
        .circle(S.RUTHEX_Q20_OD / 2.0)
        .extrude(S.RUTHEX_Q20_DEPTH + 0.1)
    )
    # Anti-rotation dowel bore (Dia 4.00 x 6.00 mm)
    pin_bore = (
        cq.Workplane("XY")
        .workplane(offset=z_boss_outer - 0.1)
        .center(0.0, S.POLE_ANTIROT_Y)
        .circle(S.POLE_ANTIROT_DIA / 2.0)
        .extrude(S.POLE_ANTIROT_DEPTH + 0.1)
    )
    return body.cut(q20_pocket).cut(pin_bore)


def build_battery_cover_clip() -> cq.Workplane:
    """4C: Low-profile rear cover w/ 2 x M2 Ruthex spine for Belt_Clip_Arm."""
    plate = make_rounded_box(S.CASE_W, S.CASE_H, S.COVER_FLAT_THK, S.CORNER_R,
                             cx=0.0, cy=S.CASE_H / 2.0, z_min=S.Z_REAR_OUTER_FLAT)
    plate = _add_cover_csk_holes(plate, S.Z_REAR_OUTER_FLAT, S.COVER_FLAT_THK)

    z_spine_outer = S.Z_REAR_OUTER_FLAT - S.CLIP_SPINE_PROTRUDE  # -43.00
    spine = make_stadium_slot(0.0, S.CLIP_SPINE_CY,
                              S.CLIP_SPINE_W, S.CLIP_SPINE_H,
                              z_spine_outer, S.CLIP_SPINE_PROTRUDE + 0.1)
    body = plate.union(spine)

    # Two M2 Ruthex pockets (Dia 3.20 x 5.00 mm, 24.0 mm pitch) open to rear face
    for my in (S.CLIP_M2_Y_BOT, S.CLIP_M2_Y_TOP):
        pk = (
            cq.Workplane("XY")
            .workplane(offset=z_spine_outer - 0.1)
            .center(0.0, my)
            .circle(S.RUTHEX_M2_OD / 2.0)
            .extrude(S.RUTHEX_M2_DEPTH + 0.1)
        )
        body = body.cut(pk)
    return body


def build_belt_clip_arm() -> cq.Workplane:
    """Separate ergonomic PETG spring belt/pocket clip (prints flat on YZ side)."""
    z_mount = S.Z_REAR_OUTER_FLAT - S.CLIP_SPINE_PROTRUDE  # -43.00 (mating face)
    # Closed 2D side profile in (Y, Z) plane:
    #   Base pad flush against z_mount from Y = 23.0 .. 57.0, thickness 3.0 mm (-43..-46)
    #   Smooth top bend around Y = 61.5, arched spring leaf down to Y = 12.0 w/ flared tip
    pts = [
        (23.0, z_mount),
        (57.0, z_mount),
        (60.5, z_mount - 0.8),
        (62.2, z_mount - 3.2),
        (62.0, z_mount - 6.0),
        (60.0, z_mount - 8.2),
        (56.0, z_mount - 9.0),
        (24.0, z_mount - 9.0),
        (17.5, z_mount - 6.4),   # Retention pinch toward case
        (13.0, z_mount - 8.0),   # Flared belt-entry lip
        (11.6, z_mount - 10.6),
        (13.8, z_mount - 11.9),
        (18.0, z_mount - 9.4),
        (24.5, z_mount - 11.6),
        (56.2, z_mount - 11.6),
        (61.5, z_mount - 10.6),
        (64.5, z_mount - 7.4),
        (64.8, z_mount - 2.6),
        (62.0, z_mount + 0.0),   # Flush top backing curve stops at z_mount
        (60.2, z_mount - 0.0),
        (57.0, z_mount - 3.0),
        (23.0, z_mount - 3.0),
    ]
    # Note: keep strictly <= z_mount so zero clash with cover spine!
    pts_clean = [
        (23.0, z_mount),
        (57.0, z_mount),
        (60.2, z_mount - 0.6),
        (62.4, z_mount - 2.8),
        (62.4, z_mount - 6.2),
        (60.0, z_mount - 8.6),
        (56.0, z_mount - 9.2),
        (24.0, z_mount - 9.2),
        (17.8, z_mount - 6.6),
        (13.2, z_mount - 8.2),
        (11.8, z_mount - 10.6),
        (14.0, z_mount - 11.8),
        (18.0, z_mount - 9.4),
        (24.5, z_mount - 11.8),
        (56.2, z_mount - 11.8),
        (61.6, z_mount - 10.6),
        (64.8, z_mount - 7.2),
        (64.8, z_mount - 2.4),
        (61.4, z_mount - 0.05),  # Keep strictly below z_mount (0.05 mm margin)
        (60.2, z_mount - 0.05),
        (57.0, z_mount - 3.0),
        (23.0, z_mount - 3.0),
    ]
    # Wait: the last 3 points crossed back inside the bend; build cleanly as outer-to-inner loop:
    pts_loop = [
        (23.0, z_mount),         # Base inner face bottom
        (57.0, z_mount),         # Base inner face top
        (60.8, z_mount - 0.6),   # Outer bend top
        (63.4, z_mount - 3.2),
        (63.6, z_mount - 7.0),
        (60.8, z_mount - 10.4),
        (56.0, z_mount - 11.8),  # Outer spring leaf top
        (24.2, z_mount - 11.8),  # Outer spring leaf low
        (17.8, z_mount - 9.4),   # Outer pinch crest
        (13.6, z_mount - 11.8),  # Outer flared lip tip
        (11.8, z_mount - 10.6),  # Tip end
        (13.2, z_mount - 8.6),   # Inner flared lip
        (17.8, z_mount - 6.6),   # Inner pinch bump
        (24.6, z_mount - 9.2),   # Inner spring leaf low
        (56.0, z_mount - 9.2),   # Inner spring leaf top
        (59.4, z_mount - 8.2),   # Inner bend curve
        (60.8, z_mount - 6.0),
        (60.6, z_mount - 4.0),
        (58.4, z_mount - 3.0),   # Meets base outer face
        (23.0, z_mount - 3.0),   # Base outer face bottom
    ]
    arm = (
        cq.Workplane("YZ")
        .workplane(offset=-S.ARM_W / 2.0)
        .polyline(pts_loop)
        .close()
        .extrude(S.ARM_W)
    )
    # 2 x M2 CSK mounting holes (24.0 mm pitch, cone facing outward -Z)
    for my in (S.CLIP_M2_Y_BOT, S.CLIP_M2_Y_TOP):
        arm = arm.cut(
            make_csk_cone_through(0.0, my, z_mount - S.ARM_BASE_THK,
                                  S.ARM_BASE_THK, S.HOLE_CLEAR_M2,
                                  S.M2_CSK_HEAD_D, cone_at_z_min=True)
        )
    return arm


# ==============================================================================
# Piece 5: Side_Actuators (RESET plunger, BOOT plunger, SW1 slide shuttle)
# ==============================================================================
def _build_tact_plunger(cy: float, z_ctr: float) -> cq.Workplane:
    """Build one captive tactile button plunger in Waveshare_Top_Box right wall."""
    # Inner tip (0.15 mm clear of PCBA tactile tip ~24.70)
    tip = (
        cq.Workplane("YZ")
        .workplane(offset=24.85)
        .center(cy, z_ctr)
        .circle(S.PLUNGER_TIP_DIA / 2.0)
        .extrude(0.75)
    )
    # Inner captive flange (X = 25.60 .. 27.20, Dia 5.40 > Dia 4.00 bore)
    flange = (
        cq.Workplane("YZ")
        .workplane(offset=25.60)
        .center(cy, z_ctr)
        .circle(S.PLUNGER_FLANGE_DIA / 2.0)
        .extrude(1.60)
    )
    # Outer shaft (X = 27.20 .. 30.80, Dia 3.50 inside Dia 4.00 bore, 0.80 mm proud)
    shaft = (
        cq.Workplane("YZ")
        .workplane(offset=27.20)
        .center(cy, z_ctr)
        .circle(S.PLUNGER_SHAFT_DIA / 2.0)
        .extrude(S.CASE_W / 2.0 + S.PLUNGER_PROUD - 27.20)
    )
    return tip.union(flange).union(shaft)


def _build_sw1_shuttle() -> cq.Workplane:
    """Build captive SW1 slide-switch shuttle w/ inner U-fork & ribbed thumb pad."""
    cy = S.WS_SW1_Y_CTR
    cz = S.WS_SW1_Z_CTR
    # Inner U-fork arms embracing onboard ~1.6 mm toggle nub (X = 24.80 .. 26.20)
    fork_gap = S.SW1_SHUTTLE_FORK_W
    arm_y = 1.10
    fork_a = (
        cq.Workplane("XY")
        .workplane(offset=cz - S.SW1_SHUTTLE_STEM_Z / 2.0)
        .center(25.50, cy - fork_gap / 2.0 - arm_y / 2.0)
        .rect(1.40, arm_y)
        .extrude(S.SW1_SHUTTLE_STEM_Z)
    )
    fork_b = (
        cq.Workplane("XY")
        .workplane(offset=cz - S.SW1_SHUTTLE_STEM_Z / 2.0)
        .center(25.50, cy + fork_gap / 2.0 + arm_y / 2.0)
        .rect(1.40, arm_y)
        .extrude(S.SW1_SHUTTLE_STEM_Z)
    )
    # Captive inner flange (X = 26.15 .. 27.25, H_Z = 4.80 > 3.40 slot, clear of BR shelf)
    flange = (
        cq.Workplane("XY")
        .workplane(offset=cz - S.SW1_SHUTTLE_FLANGE_Z / 2.0)
        .center(26.70, cy)
        .rect(1.10, S.SW1_SHUTTLE_FLANGE_Y)
        .extrude(S.SW1_SHUTTLE_FLANGE_Z)
    )
    # Slot-riding stem (X = 27.20 .. 30.10)
    stem = (
        cq.Workplane("XY")
        .workplane(offset=cz - S.SW1_SHUTTLE_STEM_Z / 2.0)
        .center(28.65, cy)
        .rect(2.90, S.SW1_SHUTTLE_STEM_Y)
        .extrude(S.SW1_SHUTTLE_STEM_Z)
    )
    # Outer thumb pad (X = 30.05 .. 31.05, 1.0 mm proud)
    pad = (
        cq.Workplane("XY")
        .workplane(offset=cz - S.SW1_SHUTTLE_STEM_Z / 2.0 - 0.10)
        .center(30.55, cy)
        .rect(1.00, S.SW1_SHUTTLE_STEM_Y + 0.80)
        .extrude(S.SW1_SHUTTLE_STEM_Z + 0.20)
    )
    return fork_a.union(fork_b).union(flange).union(stem).union(pad)


def build_side_actuators() -> cq.Workplane:
    """Return compound of 3 solids: RESET plunger, BOOT plunger, SW1 slide shuttle."""
    p_rst = _build_tact_plunger(S.WS_RESET_Y, S.WS_BTN_Z_CTR)
    p_bot = _build_tact_plunger(S.WS_BOOT_Y, S.WS_BTN_Z_CTR)
    shuttle = _build_sw1_shuttle()
    comp = cq.Compound.makeCompound([
        p_rst.val(),
        p_bot.val(),
        shuttle.val(),
    ])
    return cq.Workplane("XY").newObject([comp])


# ==============================================================================
# Parametric Hardware Stand-In Models (Collision & Packaging Checks)
# ==============================================================================
def build_hardware_refs() -> dict[str, cq.Workplane]:
    # 1. Waveshare ESP32-S3-Touch-LCD-2.8B (glass + PCBA + 4x M2 brass posts)
    ws_glass = make_rounded_box(S.WS_GLASS_W, S.WS_GLASS_H, S.WS_GLASS_THK, S.WS_GLASS_R,
                                cx=S.WS_CX, cy=S.WS_CY, z_min=S.Z_GLASS_BACK)
    ws_pcba = make_rounded_box(S.WS_PCBA_W, S.WS_PCBA_H, S.WS_PCBA_THK, 0.5,
                               cx=S.WS_CX, cy=S.WS_CY, z_min=S.WS_PCBA_Z_BOT)
    ws = ws_glass.union(ws_pcba)
    for px, py in S.M2_POSTS_ALL:
        post = (
            cq.Workplane("XY")
            .workplane(offset=S.Z_WS_POST_BOT)
            .center(px, py)
            .circle(S.WS_POST_DIA / 2.0)
            .extrude(S.WS_PCBA_Z_BOT - S.Z_WS_POST_BOT)
        )
        ws = ws.union(post)
    # J7 2x12 female header body (clearance envelope)
    j7 = (
        cq.Workplane("XY")
        .workplane(offset=S.WS_J7_Z_BOT)
        .center(S.WS_J7_X0 + S.WS_J7_W / 2.0, (S.WS_J7_Y0 + S.WS_J7_Y1) / 2.0)
        .rect(S.WS_J7_W, S.WS_J7_H)
        .extrude(S.WS_PCBA_Z_BOT - S.WS_J7_Z_BOT)
    )
    ws = ws.union(j7)

    # 2. Bare UM980 w/ Heatsink (real REF_UM980_Bare_w-HeatSink.step, centered X=0.00)
    um_raw = cq.importers.importStep(str(REF_FILES["um980"]))
    ubb = um_raw.val().BoundingBox()
    um_cx_raw = 0.5 * (ubb.xmin + ubb.xmax)
    um980 = (
        um_raw.translate((-um_cx_raw, -ubb.ymin, 0.0))
        .translate((S.UM_CX, S.UM_Y0, S.UM_Z_PCB_BOT))
    )

    # 3. TPS63020 buck-boost module (Upper-Right landscape 26 x 18 mm)
    tps = (
        cq.Workplane("XY")
        .workplane(offset=S.TPS_Z_BOT)
        .center(S.TPS_CX, S.TPS_CY)
        .rect(S.TPS_W, S.TPS_H)
        .extrude(S.TPS_Z_THK)
    )

    # 4. CR2032 wrapped coin cell (real REF-coin-cell.step, Upper-Left)
    cc = cq.importers.importStep(str(REF_FILES["coin_cell"]))
    cc_bb = cc.val().BoundingBox()
    cr2032 = (
        cc.translate((-21.094, -43.404, -cc_bb.zmin))
        .rotate((0, 0, 0), (0, 0, 1), S.RTC_BOOT_ROT_DEG)
        .translate((S.RTC_CX, S.RTC_CY, S.Z_MID_FLOOR_TOP))
    )

    # 5. SMA-F bulkhead flange (real REF-sma-female-gnss-connector.step, D-flat at bottom -Z)
    sma_raw = cq.importers.importStep(str(REF_FILES["sma"]))
    smabb = sma_raw.val().BoundingBox()
    sma_cx = 0.5 * (smabb.xmin + smabb.xmax)
    sma_cy = 0.5 * (smabb.ymin + smabb.ymax)
    sma = (
        sma_raw.translate((-sma_cx, -sma_cy, -2.0))
        .rotate((0, 0, 0), (1, 0, 0), -90)
        .translate((S.SMA_X, S.CASE_H - S.SMA_PAD_THK, S.SMA_Z))
    )

    # 6. GPS Helix Antenna (real REF_GPS_Helix_Antenna.step mounted atop SMA-F)
    hx_raw = cq.importers.importStep(str(REF_FILES["helix"]))
    hbb = hx_raw.val().BoundingBox()
    hcx = 0.5 * (hbb.xmin + hbb.xmax)
    hcy = 0.5 * (hbb.ymin + hbb.ymax)
    helix = (
        hx_raw.translate((-hcx, -hcy, -hbb.zmin))
        .rotate((0, 0, 0), (1, 0, 0), -90)
        .translate((S.SMA_X, S.CASE_H + 7.50, S.SMA_Z))
    )

    # 7. 3000 mAh 1S protected LiPo pouch cell
    lipo = make_rounded_box(S.BAT_CELL_W, S.BAT_CELL_H, S.BAT_CELL_THK, 1.5,
                            cx=0.0, cy=S.BAT_BAY_Y0 + 0.12 + S.BAT_CELL_H / 2.0,
                            z_min=S.BAT_BAY_Z_BOT + 0.25)

    return {
        "waveshare_28b": ws,
        "um980": um980,
        "tps63020": tps,
        "cr2032": cr2032,
        "sma": sma,
        "helix": helix,
        "lipo_3000": lipo,
    }


# ==============================================================================
# Print Orientation Helpers, Automated Audits & Exporters
# ==============================================================================
def to_print_bed(shape: cq.Workplane, mode: str) -> cq.Workplane:
    """Orient part flat onto Z = 0.00 build plate for support-free PETG printing."""
    if mode == "face_down":
        s = shape.rotate((0, 0, 0), (1, 0, 0), 180.0)
    elif mode == "side_down_yz":
        s = shape.rotate((0, 0, 0), (0, 1, 0), 90.0)
    elif mode == "actuators_flat":
        # Lay Side_Actuators flat on bed by rotating 90 deg around Y (plungers upright/flat)
        s = shape.rotate((0, 0, 0), (0, 1, 0), -90.0)
    else:
        s = shape
    bb = s.val().BoundingBox()
    return s.translate((0.0, 0.0, -bb.zmin))


def verify_assembly_and_refs(parts: dict[str, cq.Workplane],
                             refs: dict[str, cq.Workplane]) -> None:
    """Run manifold, outer envelope, and 0.0000 mm^3 collision audits."""
    print("\n--- [1/3] Manifold & Outer Envelope Checks ---")
    for name, shp in parts.items():
        solids = shp.solids().vals()
        n_solids = len(solids)
        expected = 3 if name == "Side_Actuators" else 1
        assert n_solids == expected, f"{name}: expected {expected} solid(s), got {n_solids}"
        bb = shp.val().BoundingBox()
        if name in ("Top_Dress_Cover", "Waveshare_Support_Frame",
                    "Mid_Electronics_Box", "Battery_Ring",
                    "Battery_Back_Cover_Flat"):
            assert abs(bb.xmin + S.CASE_W / 2.0) < 0.05, f"{name} xmin={bb.xmin:.3f}"
            assert abs(bb.xmax - S.CASE_W / 2.0) < 0.05, f"{name} xmax={bb.xmax:.3f}"
            assert abs(bb.ymin - 0.0) < 0.05, f"{name} ymin={bb.ymin:.3f}"
            assert abs(bb.ymax - S.CASE_H) < 0.05, f"{name} ymax={bb.ymax:.3f}"
        vol_cm3 = sum(s.Volume() for s in solids) / 1000.0
        mass_g = vol_cm3 * 1.27
        print(f"  [OK] {name:24s}: {n_solids} solid(s), vol={vol_cm3:6.2f} cm^3 "
              f"(~{mass_g:5.1f} g), X[{bb.xmin:6.2f},{bb.xmax:6.2f}] "
              f"Y[{bb.ymin:5.2f},{bb.ymax:5.2f}] Z[{bb.zmin:6.2f},{bb.zmax:6.2f}]")

    print("\n--- [2/3] Printed Part vs Printed Part Interference Audit ---")
    printed_pairs = [
        ("Top_Dress_Cover", "Waveshare_Support_Frame"),
        ("Top_Dress_Cover", "Mid_Electronics_Box"),
        ("Top_Dress_Cover", "Side_Actuators"),
        ("Waveshare_Support_Frame", "Mid_Electronics_Box"),
        ("Waveshare_Support_Frame", "Battery_Ring"),
        ("Mid_Electronics_Box", "Battery_Ring"),
        ("Battery_Ring", "Battery_Door_Bottom"),
        ("Mid_Electronics_Box", "Battery_Door_Bottom"),
        ("Battery_Back_Cover_Flat", "Battery_Door_Bottom"),
        ("Battery_Ring", "Battery_Back_Cover_Flat"),
        ("Battery_Ring", "Battery_Back_Cover_Pole"),
        ("Battery_Ring", "Battery_Back_Cover_Clip"),
        ("Battery_Back_Cover_Clip", "Belt_Clip_Arm"),
        ("Waveshare_Support_Frame", "Side_Actuators"),
        ("Mid_Electronics_Box", "Side_Actuators"),
        ("Battery_Ring", "Side_Actuators"),
    ]
    for a_name, b_name in printed_pairs:
        inter = parts[a_name].intersect(parts[b_name])
        vol = sum(s.Volume() for s in inter.solids().vals())
        print(f"  {a_name:24s} vs {b_name:24s}: overlap = {vol:8.4f} mm^3")
        assert vol <= 0.05, f"Interference failure: {a_name} vs {b_name} = {vol:.4f} mm^3"

    print("\n--- [3/3] Printed Enclosure vs Parametric REF_* Hardware Audit ---")
    ref_pairs = [
        ("Top_Dress_Cover", "waveshare_28b"),
        ("Waveshare_Support_Frame", "waveshare_28b"),
        ("Mid_Electronics_Box", "waveshare_28b"),
        ("Side_Actuators", "waveshare_28b"),
        ("Mid_Electronics_Box", "um980"),
        ("Waveshare_Support_Frame", "um980"),
        ("Mid_Electronics_Box", "tps63020"),
        ("Waveshare_Support_Frame", "tps63020"),
        ("Mid_Electronics_Box", "cr2032"),
        ("Mid_Electronics_Box", "sma"),
        ("Mid_Electronics_Box", "helix"),
        ("Battery_Ring", "lipo_3000"),
        ("Battery_Door_Bottom", "lipo_3000"),
        ("Mid_Electronics_Box", "lipo_3000"),
        ("Battery_Back_Cover_Flat", "lipo_3000"),
    ]
    for p_name, r_name in ref_pairs:
        inter = parts[p_name].intersect(refs[r_name])
        vol = sum(s.Volume() for s in inter.solids().vals())
        print(f"  {p_name:24s} vs REF_{r_name:14s}: overlap = {vol:8.4f} mm^3")
        assert vol <= 0.05, f"Hardware collision: {p_name} vs REF_{r_name} = {vol:.4f} mm^3"

    # REF vs REF sanity checks
    ref_internal_pairs = [
        ("waveshare_28b", "um980"),
        ("waveshare_28b", "tps63020"),
        ("waveshare_28b", "cr2032"),
        ("um980", "tps63020"),
        ("um980", "cr2032"),
        ("tps63020", "cr2032"),
        ("um980", "sma"),
        ("tps63020", "sma"),
        ("sma", "helix"),
    ]
    for ra, rb in ref_internal_pairs:
        inter = refs[ra].intersect(refs[rb])
        vol = sum(s.Volume() for s in inter.solids().vals())
        print(f"  REF_{ra:14s} vs REF_{rb:14s}: overlap = {vol:8.4f} mm^3")
        assert vol <= 0.05, f"Hardware-to-hardware clash: {ra} vs {rb} = {vol:.4f} mm^3"


def export_2d_dxf(path: Path) -> None:
    """Export AutoCAD LT 2010 (R2010 / AC1024) layered 2D interface profile DXF."""
    doc = ezdxf.new("R2010")
    msp = doc.modelspace()

    layers = [
        ("CASE_OUTLINE", 7),
        ("WAVESHARE_28B", 3),
        ("MID_ELECTRONICS", 4),
        ("BATTERY_BAY", 2),
        ("FASTENERS_M2", 1),
        ("CROWN_SMA", 6),
        ("RIGHT_WALL_IO", 5),
        ("REAR_COVERS", 30),
    ]
    for name, color in layers:
        doc.layers.add(name, color=color)

    def add_rect(cx: float, cy: float, w: float, h: float, layer: str) -> None:
        hx, hy = w / 2.0, h / 2.0
        msp.add_lwpolyline([
            (cx - hx, cy - hy),
            (cx + hx, cy - hy),
            (cx + hx, cy + hy),
            (cx - hx, cy + hy),
        ], close=True, dxfattribs={"layer": layer})

    # Front XY footprint (origin X=0, Y=0)
    add_rect(0.0, S.CASE_H / 2.0, S.CASE_W, S.CASE_H, "CASE_OUTLINE")
    add_rect(S.WS_CX, S.WS_CY, S.WS_GLASS_W, S.WS_GLASS_H, "WAVESHARE_28B")
    add_rect(S.WS_CX, S.WS_CY, S.WS_PCBA_W, S.WS_PCBA_H, "WAVESHARE_28B")
    add_rect(S.WS_CX, S.WS_CY, S.WS_LIP_OPEN_W, S.WS_LIP_OPEN_H, "WAVESHARE_28B")
    add_rect(S.UM_CX, S.UM_PCB_CY, S.UM_W, S.UM_PCB_H, "MID_ELECTRONICS")
    add_rect(S.TPS_CX, S.TPS_CY, S.TPS_W, S.TPS_H, "MID_ELECTRONICS")
    msp.add_circle((S.RTC_CX, S.RTC_CY), S.RTC_CELL_DIA / 2.0, dxfattribs={"layer": "MID_ELECTRONICS"})
    add_rect(S.BAT_SLOT_CX, S.BAT_SLOT_CY, S.BAT_SLOT_W, S.BAT_SLOT_H, "MID_ELECTRONICS")
    add_rect(0.0, S.BAT_BAY_CY, S.BAT_BAY_W, S.BAT_BAY_Y1 - S.BAT_BAY_Y0, "BATTERY_BAY")

    for px, py in S.M2_POSTS_ALL:
        msp.add_circle((px, py), S.HOLE_CLEAR_M2 / 2.0, dxfattribs={"layer": "FASTENERS_M2"})
        msp.add_circle((px, py), S.WS_POST_DIA / 2.0, dxfattribs={"layer": "FASTENERS_M2"})

    # Right-wall projection (offset X = +80 mm; local X_dxf = +Z_asm shifted, Y_dxf = Y_asm)
    rx_off = 80.0
    add_rect(rx_off + S.Z_SPLIT_12 / 2.0, S.CASE_H / 2.0, abs(S.Z_SPLIT_12), S.CASE_H, "RIGHT_WALL_IO")
    msp.add_circle((rx_off + S.WS_BTN_Z_CTR, S.WS_RESET_Y), S.WS_BTN_BORE_DIA / 2.0,
                   dxfattribs={"layer": "RIGHT_WALL_IO"})
    msp.add_circle((rx_off + S.WS_BTN_Z_CTR, S.WS_BOOT_Y), S.WS_BTN_BORE_DIA / 2.0,
                   dxfattribs={"layer": "RIGHT_WALL_IO"})
    add_rect(rx_off + S.WS_SD_Z_CTR, (S.WS_SD_Y0 + S.WS_SD_Y1) / 2.0,
             S.WS_SD_H, S.WS_SD_Y1 - S.WS_SD_Y0, "RIGHT_WALL_IO")
    add_rect(rx_off + S.WS_SW1_Z_CTR, S.WS_SW1_Y_CTR,
             S.WS_SW1_SLOT_H, S.WS_SW1_SLOT_W, "RIGHT_WALL_IO")

    # Top crown SMA projection (offset Y = +105 mm)
    ty_off = S.CASE_H + 25.0
    add_rect(0.0, ty_off + S.Z_REAR_OUTER_FLAT / 2.0, S.CASE_W, abs(S.Z_REAR_OUTER_FLAT), "CROWN_SMA")
    msp.add_circle((S.SMA_X, ty_off + S.SMA_Z), S.SMA_BORE_DIA / 2.0, dxfattribs={"layer": "CROWN_SMA"})

    # Rear covers Pole & Clip layouts (offset X = -90 and -165 mm)
    add_rect(-90.0, S.CASE_H / 2.0, S.CASE_W, S.CASE_H, "REAR_COVERS")
    add_rect(-90.0, S.POLE_BOSS_CY, S.POLE_BOSS_W, S.POLE_BOSS_H, "REAR_COVERS")
    msp.add_circle((-90.0, S.POLE_Q20_Y), S.RUTHEX_Q20_OD / 2.0, dxfattribs={"layer": "REAR_COVERS"})
    msp.add_circle((-90.0, S.POLE_ANTIROT_Y), S.POLE_ANTIROT_DIA / 2.0, dxfattribs={"layer": "REAR_COVERS"})

    add_rect(-165.0, S.CASE_H / 2.0, S.CASE_W, S.CASE_H, "REAR_COVERS")
    add_rect(-165.0, S.CLIP_SPINE_CY, S.CLIP_SPINE_W, S.CLIP_SPINE_H, "REAR_COVERS")
    for my in (S.CLIP_M2_Y_BOT, S.CLIP_M2_Y_TOP):
        msp.add_circle((-165.0, my), S.RUTHEX_M2_OD / 2.0, dxfattribs={"layer": "REAR_COVERS"})

    doc.saveas(str(path))
    print(f"  Exported DXF  -> {path.name}")


def main() -> None:
    print(f"=== {__filename__} {__version__} ===")
    STEP_DIR.mkdir(parents=True, exist_ok=True)
    STL_DIR.mkdir(parents=True, exist_ok=True)
    DXF_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Building parametric RTK_Rover_Mini {__version__} enclosure parts...")
    parts = {
        "Top_Dress_Cover":         build_top_dress_cover(),
        "Waveshare_Support_Frame": build_waveshare_support_frame(),
        "Mid_Electronics_Box":     build_mid_electronics_box(),
        "Battery_Ring":            build_battery_ring(),
        "Battery_Door_Bottom":     build_battery_door_bottom(),
        "Battery_Back_Cover_Flat": build_battery_cover_flat(),
        "Battery_Back_Cover_Pole": build_battery_cover_pole(),
        "Battery_Back_Cover_Clip": build_battery_cover_clip(),
        "Belt_Clip_Arm":           build_belt_clip_arm(),
        "Side_Actuators":          build_side_actuators(),
    }

    print("Building parametric hardware stand-in models...")
    refs = build_hardware_refs()

    verify_assembly_and_refs(parts, refs)

    print("\n--- Exporting B-Rep STEP & Print-Ready STL Files ---")
    for name, shp in parts.items():
        step_path = STEP_DIR / f"{name}.step"
        cq.exporters.export(shp, str(step_path))
        print(f"  Exported STEP -> {step_path.name}")

    stl_map = [
        ("Top_Dress_Cover",         "top_dress_cover_print.stl",         "face_down"),
        ("Waveshare_Support_Frame", "waveshare_support_frame_print.stl", "back_down"),
        ("Mid_Electronics_Box",     "mid_electronics_box_print.stl",     "back_down"),
        ("Battery_Ring",            "battery_ring_print.stl",            "back_down"),
        ("Battery_Door_Bottom",     "battery_door_bottom_print.stl",     "back_down"),
        ("Battery_Back_Cover_Flat", "battery_cover_flat_print.stl",      "back_down"),
        ("Battery_Back_Cover_Pole", "battery_cover_pole_print.stl",      "face_down"),
        ("Battery_Back_Cover_Clip", "battery_cover_clip_print.stl",      "face_down"),
        ("Belt_Clip_Arm",           "belt_clip_arm_print.stl",           "side_down_yz"),
        ("Side_Actuators",          "side_actuators_print.stl",          "actuators_flat"),
    ]
    for name, stl_name, orient in stl_map:
        stl_path = STL_DIR / stl_name
        p_shp = to_print_bed(parts[name], orient)
        cq.exporters.export(p_shp, str(stl_path), tolerance=0.05, angularTolerance=0.1)
        print(f"  Exported STL  -> {stl_name}")

    # Export 3 full Solid Edge B-Rep assemblies
    variants = [
        ("Flat", [("Battery_Back_Cover_Flat", cq.Color(0.20, 0.24, 0.29, 1.0))]),
        ("Pole", [("Battery_Back_Cover_Pole", cq.Color(0.18, 0.28, 0.36, 1.0))]),
        ("Clip", [
            ("Battery_Back_Cover_Clip", cq.Color(0.18, 0.32, 0.30, 1.0)),
            ("Belt_Clip_Arm",           cq.Color(0.12, 0.14, 0.16, 1.0)),
        ]),
    ]
    for v_name, cover_parts in variants:
        assy = cq.Assembly(name=f"RTK_Rover_Mini_Assembly_{v_name}")
        base_parts = [
            ("Top_Dress_Cover",         cq.Color(0.20, 0.24, 0.30, 0.96)),
            ("Waveshare_Support_Frame", cq.Color(0.26, 0.31, 0.38, 1.0)),
            ("Mid_Electronics_Box",     cq.Color(0.28, 0.33, 0.40, 1.0)),
            ("Battery_Ring",            cq.Color(0.16, 0.20, 0.24, 1.0)),
            ("Battery_Door_Bottom",     cq.Color(0.15, 0.54, 0.50, 1.0)),
            *cover_parts,
            ("Side_Actuators",          cq.Color(0.92, 0.48, 0.12, 1.0)),
        ]
        for pname, color in base_parts:
            assy.add(parts[pname], name=pname, color=color)
        for rname, rcolor in [
            ("waveshare_28b", cq.Color(0.08, 0.36, 0.26, 1.0)),
            ("um980",         cq.Color(0.12, 0.40, 0.28, 1.0)),
            ("tps63020",      cq.Color(0.12, 0.26, 0.56, 1.0)),
            ("cr2032",        cq.Color(0.86, 0.72, 0.16, 1.0)),
            ("sma",           cq.Color(0.84, 0.66, 0.18, 1.0)),
            ("helix",         cq.Color(0.18, 0.20, 0.24, 1.0)),
            ("lipo_3000",     cq.Color(0.80, 0.68, 0.18, 1.0)),
        ]:
            assy.add(refs[rname], name=f"REF_{rname}", color=rcolor)
        assy_path = STEP_DIR / f"RTK_Rover_Mini_Assembly_{v_name}.step"
        assy.export(str(assy_path))
        print(f"  Exported ASSY -> {assy_path.name}")

    export_2d_dxf(DXF_DIR / "RTK_Rover_Mini_Interfaces_2D.dxf")
    print(f"\n=== ALL RTK_Rover_Mini CAD {__version__} CHECKS & EXPORTS PASSED! ===")


if __name__ == "__main__":
    main()

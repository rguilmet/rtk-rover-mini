// =============================================================================
// RTK_Rover_Mini 6-Piece Enclosure v1.2.0 (PETG Support-Free)
// Parametric OpenSCAD Manifold mirror of mini_specs.py v1.2.0
// Coordinate origin: X = [-30..+30], Y = [0..84], Z = 0 front glass (-Z rear)
// Units: millimeters (mm)
// =============================================================================

/* [View & Export Selector] */
PART = "all"; // ["all", "bench_open", "rear_covers_compare", "print_plates", "dress_cover", "support_frame", "mid_box", "bat_ring", "cover_flat", "cover_pole", "cover_clip", "clip_arm", "actuators", "dress_cover_print", "support_frame_print", "mid_box_print", "bat_ring_print", "cover_flat_print", "cover_pole_print", "cover_clip_print", "clip_arm_print", "actuators_print"]
COVER_OPT = "flat"; // ["flat", "pole", "clip"]
SHOW_HARDWARE = true;
EXPLODE_MM = 0; // [0:1:40]

$fn = 48;

// --- Global Envelope & Walls ---
CASE_W = 60.00;
CASE_H = 84.00;
CORNER_R = 4.50;
WALL_SIDE = 2.50;
WALL_TOP = 2.50;
WALL_BOT = 2.50;
X_IN = CASE_W / 2 - WALL_SIDE;          // 27.50
Y_IN_MIN = WALL_BOT;                    // 2.50
Y_IN_MAX = CASE_H - WALL_TOP;           // 81.50
CAVITY_W = CASE_W - 2 * WALL_SIDE;      // 55.00
CAVITY_H = CASE_H - WALL_TOP - WALL_BOT;// 79.00

FIT_CLEAR = 0.25;
TAB_CLEAR = 0.20;
HOLE_CLEAR_M2 = 2.30;
M2_CSK_HEAD_D = 4.10;

RUTHEX_M2_OD = 3.20;   RUTHEX_M2_DEPTH = 5.00;  RUTHEX_M2_BOSS = 6.00;
RUTHEX_Q20_OD = 8.00;  RUTHEX_Q20_DEPTH = 13.70;

// --- Z-Axis Stack-Up ---
Z_FRONT_OUTER = 0.00;
Z_GLASS_BACK = -1.70;
Z_LIP_AIR_GAP = 0.45;
Z_LIP_TOP = Z_GLASS_BACK - Z_LIP_AIR_GAP;     // -2.15
Z_LIP_CORBEL_H = 1.70;
Z_LIP_THROAT_TOP = Z_LIP_TOP - Z_LIP_CORBEL_H;// -3.85
Z_LIP_THROAT_BOT = Z_LIP_THROAT_TOP - 0.40;   // -4.25
Z_SPLIT_DRESS = -5.40;
Z_WS_POST_BOT = -11.27;
Z_SPLIT_12 = -13.00;
DRESS_SKIRT_THK = 1.30;
DRESS_LIP_THK = 1.00;
DRESS_LIP_H = 0.95;
DRESS_LIP_SKIP_SD = [29.00, 45.50];
DRESS_LIP_SKIP_SW1 = [16.00, 25.00];
DRESS_LIP_SKIP_USBC = [-7.00, 7.00];
SW1_CAP_TAB_CLEAR = 0.20;
Z_MID_FLOOR_TOP = -23.50;
Z_MID_FLOOR_THK = 2.00;
Z_SPLIT_23 = -25.50;
BAT_RING_H = 11.50;
Z_SPLIT_34 = -37.00;
COVER_FLAT_THK = 2.50;
Z_REAR_OUTER_FLAT = -39.50;

// --- Alignment Tabs ---
TAB_THK = 1.00;
TAB_H = 1.20;
TAB_RECESS_DEPTH = 1.40;
TAB_INSET = 0.90;

// --- Waveshare ESP32-S3-Touch-LCD-2.8B ---
WS_CX = 0.00;
WS_CY = 42.65;
WS_GLASS_W = 52.90; WS_GLASS_H = 71.30; WS_GLASS_THK = 1.70; WS_GLASS_R = 2.50;
WS_ACTIVE_W = 43.20; WS_ACTIVE_H = 57.60;
WS_PCBA_W = 47.90; WS_PCBA_H = 66.70; WS_PCBA_THK = 1.60;
WS_PCBA_Z_TOP = -5.60; WS_PCBA_Z_BOT = -7.20;
WS_GLASS_POCKET_W = 53.50; WS_GLASS_POCKET_H = 71.90;
WS_LIP_OPEN_W = 50.10; WS_LIP_OPEN_H = 68.50;

WS_POST_DX = 40.90; WS_POST_DY = 59.70; WS_POST_DIA = 4.00;
WS_POST_COLLAR_ID = 4.40; WS_POST_COLLAR_OD = 6.20; WS_POST_COLLAR_H = 0.90;
M2_X = WS_POST_DX / 2;
M2_Y_TOP = WS_CY + WS_POST_DY / 2;      // 72.50
M2_Y_BOT = WS_CY - WS_POST_DY / 2;      // 12.80
M2_ALL = [[-M2_X, M2_Y_TOP], [M2_X, M2_Y_TOP], [-M2_X, M2_Y_BOT], [M2_X, M2_Y_BOT]];
M2_STACK = [[-M2_X, M2_Y_TOP], [M2_X, M2_Y_TOP], [-M2_X, M2_Y_BOT]];
M2_BR = [M2_X, M2_Y_BOT];

WS_J7_X0 = -20.23; WS_J7_W = 5.08; WS_J7_H = 30.48; WS_J7_Y0 = 36.71; WS_J7_Y1 = 67.19;
WS_J7_Z_BOT = -15.70;

WS_RESET_Y = 61.50; WS_BOOT_Y = 51.50; WS_BTN_Z = -8.70; WS_BTN_DIA = 4.00;
WS_SD_Y0 = 30.50; WS_SD_Y1 = 44.00; WS_SD_Z = -4.70; WS_SD_H = 2.20;
WS_SW1_Y_CTR = 20.50; WS_SW1_SLOT_W = 8.00; WS_SW1_SLOT_H = 3.40; WS_SW1_Z = -8.70;
WS_USBC_X = 0.00; WS_USBC_W = 12.00; WS_USBC_H = 6.40; WS_USBC_Z = -8.70;

// --- Mid_Electronics_Box Hardware ---
UM_W = 28.00; UM_H = 48.00; UM_Z_THK = 10.00;
UM_X0 = -1.50; UM_CX = 12.50; UM_CY = 24.00;
UM_HOLE_DX = 22.00; UM_HOLE_DY = 42.00;

TPS_W = 18.00; TPS_H = 26.00; TPS_Z_THK = 5.00;
TPS_CX = -14.50; TPS_CY = 53.50; TPS_CRADLE_H = 1.00;

RTC_CELL_DIA = 21.50; RTC_CELL_H = 4.00;
RTC_CX = -14.20; RTC_CY = 28.00;
RTC_CRADLE_ID = 22.30; RTC_CRADLE_OD = 24.30; RTC_CRADLE_H = 3.80;
RTC_BOOT_ROT_DEG = 15.0; RTC_GAP_ANGLE = 285.0; RTC_GAP_W = 13.00;

BAT_SLOT_CX = -9.50; BAT_SLOT_CY = 7.00; BAT_SLOT_W = 12.00; BAT_SLOT_H = 6.00;

SMA_X = 0.00; SMA_Z = -18.25; SMA_BORE_DIA = 6.60; SMA_FLAT = 5.98;
SMA_PAD_W = 14.00; SMA_PAD_THK = 3.50;

// --- Battery_Ring & 3000 mAh LiPo ---
BAT_CELL_W = 36.00; BAT_CELL_H = 66.00; BAT_CELL_THK = 11.00;
BAT_BAY_W = 36.40; BAT_BAY_Y0 = 15.00; BAT_BAY_Y1 = 81.50;
BAT_BAY_CY = (BAT_BAY_Y0 + BAT_BAY_Y1) / 2;

// --- Rear Cover Variants ---
POLE_BOSS_W = 16.00; POLE_BOSS_H = 31.00; POLE_BOSS_CY = 37.50; POLE_BOSS_PROTRUDE = 13.00;
POLE_Q20_Y = 45.00; POLE_ANTIROT_Y = 30.00; POLE_ANTIROT_DIA = 4.00; POLE_ANTIROT_DEPTH = 6.00;

CLIP_SPINE_W = 16.00; CLIP_SPINE_H = 36.00; CLIP_SPINE_CY = 40.00; CLIP_SPINE_PROTRUDE = 3.50;
CLIP_M2_Y_BOT = 28.00; CLIP_M2_Y_TOP = 52.00;
ARM_W = 14.00; ARM_BASE_THK = 3.00;

// --- Side Actuators ---
PLUNGER_SHAFT_DIA = 3.50; PLUNGER_FLANGE_DIA = 5.40; PLUNGER_TIP_DIA = 2.80; PLUNGER_PROUD = 0.80;
SW1_FLANGE_Y = 4.60; SW1_FLANGE_Z = 4.80; SW1_STEM_Y = 3.60; SW1_STEM_Z = 2.85; SW1_FORK_W = 1.90;

// =============================================================================
// Primitives
// =============================================================================
module rounded_rect_2d(w, h, r) {
    rr = min(r, min(w, h) / 2 - 0.05);
    if (rr > 0.05) {
        offset(r = rr) square([w - 2 * rr, h - 2 * rr], center = true);
    } else {
        square([w, h], center = true);
    }
}

module rounded_box(w, h, d, r, cx = 0, cy = CASE_H / 2, z_min = 0) {
    translate([cx, cy, z_min])
        linear_extrude(height = d)
            rounded_rect_2d(w, h, r);
}

module csk_through(cx, cy, z_min, thk, hole_d, head_d, cone_at_z_min = true) {
    cone_h = max(0.35, (head_d - hole_d) / 2);
    translate([cx, cy, z_min - 0.5])
        cylinder(h = thk + 1.0, d = hole_d);
    if (cone_at_z_min) {
        translate([cx, cy, z_min - 0.05])
            cylinder(h = cone_h + 0.05, d1 = head_d + 0.1, d2 = hole_d);
    } else {
        translate([cx, cy, z_min + thk - cone_h])
            cylinder(h = cone_h + 0.05, d1 = hole_d, d2 = head_d + 0.1);
    }
}

module teardrop_x_bore(x0, x_len, cy, z_ctr, dia, peak_plus_z = false, truncate_tip = 0) {
    r = dia / 2;
    s = peak_plus_z ? 1 : -1;
    d = r / sqrt(2);
    tip = r * sqrt(2);
    translate([x0, cy, z_ctr])
        rotate([0, 90, 0])
            linear_extrude(height = x_len)
                difference() {
                    union() {
                        circle(r = r);
                        polygon([[ -s * d, -d ], [ -s * tip, 0 ], [ -s * d, d ]]);
                    }
                    if (truncate_tip > 0) {
                        clip_w = truncate_tip + 0.5;
                        translate([ -s * (tip - truncate_tip + clip_w / 2), 0 ])
                            square([clip_w, dia + 1], center = true);
                    }
                }
}

module gabled_x_slot(x0, x_len, cy, wy, z_ctr, hz, peak_plus_z = false) {
    s = peak_plus_z ? 1 : -1;
    hy = wy / 2;
    hz2 = hz / 2;
    c = min(0.85, hy * 0.45, hz2 * 0.65);
    pts = (s > 0)
        ? [[ -hy, -hz2 ], [ hy, -hz2 ], [ hy, hz2 - c ], [ hy - c, hz2 ], [ -hy + c, hz2 ], [ -hy, hz2 - c ]]
        : [[ -hy, hz2 ], [ hy, hz2 ], [ hy, -hz2 + c ], [ hy - c, -hz2 ], [ -hy + c, -hz2 ], [ -hy, -hz2 + c ]];
    translate([x0, cy, z_ctr])
        rotate([90, 0, 90])
            linear_extrude(height = x_len)
                polygon(pts);
}

module gabled_y_slot(cx, wx, y0, y_len, z_ctr, hz, peak_plus_z = false) {
    s = peak_plus_z ? 1 : -1;
    hx = wx / 2;
    hz2 = hz / 2;
    c = min(1.0, hx * 0.4, hz2 * 0.5);
    pts = (s > 0)
        ? [[ -hx, -hz2 ], [ hx, -hz2 ], [ hx, hz2 - c ], [ hx - c, hz2 ], [ -hx + c, hz2 ], [ -hx, hz2 - c ]]
        : [[ -hx, hz2 ], [ hx, hz2 ], [ hx, -hz2 + c ], [ hx - c, -hz2 ], [ -hx + c, -hz2 ], [ -hx, -hz2 + c ]];
    translate([cx, y0 + y_len, z_ctr])
        rotate([90, 0, 0])
            linear_extrude(height = y_len)
                polygon(pts);
}

module sma_dflat_y_bore(cx, y_outer, y_len, z_ctr, dia, flat_dist, flat_plus_z = true) {
    r = dia / 2;
    foff = flat_dist - r;
    difference() {
        translate([cx, y_outer, z_ctr])
            rotate([90, 0, 0])
                cylinder(h = y_len, r = r);
        if (flat_plus_z) {
            translate([cx - r - 1, y_outer - y_len - 0.1, z_ctr + foff])
                cube([dia + 2, y_len + 0.2, dia]);
        } else {
            translate([cx - r - 1, y_outer - y_len - 0.1, z_ctr - foff - dia])
                cube([dia + 2, y_len + 0.2, dia]);
        }
    }
}

module tabs_12(extra_xy = 0, z0 = Z_SPLIT_12 - 0.05, h = TAB_H + 0.05) {
    xt = CASE_W / 2 - TAB_INSET - TAB_THK / 2;
    yb = TAB_INSET + TAB_THK / 2;
    yt = CASE_H - TAB_INSET - TAB_THK / 2;
    specs = [
        [-xt, 42.00, TAB_THK, 40.00],
        [ xt, 69.25, TAB_THK,  9.50],
        [ xt, 10.00, TAB_THK, 10.00],
        [-14.50, yt, 11.00, TAB_THK],
        [ 14.50, yt, 11.00, TAB_THK],
        [-13.00, yb, 14.00, TAB_THK],
    ];
    for (t = specs) {
        translate([t[0] - (t[2] + 2 * extra_xy) / 2, t[1] - (t[3] + 2 * extra_xy) / 2, z0])
            cube([t[2] + 2 * extra_xy, t[3] + 2 * extra_xy, h]);
    }
}

module tabs_23(extra_xy = 0, z0 = Z_SPLIT_23 - 0.05, h = 0.95) {
    xt = CASE_W / 2 - TAB_INSET - TAB_THK / 2;
    yb = TAB_INSET + TAB_THK / 2;
    yt = CASE_H - TAB_INSET - TAB_THK / 2;
    specs = [
        [-xt, 42.00, TAB_THK, 38.00],
        [ xt, 42.00, TAB_THK, 38.00],
        [  0.00, yt, 26.00, TAB_THK],
        [  0.00, yb, 26.00, TAB_THK],
    ];
    for (t = specs) {
        translate([t[0] - (t[2] + 2 * extra_xy) / 2, t[1] - (t[3] + 2 * extra_xy) / 2, z0])
            cube([t[2] + 2 * extra_xy, t[3] + 2 * extra_xy, h]);
    }
}

// =============================================================================
// Piece 1A: Top_Dress_Cover (Z = 0.00 .. -5.40, prints FACE-DOWN)
// =============================================================================
module top_dress_cover() {
    sd_cy = (WS_SD_Y0 + WS_SD_Y1) / 2;
    sd_wy = WS_SD_Y1 - WS_SD_Y0;
    sd_z_top = WS_SD_Z + WS_SD_H / 2;
    sd_z_bot = Z_SPLIT_DRESS - 0.20;
    difference() {
        union() {
            difference() {
                rounded_box(CASE_W, CASE_H, abs(Z_SPLIT_DRESS), CORNER_R, 0, CASE_H / 2, Z_SPLIT_DRESS);
                rounded_box(WS_GLASS_POCKET_W, WS_GLASS_POCKET_H, abs(Z_LIP_TOP) + 0.5,
                            WS_GLASS_R + 0.2, WS_CX, WS_CY, Z_LIP_TOP);
                hull() {
                    translate([WS_CX, WS_CY, Z_LIP_TOP])
                        linear_extrude(0.01) square([WS_GLASS_POCKET_W, WS_GLASS_POCKET_H], center = true);
                    translate([WS_CX, WS_CY, Z_LIP_THROAT_TOP])
                        linear_extrude(0.01) square([WS_LIP_OPEN_W, WS_LIP_OPEN_H], center = true);
                }
                rounded_box(WS_LIP_OPEN_W, WS_LIP_OPEN_H, Z_LIP_THROAT_TOP - Z_LIP_THROAT_BOT + 0.05,
                            1.2, WS_CX, WS_CY, Z_LIP_THROAT_BOT);
                rounded_box(CASE_W - 2 * DRESS_SKIRT_THK, CASE_H - 2 * DRESS_SKIRT_THK,
                            abs(Z_SPLIT_DRESS - Z_LIP_THROAT_BOT) + 0.5,
                            max(0.5, CORNER_R - DRESS_SKIRT_THK), 0, CASE_H / 2, Z_SPLIT_DRESS - 0.5);
                // Open-bottom MicroSD U-notch + shallow fingernail scoop
                translate([WS_PCBA_W / 2 + 0.5, WS_SD_Y0, sd_z_bot])
                    cube([CASE_W / 2 - WS_PCBA_W / 2, sd_wy, sd_z_top - sd_z_bot]);
                translate([CASE_W / 2 - 0.85, sd_cy, -4.20])
                    rotate([0, 90, 0])
                        scale([1.30 / 6.25, 1, 1])
                            cylinder(h = 1.5, r = 6.25);
            }
            // Vertical drop-in SW1 closing cap tab (zero bridging on Support_Frame)
            sw1_tab_wy = WS_SW1_SLOT_W - 2 * SW1_CAP_TAB_CLEAR;
            sw1_tab_zb = WS_SW1_Z + WS_SW1_SLOT_H / 2;
            translate([X_IN, WS_SW1_Y_CTR - sw1_tab_wy / 2, sw1_tab_zb])
                cube([WALL_SIDE, sw1_tab_wy, Z_LIP_THROAT_BOT - sw1_tab_zb + 0.05]);
        }
    }
}

// =============================================================================
// Piece 1B: Waveshare_Support_Frame (Z = -5.40 .. -13.00, prints BACK-DOWN)
// =============================================================================
module waveshare_support_frame() {
    h_frame = abs(Z_SPLIT_12 - Z_SPLIT_DRESS);
    shelf_thk = Z_WS_POST_BOT - Z_SPLIT_12;
    cav_r = max(0.5, CORNER_R - WALL_SIDE);
    difference() {
        union() {
            difference() {
                rounded_box(CASE_W, CASE_H, h_frame, CORNER_R, 0, CASE_H / 2, Z_SPLIT_12);
                rounded_box(CAVITY_W, CAVITY_H, h_frame + 1.0, cav_r, 0, CASE_H / 2, Z_SPLIT_12 - 0.5);
            }
            // Upward inner alignment lip telescoping into Top_Dress_Cover
            difference() {
                rounded_box(CASE_W - 2 * (DRESS_SKIRT_THK + TAB_CLEAR),
                            CASE_H - 2 * (DRESS_SKIRT_THK + TAB_CLEAR),
                            DRESS_LIP_H + 0.05,
                            max(0.5, CORNER_R - DRESS_SKIRT_THK - TAB_CLEAR),
                            0, CASE_H / 2, Z_SPLIT_DRESS - 0.05);
                rounded_box(CAVITY_W, CAVITY_H, DRESS_LIP_H + 0.5, cav_r, 0, CASE_H / 2, Z_SPLIT_DRESS - 0.1);
                translate([25.0, DRESS_LIP_SKIP_SD[0], Z_SPLIT_DRESS - 0.2])
                    cube([6.0, DRESS_LIP_SKIP_SD[1] - DRESS_LIP_SKIP_SD[0], DRESS_LIP_H + 0.6]);
                translate([25.0, DRESS_LIP_SKIP_SW1[0], Z_SPLIT_DRESS - 0.2])
                    cube([6.0, DRESS_LIP_SKIP_SW1[1] - DRESS_LIP_SKIP_SW1[0], DRESS_LIP_H + 0.6]);
                translate([DRESS_LIP_SKIP_USBC[0], -1.0, Z_SPLIT_DRESS - 0.2])
                    cube([DRESS_LIP_SKIP_USBC[1] - DRESS_LIP_SKIP_USBC[0], 6.0, DRESS_LIP_H + 0.6]);
            }
            // Four corner standoff ledges flat on bed + brass-post collars
            intersection() {
                rounded_box(CASE_W, CASE_H, h_frame + DRESS_LIP_H + 1, CORNER_R, 0, CASE_H / 2, Z_SPLIT_12 - 0.5);
                union() {
                    for (p = M2_ALL) {
                        sx = p[0] > 0 ? 1 : -1;
                        sy = p[1] > WS_CY ? 1 : -1;
                        x_in = p[0] - sx * 3.60;
                        x_out = sx * (X_IN + 0.60);
                        y_in = p[1] - sy * 3.60;
                        y_out = sy > 0 ? Y_IN_MAX + 0.60 : Y_IN_MIN - 0.60;
                        translate([min(x_in, x_out), min(y_in, y_out), Z_SPLIT_12])
                            cube([abs(x_out - x_in), abs(y_out - y_in), shelf_thk]);
                        translate([p[0], p[1], Z_SPLIT_12])
                            cylinder(h = shelf_thk, d = 7.60);
                        translate([p[0], p[1], Z_WS_POST_BOT])
                            cylinder(h = WS_POST_COLLAR_H, d = WS_POST_COLLAR_OD);
                    }
                }
            }
        }
        // Brass-post collar ID bores
        for (p = M2_ALL) {
            translate([p[0], p[1], Z_WS_POST_BOT - 0.05])
                cylinder(h = WS_POST_COLLAR_H + 0.50, d = WS_POST_COLLAR_ID);
        }
        // TL, TR, BL through-holes + BR flat-head CSK
        for (p = M2_STACK) {
            translate([p[0], p[1], Z_SPLIT_12 - 0.5])
                cylinder(h = shelf_thk + 1.5, d = HOLE_CLEAR_M2);
        }
        csk_through(M2_BR[0], M2_BR[1], Z_SPLIT_12, shelf_thk, HOLE_CLEAR_M2, M2_CSK_HEAD_D, true);

        // Right-wall cutouts (pure round button bores, open-top SW1 U-notch)
        for (by = [WS_RESET_Y, WS_BOOT_Y]) {
            translate([X_IN - 0.5, by, WS_BTN_Z])
                rotate([0, 90, 0])
                    cylinder(h = WALL_SIDE + 1.5, d = WS_BTN_DIA);
        }
        translate([X_IN - 0.5, WS_SD_Y0, WS_SD_Z - WS_SD_H / 2])
            cube([WALL_SIDE + 1.5, WS_SD_Y1 - WS_SD_Y0, Z_SPLIT_DRESS - (WS_SD_Z - WS_SD_H / 2) + 0.4]);
        translate([X_IN - 0.5, WS_SW1_Y_CTR - WS_SW1_SLOT_W / 2, WS_SW1_Z - WS_SW1_SLOT_H / 2])
            cube([WALL_SIDE + 1.5, WS_SW1_SLOT_W, Z_SPLIT_DRESS - (WS_SW1_Z - WS_SW1_SLOT_H / 2) + 0.4]);

        // Bottom open-top 2.8B USB-C U-notch
        translate([WS_USBC_X - WS_USBC_W / 2, -0.5, WS_USBC_Z - WS_USBC_H / 2])
            cube([WS_USBC_W, WALL_BOT + 1.5, Z_SPLIT_DRESS - (WS_USBC_Z - WS_USBC_H / 2) + 0.4]);

        // Inter-deck alignment recesses on Z = -13.00
        tabs_12(TAB_CLEAR, Z_SPLIT_12 - 0.05, TAB_RECESS_DEPTH + 0.05);
    }
}

// =============================================================================
// Piece 2: Mid_Electronics_Box
// =============================================================================
module mid_electronics_box() {
    h_box = Z_SPLIT_12 - Z_SPLIT_23;
    difference() {
        intersection() {
            rounded_box(CASE_W, CASE_H, h_box + TAB_H + 1, CORNER_R, 0, CASE_H / 2, Z_SPLIT_23);
            union() {
                difference() {
                    rounded_box(CASE_W, CASE_H, h_box, CORNER_R, 0, CASE_H / 2, Z_SPLIT_23);
                    rounded_box(CAVITY_W, CAVITY_H, Z_SPLIT_12 - Z_MID_FLOOR_TOP + 0.5,
                                max(0.5, CORNER_R - WALL_SIDE), 0, CASE_H / 2, Z_MID_FLOOR_TOP);
                }
                // SMA bulkhead pad
                translate([-SMA_PAD_W / 2, CASE_H - SMA_PAD_THK, Z_MID_FLOOR_TOP])
                    cube([SMA_PAD_W, SMA_PAD_THK, Z_SPLIT_12 - Z_MID_FLOOR_TOP]);
                // Three stack M2 pillars (TL, TR, BL)
                for (p = M2_STACK) {
                    sx = p[0] > 0 ? 1 : -1;
                    sy = p[1] > WS_CY ? 1 : -1;
                    translate([p[0], p[1], Z_MID_FLOOR_TOP])
                        cylinder(h = Z_SPLIT_12 - Z_MID_FLOOR_TOP, d = RUTHEX_M2_BOSS);
                    wx_w = abs(sx * X_IN - p[0]) + 1.5;
                    wy_w = abs((sy > 0 ? Y_IN_MAX : Y_IN_MIN) - p[1]) + 1.5;
                    translate([(p[0] + sx * X_IN) / 2 - wx_w / 2, p[1] - RUTHEX_M2_BOSS * 0.425, Z_MID_FLOOR_TOP])
                        cube([wx_w, RUTHEX_M2_BOSS * 0.85, Z_SPLIT_12 - Z_MID_FLOOR_TOP]);
                    translate([p[0] - RUTHEX_M2_BOSS * 0.425, (p[1] + (sy > 0 ? Y_IN_MAX : Y_IN_MIN)) / 2 - wy_w / 2, Z_MID_FLOOR_TOP])
                        cube([RUTHEX_M2_BOSS * 0.85, wy_w, Z_SPLIT_12 - Z_MID_FLOOR_TOP]);
                }
                // UM980 left locating rails
                translate([UM_X0 - 1.245, 10.50, Z_MID_FLOOR_TOP]) cube([1.05, 3.50, 2.50]);
                translate([UM_X0 - 1.245, 41.00, Z_MID_FLOOR_TOP]) cube([1.05, 5.50, 2.50]);
                // TPS63020 elevated cradle + corner nubs
                translate([TPS_CX - (TPS_W - 2.4) / 2, TPS_CY - (TPS_H - 2.4) / 2, Z_MID_FLOOR_TOP])
                    cube([TPS_W - 2.4, TPS_H - 2.4, TPS_CRADLE_H]);
                for (sx = [-1, 1], sy = [-1, 1]) {
                    translate([TPS_CX + sx * (TPS_W / 2 + 0.75) - 0.5,
                               TPS_CY + sy * (TPS_H / 2 - 2.50) - 1.9, Z_MID_FLOOR_TOP])
                        cube([1.0, 3.8, TPS_CRADLE_H + 2.2]);
                }
                // CR2032 split C-clip cradle
                difference() {
                    translate([RTC_CX, RTC_CY, Z_MID_FLOOR_TOP])
                        cylinder(h = RTC_CRADLE_H, d = RTC_CRADLE_OD);
                    translate([RTC_CX, RTC_CY, Z_MID_FLOOR_TOP - 0.1])
                        cylinder(h = RTC_CRADLE_H + 0.5, d = RTC_CRADLE_ID);
                    translate([RTC_CX, RTC_CY, Z_MID_FLOOR_TOP - 0.1])
                        rotate([0, 0, RTC_GAP_ANGLE])
                            translate([RTC_CRADLE_OD / 2 - 5, -RTC_GAP_W / 2, 0])
                                cube([10, RTC_GAP_W, RTC_CRADLE_H + 0.5]);
                }
                // Upward alignment tabs
                tabs_12(0, Z_SPLIT_12 - 0.05, TAB_H + 0.05);
            }
        }
        // UM980 flush bottom cutout
        translate([UM_CX - (UM_W + 2 * FIT_CLEAR) / 2, -0.5, Z_MID_FLOOR_TOP])
            cube([UM_W + 2 * FIT_CLEAR, WALL_BOT + 1.2, Z_SPLIT_12 - Z_MID_FLOOR_TOP + 0.5]);
        // UM980 4x M2 floor CSK
        for (sx = [-1, 1], sy = [-1, 1]) {
            csk_through(UM_CX + sx * UM_HOLE_DX / 2, UM_CY + sy * UM_HOLE_DY / 2,
                        Z_SPLIT_23, Z_MID_FLOOR_THK, HOLE_CLEAR_M2, M2_CSK_HEAD_D, true);
        }
        // BAT_SLOT
        rounded_box(BAT_SLOT_W, BAT_SLOT_H, Z_MID_FLOOR_THK + 1, 2.9, BAT_SLOT_CX, BAT_SLOT_CY, Z_SPLIT_23 - 0.5);
        // Top-center SMA-F D-flat bore (bottom -Z D-flat, round hole)
        sma_dflat_y_bore(SMA_X, CASE_H + 0.5, SMA_PAD_THK + 1.5, SMA_Z, SMA_BORE_DIA, SMA_FLAT, false);
        // Three M2 stack bores + BR flush CSK to Battery_Ring top M2 insert
        for (p = M2_STACK) {
            translate([p[0], p[1], Z_SPLIT_23 - 0.5])
                cylinder(h = h_box + TAB_H + 1, d = HOLE_CLEAR_M2);
        }
        csk_through(M2_BR[0], M2_BR[1], Z_SPLIT_23, Z_MID_FLOOR_THK, HOLE_CLEAR_M2, M2_CSK_HEAD_D, false);
        // Bottom rim alignment recesses
        tabs_23(TAB_CLEAR, Z_SPLIT_23 - 0.05, 1.15);
    }
}

// =============================================================================
// Piece 3: Battery_Ring
// =============================================================================
module battery_ring() {
    difference() {
        intersection() {
            rounded_box(CASE_W, CASE_H, BAT_RING_H + 1.5, CORNER_R, 0, CASE_H / 2, Z_SPLIT_34);
            union() {
                difference() {
                    rounded_box(CASE_W, CASE_H, BAT_RING_H, CORNER_R, 0, CASE_H / 2, Z_SPLIT_34);
                    rounded_box(CAVITY_W, CAVITY_H, BAT_RING_H + 1,
                                max(0.5, CORNER_R - WALL_SIDE), 0, CASE_H / 2, Z_SPLIT_34 - 0.5);
                }
                for (p = M2_ALL) {
                    sx = p[0] > 0 ? 1 : -1;
                    sy = p[1] > WS_CY ? 1 : -1;
                    translate([p[0], p[1], Z_SPLIT_34])
                        cylinder(h = BAT_RING_H, d = RUTHEX_M2_BOSS);
                    wx_w = abs(sx * X_IN - p[0]) + 1.5;
                    wy_w = abs((sy > 0 ? Y_IN_MAX : Y_IN_MIN) - p[1]) + 1.5;
                    translate([(p[0] + sx * X_IN) / 2 - wx_w / 2, p[1] - RUTHEX_M2_BOSS * 0.425, Z_SPLIT_34])
                        cube([wx_w, RUTHEX_M2_BOSS * 0.85, BAT_RING_H]);
                    translate([p[0] - RUTHEX_M2_BOSS * 0.425, (p[1] + (sy > 0 ? Y_IN_MAX : Y_IN_MIN)) / 2 - wy_w / 2, Z_SPLIT_34])
                        cube([RUTHEX_M2_BOSS * 0.85, wy_w, BAT_RING_H]);
                }
                tabs_23(0, Z_SPLIT_23 - 0.05, 0.95);
            }
        }
        // Rectangular 3000 mAh LiPo bay (creates D-flat inner faces on TL/TR)
        translate([-BAT_BAY_W / 2, BAT_BAY_Y0, Z_SPLIT_34 - 0.5])
            cube([BAT_BAY_W, BAT_BAY_Y1 - BAT_BAY_Y0, BAT_RING_H + 2]);
        // TL, TR, BL through-bores
        for (p = M2_STACK) {
            translate([p[0], p[1], Z_SPLIT_34 - 0.5])
                cylinder(h = BAT_RING_H + 2, d = HOLE_CLEAR_M2);
        }
        // BR full-height Dia 3.20 mm bore for 2x M2 Ruthex inserts (top & bottom)
        translate([M2_BR[0], M2_BR[1], Z_SPLIT_34 - 0.5])
            cylinder(h = BAT_RING_H + 1.0, d = RUTHEX_M2_OD);
    }
}

// =============================================================================
// Piece 4: Interchangeable Rear Covers + Belt_Clip_Arm
// =============================================================================
module cover_plate_base() {
    difference() {
        rounded_box(CASE_W, CASE_H, COVER_FLAT_THK, CORNER_R, 0, CASE_H / 2, Z_REAR_OUTER_FLAT);
        for (p = M2_ALL) {
            csk_through(p[0], p[1], Z_REAR_OUTER_FLAT, COVER_FLAT_THK, HOLE_CLEAR_M2, M2_CSK_HEAD_D, true);
        }
    }
}

module battery_cover_flat() { cover_plate_base(); }

module battery_cover_pole() {
    z_out = Z_REAR_OUTER_FLAT - POLE_BOSS_PROTRUDE;
    difference() {
        union() {
            cover_plate_base();
            rounded_box(POLE_BOSS_W, POLE_BOSS_H, POLE_BOSS_PROTRUDE + 0.1, 7.9,
                        0, POLE_BOSS_CY, z_out);
            hull() {
                translate([0, POLE_BOSS_CY, Z_REAR_OUTER_FLAT + 0.05])
                    linear_extrude(0.01) rounded_rect_2d(POLE_BOSS_W + 2.4, POLE_BOSS_H + 2.4, 8.5);
                translate([0, POLE_BOSS_CY, Z_REAR_OUTER_FLAT - 1.2])
                    linear_extrude(0.01) rounded_rect_2d(POLE_BOSS_W - 0.4, POLE_BOSS_H - 0.4, 7.6);
            }
        }
        translate([0, POLE_Q20_Y, z_out - 0.1]) cylinder(h = RUTHEX_Q20_DEPTH + 0.1, d = RUTHEX_Q20_OD);
        translate([0, POLE_ANTIROT_Y, z_out - 0.1]) cylinder(h = POLE_ANTIROT_DEPTH + 0.1, d = POLE_ANTIROT_DIA);
    }
}

module battery_cover_clip() {
    z_out = Z_REAR_OUTER_FLAT - CLIP_SPINE_PROTRUDE;
    difference() {
        union() {
            cover_plate_base();
            rounded_box(CLIP_SPINE_W, CLIP_SPINE_H, CLIP_SPINE_PROTRUDE + 0.1, 7.9,
                        0, CLIP_SPINE_CY, z_out);
        }
        for (my = [CLIP_M2_Y_BOT, CLIP_M2_Y_TOP]) {
            translate([0, my, z_out - 0.1]) cylinder(h = RUTHEX_M2_DEPTH + 0.1, d = RUTHEX_M2_OD);
        }
    }
}

module belt_clip_arm() {
    zm = Z_REAR_OUTER_FLAT - CLIP_SPINE_PROTRUDE;
    pts = [
        [23.0, zm], [57.0, zm], [60.8, zm - 0.6], [63.4, zm - 3.2],
        [63.6, zm - 7.0], [60.8, zm - 10.4], [56.0, zm - 11.8], [24.2, zm - 11.8],
        [17.8, zm - 9.4], [13.6, zm - 11.8], [11.8, zm - 10.6], [13.2, zm - 8.6],
        [17.8, zm - 6.6], [24.6, zm - 9.2], [56.0, zm - 9.2], [59.4, zm - 8.2],
        [60.8, zm - 6.0], [60.6, zm - 4.0], [58.4, zm - 3.0], [23.0, zm - 3.0],
    ];
    difference() {
        translate([-ARM_W / 2, 0, 0])
            rotate([90, 0, 90])
                linear_extrude(height = ARM_W)
                    polygon(pts);
        for (my = [CLIP_M2_Y_BOT, CLIP_M2_Y_TOP]) {
            csk_through(0, my, zm - ARM_BASE_THK, ARM_BASE_THK, HOLE_CLEAR_M2, M2_CSK_HEAD_D, true);
        }
    }
}

// =============================================================================
// Piece 5: Side_Actuators
// =============================================================================
module tact_plunger(cy, cz) {
    translate([24.85, cy, cz]) rotate([0, 90, 0]) cylinder(h = 0.75, d = PLUNGER_TIP_DIA);
    translate([25.60, cy, cz]) rotate([0, 90, 0]) cylinder(h = 1.60, d = PLUNGER_FLANGE_DIA);
    translate([27.20, cy, cz]) rotate([0, 90, 0]) cylinder(h = CASE_W / 2 + PLUNGER_PROUD - 27.20, d = PLUNGER_SHAFT_DIA);
}

module sw1_shuttle() {
    cy = WS_SW1_Y_CTR;
    cz = WS_SW1_Z;
    translate([24.80, cy - SW1_FORK_W / 2 - 1.1, cz - SW1_STEM_Z / 2]) cube([1.4, 1.1, SW1_STEM_Z]);
    translate([24.80, cy + SW1_FORK_W / 2, cz - SW1_STEM_Z / 2]) cube([1.4, 1.1, SW1_STEM_Z]);
    translate([26.15, cy - SW1_FLANGE_Y / 2, cz - SW1_FLANGE_Z / 2]) cube([1.1, SW1_FLANGE_Y, SW1_FLANGE_Z]);
    translate([27.20, cy - SW1_STEM_Y / 2, cz - SW1_STEM_Z / 2]) cube([2.9, SW1_STEM_Y, SW1_STEM_Z]);
    translate([30.05, cy - (SW1_STEM_Y + 0.8) / 2, cz - SW1_STEM_Z / 2 - 0.1]) cube([1.0, SW1_STEM_Y + 0.8, SW1_STEM_Z + 0.2]);
}

module side_actuators() {
    tact_plunger(WS_RESET_Y, WS_BTN_Z);
    tact_plunger(WS_BOOT_Y, WS_BTN_Z);
    sw1_shuttle();
}

// =============================================================================
// Hardware Stand-In Models (Display/Preview Only)
// =============================================================================
module hardware_waveshare() {
    color([0.08, 0.10, 0.13]) rounded_box(WS_GLASS_W, WS_GLASS_H, WS_GLASS_THK, WS_GLASS_R, WS_CX, WS_CY, Z_GLASS_BACK);
    color([0.10, 0.18, 0.28]) translate([-WS_ACTIVE_W / 2, WS_CY - WS_ACTIVE_H / 2, -0.05]) cube([WS_ACTIVE_W, WS_ACTIVE_H, 0.1]);
    color([0.08, 0.38, 0.26]) rounded_box(WS_PCBA_W, WS_PCBA_H, WS_PCBA_THK, 0.5, WS_CX, WS_CY, WS_PCBA_Z_BOT);
    color([0.85, 0.70, 0.22])
        for (p = M2_ALL) translate([p[0], p[1], Z_WS_POST_BOT]) cylinder(h = WS_PCBA_Z_BOT - Z_WS_POST_BOT, d = WS_POST_DIA);
}

module hardware_mid() {
    color([0.14, 0.15, 0.18]) rounded_box(UM_W, UM_H, UM_Z_THK, 1.0, UM_CX, UM_CY, Z_MID_FLOOR_TOP);
    color([0.14, 0.32, 0.62]) translate([TPS_CX - TPS_W / 2, TPS_CY - TPS_H / 2, Z_MID_FLOOR_TOP + TPS_CRADLE_H]) cube([TPS_W, TPS_H, TPS_Z_THK]);
    color([0.88, 0.74, 0.14]) translate([RTC_CX, RTC_CY, Z_MID_FLOOR_TOP]) {
        cylinder(h = RTC_CELL_H, d = RTC_CELL_DIA);
        rotate([0, 0, RTC_BOOT_ROT_DEG])
            translate([-5.75, -16.75, 0])
                cube([11.50, 8.50, RTC_CELL_H]);
    }
    color([0.85, 0.68, 0.20]) translate([SMA_X, CASE_H + 0.1, SMA_Z]) rotate([-90, 0, 0]) cylinder(h = 9.0, d = 6.2, $fn = 6);
}

module hardware_lipo() {
    color([0.82, 0.70, 0.20]) rounded_box(BAT_CELL_W, BAT_CELL_H, BAT_CELL_THK, 1.5, 0, BAT_BAY_Y0 + 0.25 + BAT_CELL_H / 2, Z_SPLIT_34 + 0.25);
}

// =============================================================================
// Print-Bed Placement Helper
// =============================================================================
module place_on_bed(mode = "back_down") {
    if (mode == "face_down") {
        translate([0, CASE_H, 0]) rotate([180, 0, 0]) children();
    } else if (mode == "side_yz") {
        rotate([0, 90, 0]) children();
    } else {
        children();
    }
}

// =============================================================================
// Top-Level View Dispatcher
// =============================================================================
if (PART == "all") {
    e = EXPLODE_MM;
    translate([0, 0, 2.3 * e]) {
        color([0.19, 0.23, 0.29]) top_dress_cover();
    }
    translate([0, 0, 1.3 * e]) {
        color([0.27, 0.32, 0.39]) waveshare_support_frame();
        color([0.92, 0.48, 0.12]) side_actuators();
        if (SHOW_HARDWARE) translate([0, 0, 0.45 * e]) hardware_waveshare();
    }
    translate([0, 0, 0.0]) {
        color([0.32, 0.38, 0.45]) mid_electronics_box();
        if (SHOW_HARDWARE) translate([0, 0, 0.35 * e]) hardware_mid();
    }
    translate([0, 0, -1.2 * e]) {
        color([0.18, 0.22, 0.26]) battery_ring();
        if (SHOW_HARDWARE) translate([0, 0, -0.35 * e]) hardware_lipo();
    }
    translate([0, 0, -2.5 * e]) {
        if (COVER_OPT == "pole") {
            color([0.20, 0.36, 0.48]) battery_cover_pole();
        } else if (COVER_OPT == "clip") {
            color([0.20, 0.42, 0.38]) battery_cover_clip();
            translate([0, 0, -0.4 * e]) color([0.14, 0.16, 0.19]) belt_clip_arm();
        } else {
            color([0.22, 0.26, 0.32]) battery_cover_flat();
        }
    }
} else if (PART == "bench_open") {
    // Open bench inspection: Mid_Electronics_Box, Waveshare_Support_Frame, Top_Dress_Cover
    translate([-74, 0, 25.5]) {
        color([0.32, 0.38, 0.45]) mid_electronics_box();
        if (SHOW_HARDWARE) hardware_mid();
    }
    translate([0, 0, 13.0]) {
        color([0.27, 0.32, 0.39]) waveshare_support_frame();
        color([0.92, 0.48, 0.12]) side_actuators();
    }
    translate([74, 0, 0.0]) {
        color([0.19, 0.23, 0.29]) place_on_bed("face_down") top_dress_cover();
    }
} else if (PART == "rear_covers_compare") {
    // Rear faces UP (+Z) for clear visual inspection of all 3 interchangeable covers
    translate([-74, 0, -37.0]) rotate([0, 180, 0]) color([0.22, 0.26, 0.32]) battery_cover_flat();
    translate([  0, 0, -37.0]) rotate([0, 180, 0]) color([0.20, 0.36, 0.48]) battery_cover_pole();
    translate([ 74, 0, -37.0]) rotate([0, 180, 0]) color([0.20, 0.42, 0.38]) battery_cover_clip();
    translate([132, 0, -43.0]) rotate([0, 180, 0]) color([0.14, 0.16, 0.19]) belt_clip_arm();
} else if (PART == "print_plates") {
    translate([-110,   0,  0.00]) color([0.19, 0.23, 0.29]) place_on_bed("face_down") top_dress_cover();
    translate([ -36,   0, 13.00]) color([0.27, 0.32, 0.39]) waveshare_support_frame();
    translate([  38,   0, 25.50]) color([0.32, 0.38, 0.45]) mid_electronics_box();
    translate([ 112,   0, 37.00]) color([0.18, 0.22, 0.26]) battery_ring();
    translate([-110, -98, 39.50]) color([0.22, 0.26, 0.32]) battery_cover_flat();
    translate([ -36, -98, -37.00]) color([0.20, 0.36, 0.48]) place_on_bed("face_down") battery_cover_pole();
    translate([  38, -98, -37.00]) color([0.20, 0.42, 0.38]) place_on_bed("face_down") battery_cover_clip();
    translate([ 142, -92,  7.00]) color([0.14, 0.16, 0.19]) place_on_bed("side_yz") belt_clip_arm();
    translate([ 158,  10, 31.05]) color([0.92, 0.48, 0.12]) rotate([0, 90, 0]) side_actuators();
} else if (PART == "dress_cover_print") {
    translate([0, 0, 0]) place_on_bed("face_down") top_dress_cover();
} else if (PART == "support_frame_print") {
    translate([0, 0, 13.0]) waveshare_support_frame();
} else if (PART == "mid_box_print") {
    translate([0, 0, 25.5]) mid_electronics_box();
} else if (PART == "bat_ring_print") {
    translate([0, 0, 37.0]) battery_ring();
} else if (PART == "cover_flat_print") {
    translate([0, 0, 39.5]) battery_cover_flat();
} else if (PART == "cover_pole_print") {
    translate([0, 0, -37.0]) place_on_bed("face_down") battery_cover_pole();
} else if (PART == "cover_clip_print") {
    translate([0, 0, -37.0]) place_on_bed("face_down") battery_cover_clip();
} else if (PART == "clip_arm_print") {
    translate([0, 0, 7.0]) place_on_bed("side_yz") belt_clip_arm();
} else if (PART == "actuators_print") {
    translate([0, 0, 31.05]) rotate([0, 90, 0]) side_actuators();
} else if (PART == "dress_cover") {
    top_dress_cover();
} else if (PART == "support_frame") {
    waveshare_support_frame();
} else if (PART == "mid_box") {
    mid_electronics_box();
} else if (PART == "bat_ring") {
    battery_ring();
} else if (PART == "cover_flat") {
    battery_cover_flat();
} else if (PART == "cover_pole") {
    battery_cover_pole();
} else if (PART == "cover_clip") {
    battery_cover_clip();
} else if (PART == "clip_arm") {
    belt_clip_arm();
} else if (PART == "actuators") {
    side_actuators();
}

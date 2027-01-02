// =============================================================================
// RTK_Rover_Mini 7-Piece Enclosure v2.1.0 (PETG Support-Free, Bare UM980)
// Parametric OpenSCAD Manifold mirror of mini_specs.py v2.1.0
// Coordinate origin: X = [-30..+30], Y = [0..84], Z = 0 front glass (-Z rear)
// Units: millimeters (mm)
// =============================================================================

/* [View & Export Selector] */
PART = "all"; // ["all", "bench_open", "bottom_door_open", "rear_covers_compare", "print_plates", "dress_cover", "support_frame", "mid_box", "bat_ring", "bat_door", "cover_flat", "cover_pole", "cover_clip", "clip_arm", "actuators", "dress_cover_print", "support_frame_print", "mid_box_print", "bat_ring_print", "bat_door_print", "cover_flat_print", "cover_pole_print", "cover_clip_print", "clip_arm_print", "actuators_print"]
COVER_OPT = "flat"; // ["flat", "pole", "clip"]
SHOW_HARDWARE = true;
SHOW_ANTENNA = true;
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
DRESS_LIP_H = 0.95;
DRESS_LIP_SKIP_SD = [27.00, 43.50];
DRESS_LIP_SKIP_SW1 = [14.20, 22.80];
DRESS_LIP_SKIP_USBC = [-7.50, 7.50];
SW1_CAP_TAB_CLEAR = 0.20;

Z_MID_FLOOR_TOP = -23.50;
Z_MID_FLOOR_THK = 2.00;
Z_SPLIT_23 = -25.50;
BAT_RING_H = 11.50;
Z_SPLIT_34 = -37.00;
COVER_FLAT_THK = 2.50;
Z_REAR_OUTER_FLAT = -39.50;

TAB_THK = 1.00;
TAB_H = 1.20;
TAB_RECESS_DEPTH = 1.40;
TAB_INSET = 0.90;

// --- Waveshare 2.8B (WS_CY = 40.50, aligned w/ UM980 USB-C at X=0.00) ---
WS_CX = 0.00;
WS_CY = 40.50;
WS_GLASS_W = 52.90; WS_GLASS_H = 71.30; WS_GLASS_THK = 1.70; WS_GLASS_R = 2.50;
WS_ACTIVE_W = 43.20; WS_ACTIVE_H = 57.60;
WS_PCBA_W = 47.90; WS_PCBA_H = 66.70; WS_PCBA_THK = 1.60;
WS_PCBA_Z_BOT = -7.20;
WS_PCBA_Y_TOP = WS_CY + WS_PCBA_H / 2;        // 73.85
WS_PCBA_Y_BOT = WS_CY - WS_PCBA_H / 2;        // 7.15
WS_GLASS_POCKET_W = 53.50; WS_GLASS_POCKET_H = 71.90;
WS_LIP_OPEN_W = 50.10; WS_LIP_OPEN_H = 68.50;

WS_POST_DX = 40.90; WS_POST_DY = 59.70; WS_POST_DIA = 4.00;
WS_POST_COLLAR_ID = 4.40; WS_POST_COLLAR_OD = 6.20; WS_POST_COLLAR_H = 0.90;
M2_X = WS_POST_DX / 2;
M2_Y_TOP = WS_CY + WS_POST_DY / 2;            // 70.35
M2_Y_BOT = WS_CY - WS_POST_DY / 2;            // 10.65
M2_ALL = [[-M2_X, M2_Y_TOP], [M2_X, M2_Y_TOP], [-M2_X, M2_Y_BOT], [M2_X, M2_Y_BOT]];

WS_RESET_Y = WS_PCBA_Y_TOP - 14.50;           // 59.35
WS_BOOT_Y = WS_PCBA_Y_TOP - 24.50;            // 49.35
WS_BTN_Z = -8.70; WS_BTN_DIA = 4.00;
WS_SD_Y0 = WS_PCBA_Y_BOT + 21.20;             // 28.35
WS_SD_Y1 = WS_SD_Y0 + 13.50;                  // 41.85
WS_SD_Z = -4.70; WS_SD_H = 2.20;
WS_SW1_Y_CTR = WS_PCBA_Y_TOP - 55.50;         // 18.35
WS_SW1_SLOT_W = 7.70; WS_SW1_SLOT_H = 3.40; WS_SW1_Z = -8.70;
WS_USBC_X = 0.00; WS_USBC_W = 13.00; WS_USBC_H = 6.40; WS_USBC_Z = -8.70;

// --- Mid_Electronics_Box Hardware (Bare UM980 centered) ---
UM_W = 25.40; UM_PCB_H = 36.40; UM_USBC_OVERHANG = 1.50;
UM_CX = 0.00; UM_Y0 = WALL_BOT; UM_PCB_Y0 = UM_Y0 + UM_USBC_OVERHANG;
UM_PCB_CY = UM_PCB_Y0 + UM_PCB_H / 2;         // 22.20
UM_STANDOFF_H = 1.50; UM_STANDOFF_OD = 5.20;
UM_Z_PCB_BOT = Z_MID_FLOOR_TOP + UM_STANDOFF_H; // -22.00
UM_HOLE_DX = 20.00; UM_HOLE_DY = 31.00;
UM_USBC_W = 12.50; UM_USBC_H = 6.50; UM_USBC_Z = -18.00;

TPS_W = 26.00; TPS_H = 18.00; TPS_Z_THK = 5.00;
TPS_CX = 13.50; TPS_CY = 54.50; TPS_CRADLE_H = 1.00;

RTC_CELL_DIA = 21.50; RTC_CELL_H = 4.00;
RTC_CX = -15.20; RTC_CY = 53.50;
RTC_CRADLE_ID = 22.30; RTC_CRADLE_OD = 24.30; RTC_CRADLE_H = 3.80;
RTC_BOOT_ROT_DEG = -15.0; RTC_GAP_ANGLE = 255.0; RTC_GAP_W = 13.00;

BAT_SLOT_CX = -15.10; BAT_SLOT_CY = 9.50; BAT_SLOT_W = 4.20; BAT_SLOT_H = 9.50;

SMA_X = 0.00; SMA_Z = -18.25; SMA_BORE_DIA = 6.60; SMA_FLAT = 5.98;
SMA_PAD_W = 14.00; SMA_PAD_THK = 3.50;

// --- Battery_Ring & Option A Bottom Slide-Out Door ---
BAT_CELL_W = 36.00; BAT_CELL_H = 66.00; BAT_CELL_THK = 11.00;
BAT_BAY_W = 36.40; BAT_BAY_Y0 = 15.25; BAT_BAY_Y1 = 81.50;
BAT_GUIDE_WALL_THK = 1.60; BAT_GUIDE_RIB_Y = 40.50;

DOOR_OPEN_X0 = -18.20; DOOR_OPEN_X1 = 25.20; DOOR_CLEAR = 0.20; DOOR_THK = 2.50;
DOOR_Z_MIN = Z_SPLIT_34 + DOOR_CLEAR;         // -36.80
DOOR_Z_MAX = Z_SPLIT_23 - DOOR_CLEAR;         // -25.70
DOOR_INSERT_X = 22.20; DOOR_INSERT_Z = (Z_SPLIT_23 + Z_SPLIT_34) / 2;
DOOR_CATCH_X0 = -20.70; DOOR_CATCH_Y1 = 4.50;
DOOR_SHELF_X0 = -10.00; DOOR_SHELF_X1 = 14.00;
DOOR_SHELF_Y1 = 14.80; DOOR_SHELF_H = 3.60;

// --- Rear Covers ---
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
    if (rr > 0.05) offset(r = rr) square([w - 2 * rr, h - 2 * rr], center = true);
    else square([w, h], center = true);
}

module rounded_box(w, h, d, r, cx = 0, cy = CASE_H / 2, z_min = 0) {
    translate([cx, cy, z_min]) linear_extrude(height = d) rounded_rect_2d(w, h, r);
}

module csk_through(cx, cy, z_min, thk, hole_d, head_d, cone_at_z_min = true) {
    cone_h = max(0.35, (head_d - hole_d) / 2);
    translate([cx, cy, z_min - 0.5]) cylinder(h = thk + 1.0, d = hole_d);
    if (cone_at_z_min)
        translate([cx, cy, z_min - 0.05]) cylinder(h = cone_h + 0.05, d1 = head_d + 0.1, d2 = hole_d);
    else
        translate([cx, cy, z_min + thk - cone_h]) cylinder(h = cone_h + 0.05, d1 = hole_d, d2 = head_d + 0.1);
}

module gabled_y_slot(cx, wx, y0, y_len, z_ctr, hz, peak_plus_z = true) {
    s = peak_plus_z ? 1 : -1;
    hx = wx / 2; hz2 = hz / 2; c = min(1.0, hx * 0.4, hz2 * 0.5);
    pts = (s > 0)
        ? [[ -hx, -hz2 ], [ hx, -hz2 ], [ hx, hz2 - c ], [ hx - c, hz2 ], [ -hx + c, hz2 ], [ -hx, hz2 - c ]]
        : [[ -hx, hz2 ], [ hx, hz2 ], [ hx, -hz2 + c ], [ hx - c, -hz2 ], [ -hx + c, -hz2 ], [ -hx, -hz2 + c ]];
    translate([cx, y0 + y_len, z_ctr]) rotate([90, 0, 0]) linear_extrude(height = y_len) polygon(pts);
}

module sma_dflat_y_bore(cx, y_outer, y_len, z_ctr, dia, flat_dist, flat_plus_z = false) {
    r = dia / 2; foff = flat_dist - r;
    difference() {
        translate([cx, y_outer, z_ctr]) rotate([90, 0, 0]) cylinder(h = y_len, r = r);
        if (flat_plus_z)
            translate([cx - r - 1, y_outer - y_len - 0.1, z_ctr + foff]) cube([dia + 2, y_len + 0.2, dia]);
        else
            translate([cx - r - 1, y_outer - y_len - 0.1, z_ctr - foff - dia]) cube([dia + 2, y_len + 0.2, dia]);
    }
}

module tabs_12(extra_xy = 0, z0 = Z_SPLIT_12 - 0.05, h = TAB_H + 0.05) {
    xt = CASE_W / 2 - TAB_INSET - TAB_THK / 2;
    yb = TAB_INSET + TAB_THK / 2;
    yt = CASE_H - TAB_INSET - TAB_THK / 2;
    specs = [
        [-xt, 42.00, TAB_THK, 40.00],
        [ xt, 68.50, TAB_THK,  9.00],
        [ xt,  9.00, TAB_THK,  9.00],
        [-14.50, yt, 11.00, TAB_THK],
        [ 14.50, yt, 11.00, TAB_THK],
        [-14.00, yb, 11.00, TAB_THK],
        [ 14.00, yb, 11.00, TAB_THK],
    ];
    for (t = specs)
        translate([t[0] - (t[2] + 2 * extra_xy) / 2, t[1] - (t[3] + 2 * extra_xy) / 2, z0])
            cube([t[2] + 2 * extra_xy, t[3] + 2 * extra_xy, h]);
}

module tabs_23(extra_xy = 0, z0 = Z_SPLIT_23 - 0.05, h = 0.95) {
    xt = CASE_W / 2 - TAB_INSET - TAB_THK / 2;
    yb = TAB_INSET + TAB_THK / 2;
    yt = CASE_H - TAB_INSET - TAB_THK / 2;
    specs = [
        [-xt, 42.00, TAB_THK, 38.00],
        [ xt, 42.00, TAB_THK, 38.00],
        [  0.00, yt, 26.00, TAB_THK],
        [-23.50, yb,  5.00, TAB_THK],
    ];
    for (t = specs)
        translate([t[0] - (t[2] + 2 * extra_xy) / 2, t[1] - (t[3] + 2 * extra_xy) / 2, z0])
            cube([t[2] + 2 * extra_xy, t[3] + 2 * extra_xy, h]);
}

// =============================================================================
// Piece 1A: Top_Dress_Cover (prints FACE-DOWN)
// =============================================================================
module top_dress_cover() {
    sd_cy = (WS_SD_Y0 + WS_SD_Y1) / 2;
    sd_wy = WS_SD_Y1 - WS_SD_Y0;
    sd_z_top = WS_SD_Z + WS_SD_H / 2;
    sd_z_bot = Z_SPLIT_DRESS - 0.20;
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
            translate([WS_PCBA_W / 2 + 0.5, WS_SD_Y0, sd_z_bot])
                cube([CASE_W / 2 - WS_PCBA_W / 2, sd_wy, sd_z_top - sd_z_bot]);
            translate([CASE_W / 2 - 0.85, sd_cy, -4.20])
                rotate([0, 90, 0]) scale([1.30 / 6.25, 1, 1]) cylinder(h = 1.5, r = 6.25);
        }
        sw1_tab_wy = WS_SW1_SLOT_W - 2 * SW1_CAP_TAB_CLEAR;
        sw1_tab_zb = WS_SW1_Z + WS_SW1_SLOT_H / 2;
        translate([X_IN, WS_SW1_Y_CTR - sw1_tab_wy / 2, sw1_tab_zb])
            cube([WALL_SIDE, sw1_tab_wy, Z_LIP_THROAT_BOT - sw1_tab_zb + 0.05]);
    }
}

// =============================================================================
// Piece 1B: Waveshare_Support_Frame (prints BACK-DOWN, 4 M2 through-holes)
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
            intersection() {
                rounded_box(CASE_W, CASE_H, h_frame + DRESS_LIP_H + 1, CORNER_R, 0, CASE_H / 2, Z_SPLIT_12 - 0.5);
                union() {
                    for (p = M2_ALL) {
                        sx = p[0] > 0 ? 1 : -1;
                        sy = p[1] > WS_CY ? 1 : -1;
                        x_in = p[0] - sx * 3.40; x_out = sx * (X_IN + 0.60);
                        y_in = p[1] - sy * 3.40; y_out = sy > 0 ? Y_IN_MAX + 0.60 : Y_IN_MIN - 0.60;
                        translate([min(x_in, x_out), min(y_in, y_out), Z_SPLIT_12])
                            cube([abs(x_out - x_in), abs(y_out - y_in), shelf_thk]);
                        translate([p[0], p[1], Z_SPLIT_12]) cylinder(h = shelf_thk, d = 6.80);
                        translate([p[0], p[1], Z_WS_POST_BOT]) cylinder(h = WS_POST_COLLAR_H, d = WS_POST_COLLAR_OD);
                    }
                }
            }
        }
        for (p = M2_ALL) {
            translate([p[0], p[1], Z_WS_POST_BOT - 0.05]) cylinder(h = WS_POST_COLLAR_H + 0.50, d = WS_POST_COLLAR_ID);
            translate([p[0], p[1], Z_SPLIT_12 - 0.5]) cylinder(h = shelf_thk + 1.5, d = HOLE_CLEAR_M2);
        }
        for (by = [WS_RESET_Y, WS_BOOT_Y])
            translate([X_IN - 0.5, by, WS_BTN_Z]) rotate([0, 90, 0]) cylinder(h = WALL_SIDE + 1.5, d = WS_BTN_DIA);
        translate([X_IN - 0.5, WS_SD_Y0, WS_SD_Z - WS_SD_H / 2])
            cube([WALL_SIDE + 1.5, WS_SD_Y1 - WS_SD_Y0, Z_SPLIT_DRESS - (WS_SD_Z - WS_SD_H / 2) + 0.4]);
        translate([X_IN - 0.5, WS_SW1_Y_CTR - WS_SW1_SLOT_W / 2, WS_SW1_Z - WS_SW1_SLOT_H / 2])
            cube([WALL_SIDE + 1.5, WS_SW1_SLOT_W, Z_SPLIT_DRESS - (WS_SW1_Z - WS_SW1_SLOT_H / 2) + 0.4]);
        translate([WS_USBC_X - WS_USBC_W / 2, -0.5, WS_USBC_Z - WS_USBC_H / 2])
            cube([WS_USBC_W, WALL_BOT + 1.5, Z_SPLIT_DRESS - (WS_USBC_Z - WS_USBC_H / 2) + 0.4]);
        tabs_12(TAB_CLEAR, Z_SPLIT_12 - 0.05, TAB_RECESS_DEPTH + 0.05);
    }
}

// =============================================================================
// Piece 2: Mid_Electronics_Box (4 M2 through-pillars, centered Bare UM980)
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
                translate([-SMA_PAD_W / 2, CASE_H - SMA_PAD_THK, Z_MID_FLOOR_TOP])
                    cube([SMA_PAD_W, SMA_PAD_THK, Z_SPLIT_12 - Z_MID_FLOOR_TOP]);
                for (p = M2_ALL) {
                    sx = p[0] > 0 ? 1 : -1; sy = p[1] > WS_CY ? 1 : -1;
                    translate([p[0], p[1], Z_MID_FLOOR_TOP]) cylinder(h = Z_SPLIT_12 - Z_MID_FLOOR_TOP, d = RUTHEX_M2_BOSS);
                    wx_w = abs(sx * X_IN - p[0]) + 1.5;
                    wy_w = abs((sy > 0 ? Y_IN_MAX : Y_IN_MIN) - p[1]) + 1.5;
                    translate([(p[0] + sx * X_IN) / 2 - wx_w / 2, p[1] - RUTHEX_M2_BOSS * 0.425, Z_MID_FLOOR_TOP])
                        cube([wx_w, RUTHEX_M2_BOSS * 0.85, Z_SPLIT_12 - Z_MID_FLOOR_TOP]);
                    translate([p[0] - RUTHEX_M2_BOSS * 0.425, (p[1] + (sy > 0 ? Y_IN_MAX : Y_IN_MIN)) / 2 - wy_w / 2, Z_MID_FLOOR_TOP])
                        cube([RUTHEX_M2_BOSS * 0.85, wy_w, Z_SPLIT_12 - Z_MID_FLOOR_TOP]);
                }
                // Bare UM980 4x floor standoffs (20 x 31 mm exact pitch)
                for (sx = [-1, 1], sy = [-1, 1])
                    translate([UM_CX + sx * UM_HOLE_DX / 2, UM_PCB_CY + sy * UM_HOLE_DY / 2, Z_MID_FLOOR_TOP])
                        cylinder(h = UM_STANDOFF_H, d = UM_STANDOFF_OD);
                // TPS63020 landscape cradle (Upper-Right)
                translate([TPS_CX - (TPS_W - 2.4) / 2, TPS_CY - (TPS_H - 2.4) / 2, Z_MID_FLOOR_TOP])
                    cube([TPS_W - 2.4, TPS_H - 2.4, TPS_CRADLE_H]);
                for (sx = [-1, 1], sy = [-1, 1])
                    translate([TPS_CX + sx * (TPS_W / 2 - 2.5) - 1.9,
                               TPS_CY + sy * (TPS_H / 2 + 0.75) - 0.5, Z_MID_FLOOR_TOP])
                        cube([3.8, 1.0, TPS_CRADLE_H + 2.2]);
                // CR2032 C-clip cradle (Upper-Left, gap at 255 deg)
                difference() {
                    translate([RTC_CX, RTC_CY, Z_MID_FLOOR_TOP]) cylinder(h = RTC_CRADLE_H, d = RTC_CRADLE_OD);
                    translate([RTC_CX, RTC_CY, Z_MID_FLOOR_TOP - 0.1]) cylinder(h = RTC_CRADLE_H + 0.5, d = RTC_CRADLE_ID);
                    translate([RTC_CX, RTC_CY, Z_MID_FLOOR_TOP - 0.1])
                        rotate([0, 0, RTC_GAP_ANGLE])
                            translate([RTC_CRADLE_OD / 2 - 5, -RTC_GAP_W / 2, 0])
                                cube([10, RTC_GAP_W, RTC_CRADLE_H + 0.5]);
                }
                tabs_12(0, Z_SPLIT_12 - 0.05, TAB_H + 0.05);
            }
        }
        gabled_y_slot(UM_CX, UM_USBC_W, -0.5, WALL_BOT + 1.5, UM_USBC_Z, UM_USBC_H, true);
        for (sx = [-1, 1], sy = [-1, 1])
            csk_through(UM_CX + sx * UM_HOLE_DX / 2, UM_PCB_CY + sy * UM_HOLE_DY / 2,
                        Z_SPLIT_23, Z_MID_FLOOR_THK + UM_STANDOFF_H, HOLE_CLEAR_M2, M2_CSK_HEAD_D, true);
        rounded_box(BAT_SLOT_W, BAT_SLOT_H, Z_MID_FLOOR_THK + 1, 2.0, BAT_SLOT_CX, BAT_SLOT_CY, Z_SPLIT_23 - 0.5);
        sma_dflat_y_bore(SMA_X, CASE_H + 0.5, SMA_PAD_THK + 1.5, SMA_Z, SMA_BORE_DIA, SMA_FLAT, false);
        for (p = M2_ALL) translate([p[0], p[1], Z_SPLIT_23 - 0.5]) cylinder(h = h_box + TAB_H + 1, d = HOLE_CLEAR_M2);
        tabs_23(TAB_CLEAR, Z_SPLIT_23 - 0.05, 1.15);
    }
}

// =============================================================================
// Piece 3: Battery_Ring (Full-length slide-out tunnel + horizontal M2 insert)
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
                    sx = p[0] > 0 ? 1 : -1; sy = p[1] > WS_CY ? 1 : -1;
                    translate([p[0], p[1], Z_SPLIT_34]) cylinder(h = BAT_RING_H, d = RUTHEX_M2_BOSS);
                    wx_w = abs(sx * X_IN - p[0]) + 1.5;
                    wy_w = abs((sy > 0 ? Y_IN_MAX : Y_IN_MIN) - p[1]) + 1.5;
                    translate([(p[0] + sx * X_IN) / 2 - wx_w / 2, p[1] - RUTHEX_M2_BOSS * 0.425, Z_SPLIT_34])
                        cube([wx_w, RUTHEX_M2_BOSS * 0.85, BAT_RING_H]);
                    translate([p[0] - RUTHEX_M2_BOSS * 0.425, (p[1] + (sy > 0 ? Y_IN_MAX : Y_IN_MIN)) / 2 - wy_w / 2, Z_SPLIT_34])
                        cube([RUTHEX_M2_BOSS * 0.85, wy_w, BAT_RING_H]);
                }
                // Right horizontal M2 Ruthex anchor block
                translate([BAT_BAY_W / 2, 2.0, Z_SPLIT_34])
                    cube([28.0 - BAT_BAY_W / 2, 5.5, BAT_RING_H]);
                // Continuous interior side guide walls (prevent LiPo twist)
                translate([-BAT_BAY_W / 2 - BAT_GUIDE_WALL_THK, DOOR_CATCH_Y1, Z_SPLIT_34])
                    cube([BAT_GUIDE_WALL_THK, Y_IN_MAX - DOOR_CATCH_Y1, BAT_RING_H]);
                translate([BAT_BAY_W / 2, WALL_BOT, Z_SPLIT_34])
                    cube([BAT_GUIDE_WALL_THK, Y_IN_MAX - WALL_BOT, BAT_RING_H]);
                // Mid-span lateral stiffening ribs
                for (sx = [-1, 1]) {
                    rib_in = BAT_BAY_W / 2 + BAT_GUIDE_WALL_THK - 0.2;
                    rib_out = X_IN + 0.2;
                    translate([sx > 0 ? rib_in : -rib_out,
                               BAT_GUIDE_RIB_Y - BAT_GUIDE_WALL_THK / 2, Z_SPLIT_34])
                        cube([rib_out - rib_in, BAT_GUIDE_WALL_THK, BAT_RING_H]);
                }
                tabs_23(0, Z_SPLIT_23 - 0.05, 0.95);
            }
        }
        // Full-length slide-out LiPo channel
        translate([-BAT_BAY_W / 2, -0.5, Z_SPLIT_34 - 0.5])
            cube([BAT_BAY_W, Y_IN_MAX + 0.5, BAT_RING_H + 2]);
        // Bottom door outer opening
        translate([DOOR_OPEN_X0, -0.5, Z_SPLIT_34 - 0.5])
            cube([DOOR_OPEN_X1 - DOOR_OPEN_X0, 3.0, BAT_RING_H + 2]);
        // Left interior catch pocket
        translate([DOOR_CATCH_X0, WALL_BOT, Z_SPLIT_34 - 0.5])
            cube([DOOR_OPEN_X0 - DOOR_CATCH_X0, DOOR_CATCH_Y1 - WALL_BOT, BAT_RING_H + 2]);
        // Horizontal M2 Ruthex insert bore along +Y
        translate([DOOR_INSERT_X, 2.40, DOOR_INSERT_Z])
            rotate([-90, 0, 0]) cylinder(h = 5.10, d = RUTHEX_M2_OD);
        for (p = M2_ALL) translate([p[0], p[1], Z_SPLIT_34 - 0.5]) cylinder(h = BAT_RING_H + 2, d = HOLE_CLEAR_M2);
    }
}

// =============================================================================
// Piece 4: Battery_Door_Bottom (Option A field-swappable slide-out door)
// =============================================================================
module battery_door_bottom() {
    x0 = DOOR_OPEN_X0 + DOOR_CLEAR;
    x1 = DOOR_OPEN_X1 - DOOR_CLEAR;
    pts = [
        [x0, 0.00], [x1, 0.00], [x1, DOOR_THK],
        [18.00, DOOR_THK], [18.00, 4.20], [16.20, 4.20], [16.20, DOOR_THK],
        [-16.20, DOOR_THK], [-16.20, 4.30], [-20.40, 4.30], [-20.40, 2.70], [x0, 2.70],
    ];
    cone_h = (M2_CSK_HEAD_D - HOLE_CLEAR_M2) / 2;
    difference() {
        union() {
            translate([0, 0, DOOR_Z_MIN]) linear_extrude(height = DOOR_Z_MAX - DOOR_Z_MIN) polygon(pts);
            translate([DOOR_SHELF_X0, DOOR_THK - 0.10, DOOR_Z_MIN])
                cube([DOOR_SHELF_X1 - DOOR_SHELF_X0, DOOR_SHELF_Y1 - (DOOR_THK - 0.10), DOOR_SHELF_H]);
        }
        translate([DOOR_INSERT_X, -0.5, DOOR_INSERT_Z]) rotate([-90, 0, 0]) cylinder(h = DOOR_THK + 1.0, d = HOLE_CLEAR_M2);
        translate([DOOR_INSERT_X, -0.05, DOOR_INSERT_Z]) rotate([-90, 0, 0]) cylinder(h = cone_h + 0.05, d1 = M2_CSK_HEAD_D + 0.1, d2 = HOLE_CLEAR_M2);
    }
}

// =============================================================================
// Piece 5: Interchangeable Rear Covers + Belt_Clip_Arm
// =============================================================================
module cover_plate_base() {
    difference() {
        rounded_box(CASE_W, CASE_H, COVER_FLAT_THK, CORNER_R, 0, CASE_H / 2, Z_REAR_OUTER_FLAT);
        for (p = M2_ALL) csk_through(p[0], p[1], Z_REAR_OUTER_FLAT, COVER_FLAT_THK, HOLE_CLEAR_M2, M2_CSK_HEAD_D, true);
    }
}
module battery_cover_flat() { cover_plate_base(); }
module battery_cover_pole() {
    z_out = Z_REAR_OUTER_FLAT - POLE_BOSS_PROTRUDE;
    difference() {
        union() {
            cover_plate_base();
            rounded_box(POLE_BOSS_W, POLE_BOSS_H, POLE_BOSS_PROTRUDE + 0.1, 7.9, 0, POLE_BOSS_CY, z_out);
            hull() {
                translate([0, POLE_BOSS_CY, Z_REAR_OUTER_FLAT + 0.05]) linear_extrude(0.01) rounded_rect_2d(POLE_BOSS_W + 2.4, POLE_BOSS_H + 2.4, 8.5);
                translate([0, POLE_BOSS_CY, Z_REAR_OUTER_FLAT - 1.2]) linear_extrude(0.01) rounded_rect_2d(POLE_BOSS_W - 0.4, POLE_BOSS_H - 0.4, 7.6);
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
            rounded_box(CLIP_SPINE_W, CLIP_SPINE_H, CLIP_SPINE_PROTRUDE + 0.1, 7.9, 0, CLIP_SPINE_CY, z_out);
        }
        for (my = [CLIP_M2_Y_BOT, CLIP_M2_Y_TOP])
            translate([0, my, z_out - 0.1]) cylinder(h = RUTHEX_M2_DEPTH + 0.1, d = RUTHEX_M2_OD);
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
        translate([-ARM_W / 2, 0, 0]) rotate([90, 0, 90]) linear_extrude(height = ARM_W) polygon(pts);
        for (my = [CLIP_M2_Y_BOT, CLIP_M2_Y_TOP]) csk_through(0, my, zm - ARM_BASE_THK, ARM_BASE_THK, HOLE_CLEAR_M2, M2_CSK_HEAD_D, true);
    }
}

// =============================================================================
// Piece 6: Side_Actuators
// =============================================================================
module tact_plunger(cy, cz) {
    translate([24.85, cy, cz]) rotate([0, 90, 0]) cylinder(h = 0.75, d = PLUNGER_TIP_DIA);
    translate([25.60, cy, cz]) rotate([0, 90, 0]) cylinder(h = 1.60, d = PLUNGER_FLANGE_DIA);
    translate([27.20, cy, cz]) rotate([0, 90, 0]) cylinder(h = CASE_W / 2 + PLUNGER_PROUD - 27.20, d = PLUNGER_SHAFT_DIA);
}
module sw1_shuttle() {
    cy = WS_SW1_Y_CTR; cz = WS_SW1_Z;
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
// Hardware Stand-Ins (Preview Only)
// =============================================================================
module hardware_waveshare() {
    color([0.08, 0.10, 0.13]) rounded_box(WS_GLASS_W, WS_GLASS_H, WS_GLASS_THK, WS_GLASS_R, WS_CX, WS_CY, Z_GLASS_BACK);
    color([0.10, 0.18, 0.28]) translate([-WS_ACTIVE_W / 2, WS_CY - WS_ACTIVE_H / 2, -0.05]) cube([WS_ACTIVE_W, WS_ACTIVE_H, 0.1]);
    color([0.08, 0.38, 0.26]) rounded_box(WS_PCBA_W, WS_PCBA_H, WS_PCBA_THK, 0.5, WS_CX, WS_CY, WS_PCBA_Z_BOT);
    color([0.85, 0.70, 0.22]) for (p = M2_ALL) translate([p[0], p[1], Z_WS_POST_BOT]) cylinder(h = WS_PCBA_Z_BOT - Z_WS_POST_BOT, d = WS_POST_DIA);
}
module hardware_mid() {
    // Bare UM980 PCB + Heatsink + USB-C + IPEX tower
    color([0.12, 0.42, 0.28]) translate([-UM_W / 2, UM_PCB_Y0, UM_Z_PCB_BOT]) cube([UM_W, UM_PCB_H, 1.6]);
    color([0.16, 0.18, 0.22]) translate([-10.3, UM_PCB_Y0 + 6.5, UM_Z_PCB_BOT + 1.6]) cube([20.6, 23.4, 7.1]);
    color([0.75, 0.77, 0.80]) translate([-4.5, UM_Y0, UM_Z_PCB_BOT + 1.6]) cube([9.0, 7.5, 3.2]);
    color([0.82, 0.66, 0.20]) translate([6.0, UM_PCB_Y0 + 6.7, UM_Z_PCB_BOT + 1.6]) cylinder(h = 9.4, d = 3.0);
    // TPS63020 landscape
    color([0.14, 0.32, 0.62]) translate([TPS_CX - TPS_W / 2, TPS_CY - TPS_H / 2, Z_MID_FLOOR_TOP + TPS_CRADLE_H]) cube([TPS_W, TPS_H, TPS_Z_THK]);
    // CR2032 + shrink-boot tail
    color([0.88, 0.74, 0.14]) translate([RTC_CX, RTC_CY, Z_MID_FLOOR_TOP]) {
        cylinder(h = RTC_CELL_H, d = RTC_CELL_DIA);
        rotate([0, 0, RTC_BOOT_ROT_DEG]) translate([-5.75, -16.75, 0]) cube([11.5, 8.5, RTC_CELL_H]);
    }
    // SMA-F hex nut
    color([0.85, 0.68, 0.20]) translate([SMA_X, CASE_H + 0.1, SMA_Z]) rotate([-90, 0, 0]) cylinder(h = 7.4, d = 9.2, $fn = 6);
}
module hardware_helix() {
    color([0.14, 0.16, 0.19]) translate([SMA_X, CASE_H + 7.5, SMA_Z]) rotate([-90, 0, 0]) {
        cylinder(h = 12.0, d = 28.0);
        translate([0, 0, 12.0]) cylinder(h = 47.5, d = 25.0);
    }
}
module hardware_lipo() {
    color([0.82, 0.70, 0.20]) rounded_box(BAT_CELL_W, BAT_CELL_H, BAT_CELL_THK, 1.5, 0, BAT_BAY_Y0 + 0.12 + BAT_CELL_H / 2, Z_SPLIT_34 + 0.25);
}

module place_on_bed(mode = "back_down") {
    if (mode == "face_down") translate([0, CASE_H, 0]) rotate([180, 0, 0]) children();
    else if (mode == "side_yz") rotate([0, 90, 0]) children();
    else children();
}

// =============================================================================
// Top-Level View Dispatcher
// =============================================================================
if (PART == "all") {
    e = EXPLODE_MM;
    translate([0, 0, 2.3 * e]) color([0.19, 0.23, 0.29]) top_dress_cover();
    translate([0, 0, 1.3 * e]) {
        color([0.27, 0.32, 0.39]) waveshare_support_frame();
        color([0.92, 0.48, 0.12]) side_actuators();
        if (SHOW_HARDWARE) translate([0, 0, 0.45 * e]) hardware_waveshare();
    }
    translate([0, 0, 0]) {
        color([0.32, 0.38, 0.45]) mid_electronics_box();
        if (SHOW_HARDWARE) {
            translate([0, 0, 0.30 * e]) hardware_mid();
            if (SHOW_ANTENNA) translate([0, 0.8 * e, 0]) hardware_helix();
        }
    }
    translate([0, 0, -1.2 * e]) {
        color([0.18, 0.22, 0.26]) battery_ring();
        translate([0, -0.75 * e, 0]) color([0.15, 0.56, 0.50]) battery_door_bottom();
        if (SHOW_HARDWARE) translate([0, -0.25 * e, -0.30 * e]) hardware_lipo();
    }
    translate([0, 0, -2.5 * e]) {
        if (COVER_OPT == "pole") color([0.20, 0.36, 0.48]) battery_cover_pole();
        else if (COVER_OPT == "clip") {
            color([0.20, 0.42, 0.38]) battery_cover_clip();
            translate([0, 0, -0.4 * e]) color([0.14, 0.16, 0.19]) belt_clip_arm();
        } else color([0.22, 0.26, 0.32]) battery_cover_flat();
    }
} else if (PART == "bench_open") {
    translate([-74, 0, 25.5]) { color([0.32, 0.38, 0.45]) mid_electronics_box(); if (SHOW_HARDWARE) hardware_mid(); }
    translate([0, 0, 13.0]) { color([0.27, 0.32, 0.39]) waveshare_support_frame(); color([0.92, 0.48, 0.12]) side_actuators(); }
    translate([74, 0, 0.0]) color([0.19, 0.23, 0.29]) place_on_bed("face_down") top_dress_cover();
} else if (PART == "bottom_door_open") {
    color([0.19, 0.23, 0.29]) top_dress_cover();
    color([0.27, 0.32, 0.39]) waveshare_support_frame();
    color([0.92, 0.48, 0.12]) side_actuators();
    color([0.32, 0.38, 0.45]) mid_electronics_box();
    color([0.18, 0.22, 0.26]) battery_ring();
    color([0.20, 0.36, 0.48]) battery_cover_pole();
    if (SHOW_HARDWARE) { hardware_waveshare(); hardware_mid(); translate([0, -18, 0]) hardware_lipo(); }
    translate([0, -34, 0]) color([0.15, 0.56, 0.50]) battery_door_bottom();
} else if (PART == "rear_covers_compare") {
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
    translate([ 112, -20, 36.80]) color([0.15, 0.56, 0.50]) battery_door_bottom();
    translate([ 148, -108,  7.00]) color([0.14, 0.16, 0.19]) place_on_bed("side_yz") belt_clip_arm();
    translate([ 158,  10, 31.05]) color([0.92, 0.48, 0.12]) rotate([0, 90, 0]) side_actuators();
} else if (PART == "dress_cover_print") { translate([0, 0, 0]) place_on_bed("face_down") top_dress_cover();
} else if (PART == "support_frame_print") { translate([0, 0, 13.0]) waveshare_support_frame();
} else if (PART == "mid_box_print") { translate([0, 0, 25.5]) mid_electronics_box();
} else if (PART == "bat_ring_print") { translate([0, 0, 37.0]) battery_ring();
} else if (PART == "bat_door_print") { translate([0, 0, 36.8]) battery_door_bottom();
} else if (PART == "cover_flat_print") { translate([0, 0, 39.5]) battery_cover_flat();
} else if (PART == "cover_pole_print") { translate([0, 0, -37.0]) place_on_bed("face_down") battery_cover_pole();
} else if (PART == "cover_clip_print") { translate([0, 0, -37.0]) place_on_bed("face_down") battery_cover_clip();
} else if (PART == "clip_arm_print") { translate([0, 0, 7.0]) place_on_bed("side_yz") belt_clip_arm();
} else if (PART == "actuators_print") { translate([0, 0, 31.05]) rotate([0, 90, 0]) side_actuators();
} else if (PART == "dress_cover") { top_dress_cover();
} else if (PART == "support_frame") { waveshare_support_frame();
} else if (PART == "mid_box") { mid_electronics_box();
} else if (PART == "bat_ring") { battery_ring();
} else if (PART == "bat_door") { battery_door_bottom();
} else if (PART == "cover_flat") { battery_cover_flat();
} else if (PART == "cover_pole") { battery_cover_pole();
} else if (PART == "cover_clip") { battery_cover_clip();
} else if (PART == "clip_arm") { belt_clip_arm();
} else if (PART == "actuators") { side_actuators();
}

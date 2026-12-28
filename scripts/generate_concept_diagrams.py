#!/usr/bin/env python3
"""
Generate high-resolution wiring and Concept 3 mechanical layout diagrams for
RTK_Rover_Mini (Waveshare ESP32-S3-Touch-LCD-2.8B + MJRTK-UM980 +
TPS63020 +4.20V + CR2032 RTC Backup + 3000 mAh 1S Protected LiPo).

All output paths are strictly repo-relative (zero hardcoded user paths).
"""

import os
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle
import numpy as np

__filename__ = os.path.basename(__file__)
__version__ = "v0.4.0"

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
SCHEM_DIR = os.path.join(REPO_ROOT, "docs", "schematics")
MECH_DIR = os.path.join(REPO_ROOT, "docs", "mechanical")
DPI = 220

# Palette (aligned with RTK_Rover wiring_diagram_3_5B_current.png)
C_BG = "#ffffff"
C_SHADOW = "#cbd5e1"
C_BORDER = "#334155"
C_TEXT = "#0f172a"
C_MUTED = "#475569"
C_MCU = "#1d4ed8"
C_MCU_DARK = "#1e3a8a"
C_PWR_NAVY = "#0f172a"
C_TEAL = "#0d9488"
C_CYAN = "#0284c7"
C_RED = "#dc2626"
C_DARK_RED = "#991b1b"
C_ORANGE = "#ea580c"
C_AMBER = "#d97706"
C_AMBER_LIGHT = "#fef3c7"
C_GOLD = "#ca8a04"
C_CHARCOAL = "#1e293b"
C_SLATE_LIGHT = "#f1f5f9"
C_PURPLE = "#7c3aed"


def add_shadow_box(ax, x, y, w, h, fc, ec="#0f172a", lw=1.4, r=1.4,
                   shadow_off=(0.6, -0.6), zorder=2, alpha=1.0, ls="-"):
    if shadow_off is not None:
        sx, sy = shadow_off
        ax.add_patch(FancyBboxPatch(
            (x + sx, y + sy), w, h,
            boxstyle=f"round,pad=0,rounding_size={r}",
            fc=C_SHADOW, ec="none", alpha=0.55, zorder=zorder - 0.5
        ))
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={r}",
        fc=fc, ec=ec, lw=lw, ls=ls, alpha=alpha, zorder=zorder
    )
    ax.add_patch(box)
    return box


def draw_wire(ax, pts, color, lw=2.2, ls="-", zorder=3, arrow_end=False):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    ax.plot(xs, ys, color=color, lw=lw, ls=ls, solid_capstyle="round",
            solid_joinstyle="round", zorder=zorder)
    if arrow_end and len(pts) >= 2:
        ax.annotate(
            "", xy=pts[-1], xytext=pts[-2],
            arrowprops=dict(arrowstyle="-|>,head_length=0.55,head_width=0.32",
                            color=color, lw=lw, shrinkA=0, shrinkB=0),
            zorder=zorder + 0.1
        )


def pin_dot(ax, x, y, color="#fbbf24", ec="#0f172a", r=0.72, zorder=6):
    ax.add_patch(Circle((x, y), r, fc=color, ec=ec, lw=1.0, zorder=zorder))


def draw_resistor_v(ax, cx, y_top, y_bot, label="", color="#0f172a", lw=1.4, zorder=4):
    span = y_top - y_bot
    lead = span * 0.22
    ax.plot([cx, cx], [y_top, y_top - lead], color=color, lw=lw, zorder=zorder)
    ax.plot([cx, cx], [y_bot + lead, y_bot], color=color, lw=lw, zorder=zorder)
    n_zig = 6
    zs_y = np.linspace(y_top - lead, y_bot + lead, n_zig + 1)
    xs = [cx]
    ys = [zs_y[0]]
    amp = 0.72
    for i in range(1, n_zig):
        xs.append(cx + (amp if i % 2 == 1 else -amp))
        ys.append(zs_y[i])
    xs.append(cx)
    ys.append(zs_y[-1])
    ax.plot(xs, ys, color=color, lw=lw, solid_joinstyle="round", zorder=zorder)
    if label:
        ax.text(cx + 1.05, (y_top + y_bot) / 2.0, label, fontsize=5.8,
                color=color, va="center", ha="left", fontweight="bold", zorder=zorder + 1)


def draw_ground_symbol(ax, cx, y_top, color="#1e293b", lw=1.4, zorder=4):
    ax.plot([cx, cx], [y_top, y_top - 1.0], color=color, lw=lw, zorder=zorder)
    for dy, hw in [(1.0, 1.25), (1.65, 0.8), (2.3, 0.35)]:
        ax.plot([cx - hw, cx + hw], [y_top - dy, y_top - dy], color=color, lw=lw, zorder=zorder)


def generate_wiring_diagram():
    fig, ax = plt.subplots(figsize=(13.8, 14.8), dpi=DPI)
    fig.patch.set_facecolor(C_BG)
    ax.set_facecolor(C_BG)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 109)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.text(2.5, 105.2, "RTK_Rover_Mini (2.8B) -- High-Level Wiring Diagram",
            fontsize=19.0, fontweight="bold", color=C_TEXT, ha="left", va="center")
    ax.text(2.5, 102.3,
            "2026-12-28  |  Rev 0.4  (Waveshare ESP32-S3-Touch-LCD-2.8B  +  MJRTK-UM980  +  TPS63020 +4.20V  +  CR2032  +  3000 mAh LiPo)",
            fontsize=8.9, color=C_MUTED, ha="left", va="center")
    ax.plot([2.5, 97.5], [100.6, 100.6], color="#cbd5e1", lw=1.2)

    # 1. TOP-LEFT: 1S 3.7V 3000 mAh Protected LiPo
    bx, by, bw, bh = 5.0, 70.0, 22.0, 21.5
    add_shadow_box(ax, bx, by, bw, bh, fc="#e2e8f0", ec=C_BORDER, lw=1.4, r=1.6)
    ax.add_patch(FancyBboxPatch((bx, by + bh - 4.0), bw, 4.0,
                                boxstyle="round,pad=0,rounding_size=1.2",
                                fc="#f97316", ec=C_BORDER, lw=1.2, zorder=2.2))
    ax.text(bx + bw / 2, by + bh - 2.0, "BUILT-IN PCM PROTECTION",
            fontsize=6.9, fontweight="bold", color="#ffffff", ha="center", va="center", zorder=3)
    ax.text(bx + bw / 2, by + 12.1, "1S 3.7V LiPo", fontsize=12.4,
            fontweight="bold", color=C_TEXT, ha="center", va="center", zorder=3)
    ax.text(bx + bw / 2, by + 9.0, "3000 mAh  (11.1 Wh)", fontsize=9.1,
            fontweight="bold", color="#1e293b", ha="center", va="center", zorder=3)
    ax.text(bx + bw / 2, by + 6.0, "36 x 66 x 11 mm Pouch", fontsize=7.5,
            color=C_MUTED, ha="center", va="center", zorder=3)
    ax.text(bx + bw / 2, by + 3.1, "(Mand. PCM -- TPS63020 Vin min 1.8V)", fontsize=6.3,
            color=C_DARK_RED, fontweight="bold", ha="center", va="center", zorder=3)

    bat_p_y, bat_n_y = 83.0, 75.8
    pin_dot(ax, bx + bw, bat_p_y, color=C_RED)
    pin_dot(ax, bx + bw, bat_n_y, color="#1e293b")
    ax.text(bx + bw - 1.2, bat_p_y, "+", fontsize=10, fontweight="bold", color=C_RED, ha="right", va="center", zorder=4)
    ax.text(bx + bw - 1.2, bat_n_y, "-", fontsize=11, fontweight="bold", color="#0f172a", ha="right", va="center", zorder=4)

    jst_x = 30.2
    add_shadow_box(ax, jst_x - 1.4, 73.5, 2.8, 11.8, fc="#f8fafc", ec="#475569", lw=1.2, r=0.6, shadow_off=None, zorder=4)
    ax.text(jst_x, 87.1, "JST-PH2.0\nConnector", fontsize=6.2, fontweight="bold",
            color=C_TEXT, ha="center", va="bottom", zorder=5)
    draw_wire(ax, [(bx + bw, bat_p_y), (jst_x - 1.4, bat_p_y)], C_DARK_RED, lw=2.4)
    draw_wire(ax, [(bx + bw, bat_n_y), (jst_x - 1.4, bat_n_y)], "#1e293b", lw=2.4)

    sw_x1, sw_x2 = 34.0, 38.8
    draw_wire(ax, [(jst_x + 1.4, bat_p_y), (sw_x1, bat_p_y)], C_DARK_RED, lw=2.4)
    add_shadow_box(ax, sw_x1 - 0.6, bat_p_y - 2.3, (sw_x2 - sw_x1) + 1.2, 4.6,
                   fc=C_AMBER_LIGHT, ec=C_AMBER, lw=1.2, r=0.7, shadow_off=None, zorder=3.5)
    ax.add_patch(Circle((sw_x1, bat_p_y), 0.55, fc="#ffffff", ec=C_TEXT, lw=1.1, zorder=5))
    ax.add_patch(Circle((sw_x2, bat_p_y), 0.55, fc="#ffffff", ec=C_TEXT, lw=1.1, zorder=5))
    ax.plot([sw_x1, sw_x2 - 0.2], [bat_p_y, bat_p_y + 1.65], color=C_TEXT, lw=2.0, zorder=5)
    ax.text((sw_x1 + sw_x2) / 2, bat_p_y + 3.6, "MAIN POWER\nSLIDE SWITCH\n(0.00 uA OFF)",
            fontsize=6.2, fontweight="bold", color=C_AMBER, ha="center", va="bottom", zorder=5)

    # 1B. TOP-CENTER: CR2032 3V RTC Backup Coin Cell
    cx_rtc, cy_rtc, r_rtc = 53.75, 91.5, 4.9
    ax.add_patch(Circle((cx_rtc + 0.4, cy_rtc - 0.4), r_rtc, fc=C_SHADOW, ec="none", alpha=0.55, zorder=1.5))
    ax.add_patch(Circle((cx_rtc, cy_rtc), r_rtc, fc="#e2e8f0", ec="#334155", lw=1.4, zorder=2.5))
    ax.add_patch(Circle((cx_rtc, cy_rtc), r_rtc - 0.8, fc="#f8fafc", ec="#94a3b8", lw=0.8, zorder=2.6))
    ax.text(cx_rtc, cy_rtc + 0.7, "CR2032", fontsize=6.6, fontweight="bold", color=C_TEXT, ha="center", va="center", zorder=4)
    ax.text(cx_rtc, cy_rtc - 1.3, "3V RTC Cell\n(Dia 21.5x4)", fontsize=4.3, color=C_MUTED, ha="center", va="center", zorder=4)
    # Wire straight down into 2.8B top SH1.0-2P RTC BAT port
    draw_wire(ax, [(cx_rtc - 1.1, cy_rtc - r_rtc), (cx_rtc - 1.1, 79.0)], C_PURPLE, lw=1.9)
    draw_wire(ax, [(cx_rtc + 1.1, cy_rtc - r_rtc), (cx_rtc + 1.1, 79.0)], "#1e293b", lw=1.9)
    ax.text(cx_rtc + 5.7, 83.2, "SH1.0-2P\nRTC_BAT\n(PCF85063)", fontsize=4.9, fontweight="bold",
            color=C_PURPLE, ha="left", va="center")

    # 2. TOP-RIGHT: Slinkdsco Active Helix Antenna
    ant_cx, ant_by = 84.5, 83.5
    add_shadow_box(ax, ant_cx - 3.6, ant_by + 3.2, 7.2, 11.2, fc="#1e293b", ec="#0f172a", lw=1.3, r=2.0, zorder=3)
    for i in range(4):
        cy = ant_by + 5.0 + i * 2.1
        ax.plot([ant_cx - 2.0, ant_cx + 2.0], [cy, cy + 0.9], color="#fbbf24", lw=1.6, zorder=4)
    add_shadow_box(ax, ant_cx - 2.0, ant_by + 0.2, 4.0, 3.0, fc=C_GOLD, ec="#713f12", lw=1.1, r=0.4, shadow_off=None, zorder=3)
    ax.text(ant_cx, ant_by + 16.0, "Slinkdsco Active Helix Antenna",
            fontsize=9.2, fontweight="bold", color=C_TEXT, ha="center", va="bottom")
    ax.text(ant_cx, ant_by + 14.8, "L1/L2/L5 Multi-Band GNSS (50 Ohm SMA-F)",
            fontsize=6.9, color=C_MUTED, ha="center", va="bottom")

    # 3. CENTER: Waveshare ESP32-S3-Touch-LCD-2.8B
    mx, my, mw, mh = 42.0, 42.0, 23.5, 37.0
    add_shadow_box(ax, mx, my, mw, mh, fc=C_MCU, ec=C_MCU_DARK, lw=1.8, r=1.8, zorder=2)

    # Top RTC socket dot
    pin_dot(ax, cx_rtc - 1.1, my + mh, color=C_PURPLE, r=0.55)
    pin_dot(ax, cx_rtc + 1.1, my + mh, color="#64748b", r=0.55)

    add_shadow_box(ax, mx + mw / 2 - 3.2, my - 1.8, 6.4, 2.2, fc="#94a3b8", ec=C_BORDER, lw=1.0, r=0.5, shadow_off=None, zorder=3)
    ax.text(mx + mw / 2, my - 2.3, "USB-C Down\n(5V VBUS / Debug)",
            fontsize=5.6, fontweight="bold", color=C_TEXT, ha="center", va="top")

    add_shadow_box(ax, mx + 4.4, my + 16.2, mw - 8.8, 17.5, fc=C_MCU_DARK, ec="#60a5fa", lw=1.1, r=0.9, shadow_off=None, zorder=3)
    ax.text(mx + mw / 2, my + 29.8, "2.8\" Touch LCD", fontsize=7.8, fontweight="bold", color="#e0f2fe", ha="center", va="center", zorder=4)
    ax.text(mx + mw / 2, my + 27.2, "480x640 RGB565\nST7701S + GT911", fontsize=5.8, color="#93c5fd", ha="center", va="center", zorder=4)
    ax.text(mx + mw / 2, my + 23.0, "ESP32-S3R8", fontsize=8.0, fontweight="bold", color="#ffffff", ha="center", va="center", zorder=4)
    ax.text(mx + mw / 2, my + 19.5, "8MB PSRAM | 16MB Flash\nBLE 5.0 (FICP v1.0.0)\nQMI8658C | PCF85063", fontsize=5.1, color="#bfdbfe", ha="center", va="center", zorder=4)

    ax.text(mx + mw / 2, my + 12.8, "Waveshare", fontsize=9.4, fontweight="bold", color="#ffffff", ha="center", va="center", zorder=4)
    ax.text(mx + mw / 2, my + 10.1, "ESP32-S3-Touch-LCD-2.8B", fontsize=6.1, fontweight="bold", color="#dbeafe", ha="center", va="center", zorder=4)
    ax.text(mx + mw / 2, my + 7.4, "EXIO8 Buzzer | 1-bit SD_MMC", fontsize=5.2, color="#fde68a", ha="center", va="center", zorder=4)
    ax.text(mx + mw / 2, my + 4.4, "24-Pin (2x12) Bottom Header\n(Tap 3V3/GND/TXD/RXD)", fontsize=4.7, color="#bfdbfe", ha="center", va="center", style="italic", zorder=4)
    ax.text(mx + mw / 2, my + 1.5, "Spare I2C0: IO7/IO15 (400kHz)", fontsize=4.5, color="#93c5fd", ha="center", va="center", zorder=4)

    # MCU Left Pins
    mcu_l_pins = [(69.5, "BAT", C_DARK_RED), (64.0, "GND", "#64748b"), (56.5, "3V3", C_ORANGE)]
    for py, label, col in mcu_l_pins:
        pin_dot(ax, mx, py, color=col, ec="#0f172a")
        ax.text(mx + 1.15, py, label, fontsize=6.1, fontweight="bold", color="#e2e8f0", ha="left", va="center", zorder=4)
    ax.text(mx + 1.15, 67.5, "(MX1.25)", fontsize=4.5, color="#93c5fd", ha="left", va="center", zorder=4)
    ax.text(mx + 1.15, 62.0, "(MX1.25)", fontsize=4.5, color="#93c5fd", ha="left", va="center", zorder=4)
    ax.text(mx + 1.15, 54.5, "(24-pin)", fontsize=4.5, color="#fed7aa", ha="left", va="center", zorder=4)

    # MCU Right Pins: 24-pin / SH1.0-4P UART
    mcu_r_pins = [(67.5, "IO44 RXD", C_TEAL), (61.5, "IO43 TXD", C_CYAN), (55.5, "GND", "#64748b")]
    for py, label, col in mcu_r_pins:
        pin_dot(ax, mx + mw, py, color=col, ec="#0f172a")
        ax.text(mx + mw - 1.15, py, label, fontsize=5.6, fontweight="bold", color="#e2e8f0", ha="right", va="center", zorder=4)
    ax.text(mx + mw - 0.9, 70.6, "24-pin /\nSH1.0 UART", fontsize=4.4, fontweight="bold", color="#fde68a", ha="right", va="bottom", zorder=4)

    ax.text(mx + mw / 2, 34.4,
            "Native Core preset: waveshare_s3_28b.h (ETA6098 + IO4 BAT_ADC 3.0x)\n"
            "RGB LCD (20 GPIOs) | SD_MMC (IO1/2/42) | BL (IO6) | BOOT (IO0)",
            fontsize=5.2, color=C_MUTED, ha="center", va="top",
            bbox=dict(boxstyle="round,pad=0.30", fc=C_SLATE_LIGHT, ec="#cbd5e1", lw=0.85), zorder=5)

    # 4. BOTTOM-LEFT: TPS63020 +4.20V Buck-Boost
    px, py, pw, ph = 5.0, 29.5, 24.5, 22.5
    add_shadow_box(ax, px, py, pw, ph, fc=C_PWR_NAVY, ec="#020617", lw=1.6, r=1.5, zorder=2)
    add_shadow_box(ax, px + 1.2, py + ph - 4.0, pw - 2.4, 2.9, fc=C_TEAL, ec="none", lw=0, r=0.8, shadow_off=None, zorder=3)
    ax.text(px + pw / 2, py + ph - 2.55, "TPS63020 +4.20V BUCK-BOOST",
            fontsize=7.3, fontweight="bold", color="#ffffff", ha="center", va="center", zorder=4)

    ax.text(px + pw / 2, py + 15.8, "TI TPS63020 (2.4 MHz Sync)", fontsize=7.0,
            color="#e2e8f0", fontweight="bold", ha="center", va="center", zorder=3)
    ax.text(px + pw / 2, py + 13.7, "Vin: 1.8 - 5.5V  |  Iout: 2A+  |  ~90% Eff.", fontsize=6.0,
            color="#94a3b8", ha="center", va="center", zorder=3)

    jx, jy, jw, jh = px + 2.0, py + 5.7, pw - 4.0, 6.2
    add_shadow_box(ax, jx, jy, jw, jh, fc="#1e293b", ec="#475569", lw=1.0, r=0.6, shadow_off=None, zorder=3)
    ax.text(jx + jw / 2, jy + jh - 1.15, "FIXED OUTPUT SOLDER JUMPERS", fontsize=5.7,
            fontweight="bold", color="#cbd5e1", ha="center", va="center", zorder=4)
    pads = [("3V3", False, "#64748b"), ("4V2", True, "#22c55e"), ("5V", False, "#64748b")]
    for i, (plbl, bridged, pcol) in enumerate(pads):
        cx = jx + 3.4 + i * 6.85
        cy = jy + 2.9
        ax.add_patch(Rectangle((cx - 2.0, cy - 0.8), 1.5, 1.6, fc="#cbd5e1", ec="#0f172a", lw=0.6, zorder=4))
        ax.add_patch(Rectangle((cx + 0.5, cy - 0.8), 1.5, 1.6, fc="#cbd5e1", ec="#0f172a", lw=0.6, zorder=4))
        if bridged:
            ax.add_patch(Rectangle((cx - 0.8, cy - 0.55), 1.6, 1.1, fc="#22c55e", ec="#14532d", lw=0.7, zorder=5))
        ax.text(cx, cy - 1.65, f"{plbl} [{'BRIDGED' if bridged else 'open'}]",
                fontsize=5.2, fontweight="bold" if bridged else "normal",
                color=pcol if bridged else "#94a3b8", ha="center", va="center", zorder=4)

    ax.text(px + pw / 2, py + 3.1, "Unsolder factory 5V bridge BEFORE bridging 4V2!",
            fontsize=5.6, color="#fca5a5", fontweight="bold", ha="center", va="center", zorder=3)
    ax.text(px + pw / 2, py + 1.35, "PS -> GND = Forced 2.4 MHz PWM (Lowest RF Ripple)",
            fontsize=5.3, color="#5eead4", ha="center", va="center", zorder=3)

    tps_vin_x, tps_gnd_x = 12.0, 17.5
    tps_en_y = 45.0
    tps_ps_y = 40.0
    tps_out_y = 36.7
    tps_ognd_y = 32.5

    pin_dot(ax, tps_vin_x, py + ph, color=C_DARK_RED)
    pin_dot(ax, tps_gnd_x, py + ph, color="#64748b")
    ax.text(tps_vin_x - 0.9, py + ph + 0.9, "VIN", fontsize=6.2, fontweight="bold", color=C_DARK_RED, ha="right", va="bottom")
    ax.text(tps_gnd_x + 0.9, py + ph + 0.9, "GND", fontsize=6.2, fontweight="bold", color="#1e293b", ha="left", va="bottom")

    pin_dot(ax, px + pw, tps_en_y, color=C_ORANGE)
    pin_dot(ax, px + pw, tps_ps_y, color="#64748b")
    pin_dot(ax, px + pw, tps_out_y, color=C_RED)
    pin_dot(ax, px + pw, tps_ognd_y, color="#64748b")
    ax.text(px + pw + 0.9, tps_en_y + 0.65, "EN", fontsize=6.0, fontweight="bold", color=C_ORANGE, ha="left", va="bottom")
    ax.text(px + pw + 0.9, tps_ps_y + 0.65, "PS", fontsize=6.0, fontweight="bold", color="#334155", ha="left", va="bottom")
    ax.text(px + pw + 0.9, tps_out_y + 0.95, "OUT +4.20V", fontsize=5.8, fontweight="bold", color=C_RED, ha="left", va="bottom",
            bbox=dict(boxstyle="round,pad=0.10", fc="#ffffff", ec="none", alpha=0.95), zorder=7)
    ax.text(px + pw + 0.9, tps_ognd_y - 0.65, "OUT GND", fontsize=5.8, fontweight="bold", color="#1e293b", ha="left", va="top")

    # 5. RIGHT: MJRTK-UM980 (USB-C Flush Down, 2x6 Header Facing UP)
    ux, uy, uw, uh = 74.0, 42.0, 21.0, 34.5
    add_shadow_box(ax, ux, uy, uw, uh, fc=C_CHARCOAL, ec="#020617", lw=1.6, r=1.6, zorder=2)

    add_shadow_box(ax, ux + 7.6, uy - 1.8, 5.8, 2.2, fc="#94a3b8", ec="#020617", lw=0.9, r=0.4, shadow_off=None, zorder=3)
    ax.text(ux + 10.5, uy - 2.3, "USB-C Down (Flush Wall)\nSimultaneous UPrecise", fontsize=5.5,
            fontweight="bold", color=C_TEXT, ha="center", va="top")

    add_shadow_box(ax, ux + uw - 1.2, uy + 4.5, 2.0, 3.2, fc=C_GOLD, ec="#713f12", lw=0.9, r=0.3, shadow_off=None, zorder=3)
    ax.text(ux + uw - 2.0, uy + 6.1, "IPEX", fontsize=5.2, fontweight="bold", color="#fcd34d", ha="right", va="center")

    draw_wire(ax, [(ux + uw + 0.8, uy + 6.1), (97.5, uy + 6.1), (97.5, 80.4), (ant_cx, 80.4), (ant_cx, ant_by + 0.2)],
              "#334155", lw=2.8, zorder=2.5)
    ax.text(90.0, 81.2, "IPEX-to-SMA Coax\n(75 mm Included, ~65 mm run)", fontsize=5.1,
            fontweight="bold", color=C_MUTED, ha="center", va="bottom",
            bbox=dict(boxstyle="round,pad=0.12", fc="#ffffff", ec="none", alpha=0.92))

    # 2x6 Header at TOP (active row on TOP for clean wire entry!)
    hdr_x, hdr_y, hdr_w, hdr_h = ux + 1.0, uy + uh - 13.7, uw - 2.0, 12.2
    add_shadow_box(ax, hdr_x, hdr_y, hdr_w, hdr_h, fc="#0f172a", ec="#475569", lw=1.0, r=0.6, shadow_off=None, zorder=3)
    ax.text(hdr_x + hdr_w / 2, hdr_y + 1.35, "2x6 HDR (+Y; Bottom Row Spare: TX2/RX2)",
            fontsize=4.4, color="#94a3b8", ha="center", va="center", zorder=4)

    active_labels = ["EN", "GND", "TXD", "RXD", "VCC", "PPS"]
    spare_labels = ["EN", "GND", "TX2", "RX2", "VCC", "PPS"]
    col_xs = np.linspace(hdr_x + 1.7, hdr_x + hdr_w - 1.7, 6)
    for cx, al, sl in zip(col_xs, active_labels, spare_labels):
        dot_c = {"EN": "#475569", "GND": "#64748b", "TXD": C_TEAL, "RXD": C_CYAN, "VCC": C_RED, "PPS": "#475569"}[al]
        ax.add_patch(Circle((cx, hdr_y + 8.6), 0.62, fc=dot_c, ec="#0f172a", lw=0.7, zorder=4))
        ax.text(cx, hdr_y + 6.9, al, fontsize=5.0, fontweight="bold",
                color="#e2e8f0" if al not in ("EN", "PPS") else "#64748b", ha="center", va="center", zorder=4)
        ax.add_patch(Circle((cx, hdr_y + 4.4), 0.52, fc="#334155", ec="#64748b", lw=0.7, zorder=4))
        ax.text(cx, hdr_y + 3.0, sl, fontsize=4.6, color="#64748b", ha="center", va="center", zorder=4)

    ax.text(ux + uw / 2, uy + 15.2, "MJRTK-UM980", fontsize=10.2, fontweight="bold",
            color="#f8fafc", ha="center", va="center", zorder=4)
    ax.text(ux + uw / 2, uy + 12.4, "Heatsink Case | COM1", fontsize=5.9,
            color="#94a3b8", ha="center", va="center", zorder=4)
    ax.text(ux + uw / 2, uy + 10.0, "VCC: 3.3-5V | Dual USB-C", fontsize=5.5,
            color="#fcd34d", ha="center", va="center", zorder=4)

    ax.add_patch(Circle((ux + 4.2, uy + 5.8), 0.72, fc="#22c55e", ec="#052e16", lw=0.8, zorder=4))
    ax.text(ux + 5.4, uy + 5.8, "FIX", fontsize=5.6, fontweight="bold", color="#86efac", ha="left", va="center")
    ax.add_patch(Circle((ux + 11.0, uy + 5.8), 0.72, fc="#f59e0b", ec="#451a03", lw=0.8, zorder=4))
    ax.text(ux + 12.2, uy + 5.8, "POS", fontsize=5.6, fontweight="bold", color="#fde68a", ha="left", va="center")

    # 6. ROUTED HARNESS WIRES
    draw_wire(ax, [(sw_x2, bat_p_y), (39.5, bat_p_y), (39.5, 69.5), (mx, 69.5)], C_DARK_RED, lw=2.5)
    ax.add_patch(Circle((39.5, 69.5), 0.55, fc=C_DARK_RED, ec="#ffffff", lw=0.6, zorder=6))
    draw_wire(ax, [(39.5, 69.5), (36.5, 69.5), (36.5, 58.7), (tps_vin_x, 58.7), (tps_vin_x, py + ph)], C_DARK_RED, lw=2.4)
    ax.text(24.0, 59.5, "Switched VBAT (3.0 - 4.2V)", fontsize=6.4, fontweight="bold",
            color=C_DARK_RED, ha="center", va="bottom",
            bbox=dict(boxstyle="round,pad=0.18", fc="#ffffff", ec="none", alpha=0.92))

    draw_wire(ax, [(jst_x + 1.4, bat_n_y), (33.4, bat_n_y), (33.4, 64.0), (mx, 64.0)], "#1e293b", lw=2.4)
    ax.add_patch(Circle((33.4, 64.0), 0.55, fc="#1e293b", ec="#ffffff", lw=0.6, zorder=6))
    draw_wire(ax, [(33.4, 64.0), (33.4, 54.5), (tps_gnd_x, 54.5), (tps_gnd_x, py + ph)], "#1e293b", lw=2.4)

    en_x = 34.8
    draw_wire(ax, [(mx, 56.5), (en_x, 56.5), (en_x, tps_en_y), (px + pw, tps_en_y)], C_ORANGE, lw=2.1)
    ax.text(38.4, 57.1, "3V3 -> EN", fontsize=5.7, fontweight="bold", color=C_ORANGE, ha="center", va="bottom",
            bbox=dict(boxstyle="round,pad=0.10", fc="#ffffff", ec="none", alpha=0.92))
    pd_x = 31.9
    ax.add_patch(Circle((pd_x, tps_en_y), 0.45, fc=C_ORANGE, ec="#0f172a", lw=0.5, zorder=6))
    draw_resistor_v(ax, pd_x, tps_en_y, 38.7, label="100k\nPD", color="#334155", lw=1.4)
    draw_ground_symbol(ax, pd_x, 38.7, color="#1e293b", lw=1.4)

    draw_wire(ax, [(px + pw, tps_ps_y), (36.8, tps_ps_y), (36.8, 37.8)], "#475569", lw=1.6)
    draw_ground_symbol(ax, 36.8, 37.8, color="#1e293b", lw=1.3)
    ax.text(36.8, 40.7, "PWM Mode", fontsize=5.0, color="#475569", ha="center", va="bottom", style="italic")

    um_gnd_x, um_txd_x, um_rxd_x, um_vcc_x = col_xs[1], col_xs[2], col_xs[3], col_xs[4]
    um_pin_y = hdr_y + 8.6

    draw_wire(ax, [(um_txd_x, um_pin_y), (um_txd_x, 77.8), (70.0, 77.8), (70.0, 67.5), (mx + mw, 67.5)],
              C_TEAL, lw=2.2, arrow_end=True)
    ax.text(70.0, 78.6, "TXD -> IO44\n(115200 NMEA)", fontsize=5.2, fontweight="bold",
            color=C_TEAL, ha="center", va="bottom",
            bbox=dict(boxstyle="round,pad=0.12", fc="#ffffff", ec="none", alpha=0.92))

    draw_wire(ax, [(mx + mw, 61.5), (68.3, 61.5), (68.3, 57.2), (72.2, 57.2), (72.2, 75.5), (um_rxd_x, 75.5), (um_rxd_x, um_pin_y)],
              C_CYAN, lw=2.2, arrow_end=True)
    ax.text(68.2, 63.6, "IO43 ->\nRXD\n(RTCM3)", fontsize=5.0, fontweight="bold",
            color=C_CYAN, ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.12", fc="#ffffff", ec="none", alpha=0.95), zorder=7)

    draw_wire(ax, [(mx + mw, 55.5), (70.6, 55.5), (70.6, 25.5)], "#1e293b", lw=1.9)
    ax.add_patch(Circle((70.6, 25.5), 0.55, fc="#1e293b", ec="#ffffff", lw=0.6, zorder=6))

    draw_wire(ax, [(px + pw, tps_out_y), (39.5, tps_out_y), (39.5, 28.2), (72.5, 28.2), (72.5, 73.5), (um_vcc_x, 73.5), (um_vcc_x, um_pin_y)],
              C_RED, lw=2.4, arrow_end=True)
    ax.text(56.0, 28.9, "+4.20V Regulated Rail (TPS63020 -> UM980 VCC)", fontsize=6.2,
            fontweight="bold", color=C_RED, ha="center", va="bottom",
            bbox=dict(boxstyle="round,pad=0.15", fc="#ffffff", ec="none", alpha=0.94))

    draw_wire(ax, [(px + pw, tps_ognd_y), (38.0, tps_ognd_y), (38.0, 25.5), (70.6, 25.5), (70.6, 55.5)],
              "#1e293b", lw=2.4)
    draw_wire(ax, [(70.6, 55.5), (70.6, 70.8), (um_gnd_x, 70.8), (um_gnd_x, um_pin_y)],
              "#1e293b", lw=2.2)
    ax.text(54.5, 24.6, "Dedicated GND Return & Common Star Ground", fontsize=6.0,
            fontweight="bold", color="#1e293b", ha="center", va="top")

    # 7. BOTTOM FOOTER
    ax.plot([2.5, 97.5], [20.6, 20.6], color="#cbd5e1", lw=1.2)

    ax.text(3.0, 18.8, "POWER & HARDWARE NOTES", fontsize=8.0, fontweight="bold", color=C_TEXT, ha="left", va="center")
    notes = [
        "- Native Field_Instrument_Core preset: waveshare_s3_28b.h (zero new BSP needed).",
        "- Protected 1S 3000 mAh LiPo + main slide switch isolates BAT+ (0.00 uA OFF).",
        "- CR2032 3V coin cell (Dia 21.5 x 4 mm) feeds SH1.0-2P RTC_BAT for PCF85063.",
        "- 2.8B 3V3 -> TPS63020 EN (w/ 100k PD); 4V2 bridge + PS -> GND = low RF ripple.",
        "- Tap 3V3/GND/IO43/IO44 via 2.8B bottom 24-pin header (or SH1.0-4P UART).",
        "- NEVER tie TPS63020 +4.20V OUT to Waveshare 5V/VBUS (backfeed risk).",
        "- BOTH USB-C ports sit flush on bottom wall (simultaneous UPrecise + debug/chg)."
    ]
    for i, line in enumerate(notes):
        ax.text(3.0, 16.5 - i * 1.9, line, fontsize=6.4, color="#334155",
                ha="left", va="center", family="monospace")

    tx_x = 56.2
    ax.text(tx_x, 18.8, "PIN SUMMARY (24-PIN / SH1.0 / MX1.25)", fontsize=8.0, fontweight="bold",
            color=C_TEXT, ha="left", va="center")
    tbl = [
        "Port/Pad   GPIO   Function      Target / Color / Note",
        "---------  -----  ------------  ------------------------------------",
        "BAT        --     SW_BAT_IN     LiPo+ via JST-PH2 & Switch (DkRed)",
        "GND        --     STAR_GND      Common GND Return (Black)",
        "RTC_BAT    --     3V_BACKUP     CR2032 -> SH1.0-2P (Purple/Black)",
        "3V3_EN     --     UM980_PWR_EN  TPS63020 EN + 100k PD (Orange)",
        "UART_RX    IO44   Serial0 RX    <- UM980 TXD 115200 8N1 (Teal)",
        "UART_TX    IO43   Serial0 TX    -> UM980 RXD RTCM3/Cmds (Cyan)",
        "TPS_OUT    --     +4.20V_REG    -> UM980 VCC Pin (Red, PS=GND)",
    ]
    for i, row in enumerate(tbl):
        ax.text(tx_x, 16.6 - i * 1.68, row, fontsize=5.9,
                fontweight="bold" if i == 0 else "normal",
                color=C_TEXT if i <= 1 else "#1e293b",
                ha="left", va="center", family="monospace")

    ax.text(97.5, 1.5, f"Generated by {__filename__} {__version__}",
            fontsize=5.8, color="#94a3b8", ha="right", va="bottom")

    out_png = os.path.join(SCHEM_DIR, "wiring_diagram_28b_current.png")
    out_svg = os.path.join(SCHEM_DIR, "wiring_diagram_28b_current.svg")
    fig.savefig(out_png, dpi=DPI, bbox_inches="tight", pad_inches=0.18, facecolor=C_BG)
    fig.savefig(out_svg, bbox_inches="tight", pad_inches=0.18, facecolor=C_BG)
    plt.close(fig)
    print(f"Saved: {out_png}")
    print(f"Saved: {out_svg}")


def draw_dim_h(ax, x1, x2, y, text, color="#0f172a", fontsize=6.4, text_offset=0.8, tick_len=2.0):
    ax.plot([x1, x1], [y - tick_len / 2, y + tick_len / 2], color=color, lw=0.9, zorder=10)
    ax.plot([x2, x2], [y - tick_len / 2, y + tick_len / 2], color=color, lw=0.9, zorder=10)
    ax.annotate("", xy=(x1, y), xytext=(x2, y),
                arrowprops=dict(arrowstyle="<->", color=color, lw=0.9, shrinkA=0, shrinkB=0), zorder=10)
    ax.text((x1 + x2) / 2, y + text_offset, text, fontsize=fontsize, fontweight="bold",
            color=color, ha="center", va="bottom" if text_offset >= 0 else "top",
            bbox=dict(boxstyle="round,pad=0.10", fc="#ffffff", ec="none", alpha=0.92), zorder=11)


def draw_dim_v(ax, y1, y2, x, text, color="#0f172a", fontsize=6.4, text_offset=-1.2, tick_len=2.0):
    ax.plot([x - tick_len / 2, x + tick_len / 2], [y1, y1], color=color, lw=0.9, zorder=10)
    ax.plot([x - tick_len / 2, x + tick_len / 2], [y2, y2], color=color, lw=0.9, zorder=10)
    ax.annotate("", xy=(x, y1), xytext=(x, y2),
                arrowprops=dict(arrowstyle="<->", color=color, lw=0.9, shrinkA=0, shrinkB=0), zorder=10)
    ax.text(x + text_offset, (y1 + y2) / 2, text, fontsize=fontsize, fontweight="bold",
            color=color, ha="right" if text_offset < 0 else "left", va="center", rotation=90,
            bbox=dict(boxstyle="round,pad=0.10", fc="#ffffff", ec="none", alpha=0.92), zorder=11)


def draw_chassis_c3(ax, r=4.5, lw=1.6, bottom_notch=False, show_br_dashed=True):
    # Outer 60 x 84 mm (X in [-30, +30], Y in [0, 84])
    ax.add_patch(FancyBboxPatch((-30.0, 0.0), 60.0, 84.0,
                                boxstyle=f"round,pad=0,rounding_size={r}",
                                fc="#e2e8f0", ec="#1e293b", lw=lw, zorder=1))
    # Inner cavity (2.5 mm wall -> X in [-27.5, +27.5], Y in [2.5, 81.5])
    ax.add_patch(FancyBboxPatch((-27.5, 2.5), 55.0, 79.0,
                                boxstyle=f"round,pad=0,rounding_size={max(r - 2.5, 1.4)}",
                                fc="#f8fafc", ec="#64748b", lw=0.9, zorder=1.2))
    if bottom_notch:
        # Flush UM980 bottom cutout on RIGHT side (X in [-1.8, +26.8])
        ax.add_patch(Rectangle((-1.8, -0.3), 28.6, 3.1, fc="#f8fafc", ec="none", zorder=1.6))
        ax.plot([-1.8, -1.8], [0.0, 2.5], color="#1e293b", lw=1.2, zorder=2.2)
        ax.plot([26.8, 26.8], [0.0, 2.5], color="#1e293b", lw=1.2, zorder=2.2)
    # 3 Full-Through Unified M2 Corner Tie-Posts (TL, TR, BL)
    for bx, by in [(-21.5, 72.0), (21.5, 72.0), (-21.5, 12.0)]:
        ax.add_patch(Circle((bx, by), 2.4, fc="#cbd5e1", ec="#334155", lw=0.85, zorder=5.0))
        ax.add_patch(Circle((bx, by), 1.15, fc="#1e293b", ec="#0f172a", lw=0.5, zorder=5.1))
    # BR cantilevered corner post (above UM980 at Z=26.5..28.0)
    if show_br_dashed:
        ax.add_patch(Circle((21.5, 12.0), 2.4, fc="none", ec="#0284c7", lw=1.0, ls="--", zorder=5.2))
        ax.add_patch(Circle((21.5, 12.0), 1.15, fc="none", ec="#0284c7", lw=0.7, ls="--", zorder=5.2))


def setup_panel_axes(ax, xlim, ylim, title, xstep=10, ystep=10):
    ax.set_facecolor(C_BG)
    ax.set_aspect("equal")
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.grid(True, linestyle=":", linewidth=0.5, color="#cbd5e1", zorder=0)
    ax.set_xticks(np.arange(int(np.ceil(xlim[0] / xstep)) * xstep, xlim[1] + 1, xstep))
    ax.set_yticks(np.arange(int(np.ceil(ylim[0] / ystep)) * ystep, ylim[1] + 1, ystep))
    ax.tick_params(labelsize=6.1, colors="#64748b")
    for s in ["top", "right", "left", "bottom"]:
        ax.spines[s].set_color("#cbd5e1")
    ax.set_title(title, fontsize=9.6, fontweight="bold", color=C_TEXT, pad=6)


def generate_concept3_layout():
    fig = plt.figure(figsize=(16.0, 11.5), dpi=DPI, facecolor=C_BG)

    gs = fig.add_gridspec(2, 2, width_ratios=[1.05, 1.05], height_ratios=[1.16, 1.0],
                          left=0.045, right=0.975, top=0.89, bottom=0.05,
                          wspace=0.14, hspace=0.25)

    ax_a = fig.add_subplot(gs[0, 0])
    ax_b = fig.add_subplot(gs[0, 1])
    ax_c = fig.add_subplot(gs[1, 0])
    ax_d = fig.add_subplot(gs[1, 1])

    fig.text(0.045, 0.955, "RTK_Rover_Mini (2.8B) -- Concept 3: Unified Corner-Post 3-Deck Sandwich",
             fontsize=17.2, fontweight="bold", color=C_TEXT, ha="left", va="center")
    fig.text(0.045, 0.926,
             "To-Scale Concept (mm) | 60.0 x 84.0 x 39.5 mm | Measured 2.8B (11.27 mm) | Swapped UM980 Right / TPS+CR2032 Left | Rev 0.4",
             fontsize=8.9, color=C_MUTED, ha="left", va="center")

    # ------------------------------------------------------------------
    # PANEL A: MIDDLE ELECTRONICS DECK (Swapped Sides! Z = 16.0-26.5 mm)
    # ------------------------------------------------------------------
    setup_panel_axes(ax_a, (-50, 44), (-12, 110),
                     "Panel A: Middle Electronics Deck  (Swapped Sides, Z = 16.0-26.5 mm)")
    draw_chassis_c3(ax_a, bottom_notch=True, show_br_dashed=True)

    # RIGHT SIDE: MJRTK-UM980 (28 x 48 x 10 mm) flush at Y=0
    ux, uy, uw, uh = -1.5, 0.0, 28.0, 48.0
    ax_a.add_patch(FancyBboxPatch((ux, uy), uw, uh,
                                  boxstyle="round,pad=0,rounding_size=1.0",
                                  fc=C_CHARCOAL, ec="#020617", lw=1.3, zorder=3))
    for mx_o, my_o in [(2.5, 2.5), (uw - 2.5, 2.5), (2.5, uh - 2.5), (uw - 2.5, uh - 2.5)]:
        ax_a.add_patch(Circle((ux + mx_o, uy + my_o), 1.1, fc="#cbd5e1", ec="#0f172a", lw=0.6, zorder=4))
    ax_a.text(ux + uw / 2, uy + 24.5, "MJRTK-UM980\n28.0 x 48.0 x 10.0\n4 x M2 Mounts",
              fontsize=5.6, fontweight="bold", color="#f8fafc", ha="center", va="center", rotation=90, zorder=4)

    # UM980 flush bottom USB-C (X = +12.5, Y = 0.0)
    ax_a.add_patch(Rectangle((8.3, -0.5), 8.4, 2.8, fc="#94a3b8", ec="#0f172a", lw=0.9, zorder=5))
    ax_a.text(12.5, -2.0, "UM980 USB-C\n(Flush Y=0)", fontsize=4.6, fontweight="bold", color="#1d4ed8", ha="center", va="top")

    # 10.0 mm Rigid 2x6 Header + 11.0 mm Cable Bend Bay
    ax_a.add_patch(Rectangle((4.5, 48.0), 16.0, 10.0,
                             fc="#94a3b8", ec="#0f172a", lw=1.0, hatch="///", alpha=0.85, zorder=3.2))
    ax_a.text(12.5, 53.0, "2x6 Header\n10.0 mm rigid", fontsize=4.4, fontweight="bold",
              color="#0f172a", ha="center", va="center",
              bbox=dict(boxstyle="round,pad=0.09", fc="#ffffff", ec="none", alpha=0.9), zorder=4.5)
    ax_a.add_patch(FancyBboxPatch((3.5, 58.0), 18.0, 11.0,
                                  boxstyle="round,pad=0,rounding_size=0.7",
                                  fc=C_AMBER_LIGHT, ec=C_AMBER, lw=1.0, ls="--", zorder=2.8))
    ax_a.text(12.5, 63.5, "Cable Bend Bay\n(11.0 mm)", fontsize=4.5, fontweight="bold",
              color="#92400e", ha="center", va="center", zorder=4)

    # LEFT SIDE: TPS63020 (18 x 26 x 5 mm, vertical)
    tx, ty, tw, th = -23.5, 39.5, 18.0, 26.0
    ax_a.add_patch(FancyBboxPatch((tx, ty), tw, th,
                                  boxstyle="round,pad=0,rounding_size=0.9",
                                  fc=C_PWR_NAVY, ec=C_TEAL, lw=1.2, zorder=3))
    ax_a.add_patch(Rectangle((tx + 2.5, ty + 17.2), 5.6, 5.6, fc="#94a3b8", ec="#0f172a", lw=0.7, zorder=4))
    ax_a.text(tx + 5.3, ty + 20.0, "1R5", fontsize=4.3, fontweight="bold", color="#0f172a", ha="center", va="center", zorder=5)
    ax_a.text(tx + tw / 2, ty + 10.6, "TPS63020\n+4.20V\n18 x 26 x 5", fontsize=4.9,
              fontweight="bold", color="#5eead4", ha="center", va="center", zorder=4)
    ax_a.text(tx + tw / 2, ty + 2.6, "16.5 mm Z clear!", fontsize=4.0, color="#fde68a", ha="center", va="center", zorder=4)

    # LEFT SIDE: CR2032 RTC Backup Coin Cell (Dia 22.5 x 4.2 mm)
    ax_a.add_patch(Circle((-15.75, 26.5), 11.25, fc="#cbd5e1", ec="#7c3aed", lw=1.2, zorder=3))
    ax_a.add_patch(Circle((-15.75, 26.5), 10.1, fc="#ede9fe", ec="#6d28d9", lw=0.8, zorder=3.1))
    ax_a.text(-15.75, 27.6, "CR2032\nRTC Cell", fontsize=5.1, fontweight="bold", color="#4c1d95", ha="center", va="center", zorder=4)
    ax_a.text(-15.75, 22.2, "Dia 22.5 x 4.2", fontsize=4.1, color="#5b21b6", ha="center", va="center", zorder=4)

    # BAT_SLOT (12 x 6 mm stadium) lower-left
    ax_a.add_patch(FancyBboxPatch((-15.0, 3.5), 12.0, 6.0,
                                  boxstyle="round,pad=0,rounding_size=2.2",
                                  fc="#fef2f2", ec=C_RED, lw=1.0, ls="--", zorder=2.8))
    ax_a.text(-9.0, 6.5, "BAT_SLOT", fontsize=4.1, fontweight="bold", color=C_RED, ha="center", va="center", zorder=4)

    # Left-Wall Main Power Slide Switch
    ax_a.add_patch(Rectangle((-32.2, 47.5), 4.6, 9.0, fc=C_AMBER, ec="#78350f", lw=1.0, zorder=4))
    ax_a.text(-33.1, 52.0, "Main\nSlide\nSwitch", fontsize=4.6, fontweight="bold", color="#92400e", ha="right", va="center")

    # Dead-Straight 75 mm Coax Route (center channel X = -3.0 -> Top-Center SMA-F X = 0.0, Y = 84.0)
    sma_x, sma_y = 0.0, 84.0
    ax_a.add_patch(Rectangle((sma_x - 3.6, sma_y - 2.0), 7.2, 6.2, fc=C_GOLD, ec="#713f12", lw=1.0, zorder=5))
    ax_a.add_patch(Circle((sma_x, sma_y + 1.0), 16.0, fc="none", ec=C_GOLD, lw=1.0, ls="--", zorder=4.5))
    ax_a.text(sma_x, sma_y + 17.5, "Top-Center SMA-F\nHelix Footprint (Dia ~32 mm)", fontsize=4.9,
              fontweight="bold", color="#92400e", ha="center", va="bottom")

    coax_pts = [(-1.5, 7.0), (-3.0, 7.0), (-3.0, 71.0), (0.0, 74.0), (0.0, 82.0)]
    ax_a.plot([p[0] for p in coax_pts], [p[1] for p in coax_pts],
              color="#0f172a", lw=2.3, solid_capstyle="round", solid_joinstyle="round", zorder=5.2)
    ax_a.annotate("~65 mm straight\n(<= 75 mm coax!)", xy=(-1.5, 72.5), xytext=(22.0, 91.5),
                  fontsize=4.3, fontweight="bold", color="#0f766e", ha="center", va="center",
                  bbox=dict(boxstyle="round,pad=0.12", fc="#ccfbf1", ec="#0d9488", lw=0.65),
                  arrowprops=dict(arrowstyle="->", color="#0d9488", lw=0.85, connectionstyle="arc3,rad=0.15"), zorder=6)

    # Note pointing to dashed BR post
    ax_a.text(31.2, 12.0, "BR Post\nLedge\n(Z=26.5)", fontsize=4.1, fontweight="bold",
              color="#0284c7", ha="left", va="center")

    draw_dim_h(ax_a, -30.0, 30.0, -8.5, "60.0 mm Outer Width", fontsize=6.4, text_offset=-1.1)
    draw_dim_v(ax_a, 0.0, 84.0, -43.0, "84.0 mm Outer Height", fontsize=6.4, text_offset=-1.3)

    # ------------------------------------------------------------------
    # PANEL B: FRONT DISPLAY DECK (Flush 2.8B Drop-In, Open Floor)
    # ------------------------------------------------------------------
    setup_panel_axes(ax_b, (-44, 44), (-12, 110),
                     "Panel B: Front Display Deck  (Flush 2.8B, No Full Floor)")
    draw_chassis_c3(ax_b, show_br_dashed=False)
    # Solid BR post shown in Front Deck
    ax_b.add_patch(Circle((21.5, 12.0), 2.4, fc="#cbd5e1", ec="#334155", lw=0.85, zorder=5.0))
    ax_b.add_patch(Circle((21.5, 12.0), 1.15, fc="#1e293b", ec="#0f172a", lw=0.5, zorder=5.1))

    # Waveshare 2.8B glass (52.9 x 71.3 mm) centered Y = 6.0..77.3
    ax_b.add_patch(FancyBboxPatch((-26.45, 6.0), 52.9, 71.3,
                                  boxstyle="round,pad=0,rounding_size=2.0",
                                  fc=C_MCU, ec=C_MCU_DARK, lw=1.35, zorder=3))
    ax_b.add_patch(Rectangle((-23.95, 8.3), 47.9, 66.7,
                             fc="none", ec="#bfdbfe", lw=0.8, ls="--", zorder=3.5))
    ax_b.add_patch(Rectangle((-21.6, 13.5), 43.2, 57.6,
                             fc="#0f172a", ec="#93c5fd", lw=0.95, zorder=4))
    ax_b.text(0.0, 44.5, "Waveshare 2.8B\n480 x 640 IPS\nFlush to Top Face\n(1.70 mm Glass)\n\n4 Corner M2 Posts\n(~43 x 60 pitch*)",
              fontsize=5.4, fontweight="bold", color="#e0f2fe", ha="center", va="center", zorder=5)

    # 24-pin bottom connector access zone (over LEFT TPS/CR2032 bay!)
    ax_b.add_patch(Rectangle((-20.0, 8.8), 15.0, 6.2,
                             fc="#fef3c7", ec="#d97706", lw=0.9, ls="--", alpha=0.85, zorder=4.5))
    ax_b.text(-12.5, 11.9, "24-Pin Header\n(Left Bay Clear)", fontsize=3.9,
              fontweight="bold", color="#92400e", ha="center", va="center", zorder=5)

    # Bottom dual USB-C ports (2.8B at X=0.0, UM980 at X=+12.5)
    ax_b.add_patch(Rectangle((-4.2, -0.5), 8.4, 2.8, fc="#94a3b8", ec="#0f172a", lw=0.9, zorder=5))
    ax_b.text(-1.2, -2.0, "2.8B\nUSB-C", fontsize=4.5, fontweight="bold", color="#1d4ed8", ha="center", va="top")
    ax_b.add_patch(Rectangle((8.3, -0.5), 8.4, 2.4, fc="none", ec="#334155", lw=0.9, ls="--", zorder=4.5))
    ax_b.text(12.5, -2.0, "UM980\n(Mid)", fontsize=4.5, fontweight="bold", color="#334155", ha="center", va="top")
    draw_dim_h(ax_b, 0.0, 12.5, -7.8, "12.5 mm X (16.7 diag)", fontsize=4.8, text_offset=-0.7, color="#0369a1", tick_len=1.4)

    # Top-Center SMA-F
    ax_b.add_patch(Rectangle((sma_x - 3.6, sma_y - 2.0), 7.2, 6.2, fc=C_GOLD, ec="#713f12", lw=1.0, zorder=5))
    ax_b.add_patch(Circle((sma_x, sma_y + 1.0), 16.0, fc="none", ec=C_GOLD, lw=1.0, ls="--", zorder=4.5))
    ax_b.text(sma_x, sma_y + 17.5, "Top-Center SMA-F\n(Balanced Grip)", fontsize=4.9,
              fontweight="bold", color="#92400e", ha="center", va="bottom")

    # Side access callouts (BOOT, RESET, MicroSD, Switch)
    ax_b.text(31.2, 52.0, "Right Wall:\nMicroSD\nSlot", fontsize=4.5, fontweight="bold",
              color="#0369a1", ha="left", va="center")
    ax_b.text(31.2, 26.0, "Right Wall:\nBOOT / RST\nButtons*", fontsize=4.5, fontweight="bold",
              color="#0369a1", ha="left", va="center")
    ax_b.text(-31.2, 52.0, "Left Wall:\nMain Slide\nSwitch", fontsize=4.5, fontweight="bold",
              color="#92400e", ha="right", va="center")

    # ------------------------------------------------------------------
    # PANEL C: REAR BATTERY BAY (3 Full-Through Posts Outside Cell!)
    # ------------------------------------------------------------------
    setup_panel_axes(ax_c, (-44, 44), (-12, 94),
                     "Panel C: Rear Battery Bay  (Rear_Lid Removed, Z = 2.5-14.0 mm)")
    draw_chassis_c3(ax_c, show_br_dashed=False)

    ax_c.add_patch(FancyBboxPatch((-18.5, 10.5), 37.0, 67.0,
                                  boxstyle="round,pad=0,rounding_size=1.0",
                                  fc="#cbd5e1", ec="#334155", lw=1.0, zorder=2))
    ax_c.add_patch(FancyBboxPatch((-18.0, 11.0), 36.0, 66.0,
                                  boxstyle="round,pad=0,rounding_size=1.0",
                                  fc="#fb923c", ec="#9a3412", lw=1.3, zorder=3))
    ax_c.text(0.0, 45.0, "3000 mAh 1S LiPo\n(Protected Pouch)\n\n36.0 x 66.0 x 11.0 mm\n(+0.5 mm EVA foam)",
              fontsize=6.2, fontweight="bold", color="#ffffff", ha="center", va="center", zorder=4)

    # Bottom PCM / JST-PH2.0 bay + BAT_SLOT
    ax_c.add_patch(FancyBboxPatch((-18.5, 3.0), 37.0, 7.5,
                                  boxstyle="round,pad=0,rounding_size=0.7",
                                  fc=C_AMBER_LIGHT, ec=C_AMBER, lw=0.95, ls="--", zorder=2.6))
    ax_c.text(6.5, 6.75, "PCM & JST-PH2.0\nRelief Bay", fontsize=4.5,
              fontweight="bold", color="#92400e", ha="center", va="center", zorder=4)
    ax_c.add_patch(FancyBboxPatch((-15.0, 3.5), 12.0, 6.0,
                                  boxstyle="round,pad=0,rounding_size=2.2",
                                  fc="#fef2f2", ec=C_RED, lw=1.0, ls="--", zorder=3.5))
    ax_c.text(-9.0, 6.5, "BAT_SLOT", fontsize=4.1, fontweight="bold", color=C_RED, ha="center", va="center", zorder=4.5)

    ax_c.text(-23.0, 42.0, "3 Tie-Posts\nPass Outside\nCell (|X|=21.5)", fontsize=4.3,
              fontweight="bold", color="#334155", ha="center", va="center", rotation=90)
    ax_c.text(23.0, 42.0, "BR Uses Lip\n(Rear Mount\nTBD Lid)", fontsize=4.3,
              fontweight="bold", color="#0369a1", ha="center", va="center", rotation=90)

    draw_dim_h(ax_c, -18.0, 18.0, 86.5, "36.0 mm Cell", fontsize=5.6, text_offset=0.6, color="#9a3412")
    draw_dim_v(ax_c, 11.0, 77.0, 34.5, "66.0 mm Cell", fontsize=5.6, text_offset=1.2, color="#9a3412")

    # ------------------------------------------------------------------
    # PANEL D: CROSS-SECTION X-Z STACK-UP (60.0 x 39.5 mm Exact!)
    # ------------------------------------------------------------------
    setup_panel_axes(ax_d, (-44, 44), (-18, 46),
                     "Panel D: Cross-Section X-Z Stack-Up  (60.0 x 39.5 mm Exact)")

    # 1. Rear_Battery_Lid (Z = 0..2.5)
    ax_d.add_patch(Rectangle((-30.0, 0.0), 60.0, 2.5, fc="#94a3b8", ec="#0f172a", lw=1.0, zorder=2))
    ax_d.text(0.0, 1.25, "Rear_Battery_Lid (2.5 mm, mount TBD)", fontsize=4.2, fontweight="bold",
              color="#0f172a", ha="center", va="center", zorder=4)

    # Outer walls (Z = 2.5..39.5)
    ax_d.add_patch(Rectangle((-30.0, 2.5), 2.5, 37.0, fc="#cbd5e1", ec="#0f172a", lw=0.9, zorder=2))
    ax_d.add_patch(Rectangle((27.5, 2.5), 2.5, 37.0, fc="#cbd5e1", ec="#0f172a", lw=0.9, zorder=2))

    # 2. Rear Battery Bay (Z = 2.5..14.0)
    ax_d.add_patch(Rectangle((-18.0, 2.5), 36.0, 11.0, fc="#fb923c", ec="#9a3412", lw=1.1, zorder=3))
    ax_d.text(0.0, 8.0, "3000 mAh LiPo (11.0 mm)", fontsize=5.1, fontweight="bold", color="#ffffff", ha="center", va="center", zorder=4)
    ax_d.add_patch(Rectangle((-18.0, 13.5), 36.0, 0.5, fc="#fef08a", ec="#a16207", lw=0.4, zorder=3))

    # 3. Mid_Chassis_Plate (Z = 14.0..16.0)
    ax_d.add_patch(Rectangle((-27.5, 14.0), 55.0, 2.0, fc="#64748b", ec="#0f172a", lw=0.9, zorder=2.5))
    ax_d.text(0.0, 15.0, "Mid_Chassis_Plate (2.0 mm Spine)", fontsize=4.2, fontweight="bold",
              color="#ffffff", ha="center", va="center", zorder=4)

    # 4. Middle Electronics Bay (Z = 16.0..26.5) -- SWAPPED!
    ax_d.add_patch(Rectangle((-23.5, 16.0), 18.0, 5.0, fc=C_PWR_NAVY, ec=C_TEAL, lw=1.0, zorder=3))
    ax_d.text(-14.5, 18.5, "TPS63020\n(5.0 mm)", fontsize=3.7, fontweight="bold", color="#5eead4", ha="center", va="center", zorder=4)
    ax_d.add_patch(Rectangle((-25.5, 16.0), 22.0, 4.2, fc="none", ec=C_PURPLE, lw=0.85, ls="--", zorder=3.6))
    ax_d.add_patch(Circle((-3.0, 21.0), 1.25, fc="#0f172a", ec="#fbbf24", lw=0.8, zorder=4))
    ax_d.text(-3.0, 24.0, "Coax", fontsize=3.6, fontweight="bold", color="#92400e", ha="center", va="bottom")
    ax_d.add_patch(Rectangle((-1.5, 16.0), 28.0, 10.0, fc=C_CHARCOAL, ec="#020617", lw=1.0, zorder=3))
    ax_d.text(12.5, 21.0, "MJRTK-UM980\n(10.0 mm)", fontsize=4.6, fontweight="bold", color="#f8fafc", ha="center", va="center", zorder=4)

    # Open headroom callout over Left bay (24-pin header access)
    ax_d.annotate("16.5 mm open\n24-pin space", xy=(-14.5, 24.5), xytext=(-14.5, 29.0),
                  fontsize=3.8, fontweight="bold", color="#92400e", ha="center", va="center",
                  bbox=dict(boxstyle="round,pad=0.09", fc="#fef3c7", ec="#d97706", lw=0.6), zorder=6)

    # 5. Open-Frame 2.8B Corner Ledges (Z = 26.5..28.0, NO full floor!)
    ax_d.add_patch(Rectangle((-27.5, 26.5), 8.0, 1.5, fc="#64748b", ec="#0f172a", lw=0.7, zorder=2.8))
    ax_d.add_patch(Rectangle((19.5, 26.5), 8.0, 1.5, fc="#64748b", ec="#0f172a", lw=0.7, zorder=2.8))

    # 6. Measured Waveshare 2.8B: 9.57 mm body (28.0..37.57) + 1.70 mm flush glass (37.57..39.27)
    ax_d.add_patch(Rectangle((-23.95, 28.0), 47.9, 9.57, fc=C_MCU, ec=C_MCU_DARK, lw=1.0, zorder=3))
    ax_d.text(4.0, 32.8, "2.8B Standoff->Glass\n(9.57 mm Measured)", fontsize=4.3, fontweight="bold",
              color="#ffffff", ha="center", va="center", zorder=4)
    ax_d.add_patch(Rectangle((-26.45, 37.57), 52.9, 1.70, fc="#e0f2fe", ec="#0284c7", lw=0.95, zorder=3.5))
    ax_d.text(0.0, 38.42, "Flush 1.70 mm Glass (11.27 total)", fontsize=4.0, fontweight="bold",
              color="#0369a1", ha="center", va="center", zorder=4)

    draw_dim_v(ax_d, 0.0, 39.5, -35.5, "39.5 mm Total", fontsize=6.1, text_offset=-1.2)

    layer_ticks = [(0.0, 2.5, "2.5 Lid"), (2.5, 14.0, "11.5 Bat"), (14.0, 16.0, "2.0"),
                   (16.0, 26.5, "10.5 Mid"), (26.5, 28.0, "1.5"), (28.0, 37.57, "9.57"), (37.57, 39.5, "1.9")]
    for z0, z1, lbl in layer_ticks:
        ax_d.plot([30.5, 32.8], [z0, z0], color="#475569", lw=0.6)
        ax_d.plot([30.5, 32.8], [z1, z1], color="#475569", lw=0.6)
        ax_d.text(33.4, (z0 + z1) / 2, lbl, fontsize=4.2, fontweight="bold", color="#334155", va="center", ha="left")

    note_txt = (
        "* Verify exact 2.8B M2 corner standoff pitch, 24-pin header XY, and BOOT/RST/MicroSD edge positions w/ calipers.\n"
        "1) Swapped Mid Deck: thin TPS63020 (5 mm) + CR2032 (4.2 mm, purple dashed) open 16.5 mm under left 24-pin header.\n"
        "2) Unified 3-Deck Sandwich: TL/TR/BL M2 posts pass outside 36 mm cell; BR sits on cantilevered ledge above UM980.\n"
        "3) Fits 75 mm Coax (~65 mm straight run) + flush bottom UM980 protrusion + flush top 1.70 mm 2.8B glass."
    )
    ax_d.text(0.0, -3.5, note_txt, fontsize=4.7, color="#1e293b", ha="center", va="top",
              bbox=dict(boxstyle="round,pad=0.30", fc=C_SLATE_LIGHT, ec="#cbd5e1", lw=0.85))

    fig.text(0.975, 0.015, f"Generated by {__filename__} {__version__}",
             fontsize=6.0, color="#94a3b8", ha="right", va="bottom")

    out_png = os.path.join(MECH_DIR, "mechanical_layout_28b_concept3.png")
    out_svg = os.path.join(MECH_DIR, "mechanical_layout_28b_concept3.svg")
    fig.savefig(out_png, dpi=DPI, bbox_inches="tight", pad_inches=0.16, facecolor=C_BG)
    fig.savefig(out_svg, bbox_inches="tight", pad_inches=0.16, facecolor=C_BG)
    plt.close(fig)
    print(f"Saved: {out_png}")
    print(f"Saved: {out_svg}")


def main():
    print(f"=== {__filename__} {__version__} ===")
    os.makedirs(SCHEM_DIR, exist_ok=True)
    os.makedirs(MECH_DIR, exist_ok=True)
    generate_wiring_diagram()
    generate_concept3_layout()
    print("Done.")


if __name__ == "__main__":
    main()

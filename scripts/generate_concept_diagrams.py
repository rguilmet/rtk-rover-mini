#!/usr/bin/env python3
"""
Generate high-resolution wiring and 5-piece Concept 3 mechanical layout
diagrams for RTK_Rover_Mini (Waveshare ESP32-S3-Touch-LCD-2.8B +
MJRTK-UM980 + TPS63020 +4.20V + CR2032 RTC Backup + 3000 mAh 1S LiPo).

v0.5.0:
  - Eliminated external power slide switch (uses onboard SW1 -> Q2 DMP2066LSN
    -> Q1 AO3401 / D1 MBR230LSFT1G -> switched J7 Pin 3 VCC).
  - Direct LiPo plug-in to 2.8B J2 (MX1.25-2P BAT).
  - Locked exact user caliper datums (40.9 x 59.7 mm M2 posts, J7/J9/J2 left,
    RESET/BOOT/MicroSD/SW1 right, 11.27 mm measured 2.8B stack).
  - 5-piece modular stacked enclosure architecture with zero-stress
    under-screen lip, 3 stack screws + BR M2 CSK + BR Battery_Ring insert.

All output paths are strictly repo-relative (zero hardcoded user paths).
"""

import os
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle
import numpy as np

__filename__ = os.path.basename(__file__)
__version__ = "v0.5.0"

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, ".."))
SCHEM_DIR = os.path.join(REPO_ROOT, "docs", "schematics")
MECH_DIR = os.path.join(REPO_ROOT, "docs", "mechanical")
DPI = 220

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
            "2026-12-28  |  Rev 0.5  (Onboard SW1 Power Path via J7-3 VCC -- Zero External Switch  +  MJRTK-UM980  +  TPS63020 +4.20V  +  CR2032)",
            fontsize=8.7, color=C_MUTED, ha="left", va="center")
    ax.plot([2.5, 97.5], [100.6, 100.6], color="#cbd5e1", lw=1.2)

    # 1. TOP-LEFT: 1S 3.7V 3000 mAh Protected LiPo -> DIRECT to 2.8B J2 MX1.25
    bx, by, bw, bh = 5.0, 69.5, 22.0, 21.5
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
    ax.text(bx + bw / 2, by + 3.1, "Direct to J2 MX1.25 (No Splice!)", fontsize=6.2,
            color=C_TEAL, fontweight="bold", ha="center", va="center", zorder=3)

    bat_p_y, bat_n_y = 82.0, 75.5
    pin_dot(ax, bx + bw, bat_p_y, color=C_RED)
    pin_dot(ax, bx + bw, bat_n_y, color="#1e293b")
    ax.text(bx + bw - 1.2, bat_p_y, "+", fontsize=10, fontweight="bold", color=C_RED, ha="right", va="center", zorder=4)
    ax.text(bx + bw - 1.2, bat_n_y, "-", fontsize=11, fontweight="bold", color="#0f172a", ha="right", va="center", zorder=4)

    # Inline J2 MX1.25 plug badge (zero external slide switch!)
    mx_plug_x = 33.5
    add_shadow_box(ax, mx_plug_x - 1.8, 73.2, 3.6, 11.2, fc="#f8fafc", ec="#475569", lw=1.1, r=0.6, shadow_off=None, zorder=4)
    ax.text(mx_plug_x, 85.4, "MX1.25-2P\n(Direct J2)", fontsize=6.0, fontweight="bold",
            color=C_TEXT, ha="center", va="bottom", zorder=5)
    draw_wire(ax, [(bx + bw, bat_p_y), (mx_plug_x - 1.8, bat_p_y)], C_RED, lw=2.5)
    draw_wire(ax, [(bx + bw, bat_n_y), (mx_plug_x - 1.8, bat_n_y)], "#1e293b", lw=2.5)
    draw_wire(ax, [(mx_plug_x + 1.8, bat_p_y), (42.0, bat_p_y)], C_RED, lw=2.5)
    draw_wire(ax, [(mx_plug_x + 1.8, bat_n_y), (42.0, bat_n_y)], "#1e293b", lw=2.5)
    ax.text(33.5, 71.0, "Onboard SW1 replaces\nexternal power switch", fontsize=5.2,
            color=C_TEAL, fontweight="bold", ha="center", va="top", style="italic")

    # 1B. TOP-CENTER: CR2032 3V RTC Backup Coin Cell
    cx_rtc, cy_rtc, r_rtc = 53.75, 92.2, 4.7
    ax.add_patch(Circle((cx_rtc + 0.4, cy_rtc - 0.4), r_rtc, fc=C_SHADOW, ec="none", alpha=0.55, zorder=1.5))
    ax.add_patch(Circle((cx_rtc, cy_rtc), r_rtc, fc="#e2e8f0", ec="#334155", lw=1.4, zorder=2.5))
    ax.add_patch(Circle((cx_rtc, cy_rtc), r_rtc - 0.8, fc="#f8fafc", ec="#94a3b8", lw=0.8, zorder=2.6))
    ax.text(cx_rtc, cy_rtc + 0.7, "CR2032", fontsize=6.5, fontweight="bold", color=C_TEXT, ha="center", va="center", zorder=4)
    ax.text(cx_rtc, cy_rtc - 1.3, "3V RTC Cell\n(Dia 21.5x4)", fontsize=4.2, color=C_MUTED, ha="center", va="center", zorder=4)
    draw_wire(ax, [(cx_rtc - 1.1, cy_rtc - r_rtc), (cx_rtc - 1.1, 83.0)], C_PURPLE, lw=1.9)
    draw_wire(ax, [(cx_rtc + 1.1, cy_rtc - r_rtc), (cx_rtc + 1.1, 83.0)], "#1e293b", lw=1.9)
    ax.text(cx_rtc + 5.5, 86.2, "J9 SH1.0-2P\nRTC_BAT\n(PCF85063)", fontsize=4.8, fontweight="bold",
            color=C_PURPLE, ha="left", va="center")

    # 2. TOP-RIGHT: Slinkdsco Active Helix Antenna
    ant_cx, ant_by = 84.5, 84.0
    add_shadow_box(ax, ant_cx - 3.6, ant_by + 3.2, 7.2, 11.2, fc="#1e293b", ec="#0f172a", lw=1.3, r=2.0, zorder=3)
    for i in range(4):
        cy = ant_by + 5.0 + i * 2.1
        ax.plot([ant_cx - 2.0, ant_cx + 2.0], [cy, cy + 0.9], color="#fbbf24", lw=1.6, zorder=4)
    add_shadow_box(ax, ant_cx - 2.0, ant_by + 0.2, 4.0, 3.0, fc=C_GOLD, ec="#713f12", lw=1.1, r=0.4, shadow_off=None, zorder=3)
    ax.text(ant_cx, ant_by + 16.0, "Slinkdsco Active Helix Antenna",
            fontsize=9.2, fontweight="bold", color=C_TEXT, ha="center", va="bottom")
    ax.text(ant_cx, ant_by + 14.8, "L1/L2/L5 Multi-Band GNSS (50 Ohm SMA-F)",
            fontsize=6.9, color=C_MUTED, ha="center", va="bottom")

    # 3. CENTER: Waveshare ESP32-S3-Touch-LCD-2.8B (showing onboard SW1 -> Q2 -> Q1/D1 -> VCC)
    mx, my, mw, mh = 42.0, 41.0, 23.5, 42.0
    add_shadow_box(ax, mx, my, mw, mh, fc=C_MCU, ec=C_MCU_DARK, lw=1.8, r=1.8, zorder=2)

    pin_dot(ax, cx_rtc - 1.1, my + mh, color=C_PURPLE, r=0.55)
    pin_dot(ax, cx_rtc + 1.1, my + mh, color="#64748b", r=0.55)

    add_shadow_box(ax, mx + mw / 2 - 3.2, my - 1.8, 6.4, 2.2, fc="#94a3b8", ec=C_BORDER, lw=1.0, r=0.5, shadow_off=None, zorder=3)
    ax.text(mx + mw / 2, my - 2.3, "USB-C Down\n(5V VBUS / Debug)",
            fontsize=5.6, fontweight="bold", color=C_TEXT, ha="center", va="top")

    # Onboard SW1 Power-Path Callout Box inside MCU block
    add_shadow_box(ax, mx + 3.8, my + 28.0, mw - 7.6, 11.4, fc="#0f172a", ec="#38bdf8", lw=1.1, r=0.9, shadow_off=None, zorder=3)
    ax.text(mx + mw / 2, my + 37.3, "ONBOARD SW1 POWER PATH", fontsize=5.3, fontweight="bold", color="#7dd3fc", ha="center", va="center", zorder=4)
    ax.text(mx + mw / 2, my + 34.0, "SW1 -> Q2 (DMP2066LSN 2.5A)\nQ1 (AO3401 4A) / D1 (MBR230 2A)\n-> Switched VCC (J7-3)", fontsize=4.35, color="#e2e8f0", ha="center", va="center", zorder=4)
    ax.text(mx + mw / 2, my + 29.7, "ETA6098 Chg | IO4 BAT_ADC 3.0x", fontsize=4.2, color="#86efac", ha="center", va="center", zorder=4)

    # Display / SoC box (slightly narrower to give clean margin for J7 pin labels)
    add_shadow_box(ax, mx + 5.2, my + 12.2, mw - 10.4, 14.0, fc=C_MCU_DARK, ec="#60a5fa", lw=1.0, r=0.9, shadow_off=None, zorder=3)
    ax.text(mx + mw / 2, my + 23.2, "2.8\" Touch LCD", fontsize=7.6, fontweight="bold", color="#e0f2fe", ha="center", va="center", zorder=4)
    ax.text(mx + mw / 2, my + 20.6, "480x640 RGB565\nST7701S + GT911", fontsize=5.4, color="#93c5fd", ha="center", va="center", zorder=4)
    ax.text(mx + mw / 2, my + 16.5, "ESP32-S3R8", fontsize=7.8, fontweight="bold", color="#ffffff", ha="center", va="center", zorder=4)
    ax.text(mx + mw / 2, my + 13.8, "8MB PSRAM | 16MB Flash | BLE 5.0", fontsize=4.4, color="#bfdbfe", ha="center", va="center", zorder=4)

    ax.text(mx + mw / 2, my + 9.2, "Waveshare", fontsize=9.1, fontweight="bold", color="#ffffff", ha="center", va="center", zorder=4)
    ax.text(mx + mw / 2, my + 6.5, "ESP32-S3-Touch-LCD-2.8B", fontsize=5.9, fontweight="bold", color="#dbeafe", ha="center", va="center", zorder=4)
    ax.text(mx + mw / 2, my + 3.9, "QMI8658C | PCF85063 | EXIO8 Buzz", fontsize=4.5, color="#fde68a", ha="center", va="center", zorder=4)
    ax.text(mx + mw / 2, my + 1.5, "1-bit SD_MMC | Spare I2C0 IO7/15", fontsize=4.3, color="#93c5fd", ha="center", va="center", zorder=4)

    # MCU Left Pins: J2 BAT + J7 (2x12) power pins
    mcu_l_pins = [
        (bat_p_y, "J2 BAT+", C_RED),
        (bat_n_y, "J2 GND", "#64748b"),
        (65.5, "J7-3 VCC", C_DARK_RED),
        (59.0, "J7-5 GND", "#64748b"),
        (52.5, "J7-21 3V3", C_ORANGE),
    ]
    for py, label, col in mcu_l_pins:
        pin_dot(ax, mx, py, color=col, ec="#0f172a")
        ax.text(mx + 1.05, py, label, fontsize=4.8, fontweight="bold", color="#e2e8f0", ha="left", va="center", zorder=4)

    # MCU Right Pins: J7 (2x12) UART / GND
    mcu_r_pins = [
        (66.5, "J7-20 RXD", C_TEAL),
        (60.5, "J7-18 TXD", C_CYAN),
        (54.5, "J7-23 GND", "#64748b"),
    ]
    for py, label, col in mcu_r_pins:
        pin_dot(ax, mx + mw, py, color=col, ec="#0f172a")
        ax.text(mx + mw - 1.05, py, label, fontsize=4.9, fontweight="bold", color="#e2e8f0", ha="right", va="center", zorder=4)
    ax.text(mx + mw - 0.6, 70.0, "J7 (2x12)\n(or J11)", fontsize=4.0, fontweight="bold", color="#fde68a", ha="right", va="bottom", zorder=4)

    ax.text(mx + mw / 2, 33.8,
            "NEVER tap J7-4 (BAT, unswitched) or J7-1/2 (USB_5V) for TPS63020!\n"
            "Native Core preset: waveshare_s3_28b.h | RGB (20 IO) | SD_MMC (1/2/42)",
            fontsize=5.0, color=C_MUTED, ha="center", va="top",
            bbox=dict(boxstyle="round,pad=0.28", fc=C_SLATE_LIGHT, ec="#cbd5e1", lw=0.85), zorder=5)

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
    tps_en_y, tps_ps_y, tps_out_y, tps_ognd_y = 45.0, 40.0, 36.7, 32.5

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

    # 5. RIGHT: MJRTK-UM980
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

    # 6. ROUTED HARNESS WIRES (Clean J7-3 VCC -> TPS63020 VIN!)
    draw_wire(ax, [(mx, 65.5), (tps_vin_x, 65.5), (tps_vin_x, py + ph)], C_DARK_RED, lw=2.5, arrow_end=True)
    ax.text(26.5, 66.3, "Switched VCC (J7-3): 3.0-4.2V Bat | ~4.7V USB | 0V SW1 OFF",
            fontsize=5.2, fontweight="bold", color=C_DARK_RED, ha="center", va="bottom",
            bbox=dict(boxstyle="round,pad=0.14", fc="#ffffff", ec="none", alpha=0.94))

    draw_wire(ax, [(mx, 59.0), (tps_gnd_x, 59.0), (tps_gnd_x, py + ph)], "#1e293b", lw=2.4)
    ax.text(28.5, 59.8, "J7-5/6 GND", fontsize=5.0, fontweight="bold", color="#1e293b", ha="center", va="bottom")

    en_x = 34.8
    draw_wire(ax, [(mx, 52.5), (en_x, 52.5), (en_x, tps_en_y), (px + pw, tps_en_y)], C_ORANGE, lw=2.1)
    ax.text(38.4, 53.2, "3V3 -> EN", fontsize=5.4, fontweight="bold", color=C_ORANGE, ha="center", va="bottom",
            bbox=dict(boxstyle="round,pad=0.09", fc="#ffffff", ec="none", alpha=0.92))
    pd_x = 31.9
    ax.add_patch(Circle((pd_x, tps_en_y), 0.45, fc=C_ORANGE, ec="#0f172a", lw=0.5, zorder=6))
    draw_resistor_v(ax, pd_x, tps_en_y, 38.7, label="100k\nPD", color="#334155", lw=1.4)
    draw_ground_symbol(ax, pd_x, 38.7, color="#1e293b", lw=1.4)

    draw_wire(ax, [(px + pw, tps_ps_y), (36.8, tps_ps_y), (36.8, 37.8)], "#475569", lw=1.6)
    draw_ground_symbol(ax, 36.8, 37.8, color="#1e293b", lw=1.3)
    ax.text(36.8, 40.7, "PWM Mode", fontsize=5.0, color="#475569", ha="center", va="bottom", style="italic")

    um_gnd_x, um_txd_x, um_rxd_x, um_vcc_x = col_xs[1], col_xs[2], col_xs[3], col_xs[4]
    um_pin_y = hdr_y + 8.6

    draw_wire(ax, [(um_txd_x, um_pin_y), (um_txd_x, 78.2), (70.0, 78.2), (70.0, 66.5), (mx + mw, 66.5)],
              C_TEAL, lw=2.2, arrow_end=True)
    ax.text(70.0, 79.0, "TXD -> IO44\n(115200 NMEA)", fontsize=5.2, fontweight="bold",
            color=C_TEAL, ha="center", va="bottom",
            bbox=dict(boxstyle="round,pad=0.12", fc="#ffffff", ec="none", alpha=0.92))

    draw_wire(ax, [(mx + mw, 60.5), (68.3, 60.5), (68.3, 56.2), (72.2, 56.2), (72.2, 75.5), (um_rxd_x, 75.5), (um_rxd_x, um_pin_y)],
              C_CYAN, lw=2.2, arrow_end=True)
    ax.text(68.2, 62.6, "IO43 ->\nRXD\n(RTCM3)", fontsize=5.0, fontweight="bold",
            color=C_CYAN, ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.12", fc="#ffffff", ec="none", alpha=0.95), zorder=7)

    draw_wire(ax, [(mx + mw, 54.5), (70.6, 54.5), (70.6, 25.5)], "#1e293b", lw=1.9)
    ax.add_patch(Circle((70.6, 25.5), 0.55, fc="#1e293b", ec="#ffffff", lw=0.6, zorder=6))

    draw_wire(ax, [(px + pw, tps_out_y), (39.5, tps_out_y), (39.5, 28.2), (72.5, 28.2), (72.5, 73.5), (um_vcc_x, 73.5), (um_vcc_x, um_pin_y)],
              C_RED, lw=2.4, arrow_end=True)
    ax.text(56.0, 28.9, "+4.20V Regulated Rail (TPS63020 -> UM980 VCC)", fontsize=6.2,
            fontweight="bold", color=C_RED, ha="center", va="bottom",
            bbox=dict(boxstyle="round,pad=0.15", fc="#ffffff", ec="none", alpha=0.94))

    draw_wire(ax, [(px + pw, tps_ognd_y), (38.0, tps_ognd_y), (38.0, 25.5), (70.6, 25.5), (70.6, 54.5)],
              "#1e293b", lw=2.4)
    draw_wire(ax, [(70.6, 54.5), (70.6, 70.8), (um_gnd_x, 70.8), (um_gnd_x, um_pin_y)],
              "#1e293b", lw=2.2)
    ax.text(54.5, 24.6, "Dedicated GND Return & Common Star Ground", fontsize=6.0,
            fontweight="bold", color="#1e293b", ha="center", va="top")

    # 7. BOTTOM FOOTER
    ax.plot([2.5, 97.5], [20.6, 20.6], color="#cbd5e1", lw=1.2)
    ax.text(3.0, 18.8, "POWER & HARDWARE NOTES (SCHEMATIC-VERIFIED)", fontsize=7.8, fontweight="bold", color=C_TEXT, ha="left", va="center")
    notes = [
        "- NO external slide switch: onboard SW1 drives Q2 (2.5A) -> Q1 (4A) / D1 -> J7-3 VCC.",
        "- Plug 3000 mAh protected LiPo straight into 2.8B J2 (MX1.25-2P BAT, zero splicing).",
        "- Tap TPS63020 VIN from J7-3 (VCC); NEVER J7-4 (BAT, unswitched) or J7-1/2 (USB_5V).",
        "- CR2032 3V coin cell (Dia 21.5 x 4 mm) feeds J9 SH1.0-2P RTC_BAT for PCF85063.",
        "- J7-21 (3V3) -> TPS63020 EN (w/ 100k PD); 4V2 bridge + PS -> GND = low RF ripple.",
        "- USB plugged in powers VCC (~4.7V via D1) & charges via ETA6098 even if SW1 OFF.",
        "- Only 5 plug-in wires on J7 (VCC, GND, 3V3, IO43 TXD, IO44 RXD); SW1 OFF ~13 uA."
    ]
    for i, line in enumerate(notes):
        ax.text(3.0, 16.5 - i * 1.9, line, fontsize=6.2, color="#334155",
                ha="left", va="center", family="monospace")

    tx_x = 56.2
    ax.text(tx_x, 18.8, "PIN SUMMARY (5 WIRES ON J7 + DIRECT J2/J9)", fontsize=7.8, fontweight="bold",
            color=C_TEXT, ha="left", va="center")
    tbl = [
        "Port/Pin   GPIO   Function      Target / Color / Note",
        "---------  -----  ------------  ------------------------------------",
        "J2 BAT/GND --     LIPO_DIRECT   3000 mAh PCM LiPo (MX1.25-2P)",
        "J9 RTC_BAT --     3V_BACKUP     CR2032 -> SH1.0-2P (Purple/Black)",
        "J7-3  VCC  --     SW_PWR_OUT    -> TPS63020 VIN (DkRed, SW1-gated)",
        "J7-5/6 GND --     STAR_GND      -> TPS63020 GND & Star Bus (Black)",
        "J7-21 3V3  --     UM980_EN      -> TPS63020 EN + 100k PD (Orange)",
        "J7-20 RXD  IO44   Serial0 RX    <- UM980 TXD 115200 8N1 (Teal)",
        "J7-18 TXD  IO43   Serial0 TX    -> UM980 RXD RTCM3/Cmds (Cyan)",
    ]
    for i, row in enumerate(tbl):
        ax.text(tx_x, 16.6 - i * 1.68, row, fontsize=5.85,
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


# Exact measured 2.8B M2 post coordinates (40.9 x 59.7 mm centered on X=0, Y=42.65)
POST_X = 20.45
POST_Y_BOT = 12.8
POST_Y_TOP = 72.5


def draw_chassis_c3(ax, r=4.5, lw=1.6, bottom_notch=False, br_mode="dashed"):
    # Outer 60 x 84 mm (X in [-30, +30], Y in [0, 84])
    ax.add_patch(FancyBboxPatch((-30.0, 0.0), 60.0, 84.0,
                                boxstyle=f"round,pad=0,rounding_size={r}",
                                fc="#e2e8f0", ec="#1e293b", lw=lw, zorder=1))
    # Inner cavity (2.5 mm wall -> X in [-27.5, +27.5], Y in [2.5, 81.5])
    ax.add_patch(FancyBboxPatch((-27.5, 2.5), 55.0, 79.0,
                                boxstyle=f"round,pad=0,rounding_size={max(r - 2.5, 1.4)}",
                                fc="#f8fafc", ec="#64748b", lw=0.9, zorder=1.2))
    if bottom_notch:
        ax.add_patch(Rectangle((-1.8, -0.3), 28.6, 3.1, fc="#f8fafc", ec="none", zorder=1.6))
        ax.plot([-1.8, -1.8], [0.0, 2.5], color="#1e293b", lw=1.2, zorder=2.2)
        ax.plot([26.8, 26.8], [0.0, 2.5], color="#1e293b", lw=1.2, zorder=2.2)
    # 3 Full-Through Stack M2 Corner Posts (TL, TR, BL)
    for bx, by in [(-POST_X, POST_Y_TOP), (POST_X, POST_Y_TOP), (-POST_X, POST_Y_BOT)]:
        ax.add_patch(Circle((bx, by), 2.1, fc="#cbd5e1", ec="#334155", lw=0.85, zorder=5.0))
        ax.add_patch(Circle((bx, by), 1.05, fc="#1e293b", ec="#0f172a", lw=0.5, zorder=5.1))
    # BR corner post mode
    if br_mode == "dashed":
        ax.add_patch(Circle((POST_X, POST_Y_BOT), 2.1, fc="none", ec="#0284c7", lw=1.0, ls="--", zorder=5.2))
        ax.add_patch(Circle((POST_X, POST_Y_BOT), 1.05, fc="none", ec="#0284c7", lw=0.7, ls="--", zorder=5.2))
    elif br_mode == "insert":
        ax.add_patch(Circle((POST_X, POST_Y_BOT), 2.1, fc="#fde68a", ec="#b45309", lw=0.9, zorder=5.0))
        ax.add_patch(Circle((POST_X, POST_Y_BOT), 1.05, fc="#92400e", ec="#78350f", lw=0.5, zorder=5.1))
    elif br_mode == "solid":
        ax.add_patch(Circle((POST_X, POST_Y_BOT), 2.1, fc="#cbd5e1", ec="#334155", lw=0.85, zorder=5.0))
        ax.add_patch(Circle((POST_X, POST_Y_BOT), 1.05, fc="#1e293b", ec="#0f172a", lw=0.5, zorder=5.1))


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
    ax.set_title(title, fontsize=9.5, fontweight="bold", color=C_TEXT, pad=6)


def generate_concept3_layout():
    fig = plt.figure(figsize=(16.2, 11.6), dpi=DPI, facecolor=C_BG)

    gs = fig.add_gridspec(2, 2, width_ratios=[1.05, 1.05], height_ratios=[1.16, 1.0],
                          left=0.045, right=0.975, top=0.89, bottom=0.05,
                          wspace=0.14, hspace=0.25)

    ax_a = fig.add_subplot(gs[0, 0])
    ax_b = fig.add_subplot(gs[0, 1])
    ax_c = fig.add_subplot(gs[1, 0])
    ax_d = fig.add_subplot(gs[1, 1])

    fig.text(0.045, 0.955, "RTK_Rover_Mini (2.8B) -- 5-Piece Stacked Concept 3 (Caliper-Locked)",
             fontsize=17.0, fontweight="bold", color=C_TEXT, ha="left", va="center")
    fig.text(0.045, 0.926,
             "To-Scale (mm) | 60.0 x 84.0 x 39.5 mm | 40.9 x 59.7 mm M2 Posts | Zero External Switch (Onboard SW1) | Rev 0.5",
             fontsize=8.8, color=C_MUTED, ha="left", va="center")

    # ------------------------------------------------------------------
    # PANEL A: Piece 2 -- Mid_Electronics_Box (Z = 16.0-26.5 mm)
    # ------------------------------------------------------------------
    setup_panel_axes(ax_a, (-52, 46), (-12, 110),
                     "Panel A: Piece 2 -- Mid_Electronics_Box  (Z = 16.0-26.5 mm)")
    draw_chassis_c3(ax_a, bottom_notch=True, br_mode="dashed")

    # RIGHT: MJRTK-UM980 (28 x 48 x 10 mm) flush Y=0
    ux, uy, uw, uh = -1.5, 0.0, 28.0, 48.0
    ax_a.add_patch(FancyBboxPatch((ux, uy), uw, uh,
                                  boxstyle="round,pad=0,rounding_size=1.0",
                                  fc=C_CHARCOAL, ec="#020617", lw=1.3, zorder=3))
    for mx_o, my_o in [(2.5, 2.5), (uw - 2.5, 2.5), (2.5, uh - 2.5), (uw - 2.5, uh - 2.5)]:
        ax_a.add_patch(Circle((ux + mx_o, uy + my_o), 1.1, fc="#cbd5e1", ec="#0f172a", lw=0.6, zorder=4))
    ax_a.text(ux + uw / 2, uy + 24.5, "MJRTK-UM980\n28.0 x 48.0 x 10.0\n4 x M2 Mounts",
              fontsize=5.5, fontweight="bold", color="#f8fafc", ha="center", va="center", rotation=90, zorder=4)
    ax_a.add_patch(Rectangle((8.3, -0.5), 8.4, 2.8, fc="#94a3b8", ec="#0f172a", lw=0.9, zorder=5))
    ax_a.text(12.5, -2.0, "UM980 USB-C\n(Flush Y=0)", fontsize=4.6, fontweight="bold", color="#1d4ed8", ha="center", va="top")

    # 10.0 mm Rigid 2x6 Header + 11.0 mm Cable Bend Bay
    ax_a.add_patch(Rectangle((4.5, 48.0), 16.0, 10.0,
                             fc="#94a3b8", ec="#0f172a", lw=1.0, hatch="///", alpha=0.85, zorder=3.2))
    ax_a.text(12.5, 53.0, "2x6 Header\n10.0 mm rigid", fontsize=4.3, fontweight="bold",
              color="#0f172a", ha="center", va="center",
              bbox=dict(boxstyle="round,pad=0.09", fc="#ffffff", ec="none", alpha=0.9), zorder=4.5)
    ax_a.add_patch(FancyBboxPatch((3.5, 58.0), 18.0, 11.0,
                                  boxstyle="round,pad=0,rounding_size=0.7",
                                  fc=C_AMBER_LIGHT, ec=C_AMBER, lw=1.0, ls="--", zorder=2.8))
    ax_a.text(12.5, 63.5, "Cable Bend Bay\n(11.0 mm)", fontsize=4.4, fontweight="bold",
              color="#92400e", ha="center", va="center", zorder=4)

    # LEFT: TPS63020 (18 x 26 x 5 mm) directly under J7!
    tx, ty, tw, th = -23.0, 39.5, 18.0, 26.0
    ax_a.add_patch(FancyBboxPatch((tx, ty), tw, th,
                                  boxstyle="round,pad=0,rounding_size=0.9",
                                  fc=C_PWR_NAVY, ec=C_TEAL, lw=1.2, zorder=3))
    ax_a.add_patch(Rectangle((tx + 2.5, ty + 17.2), 5.6, 5.6, fc="#94a3b8", ec="#0f172a", lw=0.7, zorder=4))
    ax_a.text(tx + 5.3, ty + 20.0, "1R5", fontsize=4.3, fontweight="bold", color="#0f172a", ha="center", va="center", zorder=5)
    ax_a.text(tx + tw / 2, ty + 10.6, "TPS63020\n+4.20V\n18 x 26 x 5", fontsize=4.9,
              fontweight="bold", color="#5eead4", ha="center", va="center", zorder=4)
    ax_a.text(tx + tw / 2, ty + 2.6, "Under J7 Header", fontsize=4.0, color="#fde68a", ha="center", va="center", zorder=4)

    # LEFT: CR2032 RTC Backup Coin Cell (Dia 22.5 x 4.2 mm) directly under J9/J2!
    ax_a.add_patch(Circle((-15.75, 26.5), 11.25, fc="#cbd5e1", ec="#7c3aed", lw=1.2, zorder=3))
    ax_a.add_patch(Circle((-15.75, 26.5), 10.1, fc="#ede9fe", ec="#6d28d9", lw=0.8, zorder=3.1))
    ax_a.text(-15.75, 27.6, "CR2032\nRTC Cell", fontsize=5.1, fontweight="bold", color="#4c1d95", ha="center", va="center", zorder=4)
    ax_a.text(-15.75, 22.2, "Dia 22.5 x 4.2", fontsize=4.1, color="#5b21b6", ha="center", va="center", zorder=4)

    # BAT_SLOT lower-left
    ax_a.add_patch(FancyBboxPatch((-15.0, 3.5), 12.0, 6.0,
                                  boxstyle="round,pad=0,rounding_size=2.2",
                                  fc="#fef2f2", ec=C_RED, lw=1.0, ls="--", zorder=2.8))
    ax_a.text(-9.0, 6.5, "BAT_SLOT", fontsize=4.1, fontweight="bold", color=C_RED, ha="center", va="center", zorder=4)

    # Top-Center SMA-F + straight ~65 mm coax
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

    ax_a.text(31.2, 12.8, "BR M2 CSK\nUpward\n(Over UM980)", fontsize=4.0, fontweight="bold",
              color="#0284c7", ha="left", va="center")
    ax_a.text(-31.2, 42.0, "Solid Clean\nLeft Wall\n(No Ext SW!)", fontsize=4.2, fontweight="bold",
              color="#0f766e", ha="right", va="center")

    draw_dim_h(ax_a, -30.0, 30.0, -8.5, "60.0 mm Outer Width", fontsize=6.4, text_offset=-1.1)
    draw_dim_v(ax_a, 0.0, 84.0, -45.5, "84.0 mm Outer Height", fontsize=6.4, text_offset=-1.2)

    # ------------------------------------------------------------------
    # PANEL B: Piece 1 -- Waveshare_Top_Box (+Z Front, Exact Calipers!)
    # ------------------------------------------------------------------
    setup_panel_axes(ax_b, (-48, 48), (-12, 110),
                     "Panel B: Piece 1 -- Waveshare_Top_Box  (Exact Calipers)")
    draw_chassis_c3(ax_b, br_mode="solid")

    # Glass (52.9 x 71.3 mm) at Y = 7.0..78.3; PCBA (47.9 x 66.7 mm) at Y = 9.3..76.0
    ax_b.add_patch(FancyBboxPatch((-26.45, 7.0), 52.9, 71.3,
                                  boxstyle="round,pad=0,rounding_size=2.0",
                                  fc=C_MCU, ec=C_MCU_DARK, lw=1.35, zorder=3))
    ax_b.add_patch(Rectangle((-23.95, 9.3), 47.9, 66.7,
                             fc="none", ec="#bfdbfe", lw=0.85, ls="--", zorder=3.5))
    ax_b.add_patch(Rectangle((-21.6, 13.85), 43.2, 57.6,
                             fc="#0f172a", ec="#93c5fd", lw=0.95, zorder=4))
    ax_b.text(0.0, 44.5, "Waveshare 2.8B\n480 x 640 IPS\n(43.2 x 57.6 Active)\n\nGlass: 52.9 x 71.3\nPCBA: 47.9 x 66.7\nM2: 40.9 x 59.7",
              fontsize=4.9, fontweight="bold", color="#e0f2fe", ha="center", va="center", zorder=5)

    # LEFT SIDE (Exact from PCBA top Y=76.0): J7 (8.81..39.29), J9 RTC (42.0), J2 BAT (49.5)
    ax_b.add_patch(Rectangle((-20.23, 36.71), 5.08, 30.48,
                             fc="#fef3c7", ec="#d97706", lw=0.8, ls="--", alpha=0.9, zorder=4.5))
    ax_b.text(-17.7, 52.0, "J7\n2x12", fontsize=3.8, fontweight="bold", color="#92400e", ha="center", va="center", zorder=5)
    ax_b.add_patch(Rectangle((-23.95, 32.0), 4.3, 4.0, fc="#ede9fe", ec="#7c3aed", lw=0.7, zorder=4.5))
    ax_b.add_patch(Rectangle((-23.95, 22.7), 4.3, 7.6, fc="#fee2e2", ec="#dc2626", lw=0.7, zorder=4.5))

    ax_b.text(-31.2, 52.0, "J7 2x12\n(8.81 from top\n3.72 from edge)", fontsize=3.9, fontweight="bold", color="#92400e", ha="right", va="center")
    ax_b.text(-31.2, 34.0, "J9 RTC (42.0)", fontsize=3.9, fontweight="bold", color="#6d28d9", ha="right", va="center")
    ax_b.text(-31.2, 26.5, "J2 BAT (49.5)", fontsize=3.9, fontweight="bold", color="#b91c1c", ha="right", va="center")

    # RIGHT SIDE (Exact from PCBA top Y=76.0): RESET (14.5), BOOT (24.5), SD (32.5..43.5), SW1 (53.5..57.5)
    ax_b.add_patch(Rectangle((23.95, 59.25), 2.5, 4.5, fc="#cbd5e1", ec="#0f172a", lw=0.7, zorder=5))
    ax_b.add_patch(Rectangle((23.95, 49.25), 2.5, 4.5, fc="#cbd5e1", ec="#0f172a", lw=0.7, zorder=5))
    ax_b.add_patch(Rectangle((23.95, 32.5), 2.2, 11.0, fc="#38bdf8", ec="#0369a1", lw=0.7, zorder=5))
    ax_b.add_patch(Rectangle((23.95, 16.5), 2.6, 8.5, fc="#f59e0b", ec="#78350f", lw=0.8, zorder=5))

    ax_b.text(31.2, 61.5, "RESET (14.5, 7d)*", fontsize=4.0, fontweight="bold", color="#334155", ha="left", va="center")
    ax_b.text(31.2, 51.5, "BOOT (24.5, 7d)*", fontsize=4.0, fontweight="bold", color="#334155", ha="left", va="center")
    ax_b.text(31.2, 38.0, "MicroSD 11x1.5\n(32.5..43.5, 3d)*", fontsize=4.0, fontweight="bold", color="#0369a1", ha="left", va="center")
    ax_b.text(31.2, 20.5, "Onboard SW1\n8.5x2 (53.5..57.5)*", fontsize=4.0, fontweight="bold", color="#b45309", ha="left", va="center")

    # Bottom dual USB-C & twin SH1.0-4P markers
    ax_b.add_patch(Rectangle((-4.5, 6.2), 9.0, 3.2, fc="#94a3b8", ec="#0f172a", lw=0.85, zorder=5))
    ax_b.text(-1.2, -2.0, "2.8B\nUSB-C", fontsize=4.4, fontweight="bold", color="#1d4ed8", ha="center", va="top")
    ax_b.add_patch(Rectangle((8.3, -0.5), 8.4, 2.4, fc="none", ec="#334155", lw=0.9, ls="--", zorder=4.5))
    ax_b.text(12.5, -2.0, "UM980\n(Mid)", fontsize=4.4, fontweight="bold", color="#334155", ha="center", va="top")
    # Twin SH1.0-4P bottom connectors (8.3 mm from PCBA edges)
    ax_b.add_patch(Rectangle((-15.65, 9.3), 6.3, 3.0, fc="#e2e8f0", ec="#334155", lw=0.6, zorder=4.5))
    ax_b.add_patch(Rectangle((9.35, 9.3), 6.3, 3.0, fc="#e2e8f0", ec="#334155", lw=0.6, zorder=4.5))
    draw_dim_h(ax_b, -POST_X, POST_X, 80.0, "40.9 mm M2", fontsize=4.9, text_offset=0.5, color="#0f172a", tick_len=1.5)
    draw_dim_h(ax_b, 0.0, 12.5, -7.8, "12.5 mm X", fontsize=4.6, text_offset=-0.7, color="#0369a1", tick_len=1.4)

    # Top-Center SMA-F
    ax_b.add_patch(Rectangle((sma_x - 3.6, sma_y - 2.0), 7.2, 6.2, fc=C_GOLD, ec="#713f12", lw=1.0, zorder=5))
    ax_b.add_patch(Circle((sma_x, sma_y + 1.0), 16.0, fc="none", ec=C_GOLD, lw=1.0, ls="--", zorder=4.5))
    ax_b.text(sma_x, sma_y + 17.5, "Top-Center SMA-F\n(Balanced Grip)", fontsize=4.9,
              fontweight="bold", color="#92400e", ha="center", va="bottom")

    # ------------------------------------------------------------------
    # PANEL C: Pieces 3 & 4 -- Battery_Ring & Interchangeable Back Cover
    # ------------------------------------------------------------------
    setup_panel_axes(ax_c, (-50, 56), (-12, 94),
                     "Panel C: Piece 3 Battery_Ring  (+ BR Ruthex Insert for Piece 4 Cover)")
    draw_chassis_c3(ax_c, br_mode="insert")

    # Centered 36 x 66 x 11 mm LiPo
    ax_c.add_patch(FancyBboxPatch((-18.2, 10.8), 36.4, 66.4,
                                  boxstyle="round,pad=0,rounding_size=0.9",
                                  fc="#cbd5e1", ec="#334155", lw=0.9, zorder=2))
    ax_c.add_patch(FancyBboxPatch((-18.0, 11.0), 36.0, 66.0,
                                  boxstyle="round,pad=0,rounding_size=0.9",
                                  fc="#fb923c", ec="#9a3412", lw=1.3, zorder=3))
    ax_c.text(0.0, 46.0, "3000 mAh 1S LiPo\n(Protected Pouch)\n\n36.0 x 66.0 x 11.0 mm\n(+0.5 mm EVA foam)\n\nDirect MX1.25 -> J2",
              fontsize=5.8, fontweight="bold", color="#ffffff", ha="center", va="center", zorder=4)

    # Bottom wire bay + BAT_SLOT
    ax_c.add_patch(FancyBboxPatch((-18.2, 3.0), 36.4, 7.6,
                                  boxstyle="round,pad=0,rounding_size=0.7",
                                  fc=C_AMBER_LIGHT, ec=C_AMBER, lw=0.9, ls="--", zorder=2.6))
    ax_c.text(6.5, 6.8, "LiPo Lead\nRelief Bay", fontsize=4.4,
              fontweight="bold", color="#92400e", ha="center", va="center", zorder=4)
    ax_c.add_patch(FancyBboxPatch((-15.0, 3.5), 12.0, 6.0,
                                  boxstyle="round,pad=0,rounding_size=2.2",
                                  fc="#fef2f2", ec=C_RED, lw=1.0, ls="--", zorder=3.5))
    ax_c.text(-9.0, 6.5, "BAT_SLOT", fontsize=4.0, fontweight="bold", color=C_RED, ha="center", va="center", zorder=4.5)

    ax_c.text(-31.2, 42.0, "D-Profile Bosses\n(2.45 mm CL to Cell)", fontsize=4.0,
              fontweight="bold", color="#334155", ha="right", va="center")
    ax_c.text(39.2, 12.8, "BR: M2 Ruthex\nInsert in Ring\n(M2x6 Cover Screw)", fontsize=3.9,
              fontweight="bold", color="#b45309", ha="left", va="center")
    ax_c.text(39.2, 46.0, "Piece 4 Cover\n(Interchangeable):\n- Flat\n- 1/4\"-20 + Pin\n- Belt Clip", fontsize=3.9,
              fontweight="bold", color="#0369a1", ha="left", va="center")

    draw_dim_h(ax_c, -18.0, 18.0, 86.5, "36.0 mm Cell", fontsize=5.6, text_offset=0.6, color="#9a3412")
    draw_dim_v(ax_c, 11.0, 77.0, 33.8, "66.0 mm Cell", fontsize=5.4, text_offset=1.0, color="#9a3412")

    # ------------------------------------------------------------------
    # PANEL D: Cross-Section X-Z Stack-Up (5 Pieces, Zero-Stress Lip!)
    # ------------------------------------------------------------------
    setup_panel_axes(ax_d, (-46, 46), (-19, 46),
                     "Panel D: Cross-Section X-Z Stack-Up  (5-Piece Architecture)")

    # Piece 4: Battery_Back_Cover (Z = 0..2.5)
    ax_d.add_patch(Rectangle((-30.0, 0.0), 60.0, 2.5, fc="#94a3b8", ec="#0f172a", lw=1.0, zorder=2))
    ax_d.text(0.0, 1.25, "Piece 4: Battery_Back_Cover (2.5 mm, Interchangeable)", fontsize=4.1, fontweight="bold",
              color="#0f172a", ha="center", va="center", zorder=4)

    # Side walls (Z = 2.5..39.5)
    ax_d.add_patch(Rectangle((-30.0, 2.5), 2.5, 37.0, fc="#cbd5e1", ec="#0f172a", lw=0.9, zorder=2))
    ax_d.add_patch(Rectangle((27.5, 2.5), 2.5, 37.0, fc="#cbd5e1", ec="#0f172a", lw=0.9, zorder=2))

    # Piece 3: Battery_Ring (Z = 2.5..14.0)
    ax_d.add_patch(Rectangle((-18.0, 2.5), 36.0, 11.0, fc="#fb923c", ec="#9a3412", lw=1.1, zorder=3))
    ax_d.text(0.0, 8.0, "3000 mAh LiPo (11.0 mm)", fontsize=5.1, fontweight="bold", color="#ffffff", ha="center", va="center", zorder=4)
    ax_d.add_patch(Rectangle((-18.0, 13.5), 36.0, 0.5, fc="#fef08a", ec="#a16207", lw=0.4, zorder=3))

    # Piece 2: Mid_Electronics_Box floor & cavity (Z = 14.0..26.5)
    ax_d.add_patch(Rectangle((-27.5, 14.0), 55.0, 2.0, fc="#64748b", ec="#0f172a", lw=0.9, zorder=2.5))
    ax_d.text(0.0, 15.0, "Piece 2: Mid_Electronics_Box Floor (2.0 mm)", fontsize=4.1, fontweight="bold",
              color="#ffffff", ha="center", va="center", zorder=4)

    ax_d.add_patch(Rectangle((-23.0, 16.0), 18.0, 5.0, fc=C_PWR_NAVY, ec=C_TEAL, lw=1.0, zorder=3))
    ax_d.text(-14.0, 18.5, "TPS63020\n(5.0)", fontsize=3.7, fontweight="bold", color="#5eead4", ha="center", va="center", zorder=4)
    ax_d.add_patch(Rectangle((-25.5, 16.0), 22.0, 4.2, fc="none", ec=C_PURPLE, lw=0.85, ls="--", zorder=3.6))
    ax_d.add_patch(Circle((-3.0, 21.0), 1.25, fc="#0f172a", ec="#fbbf24", lw=0.8, zorder=4))
    ax_d.text(-3.0, 24.0, "Coax", fontsize=3.5, fontweight="bold", color="#92400e", ha="center", va="bottom")
    ax_d.add_patch(Rectangle((-1.5, 16.0), 28.0, 10.0, fc=C_CHARCOAL, ec="#020617", lw=1.0, zorder=3))
    ax_d.text(12.5, 21.0, "MJRTK-UM980\n(10.0 mm)", fontsize=4.5, fontweight="bold", color="#f8fafc", ha="center", va="center", zorder=4)

    # Piece 1: Waveshare_Top_Box Open Ledges (Z = 26.5..28.0) + BR M2 CSK
    ax_d.add_patch(Rectangle((-27.5, 26.5), 8.0, 1.5, fc="#64748b", ec="#0f172a", lw=0.7, zorder=2.8))
    ax_d.add_patch(Rectangle((19.5, 26.5), 8.0, 1.5, fc="#64748b", ec="#0f172a", lw=0.7, zorder=2.8))

    # 2.8B PCBA (47.9 wide, 9.57 mm standoff->glass)
    ax_d.add_patch(Rectangle((-23.95, 28.0), 47.9, 9.57, fc=C_MCU, ec=C_MCU_DARK, lw=1.0, zorder=3))
    ax_d.text(0.0, 32.8, "2.8B Standoff->Glass (9.57 mm)", fontsize=4.3, fontweight="bold",
              color="#ffffff", ha="center", va="center", zorder=4)

    # Zero-Stress Under-Screen Lip (smaller than glass 52.9, larger than PCBA 47.9, 0.4 mm gap!)
    ax_d.add_patch(Rectangle((-27.5, 36.2), 3.0, 1.0, fc="#475569", ec="#0f172a", lw=0.6, zorder=3.6))
    ax_d.add_patch(Rectangle((24.5, 36.2), 3.0, 1.0, fc="#475569", ec="#0f172a", lw=0.6, zorder=3.6))
    # Floating 1.70 mm glass (NO pressure on edges!)
    ax_d.add_patch(Rectangle((-26.45, 37.57), 52.9, 1.70, fc="#e0f2fe", ec="#0284c7", lw=0.95, zorder=3.8))
    ax_d.text(0.0, 38.42, "Flush 1.70 mm Glass (0.4 mm Lip Gap!)", fontsize=3.9, fontweight="bold",
              color="#0369a1", ha="center", va="center", zorder=4.2)

    # Callout for zero-stress lip + BR screw
    ax_d.annotate("Zero-pressure lip\n(2-3 mm tolerance)", xy=(-25.5, 36.9), xytext=(-38.0, 34.0),
                  fontsize=3.7, fontweight="bold", color="#0f766e", ha="right", va="center",
                  bbox=dict(boxstyle="round,pad=0.09", fc="#ccfbf1", ec="#0d9488", lw=0.6),
                  arrowprops=dict(arrowstyle="->", color="#0d9488", lw=0.8), zorder=6)

    # Left-side long M2x30 stack screw hint
    ax_d.plot([-20.45, -20.45], [0.0, 30.0], color="#dc2626", lw=1.2, ls="--", zorder=6)
    ax_d.text(-21.6, 23.8, "M2x30", fontsize=3.4, fontweight="bold", color="#dc2626", ha="right", va="center", rotation=90,
              bbox=dict(boxstyle="round,pad=0.05", fc="#ffffff", ec="none", alpha=0.85), zorder=6.5)

    draw_dim_v(ax_d, 0.0, 39.5, -34.5, "39.5 mm", fontsize=5.8, text_offset=-1.1)

    layer_ticks = [(0.0, 2.5, "2.5 Cover"), (2.5, 14.0, "11.5 Ring"), (14.0, 16.0, "2.0"),
                   (16.0, 26.5, "10.5 Mid"), (26.5, 28.0, "1.5"), (28.0, 37.57, "9.57"), (37.57, 39.5, "1.9")]
    for z0, z1, lbl in layer_ticks:
        ax_d.plot([30.5, 32.8], [z0, z0], color="#475569", lw=0.6)
        ax_d.plot([30.5, 32.8], [z1, z1], color="#475569", lw=0.6)
        ax_d.text(33.4, (z0 + z1) / 2, lbl, fontsize=4.2, fontweight="bold", color="#334155", va="center", ha="left")

    note_txt = (
        "* Depth d = mm from back of screen glass (RESET/BOOT/SW1 = 7d; MicroSD = 3d). Vertical dims from PCBA top.\n"
        "5 Pieces: (1) Waveshare_Top_Box + (2) Mid_Electronics_Box + (3) Battery_Ring + (4) Battery_Back_Cover + (5) Side_Actuators.\n"
        "Fasteners: 3 x M2x30 stack screws (TL/TR/BL -> 2.8B brass) + 1 x M2 CSK up (BR -> 2.8B) + 1 x M2x6 (BR -> Ring insert)."
    )
    ax_d.text(0.0, -3.5, note_txt, fontsize=4.5, color="#1e293b", ha="center", va="top",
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

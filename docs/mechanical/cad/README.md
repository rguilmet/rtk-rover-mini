# RTK_Rover_Mini Parametric Enclosure CAD (`CAD v2.1.0`)

**CAD Version:** `v2.1.0`  
**Date:** January 2, 2027  
**Architecture:** **7-Piece Modular Support-Free Enclosure** (`Top_Dress_Cover` + `Waveshare_Support_Frame` + `Mid_Electronics_Box` + `Battery_Ring` + `Battery_Door_Bottom` + interchangeable `Battery_Back_Cover` + `Side_Actuators`)  
**Outer Envelope (Flat Cover):** `60.0 x 84.0 x 39.5 mm` (`R4.5 mm` corners, `2.5 mm` perimeter walls)  
**Material / Process:** 100% Support-free FDM PETG (`0.4 mm` nozzle, `0.20 mm` layers, **supports OFF**)  
**Licensing:** Creative Commons Attribution 4.0 International (`CC-BY-4.0`)

---

## 1. Preview Renders (OpenSCAD Manifold `--render`)

![Exploded 7-Piece Assembly](previews/cad_preview_exploded.png)  
*Figure 1: Exploded 7-piece stacked assembly with `REF_GPS_Helix_Antenna`, bare `UM980`, `TPS63020` (landscape), `CR2032`, bottom slide-out `Battery_Door_Bottom`, and `Pole` rear cover.*

![Open Bench View](previews/cad_preview_bench_open.png)  
*Figure 2: Open bench view showing `Mid_Electronics_Box` (`UM980_Bare` centered on `4` exact `20 x 31 mm` standoffs, `CR2032` upper-left, `TPS63020` upper-right, **`4` unobstructed corner `M2` through-pillars**, bottom `-Z` D-flat `SMA-F`), `Waveshare_Support_Frame`, and face-down `Top_Dress_Cover`.*

![Assembled Front-Right View](previews/cad_preview_front_right.png)  
*Figure 3: Assembled front-right view showing **aligned dual `USB-C` ports stacked dead-center (`X = 0.00`)** in the same bottom access plane, flush `Battery_Door_Bottom` (`1 x M2` CSK), `GPS_Helix_Antenna`, pure round `RESET`/`BOOT` bores, `SW1` cap tab, and `MicroSD` scoop.*

![Bottom Slide-Out Battery Door](previews/cad_preview_bottom_door.png)  
*Figure 4: Option A field-replaceable bottom slide-out battery door (`Battery_Door_Bottom`) open showing the `3000 mAh` LiPo sliding straight out `-Y` behind the integral left L-hook and single right-hand `M2` Ruthex screw -- **without removing the `1/4"-20` pole mount or disturbing the `4` corner stack screws**.*

![Interchangeable Rear Covers](previews/cad_preview_rear_covers.png)  
*Figure 5: Rear cover variants sharing the symmetric `40.9 x 59.7 mm` `4 x M2` CSK grid: `Flat` (`+0.0 mm`), `Pole` (`1/4"-20` Ruthex + `Dia 4.0` anti-rotation dowel bore), and `Clip` (`2 x M2` Ruthex spine + separate spring `Belt_Clip_Arm`).*

![Support-Free PETG Print Plates](previews/cad_preview_print_plates.png)  
*Figure 6: All `10` print-ready `_print.stl` meshes oriented flat on `Z = 0.00 mm` for 100% support-free PETG printing (`Battery_Door_Bottom` stands upright on its `Z = -36.80` edge for continuous horizontal grain strength through the L-hook and screw lug).*

---

## 2. Key `CAD v2.0.0` Architecture Highlights

* **Bare `UM980` w/ Heatsink (`REF_UM980_Bare_w-HeatSink.step`):** Direct-soldered wires, centered at `X = 0.00` on `4 x 1.50 mm` floor standoffs (`20.00 x 31.00 mm` exact STEP pitch). Clears BOTH `BL` and `BR` corner bosses by **`4.75 mm`** -- freeing **all `4` `M2` corner through-posts (`TL, TR, BL, BR`)** and eliminating all hidden `BR` screws and dual corner inserts.
* **Aligned Dual `USB-C` Access Plane (`X = 0.00`, `Y = 0.00`):** Shifted `Waveshare 2.8B` slightly down (`WS_CY = 40.50`) so both `2.8B USB-C` (`Z = -8.70`) and `UM980 USB-C` (`Z = -18.00`) stack symmetrically at `X = 0.00` (`9.30 mm` vertical pitch).
* **Option A Bottom (`-Y`) Slide-Out Battery Door w/ Anti-Twist Guide Walls & Retention Shelf:** `Battery_Ring` features a full-length `36.40 mm` slide channel reinforced by continuous `1.60 mm` interior side guide walls and mid-span lateral stiffening ribs (`Y = 40.50`) so the `3000 mAh` LiPo cannot twist or bind on removal. `Battery_Door_Bottom` adds a `24.00 mm` wide partial-height retention shelf (`X = -10.00..+14.00`, `Y = 2.40..14.80`, `Z = -36.80..-33.20`, `3.60 mm` tall, printed flat on the bed) leaving **`7.70 mm` vertical headroom** and the full-height left corner (`X = -18.20..-10.00`) open beneath `BAT_SLOT` for the Waveshare battery extension cable and mated inline connector. Swap batteries via the single horizontal `M2` Ruthex screw (`X = +22.20, Z = -31.25`) without touching the rear `1/4"-20` pole mount, belt clip, or electronics stack.
* **Zero-Pressure Screen Bezel & Support-Free `SW1` Cap Tab:** Retained from `CAD v1.2.0` (`Top_Dress_Cover` + `Waveshare_Support_Frame` split at `Z = -5.40 mm`, pure round `Dia 4.00 mm` `RESET`/`BOOT` holes, open-top `SW1` U-notch closed by vertical drop-in cap tab).

---

## 3. Coordinate Frame, Scripts & Reference Models

* **Frame:** Millimeters (`mm`), right-handed **Z-up** looking at front screen glass in portrait (`USB-C` down):
  * `X`: centered `[-30.00, +30.00]` (`+X` right, `-X` left)
  * `Y`: bottom-to-top `[0.00, 84.00]` (`+Y` top RF crown, `Y = 0.00` bottom dual `USB-C` & battery door face)
  * `Z`: `Z = 0.00 mm` at front display glass face, `-Z` backward into chassis (`Z = -39.50 mm` rear of flat cover)
* **Source Scripts:**
  * [`mini_specs.py`](mini_specs.py) (`v2.1.0`): Single source of truth for all datums, tolerances, and clearances.
  * [`generate_mini_enclosure.py`](generate_mini_enclosure.py) (`v2.1.0`): CadQuery `2.8.0` B-Rep generator, automated manifold & `0.0000 mm^3` boolean collision auditor (`40 / 40` pairs), STEP AP214 / STL / R2010 DXF exporter.
  * [`rtk_rover_mini_enclosure.scad`](rtk_rover_mini_enclosure.scad) (`v2.1.0`): OpenSCAD Manifold parametric mirror (`PART`, `COVER_OPT`, `SHOW_HARDWARE`, `SHOW_ANTENNA`, `EXPLODE_MM`).
  * [`render_mini_previews.py`](render_mini_previews.py) (`v2.1.0`): Automated OpenSCAD Manifold `--hardwarnings --render` preview generator.
* **Read-Only Hardware Reference STEP Models (`step/REF*.step`):**
  * `step/REF_UM980_Bare_w-HeatSink.step`: Bare `UM980` + heatsink (`25.40 x 37.90 x 12.00 mm`, `20 x 31 mm` holes, `1.50 mm` `USB-C` overhang).
  * `step/REF_GPS_Helix_Antenna.step`: Active GNSS helix antenna (`Dia 28.00 x 59.50 mm`, mounted atop `SMA-F`).
  * `step/REF-coin-cell.step`: Wrapped `CR2032` RTC cell (`Dia 21.50 x 4.00 mm` + `11.50 mm` shrink-boot tail; upper-left `-15 deg`, `255 deg` / `13.0 mm` C-clip gap).
  * `step/REF-sma-female-gnss-connector.step`: `SMA-F` bulkhead (`9.50 x 9.50 x 23.00 mm`; pure round `Dia 6.60 mm` bore w/ **bottom `-Z` anti-rotation D-flat**).

---

## 4. Part Summary, Volumes & Print Orientations

Values below are measured from CadQuery `2.8.0` B-Rep solids (`100%` solid PETG estimate at `1.27 g/cm^3`; actual printed mass is lower with `25%` gyroid infill):

| Piece | Part Name | STEP / Print STL | Solids | Vol (`cm^3`) | Est. Solid Mass (`g`) | Print Bed Orientation |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| 1A | `Top_Dress_Cover` | `step/Top_Dress_Cover.step` / `stl/top_dress_cover_print.stl` | 1 | `5.90` | `7.5` | **Face-down** (`Z = 0.00` on bed, `-Z` UP) |
| 1B | `Waveshare_Support_Frame` | `step/Waveshare_Support_Frame.step` / `stl/waveshare_support_frame_print.stl` | 1 | `5.76` | `7.3` | **Back-down** (`Z = -13.00` on bed, `+Z` UP) |
| 2 | `Mid_Electronics_Box` | `step/Mid_Electronics_Box.step` / `stl/mid_electronics_box_print.stl` | 1 | `21.04` | `26.7` | **Back-down** (`Z = -25.50` on bed, `+Z` UP) |
| 3 | `Battery_Ring` | `step/Battery_Ring.step` / `stl/battery_ring_print.stl` | 1 | `12.72` | `16.2` | **Back-down** (`Z = -37.00` on bed, `+Z` UP) |
| 4 | `Battery_Door_Bottom` | `step/Battery_Door_Bottom.step` / `stl/battery_door_bottom_print.stl` | 1 | `2.35` | `3.0` | **Upright (`Z = -36.80` on bed)** (shelf flat on bed) |
| 5A | `Battery_Back_Cover_Flat` | `step/Battery_Back_Cover_Flat.step` / `stl/battery_cover_flat_print.stl` | 1 | `12.47` | `15.8` | **Back-down** (`Z = -39.50` on bed, `+Z` UP) |
| 5B | `Battery_Back_Cover_Pole` | `step/Battery_Back_Cover_Pole.step` / `stl/battery_cover_pole_print.stl` | 1 | `17.59` | `22.3` | **Face-down** (`Z = -37.00` on bed, `-Z` UP) |
| 5C | `Battery_Back_Cover_Clip` | `step/Battery_Back_Cover_Clip.step` / `stl/battery_cover_clip_print.stl` | 1 | `14.25` | `18.1` | **Face-down** (`Z = -37.00` on bed, `-Z` UP) |
| 5C | `Belt_Clip_Arm` | `step/Belt_Clip_Arm.step` / `stl/belt_clip_arm_print.stl` | 1 | `3.65` | `4.6` | **Side-down (`YZ`)** (continuous spring layers) |
| 6 | `Side_Actuators` | `step/Side_Actuators.step` / `stl/side_actuators_print.stl` | 3 | `0.23` | `0.3` | **Flat** (upright plungers + shuttle) |

**Full Solid Edge B-Rep Assemblies:** `step/RTK_Rover_Mini_Assembly_{Flat,Pole,Clip}.step` (includes `Battery_Door_Bottom` and all `4` `REF*.step` models).  
**2D Interface Drawing (AutoCAD LT 2010 `R2010`):** `dxf/RTK_Rover_Mini_Interfaces_2D.dxf`.

---

## 5. Fastener & Heat-Set Insert BOM

| Qty | Item | Location / Purpose |
| :---: | :--- | :--- |
| 4 | `M2 x 30 mm` flat-head CSK screw | **All `4` symmetric corner stack screws (`TL, TR, BL, BR`)**: `Cover` -> `Ring` -> `Mid` -> `Support_Frame` -> `2.8B` brass posts |
| 4 | `M2 x 6 mm` flat-head CSK screw | Bare `UM980` (`20.0 x 31.0 mm` pitch) through `Mid_Electronics_Box` floor + `1.50 mm` standoffs |
| 1 | `M2 x 6 mm` flat-head CSK screw (or knurled thumbscrew) | Bottom slide-out `Battery_Door_Bottom` into `Battery_Ring` horizontal `M2` Ruthex insert |
| 1 | `Ruthex M2` heat-set insert (`Dia 3.2 x 5.0` bore) | `Battery_Ring` right-front anchor block (`X = +22.20, Z = -31.25`, along `+Y`) |
| 1 | `Ruthex 1/4"-20` heat-set insert (`Dia 8.0 x 13.7` pocket) | Optional for `Battery_Back_Cover_Pole` (`5B`) + `Dia 4.0 x 6.0 mm` anti-rotation dowel bore |
| 2 | `Ruthex M2` heat-set inserts + `2 x M2 x 6 mm` CSK | Optional for `Battery_Back_Cover_Clip` (`5C`) attaching `Belt_Clip_Arm` (`24.0 mm` pitch) |

---

## 6. Support-Free PETG Print Settings, Assembly & Field Battery Swap

* **Print Settings:** PETG, `0.20 mm` layers, `3` perimeters, `25%` gyroid infill, **supports OFF** (`0` overhangs `> 45 deg` on all `10` parts). Heat-set tip `~245 deg C`.
* **Assembly Order:**
  1. Heat-set `1 x M2` Ruthex insert horizontally into `Battery_Ring`'s bottom-right anchor block (plus `1/4"-20` or `2 x M2` inserts into your chosen rear cover).
  2. Drop `Side_Actuators` (`RESET`, `BOOT`, `SW1` shuttle) into `Waveshare_Support_Frame` right wall.
  3. Slip `Top_Dress_Cover` up from behind over the `2.8B` PCBA until it stops beneath the glass overhang (`0.45 mm` gap), then seat both onto `Waveshare_Support_Frame` (the vertical `SW1` cap tab closes the `SW1` U-notch cleanly).
  4. Mount bare `UM980` (`4 x M2 x 6 mm` CSK, `USB-C` centered at `X = 0.00`), `TPS63020` (`4V2` bridge, `PS -> GND`), `CR2032` (upper-left), and top-center `SMA-F` (D-flat at bottom `-Z`) into `Mid_Electronics_Box`. Direct-solder `UM980` `TXD/RXD/VCC/GND` wires (`5` plug-in wires on `2.8B J7`) and route `75 mm` `IPEX`-to-`SMA` coax straight up the center channel.
  5. Route the `3000 mAh` LiPo `MX1.25-2P` pigtail down through the bottom-left `BAT_SLOT` (`-15.10, 9.50`) into the wire bay right behind `Battery_Door_Bottom`.
  6. Seat `Mid_Electronics_Box` + `Battery_Ring` + chosen `Battery_Back_Cover` and tighten all **`4 x M2 x 30 mm`** corner screws.
  7. Slide the `3000 mAh` LiPo into the bottom (`-Y`) tunnel, plug in the `MX1.25-2P` lead (with optional quick-swap inline `MX1.25` pigtail tucked in the wire bay), hook `Battery_Door_Bottom`'s left L-hook inside the catch pocket, swing closed flush, and tighten the single `M2 x 6 mm` door screw.
* **Field Battery Swap:** Remove the single `M2 x 6 mm` screw on `Battery_Door_Bottom`, unhook left edge, slide LiPo out `-Y`, unplug/swap, and close -- **`1/4"-20` pole mount and `4` main screws stay untouched.**

---

## 7. Verification & Regeneration

```powershell
# 1. Regenerate STEP/STL/DXF and run manifold + 0.0000 mm^3 collision audits
python docs\mechanical\cad\generate_mini_enclosure.py

# 2. Re-render all 6 OpenSCAD Manifold preview PNGs (--hardwarnings --render)
python docs\mechanical\cad\render_mini_previews.py

# 3. Standalone OpenSCAD Manifold STL checks
$osc = "C:\Program Files\OpenSCAD (Nightly)\openscad.com"
foreach ($p in @("dress_cover_print","support_frame_print","mid_box_print","bat_ring_print","bat_door_print")) {
    & $osc --backend=Manifold --hardwarnings -D "PART=\`"$p\`"" -o "$env:TEMP\$p.stl" docs\mechanical\cad\rtk_rover_mini_enclosure.scad
}
```

**Latest Audit (`CAD v2.1.0`):**
* All `10` parts passed single-solid manifold checks (`Side_Actuators` = `3` solids) and exact outer envelope checks.
* **`40 / 40`** pairwise boolean intersection checks (including real `REF_UM980_Bare_w-HeatSink.step`, `REF_GPS_Helix_Antenna.step`, `REF-coin-cell.step`, and `REF-sma-female-gnss-connector.step`) reported **`0.0000 mm^3` overlap**.
* `bat_ring_print` and `bat_door_print` OpenSCAD Manifold `--hardwarnings` STL checks and all `6` `--render` preview PNGs passed with **`Status: NoError`** and zero warnings.

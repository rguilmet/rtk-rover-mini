# RTK_Rover_Mini Parametric Enclosure CAD (`CAD v1.2.0`)

**CAD Version:** `v1.2.0`  
**Date:** December 28, 2026  
**Architecture:** **6-Piece Modular Support-Free Enclosure** (`Top_Dress_Cover` + `Waveshare_Support_Frame` + `Mid_Electronics_Box` + `Battery_Ring` + interchangeable `Battery_Back_Cover` + `Side_Actuators`)  
**Outer Envelope (Flat Cover):** `60.0 x 84.0 x 39.5 mm` (`R4.5 mm` corners, `2.5 mm` perimeter walls)  
**Material / Process:** 100% Support-free FDM PETG (`0.4 mm` nozzle, `0.20 mm` layers, **supports OFF**)  
**Licensing:** Creative Commons Attribution 4.0 International (`CC-BY-4.0`)

---

## 1. Preview Renders (OpenSCAD Manifold `--render`)

![Exploded 6-Piece Assembly](previews/cad_preview_exploded.png)  
*Figure 1: Exploded 6-piece stacked assembly (`Top_Dress_Cover` + `Waveshare_Support_Frame` + `Side_Actuators` + `Mid_Electronics_Box` + `Battery_Ring` + interchangeable `Battery_Back_Cover_Pole`).*

![Open Bench View](previews/cad_preview_bench_open.png)  
*Figure 2: Open bench view showing `Mid_Electronics_Box` (`UM980` Right, `TPS63020` + `CR2032` Left, top-center `SMA-F` D-flat bulkhead), `Waveshare_Support_Frame` (all 4 corner ledges flat on bed, brass-post collars, `BR` CSK), and `Top_Dress_Cover` (face-down zero-pressure corbelled bezel).*

![Assembled Front-Right View](previews/cad_preview_front_right.png)  
*Figure 3: Assembled front-right view (`Flat` cover) showing flush `2.8B` glass, `Top_Dress_Cover` / `Waveshare_Support_Frame` telescoping seam, `UM980` flush bottom face, centered `2.8B USB-C`, captive `SW1` slide shuttle, `MicroSD` thumb scoop, and `BOOT` / `RESET` plungers w/ `+Z` upward teardrop gables.*

![Interchangeable Rear Covers](previews/cad_preview_rear_covers.png)  
*Figure 4: Rear cover variants sharing the symmetric `40.9 x 59.7 mm` `4 x M2` CSK grid: `Flat` (`+0.0 mm`), `Pole` (`1/4"-20` Ruthex + `Dia 4.0` anti-rotation dowel bore), and `Clip` (`2 x M2` Ruthex spine + separate spring `Belt_Clip_Arm`).*

![Support-Free PETG Print Plates](previews/cad_preview_print_plates.png)  
*Figure 5: All `9` print-ready `_print.stl` meshes oriented flat on `Z = 0.00 mm` for 100% support-free PETG printing (`Top_Dress_Cover` face-down; `Waveshare_Support_Frame` back-down w/ corner ledges flat on bed; `Belt_Clip_Arm` flat on its side for continuous layer-line spring strength).*

---

## 2. Why `Waveshare_Top_Box` Was Split (`CAD v1.1.0`)

In `CAD v1.0.0`, the single `Waveshare_Top_Box` printed face-down (`Z = 0.00`), leaving the `4` corner standoff ledges (`Z = -11.27 .. -13.00`) overhanging mid-air above the cavity. Splitting at **`Z = -5.40 mm`** eliminates every unsupported overhang across the entire enclosure:

* **`Top_Dress_Cover` (`Z = 0.00 .. -5.40 mm`, cap tab to `-7.00 mm`, prints FACE-DOWN):** Flush outer bezel, `0.45 mm` air gap below glass, `45-deg` corbelled zero-pressure lip (`50.10 x 68.50 mm` -> larger than `47.90 x 66.70` PCBA, smaller than `52.90 x 71.30` glass so it captures cleanly beneath the glass with zero adhesive pressure and zero extra screws), `1.30 mm` outer alignment skirt, open-bottom `MicroSD` U-notch + fingernail scoop, and vertical drop-in `SW1` cap tab (`Y = 16.70..24.30`, `Z = -4.25..-7.00`, closing the `SW1` slot with zero bridging).
* **`Waveshare_Support_Frame` (`Z = -5.40 .. -13.00 mm` + lip to `-4.45 mm`, prints BACK-DOWN):** All `4` corner standoff ledges and `BR` CSK sit **dead flat on the build plate**, brass-post collars rise upward, `RESET`/`BOOT` are **pure round `Dia 4.00 mm` bores** (no teardrops), and `SW1`, `2.8B USB-C`, and `MicroSD` bottom skim are **open-top U-notches** (zero bridging/supports).

---

## 3. Coordinate Frame & Scripts

* **Frame:** Millimeters (`mm`), right-handed **Z-up** looking at front screen glass in portrait (`USB-C` down):
  * `X`: centered `[-30.00, +30.00]` (`+X` right, `-X` left)
  * `Y`: bottom-to-top `[0.00, 84.00]` (`+Y` top RF crown, `Y = 0.00` flush `UM980 USB-C` wall)
  * `Z`: `Z = 0.00 mm` at front display glass face, `-Z` backward into chassis (`Z = -39.50 mm` rear of flat cover)
* **Source Scripts (Single Source of Truth):**
  * [`mini_specs.py`](mini_specs.py) (`v1.2.0`): Parametric datums, caliper measurements, tolerances, split/lip + `SW1` cap tab specs, CR2032 boot orientation, Ruthex pocket specs.
  * [`generate_mini_enclosure.py`](generate_mini_enclosure.py) (`v1.2.0`): CadQuery `2.8.0` B-Rep generator, automated manifold & `0.0000 mm^3` boolean collision auditor (using real `REF-coin-cell.stp` and `REF-sma-female-gnss-connector.stp`), STEP AP214 / STL / R2010 DXF exporter.
  * [`rtk_rover_mini_enclosure.scad`](rtk_rover_mini_enclosure.scad) (`v1.2.0`): OpenSCAD Manifold parametric mirror (`PART`, `COVER_OPT`, `SHOW_HARDWARE`, `EXPLODE_MM`).
  * [`render_mini_previews.py`](render_mini_previews.py) (`v1.2.0`): Automated OpenSCAD Manifold `--hardwarnings --render` preview generator.
* **Read-Only Hardware Reference STEP Models (`step/REF-*.stp`):**
  * `step/REF-coin-cell.stp`: Wrapped `CR2032` RTC coin cell (`Dia 21.50 x 4.00 mm` + `11.50 mm` shrink-boot wire tail; rotated `15 deg` exiting the `285 deg` / `13.0 mm` C-clip gap).
  * `step/REF-sma-female-gnss-connector.stp`: `SMA-F` bulkhead connector (`9.50 x 9.50 x 23.00 mm`, renamed from `RTK_Rover`'s `REF-sma-female-lora-connector.stp`; pure round `Dia 6.60 mm` bore w/ **bottom `-Z` anti-rotation D-flat**, no teardrop).

---

## 4. Part Summary, Volumes & Print Orientations

Values below are measured directly from CadQuery `2.8.0` B-Rep solids (`100%` solid PETG estimate at `1.27 g/cm^3`; actual printed mass is lower with `25%` gyroid infill):

| Piece | Part Name | STEP / Print STL | Solids | Vol (`cm^3`) | Est. Solid Mass (`g`) | Print Bed Orientation |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| 1A | `Top_Dress_Cover` | `step/Top_Dress_Cover.step` / `stl/top_dress_cover_print.stl` | 1 | `5.90` | `7.5` | **Face-down** (`Z = 0.00` on bed, `-Z` UP) |
| 1B | `Waveshare_Support_Frame` | `step/Waveshare_Support_Frame.step` / `stl/waveshare_support_frame_print.stl` | 1 | `5.82` | `7.4` | **Back-down** (`Z = -13.00` on bed, `+Z` UP) |
| 2 | `Mid_Electronics_Box` | `step/Mid_Electronics_Box.step` / `stl/mid_electronics_box_print.stl` | 1 | `19.41` | `24.7` | **Back-down** (`Z = -25.50` on bed, `+Z` UP) |
| 3 | `Battery_Ring` | `step/Battery_Ring.step` / `stl/battery_ring_print.stl` | 1 | `11.60` | `14.7` | **Back-down** (`Z = -37.00` on bed, `+Z` UP) |
| 4A | `Battery_Back_Cover_Flat` | `step/Battery_Back_Cover_Flat.step` / `stl/battery_cover_flat_print.stl` | 1 | `12.47` | `15.8` | **Back-down** (`Z = -39.50` on bed, `+Z` UP) |
| 4B | `Battery_Back_Cover_Pole` | `step/Battery_Back_Cover_Pole.step` / `stl/battery_cover_pole_print.stl` | 1 | `17.59` | `22.3` | **Face-down** (`Z = -37.00` on bed, `-Z` UP) |
| 4C | `Battery_Back_Cover_Clip` | `step/Battery_Back_Cover_Clip.step` / `stl/battery_cover_clip_print.stl` | 1 | `14.25` | `18.1` | **Face-down** (`Z = -37.00` on bed, `-Z` UP) |
| 4C | `Belt_Clip_Arm` | `step/Belt_Clip_Arm.step` / `stl/belt_clip_arm_print.stl` | 1 | `3.65` | `4.6` | **Side-down (`YZ`)** (continuous spring layers) |
| 5 | `Side_Actuators` | `step/Side_Actuators.step` / `stl/side_actuators_print.stl` | 3 | `0.23` | `0.3` | **Flat** (upright plungers + shuttle) |

**Full Solid Edge B-Rep Assemblies:**
* `step/RTK_Rover_Mini_Assembly_Flat.step`
* `step/RTK_Rover_Mini_Assembly_Pole.step`
* `step/RTK_Rover_Mini_Assembly_Clip.step`

**2D Interface Drawing (AutoCAD LT 2010 `R2010` / `AC1024`):**
* `dxf/RTK_Rover_Mini_Interfaces_2D.dxf` (layers: `CASE_OUTLINE`, `WAVESHARE_28B`, `MID_ELECTRONICS`, `BATTERY_BAY`, `FASTENERS_M2`, `CROWN_SMA`, `RIGHT_WALL_IO`, `REAR_COVERS`)

---

## 5. Fastener & Heat-Set Insert BOM

| Qty | Item | Location / Purpose |
| :---: | :--- | :--- |
| 3 | `M2 x 30 mm` flat-head CSK screw | `TL`, `TR`, `BL` stack screws (`Cover` -> `Ring` -> `Mid` -> `Support_Frame` -> `2.8B` brass standoffs) |
| 1 | `M2 x 5 mm` flat-head CSK screw | `BR` inner screw upward through `Waveshare_Support_Frame` ledge into `2.8B` `BR` brass post (flush over `UM980`) |
| 1 | `M2 x 5 mm` flat-head CSK screw | `BR` screw downward through `Mid_Electronics_Box` floor (flush under `UM980`) into top `Battery_Ring` `BR` `M2` Ruthex insert |
| 1 | `M2 x 6 mm` flat-head CSK screw | `BR` rear cover screw into bottom `Battery_Ring` `BR` `M2` Ruthex insert |
| 4 | `M2 x 5 mm` (or `M2 x 6 mm`) CSK screw | `MJRTK-UM980` heatsink case to `Mid_Electronics_Box` floor *(verify `UM_HOLE_DX/DY` `22.0 x 42.0` on calipers when 2nd `UM980` arrives)* |
| 2 | `Ruthex M2` heat-set insert (`Dia 3.20` full-height bore) | `Battery_Ring` `BR` corner post -- **1 top (`Z = -25.50`) + 1 bottom (`Z = -37.00`)**, `3.50 mm` gap between `4.0 mm` inserts |
| 1 | `Ruthex 1/4"-20` heat-set insert (`Dia 8.0 x 13.7` pocket) | Optional for `Battery_Back_Cover_Pole` (`4B`) + `Dia 4.0 x 6.0 mm` anti-rotation dowel bore |
| 2 | `Ruthex M2` heat-set inserts + `2 x M2 x 6 mm` CSK | Optional for `Battery_Back_Cover_Clip` (`4C`) attaching `Belt_Clip_Arm` (`24.0 mm` pitch) |

> **Why `M2` Ruthex (not `M3`)?** The `3000 mAh` LiPo bay (`X = +/-18.20`) leaves only a `6.00 mm` boss OD at the `40.9 x 59.7 mm` `2.8B` corner-post grid (`1.40 mm` radial wall around `Dia 3.20` `M2`, meeting the `1.30 mm` Ruthex min). `M3` inserts (`Dia 4.0`, min boss `OD 7.2..7.8 mm`, `5.7 mm` length) would collide with the battery bay and exceed the `11.50 mm` ring height when installed top-and-bottom. Using `M2` keeps 100% of enclosure fasteners uniform.

---

## 6. Support-Free PETG Print Settings & Assembly Order

### Recommended Print Settings
* **Filament:** PETG (dark matte or charcoal for low glare; bright accent color for `Side_Actuators`).
* **Layer Height:** `0.20 mm` | **Perimeters:** `3` (`1.2 mm` wall shells) | **Infill:** `25%` gyroid | **Supports:** **OFF** (zero overhangs `> 45 deg` on all `9` printed parts).
* **Heat-Set Tip Temp:** `~245 deg C` for PETG (press flush, never over-sink `M2` insert in `BR` corner).

### Assembly Order
1. Heat-set **`2 x M2` Ruthex inserts** into `Battery_Ring` `BR` corner (one flush from the top `Z = -25.50`, one flush from the bottom `Z = -37.00`; plus `1/4"-20` or `2 x M2` inserts into your chosen cover variant).
2. Drop `RESET` plunger, `BOOT` plunger, and `SW1` slide shuttle (`Side_Actuators`) from inside into `Waveshare_Support_Frame` right wall.
3. **Slip `Top_Dress_Cover` up from the rear over the `2.8B` PCBA** (the `50.10 x 68.50 mm` opening passes cleanly over the `47.90 x 66.70 mm` PCBA and stops under the `52.90 x 71.30 mm` glass overhang with a `0.45 mm` air gap). Seat the `2.8B` + `Top_Dress_Cover` pair onto `Waveshare_Support_Frame` (`Top_Dress_Cover`'s skirt telescopes smoothly over the upward inner lip and its vertical `SW1` cap tab closes the `SW1` U-notch cleanly, keeping the shuttle captive). Install `1 x M2 x 5 mm` flat-head CSK upward into the `BR` brass post.
4. Before installing the `UM980`, secure `Mid_Electronics_Box` to `Battery_Ring` at **`BR` using `1 x M2 x 5 mm` flat-head CSK downward** through the `Mid_Electronics_Box` floor (sits flush beneath the `UM980`) into the top `BR` `M2` Ruthex insert.
5. Mount `MJRTK-UM980` (`4 x M2` floor CSK, `USB-C` flush at `Y = 0.0`), `TPS63020` (`4V2` bridge set, `PS -> GND`), `CR2032` wrapped cell, and top-center `SMA-F` bulkhead (D-flat aligned at bottom `-Z`) into `Mid_Electronics_Box`. Route `75 mm` `IPEX`-to-`SMA` coax straight up the center channel.
6. Plug `J7` (5 wires), `J9` (`CR2032`), and route `3000 mAh` LiPo lead down through `BAT_SLOT` (`J2 MX1.25-2P` plugged directly into `2.8B` -- no external power switch).
7. Seat `Mid_Electronics_Box` + `Battery_Ring` onto `Waveshare_Support_Frame` alignment tabs, add the `3000 mAh` LiPo (`+0.5 mm` EVA foam pad), choose `Battery_Back_Cover` (`Flat` / `Pole` / `Clip`), and tighten `3 x M2 x 30 mm` (`TL/TR/BL`) + `1 x M2 x 6 mm` (`BR` bottom insert).

---

## 7. Verification & Regeneration

```powershell
# 1. Regenerate STEP/STL/DXF and run manifold + 0.0000 mm^3 collision audits
python docs\mechanical\cad\generate_mini_enclosure.py

# 2. Re-render all 5 OpenSCAD Manifold preview PNGs (--hardwarnings --render)
python docs\mechanical\cad\render_mini_previews.py

# 3. Standalone OpenSCAD Manifold STL checks
$osc = "C:\Program Files\OpenSCAD (Nightly)\openscad.com"
& $osc --backend=Manifold --hardwarnings -D 'PART=\"dress_cover_print\"' -o "$env:TEMP\dress_check.stl" docs\mechanical\cad\rtk_rover_mini_enclosure.scad
& $osc --backend=Manifold --hardwarnings -D 'PART=\"support_frame_print\"' -o "$env:TEMP\support_check.stl" docs\mechanical\cad\rtk_rover_mini_enclosure.scad
```

**Latest Audit (`CAD v1.2.0`):**
* All `9` parts passed single-solid manifold checks (`Side_Actuators` = `3` solids) and exact outer envelope checks.
* **`34 / 34`** pairwise boolean intersection checks (`printed vs printed`, `printed vs real REF-coin-cell.stp / REF-sma-female-gnss-connector.stp / parametric REF_*`, `REF vs REF`) reported **`0.0000 mm^3` overlap**.
* All `5` OpenSCAD Manifold `--hardwarnings --render` previews and `dress_cover_print`, `support_frame_print`, `mid_box_print`, and `bat_ring_print` STL checks passed with **`Status: NoError`** and zero warnings.

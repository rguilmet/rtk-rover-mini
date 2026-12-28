# RTK_Rover_Mini Parametric Enclosure CAD (`CAD v1.0.0`)

**CAD Version:** `v1.0.0`  
**Date:** December 28, 2026  
**Outer Envelope (Flat Cover):** `60.0 x 84.0 x 39.5 mm` (`R4.5 mm` corners, `2.5 mm` perimeter walls)  
**Material / Process:** Support-free FDM PETG (`0.4 mm` nozzle, `0.20 mm` layers, **supports OFF**)  
**Licensing:** Creative Commons Attribution 4.0 International (`CC-BY-4.0`)

---

## 1. Preview Renders (OpenSCAD Manifold `--render`)

![Exploded 5-Piece Assembly](previews/cad_preview_exploded.png)  
*Figure 1: Exploded 5-piece stacked assembly (`Waveshare_Top_Box` + `Side_Actuators` + `Mid_Electronics_Box` + `Battery_Ring` + interchangeable `Battery_Back_Cover_Pole`).*

![Open Bench View](previews/cad_preview_bench_open.png)  
*Figure 2: Open bench view showing `Mid_Electronics_Box` (`UM980` Right, `TPS63020` + `CR2032` Left, top-center `SMA-F` D-flat bulkhead) next to `Waveshare_Top_Box` (zero-pressure corbelled under-screen lip, NO full floor, brass-post capture collars, `BR` flat-head CSK).*

![Assembled Front-Right View](previews/cad_preview_front_right.png)  
*Figure 3: Assembled front-right view (`Flat` cover) showing flush `2.8B` glass, `UM980` flush bottom face, centered `2.8B USB-C`, captive `SW1` slide shuttle, `MicroSD` thumb scoop, and `BOOT` / `RESET` plungers.*

![Interchangeable Rear Covers](previews/cad_preview_rear_covers.png)  
*Figure 4: Rear cover variants sharing the symmetric `40.9 x 59.7 mm` `4 x M2` CSK grid: `Flat` (`+0.0 mm`), `Pole` (`1/4"-20` Ruthex + `Dia 4.0` anti-rotation dowel bore), and `Clip` (`2 x M2` Ruthex spine + separate spring `Belt_Clip_Arm`).*

![Support-Free PETG Print Plates](previews/cad_preview_print_plates.png)  
*Figure 5: All 8 print-ready `_print.stl` meshes oriented flat on `Z = 0.00 mm` for 100% support-free PETG printing (`Belt_Clip_Arm` laid flat on its side for continuous layer-line spring strength).*

---

## 2. Coordinate Frame & Scripts

* **Frame:** Millimeters (`mm`), right-handed **Z-up** looking at front screen glass in portrait (`USB-C` down):
  * `X`: centered `[-30.00, +30.00]` (`+X` right, `-X` left)
  * `Y`: bottom-to-top `[0.00, 84.00]` (`+Y` top RF crown, `Y = 0.00` flush `UM980 USB-C` wall)
  * `Z`: `Z = 0.00 mm` at front display glass face, `-Z` backward into chassis (`Z = -39.50 mm` rear of flat cover)
* **Source Scripts (Single Source of Truth):**
  * [`mini_specs.py`](mini_specs.py) (`v1.0.0`): Parametric datums, caliper measurements, tolerances, Ruthex pocket specs.
  * [`generate_mini_enclosure.py`](generate_mini_enclosure.py) (`v1.0.0`): CadQuery `2.8.0` B-Rep generator, automated manifold & `0.0000 mm^3` boolean collision auditor, STEP AP214 / STL / R2010 DXF exporter.
  * [`rtk_rover_mini_enclosure.scad`](rtk_rover_mini_enclosure.scad) (`v1.0.0`): OpenSCAD Manifold parametric mirror (`PART`, `COVER_OPT`, `SHOW_HARDWARE`, `EXPLODE_MM`).
  * [`render_mini_previews.py`](render_mini_previews.py) (`v1.0.0`): Automated OpenSCAD Manifold `--hardwarnings --render` preview generator.

---

## 3. Part Summary, Volumes & Print Orientations

Values below are measured directly from CadQuery `2.8.0` B-Rep solids (`100%` solid PETG estimate at `1.27 g/cm^3`; actual printed mass is lower with `25%` gyroid infill):

| Piece | Part Name | STEP / Print STL | Solids | Vol (`cm^3`) | Est. Solid Mass (`g`) | Print Bed Orientation |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| 1 | `Waveshare_Top_Box` | `step/Waveshare_Top_Box.step` / `stl/waveshare_top_box_print.stl` | 1 | `11.84` | `15.0` | **Face-down** (`Z = 0.00` on bed, `-Z` UP) |
| 2 | `Mid_Electronics_Box` | `step/Mid_Electronics_Box.step` / `stl/mid_electronics_box_print.stl` | 1 | `19.44` | `24.7` | **Back-down** (`Z = -25.50` on bed, `+Z` UP) |
| 3 | `Battery_Ring` | `step/Battery_Ring.step` / `stl/battery_ring_print.stl` | 1 | `11.66` | `14.8` | **Back-down** (`Z = -37.00` on bed, `+Z` UP) |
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

## 4. Fastener & Heat-Set Insert BOM

| Qty | Item | Location / Purpose |
| :---: | :--- | :--- |
| 3 | `M2 x 30 mm` flat-head CSK screw | `TL`, `TR`, `BL` stack screws (`Cover` -> `Ring` -> `Mid` -> `2.8B` brass standoffs) |
| 1 | `M2 x 5 mm` flat-head CSK screw | `BR` inner screw upward through `Waveshare_Top_Box` ledge into `2.8B` `BR` brass post (flush over `UM980`) |
| 1 | `M2 x 6 mm` flat-head CSK screw | `BR` rear cover screw into `Battery_Ring` `BR` Ruthex insert |
| 4 | `M2 x 5 mm` (or `M2 x 6 mm`) CSK screw | `MJRTK-UM980` heatsink case to `Mid_Electronics_Box` floor *(verify `UM_HOLE_DX/DY` `22.0 x 42.0` on calipers when 2nd `UM980` arrives)* |
| 1 | `Ruthex M2` heat-set insert (`Dia 3.2 x 5.0` pocket) | `Battery_Ring` `BR` corner post (open to rear `-Z`) |
| 1 | `Ruthex 1/4"-20` heat-set insert (`Dia 8.0 x 13.7` pocket) | Optional for `Battery_Back_Cover_Pole` (`4B`) + `Dia 4.0 x 6.0 mm` anti-rotation dowel bore |
| 2 | `Ruthex M2` heat-set inserts + `2 x M2 x 6 mm` CSK | Optional for `Battery_Back_Cover_Clip` (`4C`) attaching `Belt_Clip_Arm` (`24.0 mm` pitch) |

---

## 5. Support-Free PETG Print Settings & Assembly Order

### Recommended Print Settings
* **Filament:** PETG (dark matte or charcoal for low glare; bright accent color for `Side_Actuators`).
* **Layer Height:** `0.20 mm` | **Perimeters:** `3` (`1.2 mm` wall shells) | **Infill:** `25%` gyroid | **Supports:** **OFF** (all horizontal holes use 45-deg teardrop gables or bevels matched to each part's build-plate polarity; screen bezel lip uses a 45-deg corbel).
* **Heat-Set Tip Temp:** `~245 deg C` for PETG (press flush, never over-sink `M2` insert in `BR` corner).

### Assembly Order
1. Heat-set `M2` Ruthex insert into `Battery_Ring` `BR` corner (plus `1/4"-20` or `2 x M2` inserts into your chosen cover variant).
2. Drop `RESET` plunger, `BOOT` plunger, and `SW1` slide shuttle (`Side_Actuators`) from inside into `Waveshare_Top_Box` right wall.
3. Gently drop `Waveshare 2.8B` into `Waveshare_Top_Box` (`0.45 mm` air gap sits beneath the glass overhang; zero pressure on screen adhesive). Install `1 x M2 x 5 mm` flat-head CSK upward into the `BR` brass post.
4. Mount `MJRTK-UM980` (`4 x M2` floor CSK, `USB-C` flush at `Y = 0.0`), `TPS63020` (`4V2` bridge set, `PS -> GND`), `CR2032` wrapped cell, and top-center `SMA-F` bulkhead (D-flat aligned `+Z`) into `Mid_Electronics_Box`. Route `75 mm` `IPEX`-to-`SMA` coax straight up the center channel.
5. Plug `J7` (5 wires), `J9` (`CR2032`), and route `3000 mAh` LiPo lead down through `BAT_SLOT` (`J2 MX1.25-2P` plugged directly into `2.8B` -- no external power switch).
6. Seat `Mid_Electronics_Box` onto `Waveshare_Top_Box` alignment tabs, add `Battery_Ring` + `3000 mAh` LiPo (`+0.5 mm` EVA foam pad), choose `Battery_Back_Cover` (`Flat` / `Pole` / `Clip`), and tighten `3 x M2 x 30 mm` (`TL/TR/BL`) + `1 x M2 x 6 mm` (`BR`).

---

## 6. Verification & Regeneration

```powershell
# 1. Regenerate STEP/STL/DXF and run manifold + 0.0000 mm^3 collision audits
python docs\mechanical\cad\generate_mini_enclosure.py

# 2. Re-render all 5 OpenSCAD Manifold preview PNGs (--hardwarnings --render)
python docs\mechanical\cad\render_mini_previews.py

# 3. Standalone OpenSCAD Manifold STL check
& "C:\Program Files\OpenSCAD (Nightly)\openscad.com" --backend=Manifold --hardwarnings -D 'PART=\"top_box_print\"' -o "$env:TEMP\mini_check.stl" docs\mechanical\cad\rtk_rover_mini_enclosure.scad
```

**Latest Audit (`CAD v1.0.0`):**
* All `8` parts passed single-solid manifold checks (`Side_Actuators` = `3` solids) and exact outer envelope checks.
* **`30 / 30`** pairwise boolean intersection checks (`printed vs printed`, `printed vs REF_*`, `REF vs REF`) reported **`0.0000 mm^3` overlap**.
* All `5` OpenSCAD Manifold `--hardwarnings --render` previews generated with **zero warnings** and visually verified.

# Changelog

All notable changes to `RTK_Rover_Mini` are documented in this file.

## [v0.5.1] - 2027-01-02
### Changed & Added
- **`Battery_Ring` Interior Side Guide Walls & Partial-Height `Battery_Door_Bottom` Retention Shelf (`[docs/mechanical/cad v2.1.0]`):**
  - Added continuous `1.60 mm` interior side guide walls (`|X| = 18.20..19.80 mm`, full `11.50 mm` height) and mid-span lateral stiffening ribs (`Y = 40.50 mm`) inside `Battery_Ring` (`10.43 -> 12.72 cm^3`, `16.2 g` solid PETG) so the `3000 mAh` LiPo cannot twist or bind during bottom slide-out swaps.
  - Added a `24.00 mm` wide partial-height retention shelf (`X = -10.00..+14.00`, `Y = 2.40..14.80`, `Z = -36.80..-33.20`, `3.60 mm` tall, flat on the upright print bed) on `Battery_Door_Bottom` (`1.64 -> 2.35 cm^3`, `3.0 g` solid PETG) replacing the old center boss with a compact right-side guide tab (`X = +16.20..+18.00`). Leaves **`7.70 mm` vertical headroom** and the full-height left corner (`X = -18.20..-10.00`) open beneath `BAT_SLOT` for the Waveshare battery extension cable and mated inline connector.
  - Shifted `battery_door_bottom` print-plate position to `Y = -20` in `rtk_rover_mini_enclosure.scad` (`v2.1.0`) for clean clearance from `Battery_Ring` and `Belt_Clip_Arm`.
  - Verified `10/10` single-solid checks (`Side_Actuators` = `3`), **`40 / 40`** pairwise boolean checks at **`0.0000 mm^3` overlap**, `bat_ring_print` and `bat_door_print` OpenSCAD Manifold `--hardwarnings` (`Status: NoError`), and visually inspected updated `bottom_door`, `exploded`, and `print_plates` `--render` preview PNGs.

## [v0.5.0] - 2027-01-02
### Changed & Added
- **Bare-`UM980` 4-Through-Hole Redesign, Aligned Dual `USB-C`, & Option A Bottom Slide-Out Battery Door (`[docs/mechanical/cad v2.0.0]`):**
  - Renamed `REF-coin-cell.stp` and `REF-sma-female-gnss-connector.stp` to `.step` for naming consistency; integrated newly added `REF_UM980_Bare_w-HeatSink.step` (`25.40 x 37.90 x 12.00 mm`) and `REF_GPS_Helix_Antenna.step` (`Dia 28.00 x 59.50 mm`) into CadQuery collision checks and Solid Edge assemblies.
  - Centered bare `UM980` (`X = 0.00`, `4 x 1.50 mm` floor standoffs at exact `20.0 x 31.0 mm` pitch, direct-soldered wires) and shifted `Waveshare 2.8B` (`WS_CY = 40.50`) so both `USB-C` ports stack symmetrically in the same bottom access plane (`X = 0.00`, `9.30 mm` vertical pitch).
  - Freed **all `4` corner `M2` through-posts (`TL, TR, BL, BR`)** -- eliminated hidden `BR` CSK screws and dual `BR` Ruthex inserts; `4 x M2 x 30 mm` screws clamp the full stack cleanly.
  - Repacked `Mid_Electronics_Box`: `CR2032` upper-left (`-15.20, 53.50`, `-15 deg`, `255 deg` / `13.0 mm` C-clip gap), `TPS63020` landscape upper-right (`+13.50, 54.50`), and vertical `BAT_SLOT` (`-15.10, 9.50`) in the open bottom-left bay.
  - Added **Option A `Battery_Door_Bottom`** (upright support-free print, integral left L-hook, center guide boss, single right horizontal `M2` Ruthex insert at `X = +22.20, Z = -31.25`) paired with a full-length `36.40 mm` slide-out tunnel in `Battery_Ring` for field battery replacement without removing the rear `1/4"-20` pole mount.
  - Verified `10/10` single-solid checks (`Side_Actuators` = `3`), **`40 / 40`** pairwise boolean checks at **`0.0000 mm^3` overlap**, `5` OpenSCAD Manifold STL checks (`Status: NoError`), and `6` visually inspected `--render` previews (incl. new `cad_preview_bottom_door.png`).

## [v0.4.0] - 2026-12-28
### Changed
- **Round Button Holes, Support-Free `SW1` Cap Tab, Bottom-D `SMA-F`, and Dual-Insert `BR` `M2` Joint (`[docs/mechanical/cad v1.2.0]`):**
  - Replaced `Waveshare_Support_Frame` `RESET`/`BOOT` teardrop cutouts with pure round `Dia 4.00 mm` bores.
  - Replaced the bridged `SW1` slot with an open-top U-notch on `Waveshare_Support_Frame` (omitting upward lip across `Y = 16.00..25.00`) closed seamlessly from above by a vertical drop-in cap tab on `Top_Dress_Cover` (`Y = 16.70..24.30`, `Z = -4.25..-7.00`, zero bridges/supports, keeps `SW1` shuttle captive).
  - Flipped `Mid_Electronics_Box` `SMA-F` bulkhead anti-rotation D-flat to the **bottom (`-Z_asm`)** (pure round bore, no teardrop) and removed `180 deg` Y-rotation on real `REF-sma-female-gnss-connector.stp`.
  - Added a flush upward-countersunk `M2` CSK hole at `BR (+20.45, 12.80)` in `Mid_Electronics_Box` floor (under `UM980`) and converted `Battery_Ring` `BR` corner post to a full-height `Dia 3.20 mm` `M2` Ruthex through-bore accepting **`2 x M2` Ruthex inserts** (top & bottom).
  - Verified `9/9` single-solid checks, `34 / 34` boolean checks at `0.0000 mm^3`, and OpenSCAD `Status: NoError` on all 4 modified print STLs and 5 preview renders.

## [v0.3.1] - 2026-12-28
### Changed & Added
- **Imported Real Reference STEP Models & Aligned `CR2032` Cradle (`[docs/mechanical/cad v1.1.1]`):**
  - Added read-only `docs/mechanical/cad/step/REF-coin-cell.stp` and `docs/mechanical/cad/step/REF-sma-female-gnss-connector.stp` (copied from `RTK_Rover`; SMA model renamed for GNSS/`UM980`).
  - Wired both real `REF-*.stp` models into `generate_mini_enclosure.py` for collision checks and Solid Edge assemblies (`180 deg` Y-rotation aligns `SMA-F` D-flat with `+Z`).
  - Shifted `CR2032` C-clip cradle (`RTC_CX = -14.20`, `RTC_CY = 28.00`) and rotated/widened its open wire-exit gap (`285 deg`, `13.00 mm`) to match the real `11.50 mm` shrink-boot tail at `15 deg` (`Mid_Electronics_Box` vol `19.43 cm^3`, `34 / 34` boolean checks at `0.0000 mm^3`).
  - Mirrored the C-clip & shrink-boot tail preview geometry in `rtk_rover_mini_enclosure.scad` (`v1.1.1`) and re-rendered affected previews (`mid_box_print` `Status: NoError`).

## [v0.3.0] - 2026-12-28
### Changed
- **Split `Waveshare_Top_Box` for 100% Support-Free Printing (`[docs/mechanical/cad v1.1.0]`):**
  - Replaced single `Waveshare_Top_Box` with two support-free parts joining at `Z = -5.40 mm` via a captive `1.30 mm` outer skirt / `1.00 mm` upward inner lip (`0.20 mm` radial clearance):
    - `Top_Dress_Cover` (`Z = 0.00..-5.40 mm`, `5.86 cm^3`, prints **face-down**): flush bezel, `0.45 mm` air gap below glass, `45-deg` corbelled zero-pressure lip (`50.10 x 68.50 mm`, slips over PCBA and captures beneath glass with zero extra screws), open-bottom `MicroSD` U-notch + shallow fingernail scoop.
    - `Waveshare_Support_Frame` (`Z = -5.40..-13.00 mm`, `5.86 cm^3`, prints **back-down**): all `4` corner standoff ledges and `BR` `M2` CSK sit dead flat on the build plate, brass-post collars rise upward, `RESET`/`BOOT`/`SW1` gables point `+Z_asm`, `2.8B USB-C` and `MicroSD` bottom skim are open-top U-notches.
  - Updated `mini_specs.py`, `generate_mini_enclosure.py`, `rtk_rover_mini_enclosure.scad`, `render_mini_previews.py`, `docs/mechanical/cad/README.md`, and all `5` preview renders (`34 / 34` boolean checks at `0.0000 mm^3`, OpenSCAD `Status: NoError` on both split STLs).
  - Removed obsolete `step/Waveshare_Top_Box.step` and `stl/waveshare_top_box_print.stl`; restored unchanged lower-deck binary exports to keep Git diffs minimal.

## [v0.2.0] - 2026-12-28
### Added
- **Parametric 5-Piece Enclosure CAD (`[docs/mechanical/cad v1.0.0]`):**
  - Added single-source-of-truth [`docs/mechanical/cad/mini_specs.py`](docs/mechanical/cad/mini_specs.py) (`v1.0.0`) using right-handed Z-up frame (`Z = 0.00` at front display glass, `-Z` backward, `60.0 x 84.0 x 39.5 mm` flat envelope).
  - Added CadQuery `2.8.0` B-Rep generator [`docs/mechanical/cad/generate_mini_enclosure.py`](docs/mechanical/cad/generate_mini_enclosure.py) (`v1.0.0`) exporting `8` individual STEP AP214 parts, `3` full Solid Edge assemblies (`Flat`, `Pole`, `Clip`), `8` pre-oriented support-free PETG `_print.stl` meshes, and AutoCAD LT 2010 (`R2010` / `AC1024`) layered `RTK_Rover_Mini_Interfaces_2D.dxf`.
  - Passed single-solid manifold checks (`Side_Actuators` = `3` solids), exact outer envelope checks, and `30 / 30` pairwise boolean intersection audits at **`0.0000 mm^3` overlap**.
  - Added OpenSCAD Manifold mirror [`docs/mechanical/cad/rtk_rover_mini_enclosure.scad`](docs/mechanical/cad/rtk_rover_mini_enclosure.scad) (`v1.0.0`) and preview renderer [`docs/mechanical/cad/render_mini_previews.py`](docs/mechanical/cad/render_mini_previews.py) (`v1.0.0`) producing `5` zero-warning `--render` PNG previews under `docs/mechanical/cad/previews/`.
  - Added [`docs/mechanical/cad/README.md`](docs/mechanical/cad/README.md) with volumes, fastener/Ruthex BOM, support-free PETG print settings, assembly order, and regeneration commands.
  - Cross-linked `docs/mechanical/concept_layout.md`, `README.md`, and `CITATION.cff` to `v0.2.0` / `CAD v1.0.0`.

## [v0.1.1] - 2026-12-28
### Changed & Added
- **Eliminated External Power Switch via Schematic-Verified `2.8B` Power Path (`docs/schematics/system_wiring_schematics.md`, `v0.5.0`):**
  - Verified `ESP32-S3-LCD-2.8B_Schematic.pdf`: onboard `SW1` gates `Q2` (`DMP2066LSN`, `2.5 A`) -> `Q1` (`AO3401`, `4 A`) / `D1` (`MBR230LSFT1G`, `2 A`) -> switched **`J7 Pin 3 (VCC)`**.
  - Updated wiring to plug the `3000 mAh` LiPo directly into **`J2` (`MX1.25-2P BAT`, zero splicing)** and tap **`TPS63020 VIN` from `J7-3 (VCC)`** (explicit warning against unswitched `J7-4 BAT` and `J7-1/2 USB_5V`). Only `5` plug-in wires on `J7`.
- **5-Piece Modular Stacked Enclosure & Caliper-Locked Datums (`docs/mechanical/concept_layout.md`, `v0.5.0`):**
  - Refined Concept 3 into `5` pieces: `Waveshare_Top_Box` (zero-pressure under-screen lip w/ `0.4 mm` clearance for `2-3 mm` glass-to-PCBA variance), `Mid_Electronics_Box`, `Battery_Ring` (`BR` Ruthex `M2` insert), interchangeable `Battery_Back_Cover` (`Flat` / `1/4"-20` + anti-rotation / `Belt clip`), and `Side_Actuators`.
  - Locked exact user caliper datums (`40.9 x 59.7 mm` `M2` posts, `J7`/`J9`/`J2` left side, `RESET`/`BOOT`/`MicroSD`/`SW1` right wall, `11.27 mm` measured `2.8B` stack) and fastener plan (`3 x M2x30` stack screws + `1 x M2` CSK up at `BR` + `1 x M2x6` `BR` cover screw).
  - Updated `scripts/generate_concept_diagrams.py` (`v0.5.0`) and regenerated `wiring_diagram_28b_current.{png,svg}` and `mechanical_layout_28b_concept3.{png,svg}`.

## [v0.1.0] - 2026-12-28
### Added
- **Initial Repository Scaffold (`eng-project-bootstrap`):**
  - Added `.gitignore`, `.gitattributes` (`LF` normalization), `LICENSE` (`GPLv3`), `CITATION.cff`, `CONTRIBUTING.md`, `sample.secrets.local`, `examples/settings.sample.json`, `scripts/check_secrets.py` (`v2.0.0`), and `scripts/install_git_hooks.py` (`v1.2.0`).
- **Hardware Wiring Schematics (`docs/schematics/system_wiring_schematics.md`, `v0.4.0`):**
  - Documented Waveshare `ESP32-S3-Touch-LCD-2.8B` + `MJRTK-UM980` + `TPS63020` (`+4.20V` fixed bridge, `PS -> GND`, `EN <- 2.8B 3V3` w/ `100 kOhm` PD) + `CR2032` RTC backup cell (`SH1.0-2P`) + `24-pin`/`SH1.0-4P` UART (`IO43`/`IO44`) + `3000 mAh` protected 1S LiPo + power budget/runtime table.
- **Concept 3 Mechanical Layout (`docs/mechanical/concept_layout.md`, `v0.4.0`):**
  - Designed `60.0 x 84.0 x 39.5 mm` unified corner-post 3-deck sandwich with exact measured `2.8B` stack (`9.57 mm` standoff-to-glass + `1.70 mm` flush glass = `11.27 mm`), open-frame `2.8B` corner ledges, swapped `UM980` Right / `TPS63020` + `CR2032` Left middle deck (`~16.5 mm` headroom under `24-pin` header), flush bottom-wall `UM980` cutout, explicit `10.0 mm` rigid `2x6` header + `11.0 mm` cable bend bay, and straight `~65 mm` run fitting the included `75 mm` `IPEX`-to-`SMA` coax.
- **Diagram Generator & Design Archive:**
  - Added repo-relative `scripts/generate_concept_diagrams.py` (`v0.4.0`) rendering `wiring_diagram_28b_current.{png,svg}` and `mechanical_layout_28b_concept3.{png,svg}`.
  - Archived superseded `1.47"`, `2.8B` Flat 2-Deck, and `2.8B` Narrow 3-Deck PNG/SVG concepts under `docs/mechanical/archive/`.

# Changelog

All notable changes to `RTK_Rover_Mini` are documented in this file.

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

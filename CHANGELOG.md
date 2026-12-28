# Changelog

All notable changes to `RTK_Rover_Mini` are documented in this file.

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

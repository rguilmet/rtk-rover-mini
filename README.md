# RTK_Rover_Mini (`v0.5.0`)

![Version](https://img.shields.io/badge/Version-v0.5.0-blue.svg)
![Hardware](https://img.shields.io/badge/Hardware-Waveshare%20ESP32--S3--Touch--LCD--2.8B-0284c7.svg)
![GNSS](https://img.shields.io/badge/GNSS-MJRTK--UM980-0d9488.svg)
![Core](https://img.shields.io/badge/Field__Instrument__Core-%3E%3Dv1.4.0-10b981.svg)
![License](https://img.shields.io/badge/License-GPLv3-slate.svg)

Compact, single-antenna wireless RTK GNSS companion pod pairing the **Waveshare `ESP32-S3-Touch-LCD-2.8B`** (`480 x 640` capacitive touch) and **Unicore `MJRTK-UM980`** over **FICP v1.0.0 BLE 5.0** with [`RTK-Rover-Mobile`](https://github.com/rguilmet/rtk-rover-mobile).

Designed to augment standalone phone GNSS with centimeter-level RTK positioning, glanceable field status, optional MicroSD logging, and simultaneous dual `USB-C` access inside a **`60.0 x 84.0 x 39.5 mm`** 3D-printable unified corner-post enclosure.

---

## Hardware Baseline (`v0.5.0` Bare-`UM980` CAD Complete)

| Subsystem | Component | Key Specs / Notes |
| :--- | :--- | :--- |
| **Display & MCU** | Waveshare `ESP32-S3-Touch-LCD-2.8B` | `ESP32-S3R8` (`8 MB` PSRAM, `16 MB` Flash), `480x640` `ST7701S` + `GT911`, `QMI8658C`, `PCF85063ATL`, `EXIO8` buzzer, `1-bit SD_MMC`, `ETA6098` charger, onboard `SW1` power-path (`Q2`/`Q1`/`D1` -> `J7-3 VCC`), `IO4 BAT_ADC` (`3.0x`). Measured `11.27 mm` (`9.57` body + `1.70` glass), `40.9 x 59.7 mm` `M2` posts. Native preset: `Field_Instrument_Core/src/boards/waveshare_s3_28b.h`. |
| **GNSS Receiver** | Bare `UM980` w/ Heatsink | Multi-band all-constellation single-antenna RTK (`25.4 x 37.9 x 12.0 mm`, `20 x 31 mm` `M2` mounts, direct-soldered wires, centered `USB-C` aligned w/ `2.8B` at `X = 0.00`, `3.3-5V VCC`). |
| **Antenna** | `Slinkdsco` Active Helix Antenna | `L1/L2/L5` multi-band `50 Ohm SMA-F`, included **`75 mm`** `IPEX`-to-`SMA` coax (`~65 mm` straight run to top-center crown). |
| **Regulator** | TI `TPS63020` Buck-Boost Module | Fixed solder-jumper **`4V2`** (`+4.20V`, unsolder factory `5V` bridge first), `PS -> GND` forced `2.4 MHz` PWM, `VIN <- J7-3 VCC`, `EN <- J7-21 3V3` w/ `100 kOhm` pull-down. |
| **Power & RTC** | `3000 mAh` 1S Protected LiPo + `CR2032` | `36 x 66 x 11 mm` pouch plugged directly into **`J2` (`MX1.25-2P`)** -- **no external power switch** -- plus `CR2032` `3V` coin cell (`J9 SH1.0-2P`). Est. **`~6.0-6.4 hrs`** typical / **`~7.4-7.8 hrs`** w/ 30s LCD auto-dim. |

---

## Documentation & Design Artifacts

- **Production 7-Piece Support-Free Enclosure CAD (`CAD v2.0.0`):** [`docs/mechanical/cad/README.md`](docs/mechanical/cad/README.md) ([Exploded](docs/mechanical/cad/previews/cad_preview_exploded.png) | [Front-Right](docs/mechanical/cad/previews/cad_preview_front_right.png) | [Bottom Door](docs/mechanical/cad/previews/cad_preview_bottom_door.png) | [Print Plates](docs/mechanical/cad/previews/cad_preview_print_plates.png))
- **System Wiring & Pin Map (`v0.5.0`):** [`docs/schematics/system_wiring_schematics.md`](docs/schematics/system_wiring_schematics.md) ([PNG](docs/schematics/wiring_diagram_28b_current.png) | [SVG](docs/schematics/wiring_diagram_28b_current.svg))
- **Concept 3 5-Piece Mechanical Layout (`60.0 x 84.0 x 39.5 mm`):** [`docs/mechanical/concept_layout.md`](docs/mechanical/concept_layout.md) ([PNG](docs/mechanical/mechanical_layout_28b_concept3.png) | [SVG](docs/mechanical/mechanical_layout_28b_concept3.svg))
- **Archived Concept Iterations:** [`docs/mechanical/archive/README.md`](docs/mechanical/archive/README.md) (`1.47"` pod -> `2.8B` Flat 2-Deck -> `2.8B` Narrow 3-Deck)
- **Sample Config:** [`examples/settings.sample.json`](examples/settings.sample.json)
- **Diagram Generator:** [`scripts/generate_concept_diagrams.py`](scripts/generate_concept_diagrams.py)

---

## Repository Hygiene & Security Check

```powershell
# Install pre-push secret scanner hook (once per clone)
python scripts/install_git_hooks.py

# Run secret & privacy gate (expects [PASS] 100% CLEAN)
python scripts/check_secrets.py

# Regenerate STEP/STL/DXF enclosure CAD and run 0.0000 mm^3 collision audit
python docs/mechanical/cad/generate_mini_enclosure.py

# Regenerate OpenSCAD Manifold CAD preview PNGs
python docs/mechanical/cad/render_mini_previews.py

# Regenerate Concept 3 & wiring PNG/SVG diagrams
python scripts/generate_concept_diagrams.py
```

---

## Planned Next Milestones

1. Test-print `CAD v2.0.0` PETG parts (supports OFF) and dry-fit the bare `UM980`, `2.8B`, dual bottom `USB-C` cables, and slide-out `Battery_Door_Bottom`.
2. Scaffold minimal single-antenna `UM980` + `FICP v1.0.0` BLE firmware on `Field_Instrument_Core` (`waveshare_s3_28b.h`) with 1-screen status UI and `30 s` backlight auto-dim.

---

## Licensing & Attribution

* **Firmware & Tooling (`src/`, `scripts/`):** GNU General Public License v3.0 ([`LICENSE`](LICENSE)).
* **3D Mechanical CAD & Authored Documentation (`docs/`):** Creative Commons Attribution 4.0 International (`CC-BY-4.0`).
* **Author Attribution:** Roland Guilmet (`rguilmet`) -- see [`CITATION.cff`](CITATION.cff).

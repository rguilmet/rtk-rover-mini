# Contributing to RTK_Rover_Mini

Thank you for contributing to `RTK_Rover_Mini` -- the compact single-antenna `MJRTK-UM980` + Waveshare `ESP32-S3-Touch-LCD-2.8B` BLE companion pod for `RTK-Rover-Mobile`, built on `Field_Instrument_Core`.

## Code of Conduct

Be respectful, constructive, and focused on engineering quality and field reliability.

## How to Contribute

1. Fork the repository and create a feature branch (`git checkout -b feature/your-feature`).
2. Follow Semantic Versioning (`vMajor.Minor.Patch`) and update `CHANGELOG.md` + `README.md` badges on releases.
3. Run the pre-push secret scan (`python scripts/check_secrets.py`) and confirm `[PASS] 100% CLEAN`.
4. Open a pull request describing your hardware revision, changes, and bench verification results.

## Development Setup

### Arduino CLI (Waveshare ESP32-S3-Touch-LCD-2.8B)
Compile with zero warnings enforced (`--warnings default`) and static `DRAM0 <= 25%`:
```powershell
arduino-cli compile --fqbn esp32:esp32:esp32s3:UploadSpeed=921600,USBMode=hwcdc,CDCOnBoot=cdc,PSRAM=opi,FlashSize=16M,PartitionScheme=app3M_fat9M_16MB RTK_Rover_Mini --warnings default
```

## Coding & Hygiene Standards

- **Pure 7-bit ASCII:** Keep source strings, logs, UI labels, and public Markdown docs pure 7-bit ASCII (`deg`, `+/-`, `->`, `<=`, `>=`).
- **Python Script Standard:** Define `__filename__ = os.path.basename(__file__)` and independent SemVer `__version__`, printing `=== {__filename__} {__version__} ===` at startup.
- **No Hardcoded Secrets or Local Paths:** Keep credentials, private SSIDs, real survey coordinates, and local user paths out of tracked files. Use `examples/settings.sample.json` and `.secrets.local`.
- **ESP32-S3 Memory Discipline:** Place buffers `>= 1 KB` in Octal PSRAM (`MALLOC_CAP_SPIRAM`) to keep internal `DRAM0` free for BLE/DMA and optional Wi-Fi portal use.
- **Shared Core Preset:** Reuse `Field_Instrument_Core`'s schematic-verified `boards/waveshare_s3_28b.h` preset; release `SPI2_HOST` after `ST7701S` init before mounting 1-bit `SD_MMC`.
- **Pre-Push Security Gate:** Install the local Git hook once per clone:
  ```powershell
  python scripts/install_git_hooks.py
  python scripts/check_secrets.py
  ```

## Licensing

- Firmware & tooling (`src/`, `scripts/`): GNU General Public License v3.0 (`GPL-3.0`).
- Authored documentation (`docs/`) & 3D mechanical CAD: Creative Commons Attribution 4.0 International (`CC-BY-4.0`).

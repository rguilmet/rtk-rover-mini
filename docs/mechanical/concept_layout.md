# RTK_Rover_Mini -- 5-Piece Stacked Concept 3 (`60.0 x 84.0 x 39.5 mm`)

**Document Version:** `v0.5.0`  
**Date:** December 28, 2026  
**Production CAD:** [`cad/README.md`](cad/README.md) (`CAD v2.0.0` -- **7-piece** support-free bare-`UM980` redesign w/ 4 unobstructed `M2` through-posts, aligned dual `USB-C`, and Option A bottom slide-out battery door; `Z = 0.00` at front display glass, `-Z` backward into chassis; diagrams below are preserved historical Concept 3 layout)  
**Architecture:** **5-Piece Modular Stacked Enclosure** (`Waveshare_Top_Box` + `Mid_Electronics_Box` + `Battery_Ring` + interchangeable `Battery_Back_Cover` + `Side_Actuators`)  
**Design History:** See [`archive/README.md`](archive/README.md) for earlier `1.47"`, Flat 2-Deck (`76 x 92 x 28 mm`), and Concept 2 Narrow 3-Deck (`64 x 82 x 37 mm`) layouts.

---

## 1. To-Scale 4-Panel Orthographic Placement (`Rev 0.5`, Caliper-Locked)

![RTK_Rover_Mini Concept 3 5-Piece Stacked Enclosure](mechanical_layout_28b_concept3.png)  
*Figure 1: To-scale Concept 3 orthographic placement (`mm`, `Rev 0.5`) incorporating exact `Waveshare 2.8B` caliper measurements and the onboard `SW1` power path (zero external slide switch). Vector SVG: [`mechanical_layout_28b_concept3.svg`](mechanical_layout_28b_concept3.svg).*

---

## 2. The 5-Piece Modular Enclosure & Fastener Architecture

1. **Piece 1 -- `Waveshare_Top_Box` (Flush Drop-In + Zero-Stress Under-Screen Lip):**
   * Houses the `Waveshare ESP32-S3-Touch-LCD-2.8B` (`52.9 x 71.3 mm` glass flush at top, `47.9 x 66.7 mm` PCBA) with **NO full bottom floor** -- only `4` corner standoff collars/ledges (`Z = 26.5..28.0 mm`).
   * **Zero-Pressure Under-Screen Lip:** Inner bezel lip sits cleanly **beneath the overhanging screen glass** (opening larger than the `47.9 x 66.7 mm` PCBA, smaller than the `52.9 x 71.3 mm` glass) with **`0.4 mm` clearance** to accommodate **`2 - 3 mm` screen-to-PCBA adhesive variance** without putting pressure on the display edges.
   * Right-wall cutouts precisely aligned to `RESET` (`Y = 61.5`), `BOOT` (`Y = 51.5`), `MicroSD` (`Y = 32.5..43.5`), and onboard **`SW1` slide switch** (`Y = 18.5..22.5`). Left wall is completely solid and unbroken.
2. **Piece 2 -- `Mid_Electronics_Box` (`UM980` Right / `TPS63020` + `CR2032` Left):**
   * **`MJRTK-UM980` (`28 x 48 x 10.0 mm`, Right `+X`):** Protrudes flush through bottom-wall cutout (`USB-C` flush at `X = +12.5, Y = 0.0`), with explicit **`10.0 mm` rigid `2x6` header (`Y = 48..58`)** + **`11.0 mm` cable bend bay (`Y = 58..69`)** (`1.3 mm` clear of `TR` post).
   * **`TPS63020` (`18 x 26 x 5.0 mm`) + `CR2032` (`Dia 22.5 x 4.2 mm`, Left `-X`):** Lands directly beneath the `2.8B`'s left-side **`J7` (`2x12`)**, **`J9` (`RTC`)**, and **`J2` (`BAT`)** connectors (`~16.5 mm` headroom for plug-in wires).
   * **Top-Center `SMA-F` Bulkhead (`X = 0.0, Y = 84.0`):** Dead-straight **`~65 mm`** center-channel coax run fitting the included **`75 mm`** `IPEX`-to-`SMA` cable (`~10 mm` service slack).
3. **Piece 3 -- `Battery_Ring` (`11.5 mm` Perimeter Ring):**
   * Wraps the centered **`3000 mAh` 1S LiPo (`36.0 x 66.0 x 11.0 mm`)** + `0.5 mm` EVA foam.
   * Carries `3` flat-sided D-profile `M2` through-bores (`TL`/`TR`/`BL` at `X = +/-20.45 mm`, `2.45 mm` centerline-to-cell) plus **`1 x M2` Ruthex heat-set insert at `BR (+20.45, 12.8)`** for the 4th symmetric rear cover screw.
4. **Piece 4 -- `Battery_Back_Cover` (Interchangeable Rear Plate):**
   * Fastens cleanly with `4` symmetric `40.9 x 59.7 mm` `M2` screws (`3` long stack screws + `1 x M2 x 6 mm` into the `BR` `Battery_Ring` insert).
   * Swap freely between **Flat**, **`1/4"-20` Ruthex + anti-rotation pin**, or **Belt/Hat Clip** variants without disturbing any electronics.
5. **Piece 5 -- `Side_Actuators`:**
   * Captive **`RESET`** and **`BOOT`** button plungers + onboard **`SW1`** slide switch actuator riding cleanly in Piece 1's right wall.

### Fastener Summary
* **`3 x M2 x 30 mm` screws** (`TL`, `TR`, `BL` from rear through `Battery_Back_Cover` -> `Battery_Ring` -> `Mid_Electronics_Box` -> threaded into `2.8B` `M2` brass standoffs).
* **`1 x M2` flat-head CSK screw** (`BR` upward through `Mid_Electronics_Box` ledge over `UM980` -> `2.8B` `BR` brass standoff).
* **`1 x M2 x 6 mm` screw** (`BR` from rear `Battery_Back_Cover` -> `Battery_Ring` `BR` Ruthex heat-set insert).
* **`4 x M2` screws** securing `MJRTK-UM980` heatsink case to `Mid_Electronics_Box` floor.

---

## 3. Locked Caliper Datum Table (`Waveshare ESP32-S3-Touch-LCD-2.8B`)

All vertical coordinates are referenced from the **PCBA top edge (`Y = 76.0 mm`)** in front-view orientation (`screen glass` facing `+Z`, `USB-C` bottom):

| Feature | Size (`mm`) | Measured Position / Reference | Enclosure `Y` / `X` (`mm`) |
| :--- | :---: | :--- | :--- |
| **Screen Glass Outline** | `52.9 x 71.3 x 1.70` | Centered; `1.70 mm` glass thick | `X = +/-26.45`, `Y = 7.0..78.3` |
| **Active Display Area** | `43.2 x 57.6` | Centered on glass | `X = +/-21.60`, `Y = 13.85..71.45` |
| **PCBA Outline** | `47.9 x 66.7` | Centered inside glass | `X = +/-23.95`, `Y = 9.3..76.0` |
| **Standoff -> Back of Glass** | `9.57` | `11.27 mm` total incl. `1.70 mm` glass | `Z = 28.0..37.57` (`+1.70 = 39.27`) |
| **`M2` Corner Posts (`Dia 4.0`)** | `40.9 x 59.7` pitch | `3.50 mm` symmetric PCBA inset | `X = +/-20.45`, `Y = 12.8` & `72.5` |
| **`J7` `2x12` Header (Left)** | `5.08 x 30.48` (`2.54` pitch) | `8.81` from top, `3.72` from left edge | `X = -20.23..-15.15`, `Y = 36.71..67.19` |
| **`J9` `RTC` (`SH1.0-2P`, Left)** | `4.3 x 3.0` | `42.0` from top edge | `X = -23.95..-19.65`, `Y = 34.0` center |
| **`J2` `BAT` (`MX1.25-2P`, Left)** | `7.6 x 3.0` | `49.5` from top edge | `X = -23.95..-19.65`, `Y = 26.5` center |
| **`RESET` Button (Right)** | `4.5 x 2.0` | `14.5` from top to center; `~7.0` behind glass | `Y = 61.5` center |
| **`BOOT` Button (Right)** | `4.5 x 2.0` | `24.5` from top to center; `~7.0` behind glass | `Y = 51.5` center |
| **`MicroSD` (`TF`) Slot (Right)** | `11.0 x 1.5` | Starts `32.5` from top; `~3.0` behind glass | `Y = 32.5..43.5` |
| **Onboard `SW1` Switch (Right)** | `8.5 x 2.0` | `53.5` ON top / `57.5` OFF bot; `~7.0` behind glass | `Y = 18.5..22.5` travel |
| **`2.8B USB-C` (Bottom)** | `~9.0 x 3.2` | Centered on bottom PCBA edge | `X = 0.0`, `Y = 6.2..9.4` |
| **`(2) SH1.0-4P` (Bottom)** | `~6.3 x 3.0` | `8.3` from either PCBA edge (`J10 I2C0`, `J11 UART`) | `X = +/-12.5` centers, `Y = 9.3..12.3` |

---

## 4. Z-Axis Stack-Up (`60.0 x 84.0 x 39.5 mm`)

| Z-Layer (Rear -> Front) | Z Range (`mm`) | Thickness (`mm`) | Piece / Notes |
| :--- | :---: | :---: | :--- |
| **`Battery_Back_Cover`** | `0.0 - 2.5` | `2.5` | **Piece 4** -- Interchangeable (`Flat` / `1/4"-20` + pin / `Belt clip`) |
| **Battery Bay (`Ring`)** | `2.5 - 14.0` | `11.5` | **Piece 3** -- `3000 mAh` LiPo (`11.0` + `0.5` EVA foam) + `BR` Ruthex `M2` insert |
| **`Mid_Electronics_Box` Floor** | `14.0 - 16.0` | `2.0` | **Piece 2** -- Structural spine anchoring `UM980` `4 x M2`, `TPS63020`, `CR2032` |
| **Middle Electronics Bay** | `16.0 - 26.5` | `10.5` | **Piece 2** -- Left: `TPS63020` (`5.0`) + `CR2032` (`4.2`) | Center: `75 mm` coax | Right: `UM980` (`10.0`) |
| **`2.8B` Corner Ledges** | `26.5 - 28.0` | `1.5` | **Piece 1** -- NO full floor (`~16.5 mm` open space over Left bay) + `BR` `M2` CSK |
| **`2.8B` Standoff -> Glass** | `28.0 - 37.57` | **`9.57`** | Measured `Waveshare ESP32-S3-Touch-LCD-2.8B` body |
| **`2.8B` Flush Glass** | `37.57 - 39.27` | **`1.70`** | Measured glass (`11.27 mm` total); `0.4 mm` clearance over zero-pressure lip |
| **Total Envelope** | **`0.0 - 39.5`** | **`39.5`** | Compact `60.0 x 84.0 x 39.5 mm` 5-piece stacked handheld |

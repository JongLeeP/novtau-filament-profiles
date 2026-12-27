# NOVTAU 3D Printing Filament Profiles & Engineering Specifications

Official machine-readable specification dataset and slicer reference for **NOVTAU** (`Novtau Technology Co., Ltd.`) 3D printing filaments.

- **Website:** https://novtau.com
- **Slicer Profile Center (61-Grade Packs):** https://novtau.com/slicer-profiles
- **Technical Documents & Compliance Reports (Rev. 1.0 TDS, 61/61 grades live):** https://novtau.com/technical-documents
- **Filament Selector & Comparison Guides:** https://novtau.com/filament-selector · https://novtau.com/compare
- **Per-Grade TDS PDF Pattern:** `https://novtau.com/downloads/novtau-<slug>-tds-v1.pdf` (full 61-grade index table below)
- **Legacy PETG GT106 PDF:** https://novtau.com/downloads/novtau-petg-tds-v1.pdf
- **Contact:** sales@novtau.com

> **Data Qualification Notice**
> All published process parameters and material figures are **Typical values** for reference; batch test data is available on request. Standard catalog spools are **1.75 mm ± 0.02 mm**, **1 kg net weight**, shipped **vacuum-sealed with desiccant**. Unverified properties (such as unmeasured per-grade density, spool tare weight, or unmeasured mechanical values) are intentionally omitted rather than estimated.

---

## Repository Contents

| File / Directory | Description |
|---|---|
| [`orcaslicer/`](orcaslicer/) | Standalone OrcaSlicer & Bambu Studio `.json` user filament presets for 8 core NOVTAU grades (`PLA Basic`, `PLA Matte`, `PLA Tough+`, `PETG Basic`, `PETG HT`, `ASA`, `TPU 95A High-Flow`, `PA6-CF`) targeting Bambu Lab printers (A1 mini / A1 / P1P / P1S / X1 / X1C / X1E / H2D), aligned with `OrcaSlicer/OrcaSlicer#17509` and `bambulab/BambuStudio#13121`. |
| [`prusaslicer/novtau-prusaslicer-filaments.ini`](prusaslicer/novtau-prusaslicer-filaments.ini) | Standalone PrusaSlicer 2.8.0+ INI presets for 7 core NOVTAU grades (`PLA Basic`, `PLA Tough+`, `PLA Matte`, `PETG Basic`, `PETG-HT`, `ASA`, `TPU 95A`), aligned with `prusa3d/PrusaSlicer-settings-non-prusa-fff#38`. |
| [`cura/`](cura/) | Standalone UltiMaker Cura `.xml.fdm_material` profiles (validated against `fdmmaterial.xsd`) for the 7 core NOVTAU grades, aligned with `Ultimaker/fdm_materials#384`. |
| [`data/novtau-grades.json`](data/novtau-grades.json) | Complete machine-readable JSON covering all **61** published NOVTAU filament grades, process windows, product URLs, PETG GT106 COA mechanical reference, and PLA compliance test metadata. |
| [`data/novtau-grades.csv`](data/novtau-grades.csv) | Flat UTF-8 CSV table with 1-to-1 parity across all 61 grades for spreadsheets, ERP/MES import, print-farm indexing, and automated tooling. |
| [`scripts/validate.py`](scripts/validate.py) | Standalone verification script checking JSON/CSV integrity, 61-slug parity, temperature range sanity, compliance scope wording, TDS URL coverage (61/61), stock-color totals, and absence of local paths or credentials. |

---

## Slicer Support Matrix (All 4 Major Slicers)

Download ready-to-import profiles for **OrcaSlicer**, **Bambu Studio**, **PrusaSlicer**, and **UltiMaker Cura** directly from this repository or the [NOVTAU Slicer Profile Center](https://novtau.com/slicer-profiles):

| Slicer | Coverage | Direct Source / Import | Upstream PR |
|---|---|---|---|
| **OrcaSlicer** | 8 standalone JSONs here + 61-grade pack | [`orcaslicer/`](orcaslicer/) · [61-grade pack](https://novtau.com/slicer-profiles) | Merged [#17509](https://github.com/OrcaSlicer/OrcaSlicer/pull/17509) · Open [#18495](https://github.com/OrcaSlicer/OrcaSlicer/pull/18495) |
| **Bambu Studio** | 8 standalone JSONs here + 61-grade pack | [`orcaslicer/`](orcaslicer/) · [61-grade pack](https://novtau.com/slicer-profiles) | [bambulab/BambuStudio#13121](https://github.com/bambulab/BambuStudio/pull/13121) |
| **PrusaSlicer (2.8.0+)** | 7 core grades (`PLA`, `PETG`, `ASA`, `TPU 95A`) | [`prusaslicer/novtau-prusaslicer-filaments.ini`](prusaslicer/novtau-prusaslicer-filaments.ini) | [prusa3d/PrusaSlicer-settings-non-prusa-fff#38](https://github.com/prusa3d/PrusaSlicer-settings-non-prusa-fff/pull/38) |
| **UltiMaker Cura** | 7 core grades (`.xml.fdm_material`) | [`cura/`](cura/) (`NOVTAU_*.xml.fdm_material`) | [Ultimaker/fdm_materials#384](https://github.com/Ultimaker/fdm_materials/pull/384) |

### Core Slicer-Synced Grades (Typical Starting Baseline)

| Grade | OrcaSlicer / Bambu Studio JSON | Cura Material File | PrusaSlicer Preset | Nozzle | Bed | Density | TDS |
|---|---|---|---|---|---|---|---|
| PLA Basic | [`NOVTAU PLA Basic.json`](orcaslicer/NOVTAU%20PLA%20Basic.json) | [`NOVTAU_PLA_Basic_Black.xml.fdm_material`](cura/NOVTAU_PLA_Basic_Black.xml.fdm_material) | `NOVTAU PLA Basic` | 220 °C | 55 °C | 1.24 g/cm³ | [PDF](https://novtau.com/downloads/novtau-pla-basic-tds-v1.pdf) |
| PLA Tough+ | [`NOVTAU PLA Tough+.json`](orcaslicer/NOVTAU%20PLA%20Tough%2B.json) | [`NOVTAU_PLA_Tough_Plus_Black.xml.fdm_material`](cura/NOVTAU_PLA_Tough_Plus_Black.xml.fdm_material) | `NOVTAU PLA Tough+` | 210 °C | 55 °C | 1.24 g/cm³ | [PDF](https://novtau.com/downloads/novtau-pla-tough-plus-tds-v1.pdf) |
| PLA Matte | [`NOVTAU PLA Matte.json`](orcaslicer/NOVTAU%20PLA%20Matte.json) | [`NOVTAU_PLA_Matte_Black.xml.fdm_material`](cura/NOVTAU_PLA_Matte_Black.xml.fdm_material) | `NOVTAU PLA Matte` | 210 °C | 55 °C | 1.24 g/cm³ | [PDF](https://novtau.com/downloads/novtau-pla-matte-tds-v1.pdf) |
| PETG Basic | [`NOVTAU PETG Basic.json`](orcaslicer/NOVTAU%20PETG%20Basic.json) | [`NOVTAU_PETG_Basic_Black.xml.fdm_material`](cura/NOVTAU_PETG_Basic_Black.xml.fdm_material) | `NOVTAU PETG Basic` | 255 °C | 70 °C | 1.27 g/cm³ | [PDF](https://novtau.com/downloads/novtau-petg-basic-tds-v1.pdf) |
| PETG HT | [`NOVTAU PETG HT.json`](orcaslicer/NOVTAU%20PETG%20HT.json) | [`NOVTAU_PETG_HT_Black.xml.fdm_material`](cura/NOVTAU_PETG_HT_Black.xml.fdm_material) | `NOVTAU PETG-HT` | 260 °C | 90 °C | 1.27 g/cm³ | [PDF](https://novtau.com/downloads/novtau-petg-ht-tds-v1.pdf) |
| ASA | [`NOVTAU ASA.json`](orcaslicer/NOVTAU%20ASA.json) | [`NOVTAU_ASA_Black.xml.fdm_material`](cura/NOVTAU_ASA_Black.xml.fdm_material) | `NOVTAU ASA` | 245 °C | 85 °C | 1.04 g/cm³ | [PDF](https://novtau.com/downloads/novtau-asa-tds-v1.pdf) |
| TPU 95A High-Flow | [`NOVTAU TPU 95A High-Flow.json`](orcaslicer/NOVTAU%20TPU%2095A%20High-Flow.json) | [`NOVTAU_TPU_95A_Black.xml.fdm_material`](cura/NOVTAU_TPU_95A_Black.xml.fdm_material) | `NOVTAU TPU 95A` | 215 °C | 35 °C | 1.24 g/cm³ | [PDF](https://novtau.com/downloads/novtau-tpu-95a-high-flow-tds-v1.pdf) |
| PA6-CF | [`NOVTAU PA6-CF.json`](orcaslicer/NOVTAU%20PA6-CF.json) | n/a | n/a | 290 °C | 45 °C | 1.20 g/cm³ | [PDF](https://novtau.com/downloads/novtau-pa6-cf-tds-v1.pdf) |

---

## Material Families Overview (61 Published Grades)

| Series | Grades | Representative Slugs | Typical Use Cases |
|---|---:|---|---|
| **PLA** | 21 | `pla-basic`, `pla-matte`, `pla-tough-plus`, `pla-high-speed`, `pla-lite`, `pla-cf`, `sign-letter` | Print-farm production, prototyping, matte/silk/effect decor, high-opacity signage, stiff CF brackets |
| **PETG** | 11 | `petg-basic`, `petg-ht`, `petg-matte`, `petg-translucent`, `petg-cf` | Functional enclosures, impact/moisture-resistant brackets, warm-environment parts (`petg-ht`), stiff fixtures (`petg-cf`) |
| **ABS / ASA** | 6 | `abs`, `asa`, `abs-gf`, `abs-cf`, `asa-cf`, `asa-gf` | Enclosed-printer housings, UV-resistant outdoor hardware, glass/carbon-fiber tooling |
| **TPU / PEBA** | 14 | `tpu-75a`, `tpu-80a`, `tpu-85a`, `tpu-90a`, `tpu-95a-high-flow`, `tpu-98a`, `tpu-72d`, `tpu-75d`, `peba` | Seals, gaskets, footwear lattices, protective bumpers, semi-rigid clips, high-rebound elastomers |
| **PC** | 2 | `pc`, `pc-abs` | Impact-resistant enclosures, automotive interior trims, high-temperature functional parts |
| **PA / PET & Specialty** | 7 | `pa6`, `pa6-cf`, `pet-cf`, `pom`, `abs-fr`, `abs-esd`, `hips` | Wear-resistant gears, CNC/assembly jigs, static-dissipative PCB fixtures, flame-retardant housings |

Every grade maps directly to its live product page at `https://novtau.com/filaments/<slug>`.

---

## Core Industrial & Print-Farm Quick Reference (Drying & Temperatures)

Full 61-grade process parameters are in [`data/novtau-grades.csv`](data/novtau-grades.csv) and [`data/novtau-grades.json`](data/novtau-grades.json).

| Grade | Slug | Nozzle | Bed | Drying | Print Speed | Spool Type | Product Page |
|---|---|---|---|---|---|---|---|
| PLA Basic | `pla-basic` | 210–230 °C | 45–60 °C | 50 °C for 8–12 h | Up to 300 mm/s | Standard 200 mm spool | [Link](https://novtau.com/filaments/pla-basic) |
| PLA High-Speed | `pla-high-speed` | 200–240 °C | 35–60 °C | 50–55 °C, 4–6 h | 60–500 mm/s | Standard 200 mm spool | [Link](https://novtau.com/filaments/pla-high-speed) |
| PLA Tough+ | `pla-tough-plus` | 190–230 °C | 30–60 °C | 55 °C for 6 h | Up to 200 mm/s | Standard 200 mm spool | [Link](https://novtau.com/filaments/pla-tough-plus) |
| PETG Basic | `petg-basic` | 240–270 °C | 65–75 °C | 65 °C for 8 h | Up to 200 mm/s | Standard 200 mm spool | [Link](https://novtau.com/filaments/petg-basic) |
| PETG HT | `petg-ht` | 250–275 °C | 80–95 °C | 65–70 °C, 4–6 h | 40–180 mm/s | High-temperature reusable spool | [Link](https://novtau.com/filaments/petg-ht) |
| PETG-CF | `petg-cf` | 240–270 °C | 65–75 °C | 65 °C for 8 h | Up to 200 mm/s | High-temperature reusable spool | [Link](https://novtau.com/filaments/petg-cf) |
| ABS | `abs` | 245–265 °C | 90–100 °C | 70 °C for 6 h | Up to 200 mm/s | High-temperature reusable spool | [Link](https://novtau.com/filaments/abs) |
| ASA | `asa` | 230–260 °C | 75–95 °C | 70 °C for 7 h | Up to 200 mm/s | High-temperature reusable spool | [Link](https://novtau.com/filaments/asa) |
| ABS-CF | `abs-cf` | 250–275 °C | 90–110 °C | 70–80 °C, 4–6 h | 40–180 mm/s | High-temperature reusable spool | [Link](https://novtau.com/filaments/abs-cf) |
| ASA-CF | `asa-cf` | 260–280 °C | 90–100 °C | 90 °C for 6 h | Up to 200 mm/s | High-temperature reusable spool | [Link](https://novtau.com/filaments/asa-cf) |
| TPU 85A | `tpu-85a` | 210–235 °C | 35–60 °C | 55–65 °C, 4–6 h | 25–60 mm/s | High-temperature reusable spool | [Link](https://novtau.com/filaments/tpu-85a) |
| TPU 90A | `tpu-90a` | 215–240 °C | 35–60 °C | 55–65 °C, 4–6 h | 30–80 mm/s | High-temperature reusable spool | [Link](https://novtau.com/filaments/tpu-90a) |
| TPU 95A High-Flow | `tpu-95a-high-flow` | 200–230 °C | 25–50 °C | 70 °C for 8 h | Up to 100 mm/s | High-temperature reusable spool | [Link](https://novtau.com/filaments/tpu-95a-high-flow) |
| TPU 72D | `tpu-72d` | 225–250 °C | 45–65 °C | 60–65 °C, 4–6 h | 40–120 mm/s | High-temperature reusable spool | [Link](https://novtau.com/filaments/tpu-72d) |
| PC | `pc` | 250–270 °C | 90–105 °C | 75 °C for 6 h | Up to 200 mm/s | High-temperature reusable spool | [Link](https://novtau.com/filaments/pc) |
| PC/ABS | `pc-abs` | 255–280 °C | 95–110 °C | 75–80 °C, 4–6 h | 40–160 mm/s | High-temperature reusable spool | [Link](https://novtau.com/filaments/pc-abs) |
| PA6 | `pa6` | 255–280 °C | 80–100 °C | 80 °C, 6–8 h | 30–120 mm/s | High-temperature reusable spool | [Link](https://novtau.com/filaments/pa6) |
| PA6-CF | `pa6-cf` | 280–300 °C | 40–50 °C | 100 °C for 10 h | Up to 100 mm/s | High-temperature reusable spool | [Link](https://novtau.com/filaments/pa6-cf) |
| PET-CF | `pet-cf` | 270–300 °C | 70–80 °C | 100 °C for 10 h | Up to 100 mm/s | High-temperature reusable spool | [Link](https://novtau.com/filaments/pet-cf) |
| POM | `pom` | 215–240 °C | 100–120 °C | 70–80 °C, 4–6 h | 25–60 mm/s | High-temperature reusable spool | [Link](https://novtau.com/filaments/pom) |

---

## Verified Mechanical & Compliance Reference Data

### 1. Standard Unfilled PETG: Internal Technical COA (`GT106`, 2025-09-30)

Applies **only** to standard unfilled PETG grades (excludes `petg-cf` and `petg-ht`). Full 1-page PDF: [novtau-petg-tds-v1.pdf](https://novtau.com/downloads/novtau-petg-tds-v1.pdf).

#### Printed-Part Measured Typical Values (2 parallel specimens)

| Property | Standard | Typical Value |
|---|---|---|
| Tensile strength (X-Y) | GB/T 1040.4 | 40.5–41.5 MPa (avg 41.0 MPa) |
| Elongation at break (X-Y) | GB/T 1040.4 | 12.7–15.2% (avg 14.0%) |
| Tensile modulus (X-Y) | GB/T 1040.1 | 1,248.7–1,259.4 MPa |
| Tensile strength (Z) | GB/T 1040.4 | 22.7–23.5 MPa (avg 23.1 MPa) |
| Elongation at break (Z) | GB/T 1040.4 | 1.9–2.0% |
| Tensile modulus (Z) | GB/T 1040.1 | 1,271.3–1,274.8 MPa |
| Flexural strength | GB/T 9341 | 60.5–61.0 MPa |
| Flexural modulus | GB/T 9341 | 2,722.5–2,729.1 MPa |
| Charpy notched impact strength | GB/T 1043.1 | 4.2 kJ/m² |

#### Virgin Base Resin Physical / Thermal Reference (Injection-Molded ASTM Reference Only)

*Note: These figures are injection-molded base resin reference values, not printed-part guarantees.*

| Property | Standard | Reference Value |
|---|---|---|
| Density / specific gravity | ASTM D792 | 1.27 g/cm³ |
| Intrinsic viscosity | Ubbelohde viscometer | 0.750–0.800 dL/g |
| Moisture absorption | ASTM D570 | 0.12–0.15% |
| Heat deflection temperature (0.45 MPa) | ASTM D648 | 77 °C |
| Rockwell hardness | R-scale | 106–120 R |

### 2. Compliance Testing (PLA RoHS / REACH / MSDS Only)

- **Scope:** **PLA only** (tested sample: `PLA NT-PLA-WH`). Compliance status is reported as **tested** (laboratory test report only). Documentation for non-PLA grades is available on request via https://novtau.com/technical-documents.
- **Testing Laboratory:** Soar Testing Certification Co., Ltd.
- **Test Date:** 2026-05-28

| Standard | Result | Report Number | Scope |
|---|---|---|---|
| RoHS 2011/65/EU + (EU)2015/863 | PASS (tested) | `S260525013001-1` | PLA only |
| REACH SVHC (253 substances) | Not detected / PASS (tested) | `S260525014001-1` | PLA only |
| MSDS (EC 1272/2008 / GHS) | Non-hazardous | `S260525015001-1` | PLA only |

---

## Live Technical Documentation: Rev. 1.0 TDS, 61 of 61 Grades

Every published grade now ships its own single-page **Rev. 1.0 Technical Data Sheet** as a public PDF. The machine-readable source of truth is [`data/novtau-grades.json`](data/novtau-grades.json) → `grades[].tds_pdf_url`.

- **Document index (human):** https://novtau.com/technical-documents
- **URL pattern:** `https://novtau.com/downloads/novtau-<slug>-tds-v1.pdf`
- **Coverage:** 61 of 61 grades (100%), 1 page each, revision `Rev. 1.0`
- **Stock colors:** **477** total live colors across all grades (`grades[].stock_colors`, `total_stock_colors` at JSON root)
- **Compliance tiers:** 20 grades carry the PLA RoHS/REACH/MSDS tested reference, 1 grade (`petg-basic`) carries the GT106 COA reference, 40 grades are batch-COA-on-request
- **Legacy alias:** `https://novtau.com/downloads/novtau-petg-tds-v1.pdf` remains live for `petg-basic` link compatibility

### TDS & Stock-Color Index

| Slug | Grade | Series | Stock Colors | TDS Doc ID | TDS Rev. 1.0 PDF |
|---|---|---|---:|---|---|
| [`pla-basic`](https://novtau.com/filaments/pla-basic) | PLA Basic | PLA | 26 | `TDS-PLA-BASIC-V1` | [PDF](https://novtau.com/downloads/novtau-pla-basic-tds-v1.pdf) |
| [`pla-matte`](https://novtau.com/filaments/pla-matte) | PLA Matte | PLA | 30 | `TDS-PLA-MATTE-V1` | [PDF](https://novtau.com/downloads/novtau-pla-matte-tds-v1.pdf) |
| [`pla-silk-plus`](https://novtau.com/filaments/pla-silk-plus) | PLA Silk+ | PLA | 23 | `TDS-PLA-SILK-PLUS-V1` | [PDF](https://novtau.com/downloads/novtau-pla-silk-plus-tds-v1.pdf) |
| [`pla-translucent`](https://novtau.com/filaments/pla-translucent) | PLA Translucent | PLA | 14 | `TDS-PLA-TRANSLUCENT-V1` | [PDF](https://novtau.com/downloads/novtau-pla-translucent-tds-v1.pdf) |
| [`pla-tough-plus`](https://novtau.com/filaments/pla-tough-plus) | PLA Tough+ | PLA | 10 | `TDS-PLA-TOUGH-PLUS-V1` | [PDF](https://novtau.com/downloads/novtau-pla-tough-plus-tds-v1.pdf) |
| [`pla-silk-multi-color`](https://novtau.com/filaments/pla-silk-multi-color) | PLA Silk Multi-Color | PLA | 7 | `TDS-PLA-SILK-MULTI-COLOR-V1` | [PDF](https://novtau.com/downloads/novtau-pla-silk-multi-color-tds-v1.pdf) |
| [`pla-basic-gradient`](https://novtau.com/filaments/pla-basic-gradient) | PLA Basic Gradient | PLA | 6 | `TDS-PLA-BASIC-GRADIENT-V1` | [PDF](https://novtau.com/downloads/novtau-pla-basic-gradient-tds-v1.pdf) |
| [`pla-sparkle`](https://novtau.com/filaments/pla-sparkle) | PLA Sparkle | PLA | 6 | `TDS-PLA-SPARKLE-V1` | [PDF](https://novtau.com/downloads/novtau-pla-sparkle-tds-v1.pdf) |
| [`pla-metal`](https://novtau.com/filaments/pla-metal) | PLA Metal | PLA | 3 | `TDS-PLA-METAL-V1` | [PDF](https://novtau.com/downloads/novtau-pla-metal-tds-v1.pdf) |
| [`pla-marble`](https://novtau.com/filaments/pla-marble) | PLA Marble | PLA | 3 | `TDS-PLA-MARBLE-V1` | [PDF](https://novtau.com/downloads/novtau-pla-marble-tds-v1.pdf) |
| [`pla-wood`](https://novtau.com/filaments/pla-wood) | PLA Wood | PLA | 5 | `TDS-PLA-WOOD-V1` | [PDF](https://novtau.com/downloads/novtau-pla-wood-tds-v1.pdf) |
| [`pla-glow`](https://novtau.com/filaments/pla-glow) | PLA Glow | PLA | 2 | `TDS-PLA-GLOW-V1` | [PDF](https://novtau.com/downloads/novtau-pla-glow-tds-v1.pdf) |
| [`pla-cf`](https://novtau.com/filaments/pla-cf) | PLA-CF | PLA | 6 | `TDS-PLA-CF-V1` | [PDF](https://novtau.com/downloads/novtau-pla-cf-tds-v1.pdf) |
| [`petg-basic`](https://novtau.com/filaments/petg-basic) | PETG Basic | PETG | 47 | `TDS-PETG-BASIC-V1` | [PDF](https://novtau.com/downloads/novtau-petg-basic-tds-v1.pdf) |
| [`petg-translucent`](https://novtau.com/filaments/petg-translucent) | PETG Translucent | PETG | 17 | `TDS-PETG-TRANSLUCENT-V1` | [PDF](https://novtau.com/downloads/novtau-petg-translucent-tds-v1.pdf) |
| [`petg-cf`](https://novtau.com/filaments/petg-cf) | PETG-CF | PETG | 1 | `TDS-PETG-CF-V1` | [PDF](https://novtau.com/downloads/novtau-petg-cf-tds-v1.pdf) |
| [`abs`](https://novtau.com/filaments/abs) | ABS | ABS / ASA | 7 | `TDS-ABS-V1` | [PDF](https://novtau.com/downloads/novtau-abs-tds-v1.pdf) |
| [`asa`](https://novtau.com/filaments/asa) | ASA | ABS / ASA | 12 | `TDS-ASA-V1` | [PDF](https://novtau.com/downloads/novtau-asa-tds-v1.pdf) |
| [`abs-gf`](https://novtau.com/filaments/abs-gf) | ABS-GF | ABS / ASA | 2 | `TDS-ABS-GF-V1` | [PDF](https://novtau.com/downloads/novtau-abs-gf-tds-v1.pdf) |
| [`asa-cf`](https://novtau.com/filaments/asa-cf) | ASA-CF | ABS / ASA | 1 | `TDS-ASA-CF-V1` | [PDF](https://novtau.com/downloads/novtau-asa-cf-tds-v1.pdf) |
| [`tpu-95a-high-flow`](https://novtau.com/filaments/tpu-95a-high-flow) | TPU 95A High-Flow | TPU | 12 | `TDS-TPU-95A-HF-V1` | [PDF](https://novtau.com/downloads/novtau-tpu-95a-high-flow-tds-v1.pdf) |
| [`tpu-flexible`](https://novtau.com/filaments/tpu-flexible) | TPU Flexible | TPU | 12 | `TDS-TPU-FLEXIBLE-V1` | [PDF](https://novtau.com/downloads/novtau-tpu-flexible-tds-v1.pdf) |
| [`pc`](https://novtau.com/filaments/pc) | PC | PC | 3 | `TDS-PC-V1` | [PDF](https://novtau.com/downloads/novtau-pc-tds-v1.pdf) |
| [`pa6-cf`](https://novtau.com/filaments/pa6-cf) | PA6-CF | PA / PET | 1 | `TDS-PA6-CF-V1` | [PDF](https://novtau.com/downloads/novtau-pa6-cf-tds-v1.pdf) |
| [`pet-cf`](https://novtau.com/filaments/pet-cf) | PET-CF | PA / PET | 1 | `TDS-PET-CF-V1` | [PDF](https://novtau.com/downloads/novtau-pet-cf-tds-v1.pdf) |
| [`pla-pearl`](https://novtau.com/filaments/pla-pearl) | PLA Pearl | PLA | 5 | `TDS-PLA-PEARL-V1` | [PDF](https://novtau.com/downloads/novtau-pla-pearl-tds-v1.pdf) |
| [`pla-photochromic`](https://novtau.com/filaments/pla-photochromic) | PLA Photochromic | PLA | 3 | `TDS-PLA-PHOTOCHROMIC-V1` | [PDF](https://novtau.com/downloads/novtau-pla-photochromic-tds-v1.pdf) |
| [`pla-thermochromic`](https://novtau.com/filaments/pla-thermochromic) | PLA Thermochromic | PLA | 3 | `TDS-PLA-THERMOCHROMIC-V1` | [PDF](https://novtau.com/downloads/novtau-pla-thermochromic-tds-v1.pdf) |
| [`pla-matte-multi-color`](https://novtau.com/filaments/pla-matte-multi-color) | PLA Matte Multi-Color | PLA | 5 | `TDS-PLA-MATTE-MULTI-COLOR-V1` | [PDF](https://novtau.com/downloads/novtau-pla-matte-multi-color-tds-v1.pdf) |
| [`petg-multi-color`](https://novtau.com/filaments/petg-multi-color) | PETG Multi-Color | PETG | 6 | `TDS-PETG-MULTI-COLOR-V1` | [PDF](https://novtau.com/downloads/novtau-petg-multi-color-tds-v1.pdf) |
| [`petg-metal`](https://novtau.com/filaments/petg-metal) | PETG Metallic | PETG | 3 | `TDS-PETG-METAL-V1` | [PDF](https://novtau.com/downloads/novtau-petg-metal-tds-v1.pdf) |
| [`petg-sparkle`](https://novtau.com/filaments/petg-sparkle) | PETG Sparkle | PETG | 3 | `TDS-PETG-SPARKLE-V1` | [PDF](https://novtau.com/downloads/novtau-petg-sparkle-tds-v1.pdf) |
| [`petg-marble`](https://novtau.com/filaments/petg-marble) | PETG Marble | PETG | 1 | `TDS-PETG-MARBLE-V1` | [PDF](https://novtau.com/downloads/novtau-petg-marble-tds-v1.pdf) |
| [`pla-lite`](https://novtau.com/filaments/pla-lite) | PLA Lite | PLA | 16 | `TDS-PLA-LITE-V1` | [PDF](https://novtau.com/downloads/novtau-pla-lite-tds-v1.pdf) |
| [`pla-high-speed`](https://novtau.com/filaments/pla-high-speed) | PLA High-Speed | PLA | 6 | `TDS-PLA-HIGH-SPEED-V1` | [PDF](https://novtau.com/downloads/novtau-pla-high-speed-tds-v1.pdf) |
| [`pla-chameleon`](https://novtau.com/filaments/pla-chameleon) | PLA Chameleon | PLA | 10 | `TDS-PLA-CHAMELEON-V1` | [PDF](https://novtau.com/downloads/novtau-pla-chameleon-tds-v1.pdf) |
| [`sign-letter`](https://novtau.com/filaments/sign-letter) | Sign Letter Blackout | PLA | 13 | `TDS-SIGN-LETTER-V1` | [PDF](https://novtau.com/downloads/novtau-sign-letter-tds-v1.pdf) |
| [`petg-matte`](https://novtau.com/filaments/petg-matte) | PETG Matte | PETG | 16 | `TDS-PETG-MATTE-V1` | [PDF](https://novtau.com/downloads/novtau-petg-matte-tds-v1.pdf) |
| [`petg-glow`](https://novtau.com/filaments/petg-glow) | PETG Glow | PETG | 11 | `TDS-PETG-GLOW-V1` | [PDF](https://novtau.com/downloads/novtau-petg-glow-tds-v1.pdf) |
| [`petg-ht`](https://novtau.com/filaments/petg-ht) | PETG HT | PETG | 3 | `TDS-PETG-HT-V1` | [PDF](https://novtau.com/downloads/novtau-petg-ht-tds-v1.pdf) |
| [`abs-cf`](https://novtau.com/filaments/abs-cf) | ABS-CF | ABS / ASA | 1 | `TDS-ABS-CF-V1` | [PDF](https://novtau.com/downloads/novtau-abs-cf-tds-v1.pdf) |
| [`asa-gf`](https://novtau.com/filaments/asa-gf) | ASA-GF | ABS / ASA | 1 | `TDS-ASA-GF-V1` | [PDF](https://novtau.com/downloads/novtau-asa-gf-tds-v1.pdf) |
| [`tpu-75a`](https://novtau.com/filaments/tpu-75a) | TPU 75A | TPU | 5 | `TDS-TPU-75A-V1` | [PDF](https://novtau.com/downloads/novtau-tpu-75a-tds-v1.pdf) |
| [`tpu-80a`](https://novtau.com/filaments/tpu-80a) | TPU 80A | TPU | 4 | `TDS-TPU-80A-V1` | [PDF](https://novtau.com/downloads/novtau-tpu-80a-tds-v1.pdf) |
| [`tpu-85a`](https://novtau.com/filaments/tpu-85a) | TPU 85A | TPU | 12 | `TDS-TPU-85A-V1` | [PDF](https://novtau.com/downloads/novtau-tpu-85a-tds-v1.pdf) |
| [`tpu-90a`](https://novtau.com/filaments/tpu-90a) | TPU 90A | TPU | 11 | `TDS-TPU-90A-V1` | [PDF](https://novtau.com/downloads/novtau-tpu-90a-tds-v1.pdf) |
| [`tpu-98a`](https://novtau.com/filaments/tpu-98a) | TPU 98A | TPU | 1 | `TDS-TPU-98A-V1` | [PDF](https://novtau.com/downloads/novtau-tpu-98a-tds-v1.pdf) |
| [`tpu-72d`](https://novtau.com/filaments/tpu-72d) | TPU 72D | TPU | 7 | `TDS-TPU-72D-V1` | [PDF](https://novtau.com/downloads/novtau-tpu-72d-tds-v1.pdf) |
| [`tpu-75d`](https://novtau.com/filaments/tpu-75d) | TPU 75D | TPU | 2 | `TDS-TPU-75D-V1` | [PDF](https://novtau.com/downloads/novtau-tpu-75d-tds-v1.pdf) |
| [`tpu-silk`](https://novtau.com/filaments/tpu-silk) | TPU Silk | TPU | 2 | `TDS-TPU-SILK-V1` | [PDF](https://novtau.com/downloads/novtau-tpu-silk-tds-v1.pdf) |
| [`tpu-multi-color`](https://novtau.com/filaments/tpu-multi-color) | TPU Multi-Color | TPU | 5 | `TDS-TPU-MULTI-COLOR-V1` | [PDF](https://novtau.com/downloads/novtau-tpu-multi-color-tds-v1.pdf) |
| [`tpu-glow`](https://novtau.com/filaments/tpu-glow) | TPU Glow | TPU | 7 | `TDS-TPU-GLOW-V1` | [PDF](https://novtau.com/downloads/novtau-tpu-glow-tds-v1.pdf) |
| [`tpu-antibacterial`](https://novtau.com/filaments/tpu-antibacterial) | TPU Antibacterial | TPU | 1 | `TDS-TPU-ANTIBACTERIAL-V1` | [PDF](https://novtau.com/downloads/novtau-tpu-antibacterial-tds-v1.pdf) |
| [`peba`](https://novtau.com/filaments/peba) | PEBA | TPU | 7 | `TDS-PEBA-V1` | [PDF](https://novtau.com/downloads/novtau-peba-tds-v1.pdf) |
| [`pc-abs`](https://novtau.com/filaments/pc-abs) | PC/ABS | PC | 1 | `TDS-PC-ABS-V1` | [PDF](https://novtau.com/downloads/novtau-pc-abs-tds-v1.pdf) |
| [`pa6`](https://novtau.com/filaments/pa6) | PA6 | PA / PET | 12 | `TDS-PA6-V1` | [PDF](https://novtau.com/downloads/novtau-pa6-tds-v1.pdf) |
| [`pom`](https://novtau.com/filaments/pom) | POM | PA / PET | 12 | `TDS-POM-V1` | [PDF](https://novtau.com/downloads/novtau-pom-tds-v1.pdf) |
| [`abs-fr`](https://novtau.com/filaments/abs-fr) | ABS-FR | PA / PET | 2 | `TDS-ABS-FR-V1` | [PDF](https://novtau.com/downloads/novtau-abs-fr-tds-v1.pdf) |
| [`abs-esd`](https://novtau.com/filaments/abs-esd) | ABS-ESD | PA / PET | 1 | `TDS-ABS-ESD-V1` | [PDF](https://novtau.com/downloads/novtau-abs-esd-tds-v1.pdf) |
| [`petg-chameleon`](https://novtau.com/filaments/petg-chameleon) | PETG Chameleon | PETG | 10 | `TDS-PETG-CHAMELEON-V1` | [PDF](https://novtau.com/downloads/novtau-petg-chameleon-tds-v1.pdf) |
| [`hips`](https://novtau.com/filaments/hips) | HIPS | PA / PET | 12 | `TDS-HIPS-V1` | [PDF](https://novtau.com/downloads/novtau-hips-tds-v1.pdf) |

---

## Engineering Guides & Calibration Assets

Published, indexable engineering guides backing the parameters in this dataset:

| Guide | Focus |
|---|---|
| [PETG HT vs PETG vs ABS: High-Temperature Selection](https://novtau.com/resources/guides/petg-ht-vs-petg-vs-abs-high-temp-guide) | Heat resistance, warp control, and enclosure requirements for warm-environment parts |
| [3 kg / 5 kg Large Spools for Print Farms](https://novtau.com/resources/guides/3kg-5kg-large-spool-print-farm-guide) | Spool handling, dryer fitment, and changeover economics for continuous farm production |
| [PA6-CF vs PET-CF: Industrial Drying & Process Windows](https://novtau.com/resources/guides/pa6-cf-vs-pet-cf-industrial-drying-guide) | Moisture uptake, drying profiles, and nozzle/bed settings for CF-filled nylon and PET |
| [PLA Tough+ vs PLA High-Speed: Print Farm Throughput](https://novtau.com/resources/guides/pla-tough-plus-vs-pla-high-speed-print-farm-guide) | Impact performance vs flow-limited throughput trade-offs at farm scale |

### Calibration Assets & 3D Model Hubs

- **Thingiverse (Calibration Swatch & Step-Gauge Kit):** https://www.thingiverse.com/thing:7449828 · https://www.thingiverse.com/thing:7444494
- **Thangs (Calibration Model):** https://thangs.com/m/1678140 ([NOVTAU Designer Profile](https://thangs.com/designer/NOVTAU))
- **MakerWorld:** https://makerworld.com/en/@NOVTAU
- **Printables:** https://www.printables.com/@NOVTAU_5663056

---

## Official Tools & Open-Data Mirrors

| Resource | Link |
|---|---|
| **Slicer Profile Center** | https://novtau.com/slicer-profiles |
| **Technical Documents (Rev. 1.0 TDS)** | https://novtau.com/technical-documents |
| **Filament Selector** | https://novtau.com/filament-selector |
| **Material & Print-Farm Comparisons** | https://novtau.com/compare |
| **TPU Shore Hardness Selector** | https://novtau.com/tpu-selector |
| **Spool & AMS Compatibility Checker** | https://novtau.com/spool-ams-compatibility |
| **Filament Drying Calculator (61 Grades)** | https://novtau.com/filament-drying-calculator |
| **Tolerance & Compliance Checker (±0.02 mm)** | https://novtau.com/filament-tolerance-compliance-checker |
| **Filament Weight-to-Length Calculator** | https://novtau.com/filament-weight-length-calculator |
- **Nozzle Size, Abrasive Wear & Enclosure Guide (61 Grades):** https://novtau.com/filament-nozzle-compatibility-guide — interactive brass vs hardened steel vs ruby/SiC wear checker, 0.2–0.8 mm jam risk, and chamber/extruder rules across all 61 grades.
- **[Filament Heat Resistance, Hot-Car & Outdoor UV Guide (61 Grades)](https://novtau.com/filament-heat-resistance-guide)**: Interactive 4-tier service temperature ladder (Indoor <= 50 C, Warm 55-75 C, Hot Car 80-100 C, Industrial > 100 C) with outdoor UV stability, enclosure rules, and Rev. 1.0 TDS parameters
- **Print-Farm Filament Consumption & Spool Reorder Calculator (1 kg vs 3 kg vs 5 kg)**: https://novtau.com/print-farm-spool-reorder-calculator (calculate monthly print-farm burn, 66-80% changeover labor savings across verified spool tare weights 145 g / 376 g / 598 g, safety-stock reorder triggers, and 10-spool export carton CBM).
- **3D Filament Annealing & Post-Processing Guide (61 Grades)**: https://novtau.com/filament-annealing-post-processing-guide (interactive oven soak schedule, dimensional shrinkage margins, vapor-smoothing safety boundaries, and Rev. 1.0 TDS links across all 61 NOVTAU grades).
- **3D Filament Chemical Resistance & Solvent Guide (61 Grades)**: https://novtau.com/filament-chemical-resistance-guide (interactive 10-media chemical/fuel/IPA/acetone/coolant exposure matrix, qualitative screening verdicts, and Rev. 1.0 TDS links across all 61 NOVTAU grades).
- **3D Printer Filament Strength, Stiffness & Impact Resistance Guide (61 Grades)**: https://novtau.com/filament-strength-impact-stiffness-guide (interactive 61-grade mechanical selector comparing X-Y stiffness, drop impact toughness, Z-axis layer adhesion, GT106 PETG Basic baseline, and Rev. 1.0 TDS links).
- **3D Filament Bed Adhesion & Warping Prevention Guide (61 Grades)**: https://novtau.com/filament-bed-adhesion-warping-guide (interactive build-plate selector across Smooth PEI, Textured PEI, Engineering Plate/Garolite, and Glass + Glue, adhesive/brim/chamber rules, and Rev. 1.0 TDS bed temperatures across all 61 grades).
- **3D Printer Filament Max Print Speed & Volumetric Flow Rate Guide (61 Grades)**: https://novtau.com/filament-print-speed-volumetric-flow-guide (interactive 61-grade mm/s & mm3/s flow calculator matching 0.4/0.6/0.8 mm nozzles, 0.12-0.32 mm layers, and 12/21/32 mm3/s hotends against Rev. 1.0 TDS speed windows).
- **3D Filament Enclosure, VOC & Ventilation Safety Guide (61 Grades)**: https://novtau.com/filament-enclosure-ventilation-fume-safety-guide (interactive 61-grade EHS enclosure temperature, styrene/VOC emission, and HEPA + activated carbon vs direct ducted outdoor exhaust matcher including POM 215-240 C thermal safety rules).
- **3D Filament Support Interface & Overhang Cooling Guide (61 Grades)**: https://novtau.com/filament-support-interface-overhang-guide (interactive 61-grade FDM support workbench covering single-extruder, Bambu AMS 0.00 mm immiscible PLA/PETG interfaces with >= 650-800 mm3 flush warning, IDEX, and overhang fan ceilings).
- **3D Filament Moisture Absorption, Hygroscopicity & Humidity Storage Guide (61 Grades)**: https://novtau.com/filament-moisture-hygroscopicity-storage-guide (open-air print windows at 50% RH, <= 35% vs 40-55% vs >= 60% RH shop bands, desiccant totes vs active PTFE dry boxes, and Rev. 1.0 TDS drying tables).
- **3D Filament Extruder Retraction, Stringing & Ooze Troubleshooting Guide (61 Grades)**: https://novtau.com/filament-extruder-retraction-stringing-guide (Direct-Drive vs Enclosed High-Flow vs Bowden PTFE distances, speed, Z-hop, pressure advance K-factors, and wet-spool steam-ooze triage).
- **3D Filament Layer Height, CAD Clearance & XY Shrinkage Guide (61 Grades)**: https://novtau.com/filament-layer-height-dimensional-tolerance-guide (interactive 0.4/0.6/0.8 mm nozzle layer height and press-fit/snug/PIP clearance matrix across 61 grades).
- **3D Printing Infill Pattern & Wall-Loop Strength-to-Weight Guide (61 Grades)**: https://novtau.com/filament-infill-wall-loop-strength-weight-guide (interactive wall-loop vs Gyroid/Adaptive Cubic/Grid/Lightning structural selector with Standard PETG Basic GT106 reference).
- **3D Filament Layer Adhesion, Z-Strength & Delamination Guide (61 Grades)**: https://novtau.com/filament-layer-adhesion-z-strength-delamination-guide (interactive Z-bond tuning workbench covering base-resin cooling fan ceilings, chamber heat-soak, and GT106 41.0 MPa X-Y vs 23.1 MPa Z anisotropy).
| **Print-Farm Filament Cost Calculator** | https://novtau.com/filament-cost-calculator |
| **Export Carton & Freight CBM Calculator** | https://novtau.com/export-carton-calculator |
| **Hugging Face Dataset** | https://huggingface.co/datasets/NOVTAU/novtau-filament-specs |
| **Kaggle Dataset (61 Grades)** | https://www.kaggle.com/datasets/novtaufilament/3d-printing-filament-material-specs-61-grades |
| **Zenodo Permanent DOI** | https://doi.org/10.5281/zenodo.24856433 |
| **Open Spec Dataset (GitHub)** | https://github.com/JongLeeP/novtau-filament-specs |

---

## Production Capacity & Trade Terms

| Item | Value |
|---|---|
| Monthly capacity | **1,000+ metric tons/month** |
| Production lines | **120+ extrusion lines (expanding)** |
| Factory area & team | **10,000+ m²** · **100+ staff** (operating since 2020) |
| Filament diameter | **1.75 mm ± 0.02 mm** (dual-axis inline laser gauging) |
| Wholesale & OEM MOQ | **100 mixed spools** stock (3–7 business days) · **500 spools** private-label OEM (15–30 business days) |
| Custom Pantone / RAL | From **200 spools/color**, no color-matching fee |
| Trade terms | **EXW / FOB / CIF / DAP / DDP** · factory audits & live video tours available on request |

---

## Open-Source Database & Slicer Ecosystem Status

| Project | Status | Reference |
|---|---|---|
| **Open Filament Database (OFD)** | Merged (PRs #903, #909, #974) | [data/novtau](https://github.com/OpenFilamentCollective/open-filament-database/tree/main/data/novtau) |
| **SpoolmanDB** | Merged (PRs #508, #530) · Open (#555) | [filaments/novtau.json](https://github.com/Donkie/SpoolmanDB/blob/master/filaments/novtau.json) |
| **OpenPrintTag Material Database** | Merged (brand + 26 core materials) | [OpenPrintTag/openprinttag-database#384](https://github.com/OpenPrintTag/openprinttag-database/pull/384) |
| **3D Filament Profiles** | Merged (brand logos) | [MarksMakerSpace/filament-profiles#886](https://github.com/MarksMakerSpace/filament-profiles/pull/886) |
| **OrcaSlicer** | Merged (`#17509`) · Open (`#18495`, remaining 39 grades) | [#17509](https://github.com/OrcaSlicer/OrcaSlicer/pull/17509) · [#18495](https://github.com/OrcaSlicer/OrcaSlicer/pull/18495) |
| **Bambu Studio** | Open PR | [bambulab/BambuStudio#13121](https://github.com/bambulab/BambuStudio/pull/13121) |
| **PrusaSlicer** | Open PR (7 core templates) | [prusa3d/PrusaSlicer-settings-non-prusa-fff#38](https://github.com/prusa3d/PrusaSlicer-settings-non-prusa-fff/pull/38) |
| **UltiMaker Cura (`fdm_materials`)** | Open PR (7 core materials) | [Ultimaker/fdm_materials#384](https://github.com/Ultimaker/fdm_materials/pull/384) |

---

## Validation

Run the built-in validator (Python 3.10+, standard library only):

```bash
python scripts/validate.py
```

The validator checks JSON/CSV parse integrity, exact 61-grade slug parity, numeric temperature/drying bounds, PETG GT106 applicability exclusions, PLA-only compliance wording, 61/61 Rev. 1.0 TDS URL coverage, the 477 stock-color total, and scans the repository for accidental local paths or credentials.

---

## License

MIT License: see [LICENSE](LICENSE).

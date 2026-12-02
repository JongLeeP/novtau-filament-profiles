# NOVTAU 3D Printing Filament Profiles & Engineering Specifications

Official machine-readable specification dataset and slicer reference for **NOVTAU** (`Novtau Technology Co., Ltd.`) 3D printing filaments.

- **Website:** https://novtau.com
- **Technical Documents & Compliance Reports:** https://novtau.com/technical-documents
- **PETG Technical Data Sheet (PDF):** https://novtau.com/downloads/novtau-petg-tds-v1.pdf
- **Contact:** sales@novtau.com
- **Manufacturing Location:** Qiuchang Industrial Park, Huiyang District, Huizhou, Guangdong, China

> **Data Qualification Notice**
> All published process parameters and material figures are **Typical values** for reference; batch test data is available on request. Standard catalog spools are **1.75 mm ± 0.02 mm**, **1 kg net weight**, shipped **vacuum-sealed with desiccant**. Unverified properties (such as unmeasured per-grade density, spool tare weight, or unmeasured mechanical values) are intentionally omitted rather than estimated.

---

## Repository Contents

| File | Description |
|---|---|
| [`data/novtau-grades.json`](data/novtau-grades.json) | Complete machine-readable JSON covering all **61** published NOVTAU filament grades, process windows, product URLs, PETG GT106 COA mechanical reference, and PLA compliance test metadata. |
| [`data/novtau-grades.csv`](data/novtau-grades.csv) | Flat UTF-8 CSV table with 1-to-1 parity across all 61 grades for spreadsheets, ERP/MES import, print-farm indexing, and automated tooling. |
| [`scripts/validate.py`](scripts/validate.py) | Standalone verification script checking JSON/CSV integrity, 61-slug parity, temperature range sanity, compliance scope wording, and absence of local paths or credentials. |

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

### 1. Standard Unfilled PETG — Internal Technical COA (`GT106`, 2025-09-30)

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

- **Scope:** **PLA only** (tested sample: `PLA NT-PLA-WH`). Compliance status is reported as **tested** (not "certified"). Documentation for non-PLA grades is available on request via https://novtau.com/technical-documents.
- **Testing Laboratory:** Soar Testing Certification (GuangDong) Co., Ltd.
- **Test Date:** 2026-05-28

| Standard | Result | Report Number | Scope |
|---|---|---|---|
| RoHS 2011/65/EU + (EU)2015/863 | PASS (tested) | `S260525013001-1` | PLA only |
| REACH SVHC (253 substances) | Not detected / PASS (tested) | `S260525014001-1` | PLA only |
| MSDS (EC 1272/2008 / GHS) | Non-hazardous | `S260525015001-1` | PLA only |

---

## Open-Source Database & Slicer Ecosystem Status

| Project | Status | Reference |
|---|---|---|
| **Open Filament Database (OFD)** | Merged (PRs #899, #903, #909) | [data/novtau](https://github.com/OpenFilamentCollective/open-filament-database/tree/main/data/novtau) |
| **SpoolmanDB** | Merged (PRs #508, #530) | [filaments/novtau.json](https://github.com/Donkie/SpoolmanDB/blob/master/filaments/novtau.json) |
| **OpenPrintTag Material Database** | Open PR (brand + 26 core materials) | [OpenPrintTag/openprinttag-database#384](https://github.com/OpenPrintTag/openprinttag-database/pull/384) |
| **OrcaSlicer** | Open PR (labeled `profile`) | [OrcaSlicer/OrcaSlicer#17509](https://github.com/OrcaSlicer/OrcaSlicer/pull/17509) |
| **Bambu Studio** | Open PR | [bambulab/BambuStudio#13121](https://github.com/bambulab/BambuStudio/pull/13121) |

---

## Validation

Run the built-in validator (Python 3.10+, standard library only):

```bash
python scripts/validate.py
```

The validator checks JSON/CSV parse integrity, exact 61-grade slug parity, numeric temperature/drying bounds, PETG GT106 applicability exclusions, PLA-only compliance wording, and scans the repository for accidental local paths or credentials.

---

## License

MIT License — see [LICENSE](LICENSE).

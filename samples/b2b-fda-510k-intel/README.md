# US FDA 510(k) MedTech Clearances, AI/ML & Surgical Robotics DB

> Full 510(k) clearance corpus with corporate-parent consolidation, review-time benchmarks, and audited AI/ML, SaMD, RPM/CGM, and surgical robotics flags.

## Verified Institutional Snapshot
- **Commercial Vertical**: Healthcare, Pharma & Biotech
- **Official Government Primary Source**: U.S. Food & Drug Administration (openFDA 510(k) Registry) (https://open.fda.gov/)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **31,464** across **4** normalized base tables
- **Primary Analytical Table**: `clearances` (**22,092** rows)
- **Headline Verified Metric**: **22,092** — Verified 510(k) Clearances
- **Date Coverage**: 2020-01-02 to 2026-12-13
- **Deterministic Verification Gate**: **32/32 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `clearances` (ordered by `decision_date DESC NULLS LAST, k_number ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `applicants_summary`: **7,675** rows (21 columns)
- `clearances`: **22,092** rows (34 columns)
- `panel_benchmarks`: **20** rows (22 columns)
- `product_code_benchmarks`: **1,677** rows (12 columns)

## Selected Audited Findings
- #1 Product Code Overall: LLZ (*System, Image Processing, Radiological* — 489 clearances, 136.0d median, top OEM: Siemens Healthineers).
- #1 Automated AI Imaging Code: QIH (*Automated Radiological Image Processing Software* — 350 clearances, 138.0d median, top OEM: Siemens Healthineers), alongside dedicated AI triage/CAD codes QAS (85), QKB (48), MYN (42), QFM (39), QDQ (38), QNP (23), and POK (22).
- Top Hardware & Consumable Codes: LZA (Exam Gloves, 452), GEX (Powered Laser Surgical Instrument, 450), FXX (Surgical Masks, 384), GEI (Electrosurgical, 384), IYN (Ultrasound Doppler, 356), HRS (Bone Fixation Plates, 340), and OLO (Orthopedic Stereotaxic Instrument, 281).

## Target Institutional Buyers
- MedTech Regulatory Affairs & RA/QA Consultancies
- Healthcare PE / MedTech Corp Dev
- Medical Device OEM Product Teams
- Digital Health & AI/SaMD Founders

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $990 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $2,900/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $7,500/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

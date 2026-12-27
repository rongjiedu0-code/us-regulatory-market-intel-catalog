# US FDA Warning Letters, cGMP Violations & Recall Enforcement Links DB

> FDA Warning Letters with character-offset verbatim violation quotes, verified 21 CFR citations, and cross-linked recall enforcement actions.

## Verified Institutional Snapshot
- **Commercial Vertical**: Healthcare, Pharma & Biotech
- **Official Government Primary Source**: U.S. Food & Drug Administration (FDA Warning Letters & Enforcement) (https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/compliance-actions-and-activities/warning-letters)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **1,877** across **3** normalized base tables
- **Primary Analytical Table**: `warning_letters` (**455** rows)
- **Headline Verified Metric**: **1,095** — Verbatim-Anchored cGMP/Regulatory Violations
- **Date Coverage**: 2024-01-26 to 2026-12-15
- **Deterministic Verification Gate**: **13,607/13,607 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `warning_letters` (ordered by `issue_date DESC NULLS LAST, letter_id ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `enforcement_links`: **327** rows (13 columns)
- `violations`: **1,095** rows (10 columns)
- `warning_letters`: **455** rows (12 columns)

## Selected Audited Findings
- Buyer Implication: Pharmaceutical sponsors, CDMOs, and OTC/API importers face heightened FDA scrutiny on raw-material supplier qualification and DEG/EG testing. Supplier audit checklists must verify independent lot-level identity testing rather than paper CoA acceptance.
- Repeat Offender Spotlight: Empower Clinic Services, LLC dba Empower Pharmacy (United States, Compounding) appears twice in the multi-year archive (2025-04-02 and 2026-09-18), illustrating persistent FDA follow-up on high-volume 503A/503B sterile compounders.
- Pharma / Biotech Vendor & CDMO Qualification: Screen suppliers and contract manufacturers in seconds across 32 countries before signing quality agreements.
- MedTech QA/RA & CAPA Benchmarking: Track CDRH enforcement across 21 CFR 820.100(a), 820.30(g), 820.198(a), and the February 2026 QMSR (ISO 13485:2016) transition.
- Life Sciences M&A & PE Due Diligence: Quantify historical Warning Letter severity, Import Alert exposure, repeat-offender risk, and Class I/II recall history with 100% verbatim source provenance.

## Target Institutional Buyers
- Pharma QA/QC & cGMP Compliance Consultancies
- CDMO / Supply Chain Risk Officers
- Life Sciences Regulatory Counsel
- Biotech Event-Driven Analysts

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $890 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $2,600/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $6,500/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

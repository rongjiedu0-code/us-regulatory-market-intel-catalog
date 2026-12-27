# US NIH SBIR/STTR Non-Dilutive Biotech & MedTech Grant Intelligence DB

> Multi-year NIH SBIR/STTR awards with entity-resolved company profiles, Phase I→II graduation metrics, and therapeutic modality benchmarks.

## Verified Institutional Snapshot
- **Commercial Vertical**: Healthcare, Pharma & Biotech
- **Official Government Primary Source**: National Institutes of Health (NIH RePORTER API) (https://reporter.nih.gov/)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **17,162** across **5** normalized base tables
- **Primary Analytical Table**: `sbir_awards` (**13,158** rows)
- **Headline Verified Metric**: **$8.34B** — Total NIH SBIR/STTR Funding Obligated
- **Date Coverage**: 2019-11-08 to 2026-12-11
- **Deterministic Verification Gate**: **32/32 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `sbir_awards` (ordered by `award_amount_usd DESC NULLS LAST, appl_id ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `company_profiles`: **3,920** rows (20 columns)
- `institute_benchmarks`: **24** rows (13 columns)
- `modality_benchmarks`: **7** rows (13 columns)
- `sbir_awards`: **13,158** rows (37 columns)
- `state_hub_benchmarks`: **53** rows (8 columns)

## Selected Audited Findings
- AI/ML & Digital Health was the fastest-growing modality in the entire NIH portfolio, surging +57.35% YoY from FY2024 to FY2025 (reaching $1.06B cumulative across 786 companies).
- Gene, Cell & RNA Therapies posted +31.95% YoY growth in FY2025 ($442.5M cumulative across 333 companies, after strict Wave 10B exclusion of non-therapy iPSC screening assays, RNA-seq kits, and small-molecule LNPs).
- Oncology accelerated +9.57% YoY ($1.64B cumulative across 1,050 companies — the broadest company base of any modality).
- Infectious Disease & Vaccines normalized -9.53% YoY as COVID-19 pandemic supplemental awards rolled off, yet remains the #3 cumulative modality at $1.61B (after Wave 10B case-sensitive AIDS fix removing 35 hearing/walking/teaching-aid false positives).
- Life Sciences Tools, Reagents & CRO Sales Teams: Query sbir_awards for fresh FY2025–FY2026 Phase II awards ($850K–$3.24M single-year obligations) with named contact_pi_name, org_city, org_state, and exact project_title to run high-conversion outbound right as budgets unlock.

## Target Institutional Buyers
- Life Sciences Venture Capitalists
- Pharma Early-Stage Sourcing & Licensing
- Lab Equipment, CRO & CDMO Sales Teams
- Biotech Economic Development Agencies

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $1,090 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $3,200/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $7,900/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

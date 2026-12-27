# US NSF SBIR/STTR Deep-Tech Commercial Startup Grants Intelligence DB

> Pure commercial NSF SBIR/STTR startup grants (with non-commercial university programs audited & excluded), UEI entity resolution, and 7 deep-tech verticals.

## Verified Institutional Snapshot
- **Commercial Vertical**: Federal GovCon & Deep-Tech Capital
- **Official Government Primary Source**: National Science Foundation (NSF Award Search API) (https://www.nsf.gov/awardsearch/)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **5,075** across **6** normalized base tables
- **Primary Analytical Table**: `sbir_awards` (**2,772** rows)
- **Headline Verified Metric**: **$1.51B** — Total Commercial NSF SBIR/STTR Obligated
- **Date Coverage**: 2020-01-01 to 2026-12-15
- **Deterministic Verification Gate**: **31/31 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `sbir_awards` (ordered by `funds_obligated_usd DESC NULLS LAST, award_id ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `company_profiles`: **2,203** rows (14 columns)
- `excluded_non_commercial_awards`: **34** rows (9 columns)
- `phase_benchmarks`: **6** rows (8 columns)
- `sbir_awards`: **2,772** rows (25 columns)
- `state_hub_benchmarks`: **53** rows (10 columns)
- `vertical_benchmarks`: **7** rows (23 columns)

## Selected Audited Findings
- AI & Machine Learning represents 608 unique startups ($379.69M) with strong 2026 YTD persistence ($45.76M, ~30.7% of all 2026 YTD NSF SBIR/STTR dollars).
- Semiconductors & Photonics (228 startups, $141.46M) doubled in 2025 ($33.93M vs. $16.89M in 2024), creating a concentrated high-ACV prospect pool for EDA software, foundry shuttle, and metrology vendors.
- Robotics & Autonomy (229 startups, $152.75M) similarly doubled in 2025 ($27.02M), signaling strong federal backing for physical-AI and industrial autonomy.

## Target Institutional Buyers
- Deep-Tech & Frontier Venture Capitalists
- Corporate R&D & Strategic Venture Arms
- Semiconductor, AI, Robotics & CleanTech Scouts
- Federal Grant & R&D Tax Credit Advisors

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $990 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $2,900/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $7,200/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

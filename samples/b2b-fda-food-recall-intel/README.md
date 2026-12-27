# US FDA Food Safety & Enforcement Recall Intelligence DB (openFDA)

> Full openFDA food recall archive with normalized firm profiles, Class I/II/III severity, pathogen & allergen taxonomy, and 554K+ state-level exposure links.

## Verified Institutional Snapshot
- **Commercial Vertical**: Aviation, Auto, Consumer & Workplace Safety
- **Official Government Primary Source**: U.S. Food & Drug Administration (openFDA Food Enforcement Bulk Archive) (https://open.fda.gov/apis/food/enforcement/)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **590,037** across **5** normalized base tables
- **Primary Analytical Table**: `recalls` (**29,717** rows)
- **Headline Verified Metric**: **29,717** — Federal Food Recall Actions (openFDA Full History)
- **Date Coverage**: 2008-02-22 to 2026-11-27
- **Deterministic Verification Gate**: **13/13 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `recalls` (ordered by `recall_initiation_date DESC NULLS LAST, recall_uid ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `firm_risk_profiles`: **5,205** rows (14 columns)
- `hazard_annual_trends`: **422** rows (7 columns)
- `recall_state_exposure`: **554,641** rows (3 columns)
- `recalls`: **29,717** rows (29 columns)
- `state_exposure_summary`: **52** rows (8 columns)

## Selected Audited Findings
- Total Federal Food Recalls: 29,717
- Distinct Enforcement Events: 8,014
- Unique Normalized Recalling Firms: 5,205 (510 repeat offenders with >= 3 distinct events)
- State-Level Exposure Links: 554,641 rows
- FDA Classification Lag: Median 38.0 days (Mean 68.3 days)

## Target Institutional Buyers
- Food & CPG Supply-Chain Risk Teams
- Product Contamination & Recall Insurers
- Retailer QA & Vendor Compliance
- Consumer Safety Law Firms

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $1,090 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $3,400/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $8,500/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

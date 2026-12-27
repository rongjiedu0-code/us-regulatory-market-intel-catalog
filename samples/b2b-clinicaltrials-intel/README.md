# US ClinicalTrials.gov Industry Phase 2/3 Pipeline & Catalyst Intelligence DB

> Industry-sponsored Phase 2/3 interventional clinical trials with normalized sponsors, GLP-1/ADC/cell-therapy flags, stop-reason taxonomy, and readout catalysts.

## Verified Institutional Snapshot
- **Commercial Vertical**: Healthcare, Pharma & Biotech
- **Official Government Primary Source**: NIH National Library of Medicine (ClinicalTrials.gov API v2) (https://clinicaltrials.gov/)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **41,165** across **5** normalized base tables
- **Primary Analytical Table**: `trials` (**7,721** rows)
- **Headline Verified Metric**: **2,884,753** — Total Planned Enrollment (Phase 2/3)
- **Date Coverage**: 2024-01 to 2026-12-31
- **Deterministic Verification Gate**: **31/31 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `trials` (ordered by `enrollment_count DESC NULLS LAST, nct_id ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `conditions`: **12,284** rows (3 columns)
- `interventions`: **18,755** rows (5 columns)
- `sponsors_summary`: **2,393** rows (13 columns)
- `therapeutic_benchmarks`: **12** rows (20 columns)
- `trials`: **7,721** rows (45 columns)

## Selected Audited Findings
- Dense 2027 Clinical Catalyst Calendar: 2,120 active/recruiting/not-yet-recruiting trials carry 2027 primary completion dates — including 736 pivotal Phase 3 readouts — heavily weighted toward 2027-Q4 (650 trials vs. 449 in Q1, 549 in Q2, and 472 in Q3).
- United States: 3,588 trials (46.5%), of which 1,270 are US-only.
- China: 2,925 trials (37.9%), of which 2,141 are China-only.
- Joint US + China Bridge Trials: 720 trials (9.3%) actively recruit in both the US and China.
- EU + UK: 2,241 trials (29.0%), led by Spain (1,499), Germany (1,239), UK (1,237), Italy (1,179), France (1,158), and Poland (1,096).

## Target Institutional Buyers
- Biotech Institutional Investors
- CRO Business Development Teams
- Pharma Competitive Intelligence
- Clinical Trial Site Networks

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $1,190 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $3,600/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $8,900/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

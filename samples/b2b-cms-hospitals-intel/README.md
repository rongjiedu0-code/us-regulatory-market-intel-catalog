# US CMS Hospital Quality, HRRP Readmission & HACRP Penalty Distress DB

> 5,400+ US hospitals cross-linked across CMS Star Ratings, HRRP readmission penalties, HACRP 1% payment cuts, and MSPB spending efficiency.

## Verified Institutional Snapshot
- **Commercial Vertical**: Healthcare, Pharma & Biotech
- **Official Government Primary Source**: Centers for Medicare & Medicaid Services (CMS Care Compare) (https://data.cms.gov/provider-data/)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **31,505** across **6** normalized base tables
- **Primary Analytical Table**: `hospitals_master` (**5,435** rows)
- **Headline Verified Metric**: **5,435** — US Hospitals Benchmarked
- **Date Coverage**: 06/30/2024
- **Deterministic Verification Gate**: **34/34 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `hospitals_master` (ordered by `distress_flag_count DESC NULLS LAST, facility_id ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `hacrp_scores`: **3,055** rows (27 columns)
- `hospitals_master`: **5,435** rows (46 columns)
- `hrrp_measures`: **18,330** rows (16 columns)
- `mspb_efficiency`: **4,623** rows (15 columns)
- `ownership_benchmarks`: **6** rows (22 columns)
- `state_benchmarks`: **56** rows (22 columns)

## Selected Audited Findings
- 0 Flags: 2,679 hospitals (49.29% — includes non-IPPS exempt hospitals and clean performers)
- 1 Flag: 1,180 hospitals (21.71%)
- 2 Flags: 972 hospitals (17.88%)
- 3 Flags (High Distress): 456 hospitals (8.39%)
- 4 Flags (Maximum Distress): 148 hospitals (2.72% — prime turnaround & clinical-AI targets)

## Target Institutional Buyers
- Healthcare RCM & Clinical Quality SaaS Vendors
- Hospital Turnaround & Distressed Debt Funds
- Health System Strategy Teams
- Medical Staffing & Advisory Firms

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $990 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $2,900/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $7,200/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

# US CPSC Consumer Product Recalls, Hazards, Injuries & Retailer Links DB

> Structured CPSC consumer recalls with US affected unit counts, reported incidents/injuries/deaths, origin-country tracking, and normalized retailer exposure links.

## Verified Institutional Snapshot
- **Commercial Vertical**: Aviation, Auto, Consumer & Workplace Safety
- **Official Government Primary Source**: U.S. Consumer Product Safety Commission (CPSC Recalls API) (https://www.cpsc.gov/Recalls)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **8,461** across **3** normalized base tables
- **Primary Analytical Table**: `cpsc_recalls` (**2,393** rows)
- **Headline Verified Metric**: **489,170,101** — US Consumer Units Recalled
- **Date Coverage**: 2020-01-09 to 2026-12-17
- **Deterministic Verification Gate**: **29/29 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `cpsc_recalls` (ordered by `units_affected_us DESC NULLS LAST, recall_id ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `cpsc_hazard_links`: **2,391** rows (4 columns)
- `cpsc_recalls`: **2,393** rows (24 columns)
- `cpsc_retailer_links`: **3,677** rows (3 columns)

## Selected Audited Findings
- Analytical SQL / BI: cpsc_intel.duckdb & data/*.parquet
- Application / Embedded SQL: cpsc_intel.sqlite
- Interactive Executive Explorer: explorer/index.html + explorer/data.json
- Raw Audit Trail: raw/cpsc_recalls_{2020..2026}.json + raw/manifest.json (SHA-256 verified) + reports/audit.json

## Target Institutional Buyers
- Product Liability & Excess Casualty Underwriters
- E-Commerce & Big-Box Retail Compliance
- Consumer Brand QA & Supply Chain Teams
- Plaintiff & Defense Product Liability Counsel

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $890 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $2,600/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $6,500/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

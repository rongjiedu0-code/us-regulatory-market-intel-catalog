# US SEC Form D Private Placements, Fund Flows & Placement Agents DB

> 62,000+ SEC Form D private offerings with amendment deduplication, Rule 506(b)/506(c) flags, pooled fund taxonomy, and normalized placement agent league tables.

## Verified Institutional Snapshot
- **Commercial Vertical**: Banking, Private Capital & Financial Enforcement
- **Official Government Primary Source**: U.S. Securities and Exchange Commission (SEC EDGAR Form D) (https://www.sec.gov/dera/data/form-d)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **65,956** across **3** normalized base tables
- **Primary Analytical Table**: `formd_offerings` (**62,963** rows)
- **Headline Verified Metric**: **$11.44T** — Deduplicated Private Capital Raised (Latest Filings)
- **Date Coverage**: 2025-10-01 to 2026-09-30
- **Deterministic Verification Gate**: **25/25 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `formd_offerings` (ordered by `total_amount_sold_usd DESC NULLS LAST, accession_number ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `formd_industry_benchmarks`: **38** rows (8 columns)
- `formd_offerings`: **62,963** rows (26 columns)
- `formd_placement_agents`: **2,955** rows (7 columns)

## Selected Audited Findings
- See `SAMPLE_BUYER_REPORT.md` for full audited analytical findings.

## Target Institutional Buyers
- PE/VC Sourcing & Fund-of-Funds LPs
- Prime Brokers & Fund Administrators
- Placement Agents & Wealth Managers
- B2B SaaS Sales Intelligence Teams

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $1,390 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $4,200/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $10,500/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

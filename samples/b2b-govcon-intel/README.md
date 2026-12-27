# US Federal GovCon IT, AI, Cybersecurity & Cloud Prime Contracts DB

> High-value federal IT/Cyber/AI/Cloud prime contracts with corporate-parent consolidation (zero JV false merges), agency benchmarks, and domain classification.

## Verified Institutional Snapshot
- **Commercial Vertical**: Federal GovCon & Deep-Tech Capital
- **Official Government Primary Source**: U.S. Treasury USAspending.gov API (https://www.usaspending.gov/)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **11,700** across **3** normalized base tables
- **Primary Analytical Table**: `govcon_awards` (**9,862** rows)
- **Headline Verified Metric**: **$464.63B** — Total Federal Prime Contracts Obligated
- **Date Coverage**: 2001-02-01 to 2027-02-01
- **Deterministic Verification Gate**: **21/21 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `govcon_awards` (ordered by `award_amount_usd DESC NULLS LAST, generated_internal_id ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `govcon_agency_benchmarks`: **44** rows (8 columns)
- `govcon_awards`: **9,862** rows (24 columns)
- `govcon_contractors`: **1,794** rows (9 columns)

## Selected Audited Findings
- See `SAMPLE_BUYER_REPORT.md` for full audited analytical findings.

## Target Institutional Buyers
- GovCon Capture, BD & Proposal Teams
- Defense & Federal IT PE Investors
- Enterprise Cloud, AI & Cyber Federal Sales
- GovCon M&A Advisory Bankers

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $1,490 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $4,500/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $11,500/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

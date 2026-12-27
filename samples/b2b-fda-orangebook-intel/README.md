# US FDA Orange Book Patent Cliffs, Exclusivities & Generic Competition DB

> Normalized NDA/ANDA products, patent expirations, regulatory exclusivities, and 2027–2030 zero-generic monopoly LOE calendar.

## Verified Institutional Snapshot
- **Commercial Vertical**: Healthcare, Pharma & Biotech
- **Official Government Primary Source**: U.S. Food & Drug Administration (FDA CDER) (https://www.fda.gov/drugs/drug-approvals-and-databases/approved-drug-products-therapeutic-equivalence-evaluations-orange-book)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **81,414** across **6** normalized base tables
- **Primary Analytical Table**: `nda_loe_calendar` (**2,589** rows)
- **Headline Verified Metric**: **49,166** — Approved Drug Products Tracked
- **Date Coverage**: 2027-01-01 to 2046-01-13
- **Deterministic Verification Gate**: **36/36 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `nda_loe_calendar` (ordered by `active_patent_count DESC NULLS LAST, appl_no ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `exclusivities`: **2,480** rows (7 columns)
- `molecule_competition`: **2,775** rows (12 columns)
- `nda_loe_calendar`: **2,589** rows (23 columns)
- `patents`: **22,833** rows (12 columns)
- `products`: **49,166** rows (18 columns)
- `sponsor_benchmarks`: **1,571** rows (10 columns)

## Selected Audited Findings
- Second Wave Accelerates in 2031–2035: An additional 356 active NDAs — including 250 monopoly NDAs — reach effective LOE in 2031–2035.
- 5-Way Exact Parity: fda_orangebook_intel.duckdb, fda_orangebook_intel.sqlite, data/*.parquet, data/nda_loe_calendar.jsonl, explorer/data.json, and reports/analytics_summary.json are 100% synchronized.

## Target Institutional Buyers
- Generic & 505(b)(2) BD Teams
- Pharma IP & Hatch-Waxman Counsel
- Biopharma M&A Bankers
- Healthcare Quant Funds

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $1,290 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $3,900/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $9,800/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

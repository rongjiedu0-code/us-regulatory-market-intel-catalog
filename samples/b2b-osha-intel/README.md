# US OSHA Severe Injury Intelligence, Employer Rollups & NAICS Benchmarks DB

> 37,000+ OSHA severe injury reports with entity-resolved employer rollups, NAICS 2/3-digit benchmarks, and machinery/fall/forklift/heat hazard flags.

## Verified Institutional Snapshot
- **Commercial Vertical**: Aviation, Auto, Consumer & Workplace Safety
- **Official Government Primary Source**: Occupational Safety and Health Administration (OSHA Severe Injury Reports) (https://www.osha.gov/severeinjury)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **63,011** across **3** normalized base tables
- **Primary Analytical Table**: `osha_incidents` (**37,486** rows)
- **Headline Verified Metric**: **37,486** — Severe Workplace Injuries (Hospitalizations/Amputations)
- **Date Coverage**: 2022-01-01 to 2026-01-31
- **Deterministic Verification Gate**: **40/40 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `osha_incidents` (ordered by `hospitalized_count DESC NULLS LAST, incident_id ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `osha_employer_rollups`: **25,401** rows (10 columns)
- `osha_incidents`: **37,486** rows (27 columns)
- `osha_naics_benchmarks`: **124** rows (8 columns)

## Selected Audited Findings
- Manufacturing (NAICS 31, 32, 33 combined) represents 11,811 incidents (31.5% of all reports) but 5,362 amputations (54.8% of all US amputations in the feed):
- NAICS 33 (Metals, Machinery, Electronics, Transport): 5,590 incidents | 2,536 amputations (45.35% amp rate)
- NAICS 32 (Wood, Paper, Chemical, Plastics, Nonmetallic): 3,672 incidents | 1,603 amputations (43.63% amp rate)
- NAICS 31 (Food, Beverage, Textile, Apparel): 2,549 incidents | 1,223 amputations (47.94% amp rate)
- Construction (NAICS 23) is the single largest 2-digit sector by incident volume (6,699 incidents, 6,072 hospitalizations) but has a lower amputation rate (15.21%), driven heavily by falls from elevation.

## Target Institutional Buyers
- Workers' Compensation Underwriters & Actuaries
- Industrial EHS Software & PPE Vendors
- PE Industrial / Logistics Diligence Teams
- Corporate Safety & Risk Officers

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $990 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $2,900/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $7,200/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

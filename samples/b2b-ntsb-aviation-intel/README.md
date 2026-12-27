# US NTSB Aviation Accidents, Incidents & OEM Safety Intelligence DB

> Full NTSB aviation investigation corpus linking events, aircraft, engines, causal findings, narratives, and OEM safety profiles — directly complementary to FAA ADs.

## Verified Institutional Snapshot
- **Commercial Vertical**: Aviation, Auto, Consumer & Workplace Safety
- **Official Government Primary Source**: National Transportation Safety Board (NTSB Carol / avall.mdb) (https://www.ntsb.gov/Pages/AviationQueryV2.aspx)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **206,275** across **8** normalized base tables
- **Primary Analytical Table**: `events` (**31,551** rows)
- **Headline Verified Metric**: **31,551** — NTSB Aviation Accidents & Incidents Investigated
- **Date Coverage**: 2008-01-01 to 2026-11-30
- **Deterministic Verification Gate**: **16/16 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `events` (ordered by `inj_tot_f DESC NULLS LAST, ev_id ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `aircraft`: **32,111** rows (22 columns)
- `annual_aviation_trends`: **19** rows (7 columns)
- `engines`: **28,910** rows (11 columns)
- `events`: **31,551** rows (22 columns)
- `findings`: **73,631** rows (7 columns)
- `narratives`: **28,760** rows (5 columns)
- `oem_safety_profiles`: **4,052** rows (11 columns)
- `probable_cause_summary`: **7,241** rows (5 columns)

## Selected Audited Findings
- Total NTSB Investigated Events: 31,551
- Fatal Events: 6,444 (20.42% of events) | Total Fatalities: 16,917
- Involved Aircraft Records: 32,111 across 4,052 normalized OEM makes
- Structured NTSB Probable-Cause & Factor Findings: 73,631
- Engine Powerplant Records: 28,910 | Official Investigation Narratives: 28,760

## Target Institutional Buyers
- Aviation & Aerospace Insurance Underwriters
- Aircraft OEM & MRO Fleet Reliability Teams
- Airline Safety & Operations Leaders
- Aviation Litigation & Expert Witnesses

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $1,290 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $3,900/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $9,800/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

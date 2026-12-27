# US FAA Airworthiness Directives (AD), OEM Reliability & Fleet Cost DB

> FAA Airworthiness Directives with extracted US affected fleet counts, per-aircraft & fleet compliance costs, superseding chains, and normalized OEM rollups.

## Verified Institutional Snapshot
- **Commercial Vertical**: Aviation, Auto, Consumer & Workplace Safety
- **Official Government Primary Source**: Federal Aviation Administration (Federal Register / FAA DRS) (https://www.federalregister.gov/)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **3,195** across **4** normalized base tables
- **Primary Analytical Table**: `directives` (**2,591** rows)
- **Headline Verified Metric**: **$4.24B** — Estimated US Fleet AD Compliance Cost
- **Date Coverage**: 2020-01-06 to 2026-12-28
- **Deterministic Verification Gate**: **35/35 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `directives` (ordered by `estimated_us_fleet_cost_usd DESC NULLS LAST, document_number ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `category_benchmarks`: **9** rows (9 columns)
- `directives`: **2,591** rows (32 columns)
- `oem_summary`: **108** rows (12 columns)
- `supersedes_links`: **487** rows (3 columns)

## Selected Audited Findings
- Narrowbody Workhorses: Airbus A320 Family (161 ADs, 40 urgent, 160,869 cumulative US units, $508.6M) and Boeing 737 (102 ADs, 28 urgent, 83,748 cumulative US units, $372.8M) together represent $881.4M in US compliance cost.
- Widebody Fleet Exposure: Airbus A330 (95 ADs, $164.6M), Boeing 777 (43 ADs, $131.2M), Boeing 757 (35 ADs, $122.1M), Boeing 787 (63 ADs, $101.2M), and Airbus A350 (132 ADs, $41.2M).
- Regional Jet Lessors Alert: Embraer E-Jet (ERJ 170/190) logged 42 ADs with a 52.4% urgency rate (22 immediately adopted) and $171.0M in US compliance costs; MHI RJ CRJ (CL-600) logged 0 ADs totaling $0.0M.
- Propulsion OEMs: Pratt & Whitney leads engine OEM compliance spend at $571.0M (66 ADs, 24.24% urgent), followed by GE Aerospace at $207.4M (86 ADs), Rolls-Royce at $174.3M (87 ADs, 28.74% urgent), and CFM International at $169.3M (33 ADs).
- Part 145 MROs: Prioritize hangar capacity and NDT (non-destructive testing) tooling around Structural Fatigue / Cracking ($163,200 median AD cost) and high-volume narrowbody/regional/propulsion fleets (A320, 737, PW1100G, LEAP, E-Jet, CRJ).

## Target Institutional Buyers
- Aircraft Lessors & Aviation Finance
- MRO & Aerospace Aftermarket Parts Suppliers
- Aerospace Equity Analysts & OEMs
- Airline Fleet Safety & Technical Operations

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $1,090 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $3,200/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $7,900/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

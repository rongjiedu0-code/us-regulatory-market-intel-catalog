# US NOAA Storm Events County-Level Catastrophe & P&C Insurance Loss DB

> 474,000+ NOAA Storm Events normalized into county & episode catastrophe loss tables across Severe Convective Storm (SCS), flood, hurricane, and wildfire perils.

## Verified Institutional Snapshot
- **Commercial Vertical**: Climate, Catastrophe & P&C Insurance Risk
- **Official Government Primary Source**: NOAA National Centers for Environmental Information (NCEI Storm Events) (https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **549,845** across **5** normalized base tables
- **Primary Analytical Table**: `storm_events` (**474,608** rows)
- **Headline Verified Metric**: **$116.30B** — Total Verified NOAA Property & Crop Cat Losses
- **Date Coverage**: 2020-01-01 00:00:00 to 2026-08-31 21:30:00
- **Deterministic Verification Gate**: **33/33 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `storm_events` (ordered by `total_damage_usd DESC NULLS LAST, event_id ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `county_risk_benchmarks`: **7,869** rows (17 columns)
- `episodes_summary`: **67,290** rows (16 columns)
- `peril_benchmarks`: **9** rows (17 columns)
- `state_benchmarks`: **69** rows (15 columns)
- `storm_events`: **474,608** rows (34 columns)

## Selected Audited Findings
- Extreme Tail Concentration: Just 2,980 events (0.63% of all events) crossed the $1M+ material loss threshold, while 20 $1B+ multi-county storm outbreaks alone produced $76.49B (65.77% of all US catastrophe losses over the 7-year window).
- Geographic Concentration: The top 5 states/territories account for $75.43B (64.86%) of total US losses, and the top 10 account for $92.62B (79.64%). At the county/zone level, the top 20 counties/zones represent $49.76B (42.79%) of national losses.
- Peak Seasonal Exposure: August and September alone generate $74.44B (64.01%) of total catastrophe losses (peak tropical cyclone landfalls & western wildfires), while March–June accounts for $21.93B (18.86%) driven by Severe Convective Storm outbreaks.
- Human Mortality Divergence: While Tropical Cyclones dominate dollar losses, Heat / Drought is the #1 weather killer in the US (3,250 deaths, 43.55% of all weather fatalities), underscoring distinct life/health vs. property risk profiles.
- County-Level Rate Filing & Deductible Tiering: Join county_risk_benchmarks (county_key / FIPS) against policy TIV portfolios to price wind/hail percentage deductibles in top giant-hail (>= 2.0") and EF3+ tornado corridors.

## Target Institutional Buyers
- P&C Insurers, MGAs & Reinsurance Actuaries
- Catastrophe Bond & ILS Funds
- Commercial Real Estate Climate Risk Teams
- Municipal Bond & Infrastructure Analysts

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $1,490 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $4,500/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $11,500/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

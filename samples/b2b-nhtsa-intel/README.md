# US NHTSA Deduplicated Vehicle Recalls, EV Battery, ADAS & OTA Remedy DB

> Eliminates the 25.4x naive NHTSA flat-file double-count; tracks OTA software remedies, EV/hybrid battery thermal risk, park-outside warnings, and ADAS recalls.

## Verified Institutional Snapshot
- **Commercial Vertical**: Aviation, Auto, Consumer & Workplace Safety
- **Official Government Primary Source**: National Highway Traffic Safety Administration (NHTSA Flat Files) (https://www.nhtsa.gov/nhtsa-datasets-and-apis)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **23,419** across **3** normalized base tables
- **Primary Analytical Table**: `nhtsa_recalls` (**2,997** rows)
- **Headline Verified Metric**: **106,176,797** — Deduplicated US Vehicles Recalled
- **Date Coverage**: 2024-01-03 to 2026-12-18
- **Deterministic Verification Gate**: **46/46 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `nhtsa_recalls` (ordered by `potential_units_affected DESC NULLS LAST, campaign_id ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `nhtsa_affected_vehicles`: **16,841** rows (5 columns)
- `nhtsa_component_links`: **3,581** rows (4 columns)
- `nhtsa_recalls`: **2,997** rows (21 columns)

## Selected Audited Findings
- Tesla appears #5 in raw recalled units (6.14M), yet 97.7% of those units (~5.99M) were resolved via zero-dealer-visit OTA updates (e.g., 24V051000 instrument-cluster font size, 24V554000 hood-latch software), leaving only ~141k physical-remedy units across 3 years.
- 567 campaigns (12,780,719 units) involve causal fire or thermal runaway risk — rising steadily in affected volume from 3.55M (2024) -> 3.91M (2025) -> 5.32M (2026).
- Actuarial / Garage-Liability Implication: Park-outside advisories directly affect residential homeowner/garage fire subrogation and commercial parking-structure risk underwriting.
- 125 campaigns covering 1,201,521 units across 2024–2026 (2024: 50 / 439.2k; 2025: 44 / 601.1k; 2026: 31 / 161.2k).

## Target Institutional Buyers
- Automotive OEMs & Tier-1 Suppliers
- Auto Warranty & Product Liability Insurers
- Mobility & EV Equity Analysts
- Fleet Management & Used-Car Platforms

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $990 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $2,900/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $7,200/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

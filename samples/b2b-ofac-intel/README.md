# US Treasury OFAC Sanctions Enforcement, Penalties & Aggravating Factors DB

> OFAC enforcement actions with statutory max vs. settlement ratios, General Factors (aggravating/mitigating), and sanctions program exposure links.

## Verified Institutional Snapshot
- **Commercial Vertical**: Trade Sanctions, Privacy & Environmental Enforcement
- **Official Government Primary Source**: U.S. Dept. of the Treasury (OFAC Enforcement Releases) (https://ofac.treasury.gov/civil-penalties-and-enforcement-information)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **1,552** across **3** normalized base tables
- **Primary Analytical Table**: `enforcement_actions` (**147** rows)
- **Headline Verified Metric**: **$3.66B** — Total OFAC Sanctions Settlements
- **Date Coverage**: 2017-01-12 to 2026-10-27
- **Deterministic Verification Gate**: **6,161/6,161 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `enforcement_actions` (ordered by `settlement_amount_usd DESC NULLS LAST, action_id ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `enforcement_actions`: **147** rows (23 columns)
- `enforcement_factors`: **1,122** rows (7 columns)
- `sanctions_program_links`: **283** rows (4 columns)

## Selected Audited Findings
- Extreme Concentration of Financial Tail Risk: Across 147 official OFAC actions from 2017–2026 totaling $3.66 billion, just 30 Non-VSD Egregious cases accounted for $3.37 billion (92.0% of all enforcement dollars).
- The Quantified Value of Voluntary Self-Disclosure (VSD):
- VSD cases (n=71) totaled 197.55M97.78M (mean $2.79M, median $466,912).
- Non-VSD cases (n=71) totaled $3.46B (94.4% of total dollars; mean $48.72M — 17.5x higher than VSD; median $1.05M — 2.25x higher).
- Egregious determinations (n=48) totaled $3.50B (95.6% of total dollars; mean $72.98M, median $3.22M).

## Target Institutional Buyers
- Trade Compliance & Sanctions Law Firms
- Global Bank AML/Sanctions Officers
- Crypto Exchange Compliance Teams
- Sanctions Screening SaaS Vendors

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $890 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $2,600/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $6,500/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

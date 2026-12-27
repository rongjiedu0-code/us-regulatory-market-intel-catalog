# US CFPB Consumer Finance, Bank & Fintech Enforcement Intelligence DB

> CFPB enforcement actions with consumer redress vs. civil money penalty splits, statutory links (UDAAP/TILA/FCRA/EFTA), and verbatim order obligations.

## Verified Institutional Snapshot
- **Commercial Vertical**: Banking, Private Capital & Financial Enforcement
- **Official Government Primary Source**: Consumer Financial Protection Bureau (CFPB Enforcement) (https://www.consumerfinance.gov/enforcement/actions/)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **1,448** across **3** normalized base tables
- **Primary Analytical Table**: `cfpb_actions` (**200** rows)
- **Headline Verified Metric**: **$12.24B** — Total CFPB Redress & Civil Penalties
- **Date Coverage**: 2017-06-27 to 2025-08-21
- **Deterministic Verification Gate**: **7,019/7,019 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `cfpb_actions` (ordered by `total_monetary_usd DESC NULLS LAST, action_id ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `cfpb_actions`: **200** rows (22 columns)
- `cfpb_violations_and_orders`: **918** rows (7 columns)
- `statute_links`: **330** rows (3 columns)

## Selected Audited Findings
- $8,038,864,574.18 in consumer redress, restitution, refunds, and debt relief
- $4,198,109,483.00 in Civil Money Penalties (CMPs)
- 167 of 200 actions (83.5%) resulted in quantified monetary orders; 83 actions (41.5%) imposed permanent injunctions or industry bans; 52 actions (26.0%) mandated formal compliance plans, governance committees, or independent audits.
- CFPA UDAAP is the universal enforcement hammer: Cited in 156 of 200 actions (78.0%) totaling $9.73 billion, UDAAP is routinely stacked alongside technical statutes (FCRA 35 actions, TILA 34, EFTA 27, TSR 18, FDCPA 15).
- Repeat-offender escalation is severe: Bank of America, N.A. appears in 5 separate actions ($292.99M), Citibank, N.A. in 3 ($367.40M), Freedom Mortgage in 3 ($7.45M), and Wells Fargo Bank, N.A. in 2 mega-actions totaling $4.70 billion ($1.0B in 2018; $3.7B in 2022).

## Target Institutional Buyers
- Bank & Fintech Compliance / Legal Teams
- Consumer Lending Risk & Fair-Lending Counsel
- RegTech Vendors
- Financial Services PE Due Diligence

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $790 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $2,400/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $5,900/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

# US CFTC Derivatives, Commodities & Crypto Enforcement Intelligence DB

> Full-history CFTC enforcement docket across commodities, FX, swaps, and digital assets with linked legal filings, penalty extraction, and trading-ban flags.

## Verified Institutional Snapshot
- **Commercial Vertical**: Banking, Private Capital & Financial Enforcement
- **Official Government Primary Source**: U.S. Commodity Futures Trading Commission (CFTC) (https://www.cftc.gov/LawRegulation/EnforcementActions/index.htm)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **5,877** across **5** normalized base tables
- **Primary Analytical Table**: `enforcement_actions` (**2,608** rows)
- **Headline Verified Metric**: **$72.03B** — Disclosed CFTC Monetary Penalties & Restitution
- **Date Coverage**: 1995-07-27 to 2026-12-22
- **Deterministic Verification Gate**: **14/14 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `enforcement_actions` (ordered by `disclosed_penalty_usd DESC NULLS LAST, action_uid ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `annual_enforcement_trends`: **31** rows (8 columns)
- `asset_class_summary`: **9** rows (7 columns)
- `enforcement_actions`: **2,608** rows (16 columns)
- `enforcement_documents`: **3,221** rows (5 columns)
- `violation_summary`: **8** rows (5 columns)

## Selected Audited Findings
- Total Official CFTC Enforcement Actions: 2,608
- Linked Official Legal Orders / Complaints: 3,221
- Crypto / Digital Asset Actions: 108 (4.14% of all actions)
- Actions Imposing Trading / Registration Bans: 53
- Headline-Disclosed Monetary Penalties/Restitution: $72,033,883,415.30

## Target Institutional Buyers
- Derivatives & Digital-Asset Compliance Teams
- Financial Regulatory Defense Counsel
- Institutional Crypto & Quant Funds
- Bank & FCM Risk Officers

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $990 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $3,200/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $7,900/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

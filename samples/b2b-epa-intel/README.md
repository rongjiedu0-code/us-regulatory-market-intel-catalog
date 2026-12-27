# US EPA Federal Environmental Enforcement, Penalties & SEP Remediation DB

> Deduplicated EPA judicial & administrative cases with exact penny-reconciled federal penalties, complying action capex, SEPs, and Clean Air/Water/RCRA links.

## Verified Institutional Snapshot
- **Commercial Vertical**: Trade Sanctions, Privacy & Environmental Enforcement
- **Official Government Primary Source**: U.S. Environmental Protection Agency (EPA ECHO) (https://echo.epa.gov/)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **3,507** across **3** normalized base tables
- **Primary Analytical Table**: `epa_cases` (**537** rows)
- **Headline Verified Metric**: **$34.80B** — Total EPA Penalties & Complying Action Obligations
- **Date Coverage**: 2020-01-15 to 2026-11-19
- **Deterministic Verification Gate**: **26/26 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `epa_cases` (ordered by `total_monetary_obligation_usd DESC NULLS LAST, case_id ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `epa_case_penalties_and_remediation`: **1,994** rows (10 columns)
- `epa_cases`: **537** rows (24 columns)
- `statute_links`: **976** rows (4 columns)

## Selected Audited Findings
- 99.25% of total monetary obligations ($34.54B) and 95.39% of federal penalties ($3.73B) arise from Judicial consent decrees and court orders.
- 385 of 537 cases (71.69%) include mandatory Injunctive Relief, while 42 cases (7.82%) incorporate Supplemental Environmental Projects (SEPs) totaling $59,695,648.34 (86.43% of SEP dollars occur in Judicial settlements).
- CAA accounts for 55.12% of all cases (296/537) and 92.02% of all federal cash penalties ($3.60B).
- CWA accounts for 54.68% of total dollar obligations ($19.03B), driven by multi-billion-dollar municipal combined sewer overflow (CSO) and industrial discharge capital mandates.
- Top EPA Regions by Total Obligation:

## Target Institutional Buyers
- ESG & Environmental Due Diligence Advisors
- Industrial / Energy / Chemical PE Investors
- Environmental Remediation & Law Firms
- Corporate EHS & Sustainability Teams

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $990 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $2,900/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $7,200/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

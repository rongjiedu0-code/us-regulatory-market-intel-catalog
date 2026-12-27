# US FTC Privacy, AI, Dark Patterns & Consumer Protection Orders DB

> FTC enforcement orders with 20-year consent decree obligations, monetary relief vs. suspended penalties, and statutory citations (FTC Act §5, COPPA, GLBA, ROSCA).

## Verified Institutional Snapshot
- **Commercial Vertical**: Trade Sanctions, Privacy & Environmental Enforcement
- **Official Government Primary Source**: Federal Trade Commission (FTC Legal Library) (https://www.ftc.gov/legal-library/browse/cases-proceedings)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **794** across **3** normalized base tables
- **Primary Analytical Table**: `enforcement_cases` (**96** rows)
- **Headline Verified Metric**: **$272.50M** — Total FTC Monetary Relief & Civil Penalties
- **Date Coverage**: 2015-04-13 to 2026-05-28
- **Deterministic Verification Gate**: **2,860/2,860 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 96 highest-signal rows from `enforcement_cases` (ordered by `monetary_relief_usd DESC NULLS LAST, case_id ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `enforcement_cases`: **96** rows (23 columns)
- `order_obligations`: **596** rows (6 columns)
- `statutory_links`: **102** rows (3 columns)

## Selected Audited Findings
- Monetary Relief Concentration (2023–2026): Over 99.6% ($271.65M of $272.50M) of total verified monetary relief in the administrative consent order corpus occurred from 2023 through 2026, led by:
- Epic Games, Inc. (2023-01-04, File No. 192 3203): $245,000,000 — dark patterns and unauthorized in-game billing.
- Avast Limited et al. (2024-02-29, File No. 202 3033): $16,500,000 — granular browsing-data monetization and mandatory data/model deletion.
- BetterHelp, Inc. (2023-03-14, File No. 202 3169): $7,800,000 — disclosure of sensitive mental-health consumer data for targeted advertising.
- accessiBe (2025-01-06, File No. 222 3156): $1,000,000 — deceptive AI-powered web accessibility (accessWidget) compliance claims.

## Target Institutional Buyers
- Privacy & AI Governance Law Firms
- AdTech, Consumer Tech & SaaS GC Offices
- Privacy Engineering / Consent Vendors
- Antitrust & Regulatory Consultants

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $790 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $2,200/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $5,500/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

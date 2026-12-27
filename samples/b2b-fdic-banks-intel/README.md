# US FDIC Bank Call Reports, CRE Concentration, Uninsured Deposits & M&A DB

> Active US FDIC-insured banks with quarterly Call Report financials, CRE-to-capital & uninsured deposit stress metrics, historical failures, and M&A events.

## Verified Institutional Snapshot
- **Commercial Vertical**: Banking, Private Capital & Financial Enforcement
- **Official Government Primary Source**: Federal Deposit Insurance Corporation (FDIC BankFind Suite API) (https://banks.data.fdic.gov/)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **28,924** across **6** normalized base tables
- **Primary Analytical Table**: `banks_latest` (**4,190** rows)
- **Headline Verified Metric**: **$26.74T** — Total US Banking System Assets Tracked
- **Date Coverage**: 2001-02-02 to 2026-11-27
- **Deterministic Verification Gate**: **32/32 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `banks_latest` (ordered by `total_assets_usd DESC NULLS LAST, cert ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `asset_tier_benchmarks`: **5** rows (19 columns)
- `bank_failures`: **590** rows (21 columns)
- `banks_latest`: **4,190** rows (70 columns)
- `ma_events`: **2,270** rows (18 columns)
- `quarterly_financials`: **21,814** rows (49 columns)
- `state_benchmarks`: **55** rows (19 columns)

## Selected Audited Findings
- Uninsured Deposits Remain Structurally Elevated: Estimated uninsured deposits (DEPUNINS) stand at $8.849T (42.24% of total system deposits), growing +11.74% YoY across all filers. Across the industry, 254 banks carry uninsured deposit ratios >= 50%.
- Compounding Multi-Flag Stress: 365 active banks trigger 2 or more simultaneous deterministic risk flags (CRE >= 300%, Uninsured >= 50%, ROA < 0%, or NPL >= 2.0%), and 39 banks trigger 3 or more simultaneous risk flags.
- Regional Bank M&A Rebound: After hitting a multi-year trough of 91 acquired banks in 2024, FDIC-recorded bank consolidation surged +51.6% in 2025 (138 targets) and accelerated further to 152 acquired banks in 2026 — bringing 2020–2026 total acquired targets to 1,134.
- 26-Year Actual Failure Toll (2001–2026): 577 actual bank failures (RESTYPE = 'FAILURE'), $1.256T failed assets, $970.36B failed deposits, and $107.44B estimated DIF loss (excluding 13 Open Bank Assistance transactions from 2008–2009).
- 2023–2026 Post-SVB Cohort: 16 actual failures totaling $545.69B in failed assets and $34.88B in estimated DIF loss:

## Target Institutional Buyers
- Bank Equity & Credit Hedge Funds
- FIG Investment Bankers & M&A Advisors
- Treasury & Corporate Deposit Risk Managers
- Fintech & Core Banking Vendors

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $1,490 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $4,500/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $11,500/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

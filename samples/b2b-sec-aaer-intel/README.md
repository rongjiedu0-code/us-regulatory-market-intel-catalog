# US SEC Accounting & Auditing Enforcement Releases (AAER) Intelligence DB

> Structured SEC AAER enforcement actions with accounting fraud themes, Rule 102(e) suspensions, officer/director bars, and verbatim-anchored sanction findings.

## Verified Institutional Snapshot
- **Commercial Vertical**: Banking, Private Capital & Financial Enforcement
- **Official Government Primary Source**: U.S. Securities and Exchange Commission (SEC AAER) (https://www.sec.gov/divisions/enforce/friactions)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **2,053** across **3** normalized base tables
- **Primary Analytical Table**: `aaer_actions` (**250** rows)
- **Headline Verified Metric**: **$1.23B** — Total SEC AAER Disgorgement, Interest & Penalties
- **Date Coverage**: 2022-09-30 to 2026-12-21
- **Deterministic Verification Gate**: **8,670/8,670 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `aaer_actions` (ordered by `total_monetary_usd DESC NULLS LAST, aaer_number ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `aaer_actions`: **250** rows (22 columns)
- `aaer_findings_and_sanctions`: **591** rows (7 columns)
- `statute_links`: **1,212** rows (3 columns)

## Selected Audited Findings
- Civil Penalties Surpassed Disgorgement: Civil penalties represented 55.50% ($684.86M) of total monetary sanctions versus 36.70% ($452.92M) in disgorgement and 7.80% ($96.26M) in prejudgment interest.
- Gatekeeper Concentration: Nearly half of all SEC AAERs (47.2%, 118 actions) target audit firms or individual CPAs — yet they represent only 2.54% of monetary dollars because SEC gatekeeper enforcement relies primarily on Rule 102(e) practice suspensions (48 ordered suspensions).
- Issuer Dollar Concentration: Public Issuers (alone or alongside executives in Mixed actions) account for 87.6% ($1.081B) of all ordered monetary relief.
- Periodic Reporting (424 links) and Books, Records & ICFR (292 links) dominate enforcement architecture: Section 13(a) (106 AAERs), Section 13(b)(2)(A) (90), Rule 13a-1 (82), Section 13(b)(2)(B) (74), and Rule 12b-20 (74).
- Auditor Oversight & Practice (209 links): Rule 102(e) is cited in 130 AAERs and Section 4C in 79 AAERs, while Rule 2-02(b) (Reg S-X) and PCAOB Auditing Standards each appear in 26 AAERs.

## Target Institutional Buyers
- Forensic Accounting & Audit Committees
- D&O Insurance Underwriters
- Securities Litigation Law Firms
- Short-Sellers & Fundamental Credit Analysts

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $890 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $2,600/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $6,500/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

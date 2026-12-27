# US SEC Item 1.05 Material Cybersecurity Incident Disclosures DB

> Public-company SEC Item 1.05 cybersecurity incident disclosures with discovery-to-filing latency, threat actors, amendment chains, and SHA-256 archived EDGAR HTML.

## Verified Institutional Snapshot
- **Commercial Vertical**: Banking, Private Capital & Financial Enforcement
- **Official Government Primary Source**: U.S. Securities and Exchange Commission (SEC EDGAR 8-K / 6-K) (https://www.sec.gov/edgar/searchedgar/companysearch)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **270** across **2** normalized base tables
- **Primary Analytical Table**: `incidents` (**132** rows)
- **Headline Verified Metric**: **132** — Audited Material Cyber Incidents (8-K Item 1.05)
- **Date Coverage**: 2023-12-18 to 2026-12-21
- **Deterministic Verification Gate**: **132/132 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `incidents` (ordered by `discovery_date DESC NULLS LAST, incident_id ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `filings`: **138** rows (14 columns)
- `incidents`: **132** rows (21 columns)

## Selected Audited Findings
- State Commercial Banks — 11 filings (6 companies)
- Surgical & Medical Instruments & Apparatus — 9 filings (6 companies)
- Services — Prepackaged Software — 5 filings (4 companies)
- Finance Services — 5 filings (3 companies)
- Title Insurance — 4 filings (2 companies)

## Target Institutional Buyers
- Cyber Insurance Underwriters & Brokers
- Enterprise CISO & Board Risk Teams
- Incident Response & Cyber Legal Counsel
- Cybersecurity Equity & M&A Analysts

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $890 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $2,600/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $6,500/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

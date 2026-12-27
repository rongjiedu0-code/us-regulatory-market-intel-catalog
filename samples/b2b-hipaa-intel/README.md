# US HHS OCR HIPAA Breach Enforcement, CAPs & Financial Settlements DB

> Complete HHS OCR HIPAA resolution agreements & civil money penalties with 45 CFR citations, corrective action plan (CAP) durations, and affected-individual counts.

## Verified Institutional Snapshot
- **Commercial Vertical**: Healthcare, Pharma & Biotech
- **Official Government Primary Source**: U.S. Dept. of Health & Human Services (HHS OCR) (https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/agreements/index.html)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **1,292** across **3** normalized base tables
- **Primary Analytical Table**: `hipaa_actions` (**160** rows)
- **Headline Verified Metric**: **$160.33M** — Total HIPAA Settlements & CMPs
- **Date Coverage**: 2008-07-16 to 2026-12-17
- **Deterministic Verification Gate**: **7,173/7,173 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `hipaa_actions` (ordered by `settlement_or_cmp_usd DESC NULLS LAST, action_id ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `cfr_links`: **629** rows (3 columns)
- `hipaa_actions`: **160** rows (19 columns)
- `hipaa_obligations_and_findings`: **503** rows (7 columns)

## Selected Audited Findings
- Mean / Median Monetary Exposure: $1,008,333 mean / $250,000 median (ranging from $5,000 for small-practice Right of Access settlements up to $16,000,000 for Anthem, Inc.).
- Patient Blast Radius: 39,747,224 individuals affected across the 46 actions disclosing exact patient/member counts.
- Resolution Agreements (146 actions): $140,582,937 total, $969,538 mean, $250,000 median.
- Civil Money Penalties (14 actions): $19,742,065 total, $1,410,148 mean, $869,133 median — a 3.48× higher median monetary penalty when covered entities fail to settle informally with OCR (notably peaking in 2024 with 6 CMPs issued in a single year).
- Health Plans carry 6.0× the median penalty severity of Healthcare Providers ($1,500,000 vs. $250,000) due to massive member-record concentrations (Anthem $16.0M, Premera Blue Cross $6.85M / 10.4M individuals, Excellus Health Plan $5.1M / 9.3M individuals, Triple-S $3.5M).

## Target Institutional Buyers
- Healthcare Cybersecurity & Privacy GRC Vendors
- Healthcare Privacy Counsel & Law Firms
- Cyber Insurance Underwriters
- Health System CISOs & Compliance Officers

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $790 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $2,200/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $5,500/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

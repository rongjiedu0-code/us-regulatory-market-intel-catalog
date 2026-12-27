# US CMS Medicare Part D & Part B Drug Spending × FDA Patent Cliff DB

> Unified Medicare Part D & Part B drug spending linked directly to FDA Orange Book patent & exclusivity loss-of-exclusivity (LOE) cliffs.

## Verified Institutional Snapshot
- **Commercial Vertical**: Healthcare, Pharma & Biotech
- **Official Government Primary Source**: Centers for Medicare & Medicaid Services (CMS) + FDA Orange Book (https://data.cms.gov/)
- **Archival Provenance**: 100% raw official source files archived with SHA-256 checksums (`raw/manifest.json`)
- **Total Verified Records**: **21,754** across **6** normalized base tables
- **Primary Analytical Table**: `unified_blockbuster_drugs` (**4,424** rows)
- **Headline Verified Metric**: **$349.51B** — Latest-Year Medicare Spend (Part D + Part B)
- **Date Coverage**: 2024
- **Deterministic Verification Gate**: **33/33 PASS (100.0%)**

## Included in This Free Sample Pack
1. `sample_100_rows.csv` — Top 100 highest-signal rows from `unified_blockbuster_drugs` (ordered by `latest_year_spending_usd DESC NULLS LAST, drug_id ASC NULLS LAST`)
2. `sample_100_rows.parquet` — ZSTD-compressed Apache Parquet equivalent with identical schema & rows
3. `DATA_DICTIONARY.md` — Live DuckDB schema, exact row counts, and column-level non-null completeness % for every table
4. `SAMPLE_BUYER_REPORT.md` — Full institutional buyer intelligence memo with audited rankings and methodology
5. `PRICING_AND_LICENSE.md` — Commercial licensing tiers, refresh SLAs, and evaluation license terms

## Full Database Table Inventory
- `manufacturer_benchmarks`: **795** rows (17 columns)
- `orangebook_patent_crosswalk`: **1,200** rows (28 columns)
- `part_b_drug_totals`: **799** rows (58 columns)
- `part_d_drug_totals`: **3,625** rows (57 columns)
- `part_d_manufacturer_rows`: **10,911** rows (57 columns)
- `unified_blockbuster_drugs`: **4,424** rows (30 columns)

## Selected Audited Findings
- Extreme Blockbuster Concentration: Just 56 billion-dollar drugs (48 Part D + 8 Part B, representing 1.27% of the 4,424 tracked drugs) account for $176.01B — 50.36% of all 2024 Medicare Part D + Part B gross spending.
- Ozempic (Novo Nordisk): $1.46B (2020) -> $12.97B (2024) (+790.9%); Rybelsus: $73.4M -> $1.89B (+2,473.5%).
- Mounjaro (Eli Lilly): $0 (2020) -> $144.0M (2022) -> $2.36B (2023) -> $6.34B (2024) — fastest launch ramp in Part D history.
- Next-Gen Oncology & ADCs:
- Brukinsa (BeiGene, BTK inhibitor): $12.5M -> $1.72B (+13,685.2%), rapidly capturing share from AbbVie's Imbruvica (-23.5% vs. 2020).

## Target Institutional Buyers
- Pharma Market Access & Pricing Teams
- Healthcare Hedge Funds & Equity Analysts
- Generic / Biosimilar Portfolio Strategists
- PBMs & Health Plan Actuaries

## Commercial Licensing Tiers (Full Database: DuckDB + SQLite + Parquet + CSV + Interactive Explorer)
- **Single-Seat Historical Snapshot**: $1,490 (one-time)
- **Team Annual Subscription (Monthly Automated Refresh)**: $4,900/yr
- **Enterprise Multi-DB Bundle & Custom Crosswalk**: $12,500/yr

See `PRICING_AND_LICENSE.md` for full licensing terms and delivery formats.

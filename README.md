# US Regulatory & Market Intelligence Catalog (26 Audited B2B Databases)

- **Live Interactive Portal**: https://rongjiedu0-code.github.io/us-regulatory-market-intel-catalog/
- **Hugging Face Dataset Mirror**: https://huggingface.co/datasets/rongjiedu/us-regulatory-market-intel-samples
- **Commercial Licensing & Custom Refresh Inquiries**: [canvasbean33+licensing@mail.grokbot.com](mailto:canvasbean33+licensing@mail.grokbot.com)

An independently red-team audited portfolio of **26 institutional US regulatory & market intelligence databases** spanning **1,799,032 verified base records** across **109 normalized DuckDB tables** (`46,181 / 46,181` independent verification checks PASS, 100.0%).

Wave 12 additions (independently audited):
- **openFDA Food Safety & Enforcement Recalls** (`b2b-fda-food-recall-intel`): 29,717 recall actions + 554,641 state-level exposure links (590,037 total base rows, 13/13 PASS)
- **CFTC Derivatives, Commodities & Crypto Enforcement** (`b2b-cftc-enforcement-intel`): 2,608 enforcement actions + 3,221 linked legal filings (5,877 total base rows, 14/14 PASS)
- **NTSB Aviation Accidents, Incidents & OEM Safety** (`b2b-ntsb-aviation-intel`): 31,551 aviation investigations linked to 32,111 aircraft, 28,910 engines, and 73,631 causal findings (206,275 total base rows, 16/16 PASS)

## Commercial Bundles & Pricing

All 26 free 100-row evaluation sample packs (CSV + Parquet + data dictionaries + buyer reports) are available immediately in `samples/` and `sample_zips/` (or as one combined archive in `US_Regulatory_Market_Intel_26DB_Free_Sample_Pack.zip`).

| Bundle | Verticals Included | Single-Seat Snapshot | Team License (up to 10 seats) | Auto-Refresh Feed |
|---|---|---:|---:|---:|
| **Bundle 1: Pharma, Biotech & Medicare** | 8 DBs (CMS Drug Spending $349.51B, Orange Book, ClinicalTrials, 510(k), CMS Hospitals, NIH SBIR, FDA Warning Letters, HIPAA) | $499 | $1,499 | $499/mo or $4,800/yr |
| **Bundle 2: Banking, Private Capital & Financial Enforcement** | 6 DBs (FDIC $26.74T Banks/CRE, SEC Form D $11.44T, CFPB, SEC AAER, SEC 8-K Cyber, **CFTC Derivatives & Crypto Enforcement**) | $449 | $1,299 | $449/mo or $4,400/yr |
| **Bundle 3: Federal GovCon & Deep-Tech Capital** | 3 DBs (USAspending $464.63B Prime Contracts, NIH SBIR, NSF SBIR) | $399 | $1,199 | $399/mo or $3,800/yr |
| **Bundle 4: Safety, Aviation, Food, Auto & Compliance** | 9 DBs (FAA ADs, **NTSB Aviation Accidents**, **openFDA Food Safety Recalls**, NHTSA, CPSC, OSHA, OFAC, FTC Privacy, EPA) | $449 | $1,299 | $449/mo or $4,400/yr |
| **Bundle 5: All-Access 26-DB Institutional Master** | All 26 audited DBs (including NOAA $116.30B County Catastrophe Risk) · Unlimited internal seats | **$2,999** | Included | $999/mo or $9,900/yr |

### How to Request Commercial Access
1. Inspect any of the 26 free sample packs in `sample_zips/` or via the [Interactive Portal](https://rongjiedu0-code.github.io/us-regulatory-market-intel-catalog/).
2. Email **[canvasbean33+licensing@mail.grokbot.com](mailto:canvasbean33+licensing@mail.grokbot.com)** (or open an issue in this repository) with the bundle(s) and seat/refresh tier you need.
3. Delivery includes full normalized DuckDB/SQLite, Apache Parquet, CSV, JSONL, SHA-256 raw source manifests, and automated audit reports.

## What's Inside This Repository

- `index.html`: Self-contained interactive catalog portal (filterable by sector, cadence, record count, and key metrics).
- `catalog.json` & `CATALOG_MANIFEST.json`: Machine-readable catalog index and SHA-256 checksums for all 26 free sample packs.
- `samples/<slug>/`: Clean CSV/Parquet evaluation slices, schema docs, and buyer reports for all 26 verticals.
- `sample_zips/<slug>_sample_pack.zip`: Ready-to-download `.zip` bundles for every vertical.
- `US_Regulatory_Market_Intel_26DB_Free_Sample_Pack.zip`: Combined 26-DB free evaluation pack.
- `verify_catalog.py`: Automated catalog integrity verifier (`11/11 PASS`).

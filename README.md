# US Regulatory & Market Intelligence Catalog (23 Audited B2B Databases)

- **Live Interactive Portal**: https://rongjiedu0-code.github.io/us-regulatory-market-intel-catalog/
- **Hugging Face Dataset Mirror**: https://huggingface.co/datasets/rongjiedu/us-regulatory-market-intel-samples
- **Commercial Licensing & Custom Refresh Inquiries**: [canvasbean33+licensing@mail.grokbot.com](mailto:canvasbean33+licensing@mail.grokbot.com)

An independently red-team audited portfolio of **23 institutional US regulatory & market intelligence databases** spanning **996,843 verified base records** across **91 normalized DuckDB tables** (`46,138 / 46,138` independent verification checks PASS).

## Commercial Bundles & Pricing

All 23 free 100-row evaluation sample packs (CSV + Parquet + data dictionaries + buyer reports) are available immediately in `samples/` and `sample_zips/`.

| Bundle | Verticals Included | Single-Seat Snapshot | Team License (up to 10 seats) | Auto-Refresh Feed |
|---|---|---:|---:|---:|
| **Bundle 1: Pharma, Biotech & Medicare** | 8 DBs (CMS Drug Spending $349.51B, Orange Book, ClinicalTrials, 510(k), CMS Hospitals, NIH SBIR, FDA Warning Letters, HIPAA) | $499 | $1,499 | $499/mo or $4,800/yr |
| **Bundle 2: Banking, Private Capital & Financial Enforcement** | 5 DBs (FDIC $26.74T Banks/CRE, SEC Form D $11.44T, CFPB, SEC AAER, SEC 8-K Cyber) | $449 | $1,299 | $449/mo or $4,400/yr |
| **Bundle 3: Federal GovCon & Deep-Tech Capital** | 3 DBs (USAspending $464.63B Prime Contracts, NIH SBIR, NSF SBIR) | $399 | $1,199 | $399/mo or $3,800/yr |
| **Bundle 4: Safety, Aviation, Auto & Compliance** | 7 DBs (FAA ADs, NHTSA, CPSC, OSHA, OFAC, FTC Privacy, EPA) | $449 | $1,299 | $449/mo or $4,400/yr |
| **Bundle 5: All-Access 23-DB Institutional Master** | All 23 audited DBs (including NOAA $116.30B County Catastrophe Risk) · Unlimited internal seats | **$2,999** | Included | $999/mo or $9,900/yr |

### How to Request Commercial Access
1. Inspect any of the 23 free sample packs in `sample_zips/` or via the [Interactive Portal](https://rongjiedu0-code.github.io/us-regulatory-market-intel-catalog/).
2. Email **[canvasbean33+licensing@mail.grokbot.com](mailto:canvasbean33+licensing@mail.grokbot.com)** (or open an issue in this repository) with the bundle(s) and seat/refresh tier you need.
3. Delivery includes full normalized DuckDB/SQLite, Apache Parquet, CSV, JSONL, SHA-256 raw source manifests, and automated audit reports.

## What's Inside This Repository

- `index.html`: Self-contained interactive catalog portal (filterable by sector, cadence, record count, and key metrics).
- `catalog.json` & `CATALOG_MANIFEST.json`: Machine-readable catalog index and SHA-256 checksums for all 23 free sample packs.
- `samples/<slug>/`: Clean CSV/JSON/Parquet evaluation slices, schema docs, and buyer reports for all 23 verticals.
- `sample_zips/<slug>_sample_pack.zip`: Ready-to-download `.zip` bundles for every vertical.
- `verify_catalog.py`: Automated catalog integrity verifier (`11/11 PASS`).

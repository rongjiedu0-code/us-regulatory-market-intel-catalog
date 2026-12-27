# US Regulatory & Market Intelligence Catalog (23 Audited B2B Databases)

Live Interactive Portal: **https://rongjiedu0-code.github.io/us-regulatory-market-intel-catalog/**  
Hugging Face Dataset Mirror: **https://huggingface.co/datasets/rongjiedu/us-regulatory-market-intel-samples**

An independently red-team audited portfolio of **23 institutional US regulatory & market intelligence databases** spanning **996,843 verified base records** across **91 normalized DuckDB tables** (`46,138 / 46,138` verification checks PASS).

## What's Inside This Repository

- `index.html`: Self-contained interactive catalog portal (filterable by sector, cadence, record count, and key metrics).
- `catalog.json` & `CATALOG_MANIFEST.json`: Machine-readable catalog index and SHA-256 checksums for all 23 free sample packs.
- `samples/<slug>/`: Clean CSV/JSON evaluation slices, schema docs, and SQL starter queries for all 23 verticals.
- `sample_zips/<slug>_sample_pack.zip`: Ready-to-download `.zip` bundles for every vertical.
- `verify_catalog.py`: Automated catalog integrity verifier (`11/11 PASS`).

## 23 Audited Verticals

FDA Warning Letters & Recalls · SEC 8-K Cybersecurity · US Treasury OFAC Sanctions · US FTC Privacy/Data/AI Orders · HHS OCR HIPAA · SEC AAER Forensic Accounting · CFPB Enforcement · EPA Federal Enforcement · NHTSA Vehicle Recalls · CPSC Consumer Recalls · OSHA Severe Injuries · SEC Form D Private Capital Markets · US Federal AI/Cyber/Cloud Prime Contracting · Biotech/Pharma Phase 2/3 ClinicalTrials · FDA 510(k) Medical Devices · FAA Airworthiness Directives · FDIC Banking System Health & CRE · NOAA Catastrophe Loss & P&C Risk · FDA Orange Book Patent Cliffs · NIH SBIR/STTR Biotech Grants · CMS Medicare Hospital Quality & HRRP/HACRP · CMS Medicare Drug Spending + Orange Book Crosswalk · NSF SBIR/STTR Deep-Tech Startup Grants.

## Licensing & Commercial Access

Public sample packs and the catalog portal are released under **CC-BY-NC-4.0** for evaluation. Full normalized DuckDB databases (996,843 verified records) and automated weekly/monthly delta feeds are available for commercial licensing.

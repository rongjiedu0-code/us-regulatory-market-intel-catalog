# Pricing & Commercial License — US NOAA Storm Events County-Level Catastrophe & P&C Insurance Loss DB

## 1. Commercial Delivery & Pricing Tiers

| Tier | Price | Seats / Usage | Delivery Formats | Refresh Cadence |
|---|---:|---|---|---|
| **Single-Seat Historical Snapshot** | **$1,490** (one-time) | 1 internal analyst / researcher | DuckDB, SQLite, Parquet, CSV, Data Dictionary, Buyer Report, Offline Explorer | Point-in-time audited snapshot |
| **Team Annual Subscription** | **$4,500/yr** | Up to 10 internal seats + internal BI/warehouse ingestion | All formats + incremental diff tables + SHA-256 audit log | Monthly automated official-source refresh |
| **Enterprise Multi-DB & Crosswalk** | **$11,500/yr** | Organization-wide internal & production model rights | All formats + custom entity crosswalks + vertical bundle discounts (up to 35% off) | Monthly / event-driven refresh + SLA |

### Available Cross-Linked Multi-DB Bundles
- **Pharma & Healthcare Alpha Bundle (8 DBs)**: CMS Medicare Drug Spending × FDA Orange Book Patent Cliffs + ClinicalTrials.gov Phase 2/3 + FDA 510(k) + CMS Hospitals + NIH SBIR + FDA Warning Letters + HIPAA.
- **Financial & Private Capital Risk Bundle (5 DBs)**: FDIC Bank Call Reports + SEC Form D Private Placements + SEC AAER + CFPB Enforcement + SEC Item 1.05 Cyber.
- **Federal GovCon & Deep-Tech Capital Bundle (2 DBs)**: USAspending Federal IT/AI/Cyber/Cloud Prime Contracts + NSF SBIR/STTR Deep-Tech Commercial Grants.
- **Safety, Enforcement & Catastrophe Risk Bundle (8 DBs)**: NOAA Storm Events Cat Risk + FAA AD + NHTSA Recalls + CPSC Recalls + OSHA Severe Injuries + OFAC + FTC + EPA.

---

## 2. Free 100-Row Sample Pack — Commercial Evaluation License

This sample pack (`b2b-noaa-catrisk-intel_sample_pack.zip`) is provided strictly for **internal evaluation, schema inspection, and due diligence** by prospective institutional buyers.

- **Permitted**: Internal inspection, loading into local DuckDB/Python/SQL/BI tools to evaluate schema quality, completeness, entity normalization, and audit fidelity.
- **Restricted**: Redistribution, resale, public republishing of the derivative normalized tables as a competing dataset, or production commercial deployment without an active Snapshot, Team, or Enterprise license.
- **Underlying Public Data**: All underlying raw records originate from official U.S. government public datasets (NOAA National Centers for Environmental Information (NCEI Storm Events)). Our copyright and commercial license cover the entity-resolution pipelines, deduplication reconciliations, domain taxonomies, cross-database crosswalks, QA verification gates, and analytical reports.
- **Provenance & Audit Guarantee**: Every full delivery includes `raw/manifest.json` with SHA-256 hashes of the archived official government source files and deterministic `verify.py` verification scripts (33/33 PASS).

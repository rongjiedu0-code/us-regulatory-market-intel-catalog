# FDA Compliance & Enforcement Intelligence Briefing (2024–2026 Multi-Year Edition)

**Prepared from:** `fda_intel.duckdb` (Phase 3 Verified Dataset)  
**Coverage Window:** January 26, 2024 – December 15, 2026 (**455 Warning Letters**, **1,095 Violations**, **327 openFDA Recall Cross-Links**, **32 Countries**)  
**Verification Standard:** `verify.py` deterministic audit gate — **13,607 / 13,607 checks passed (100.0%, 0 failures)**; every violation quote is a verified literal substring of archived official `fda.gov` text with SHA-256 provenance.

---

## Executive Summary: 3 Structural Multi-Year Findings (2024–2026)

### 1. Incoming Component Testing (`21 CFR 211.84(d)(1)`) Surged to #1 Overall Across Pharma cGMP
Across all 455 letters, **`21 CFR 211.84(d)(1)`** (failure to test each lot of components for identity, purity, and high-risk contaminants such as diethylene glycol / ethylene glycol rather than relying unverified on supplier CoAs) is the **#1 most cited regulation** (**55 letters** across all categories; **54 Drugs letters**), ahead of **CAPA / Failure Investigations (`21 CFR 211.192`, 53 letters)**, **Sterile Contamination Controls (`21 CFR 211.113(b)`, 46 letters)**, and **Process Validation (`21 CFR 211.100(a)`, 39 letters)**.
- **Buyer Implication:** Pharmaceutical sponsors, CDMOs, and OTC/API importers face heightened FDA scrutiny on raw-material supplier qualification and DEG/EG testing. Supplier audit checklists must verify independent lot-level identity testing rather than paper CoA acceptance.

### 2. Sterile Compounding Enforcement Accelerated Sharply (6 -> 14 -> 34 Letters) with Multi-Year Repeat Offenders
Compounding (503A/503B) Warning Letters rose steeply across the 2024–2026 sample (**6 letters in 2024**, **14 in 2025**, **34 in 2026**; **54 total**, **133 violations**). **Sterility & Contamination** is the #2 violation category overall (**243 violations across 147 letters, 32.3%**), and `21 CFR 211.113(b)` alone appears in **22 Compounding letters (40.7%)** and **19 Drugs letters**.
- **Repeat Offender Spotlight:** **Empower Clinic Services, LLC dba Empower Pharmacy** (United States, Compounding) appears twice in the multi-year archive (**2025-04-02** and **2026-09-18**), illustrating persistent FDA follow-up on high-volume 503A/503B sterile compounders.

### 3. Foreign Facility Risk Remains Heavily Skewed Toward Critical Severity & Import Alerts (India & China Lead)
Non-US facilities account for **132 of 455 letters (29.0%)** spanning **31 foreign countries**, led by **India (33 letters, 23 Critical — 69.7%)** and **China (32 letters, 23 Critical — 71.9%)**, followed by South Korea (8), Canada (6), Germany (5), and Japan (4). By comparison, US facilities show a **44.0% Critical rate (142 / 323)**.
- **Import Alert & Recall Linkages:** **77 letters** carry explicit **Import Alert** signals across 2024–2026 (30 in 2024, 13 in 2025, 34 in 2026). Cross-linking against live openFDA enforcement APIs surfaces **327 verified recalls across 96 Warning Letters (21.1% of dataset)**, including **49 Class I (highest-risk) recalls** across 23 firms.

---

## Multi-Year Enforcement Trend Table (2024–2026)

| Year | Letters | Violations | Critical Letters | Non-US Letters | Import Alert Letters | Repeat Violation Letters | Data Integrity Letters |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **2024** | 110 | 283 | 62 (56.4%) | 47 (42.7%) | 30 | 5 | 3 |
| **2025** | 133 | 303 | 58 (43.6%) | 20 (15.0%) | 13 | 4 | 1 |
| **2026** | 212 | 509 | 105 (49.5%) | 65 (30.7%) | 34 | 14 | 9 |
| **Total** | **455** | **1,095** | **225 (49.5%)** | **132 (29.0%)** | **77** | **23** | **13** |

---

## Top 10 Most Violated `21 CFR` Sections (Verified in Raw Text)

| Rank | `21 CFR` Section | Letters Cited | Primary Domain | Regulatory Focus |
| :---: | :--- | ---: | :--- | :--- |
| 1 | `21 CFR 211.84(d)(1)` | 55 | Drugs | Incoming component identity & purity testing (DEG/EG, CoA verification) |
| 2 | `21 CFR 211.192` | 53 | Drugs | Thorough investigation of unexplained discrepancies / OOS batches |
| 3 | `21 CFR 211.113(b)` | 46 | Compounding / Drugs | Written procedures to prevent microbiological contamination of sterile products |
| 4 | `21 CFR 211.100(a)` | 39 | Drugs | Written production & process control procedures / process validation |
| 5 | `21 CFR 211.165(a)` | 24 | Drugs | Finished drug product release testing for identity & strength |
| 6 | `21 CFR 211.166(a)` | 21 | Drugs | Written stability testing program to assess drug product stability |
| 7 | `21 CFR 211.160(b)` | 20 | Drugs | Scientifically sound laboratory controls, specifications, and test procedures |
| 8 | `21 CFR 820.100(a)` | 19 | Devices | Medical device Corrective and Preventive Action (CAPA) procedures |
| 9 | `21 CFR 211.194(a)` | 15 | Drugs | Complete laboratory testing records & raw analytical data retention |
| 10 | `21 CFR 211.22(a)` | 14 | Drugs | Quality Control Unit (QCU) authority & oversight responsibilities |

---

## Top Violation Categories Across All 455 Letters

| Violation Category | Violations | Letters Affected | % of All Letters |
| :--- | ---: | ---: | ---: |
| **CGMP General** | 305 | 211 | 46.4% |
| **Sterility & Contamination** | 243 | 147 | 32.3% |
| **Validation** | 123 | 102 | 22.4% |
| **CAPA** | 89 | 84 | 18.5% |
| **Supplier & Import Controls** | 84 | 76 | 16.7% |
| **Quality System & Complaints** | 74 | 65 | 14.3% |
| **Unapproved New Drug** | 80 | 60 | 13.2% |
| **Labeling** | 56 | 49 | 10.8% |
| **Clinical Trials** | 26 | 17 | 3.7% |
| **Data Integrity** | 13 | 13 | 2.9% |

---

## High-Severity openFDA Class I Recall Cross-Links (Selected)

Cross-linking the 455 Warning Letter recipients against live openFDA `drug`, `device`, and `food` enforcement endpoints identified **327 verified recall events across 96 Warning Letters**, including **49 Class I recalls** (reasonable probability of serious adverse health consequences or death):

| Company | Country | Product Category | WL Issue Date | Class I Recalls | Sample openFDA Recall Reason |
| :--- | :--- | :--- | :--- | ---: | :--- |
| **Moonlight Packing Corporation** | United States | Food | 2026-04-20 | 5 | Potential contamination with *Listeria monocytogenes* |
| **Middlefield Original Cheese Cooperative** | United States | Food | 2026-03-06 | 5 | Potential *Listeria monocytogenes* in cheese |
| **Kingdom Creamery of Vermont LLC** | United States | Food | 2024-12-26 | 5 | Potential *Listeria monocytogenes* contamination |
| **Abbott Diabetes Care, Inc.** | United States | Devices | 2026-01-23 | 4 | Blood glucose meter inaccurate reading at extreme glucose levels |
| **California Dairies, Inc.** | United States | Food | 2026-07-24 | 3 | Potential contamination with *Salmonella* |
| **The Kroger Company** | United States | Food | 2025-12-12 | 3 | Possible Hepatitis A contamination |
| **Fresenius Kabi USA LLC** | Germany | Drugs | 2026-09-22 | 2 | Incorrect latex-free stopper labeling on injectable vials |
| **SCA Pharmaceuticals, LLC** | United States | Compounding | 2026-09-14 | 2 | Presence of particulate matter in vancomycin vials |

---

## How Buyers Use This Dataset

- **Pharma / Biotech Vendor & CDMO Qualification:** Screen suppliers and contract manufacturers in seconds across 32 countries before signing quality agreements.
- **MedTech QA/RA & CAPA Benchmarking:** Track CDRH enforcement across `21 CFR 820.100(a)`, `820.30(g)`, `820.198(a)`, and the February 2026 QMSR (ISO 13485:2016) transition.
- **Life Sciences M&A & PE Due Diligence:** Quantify historical Warning Letter severity, Import Alert exposure, repeat-offender risk, and Class I/II recall history with 100% verbatim source provenance.
- **Self-Service Exploration:** Open `explorer/index.html` (backed by `explorer/data.json`) in any static host (Cloudflare Pages / GitHub Pages) for instant zero-backend filtering, verbatim quote inspection, and CSV export.

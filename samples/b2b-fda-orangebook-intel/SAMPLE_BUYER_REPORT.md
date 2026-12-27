# US Small-Molecule Patent Cliffs, Patent Thickets & Generic Competition Intelligence Brief

**Edition**: Official FDA Orange Book December 2026 Bulk Release (`EOBZIP_2026_11.zip`, Last-Modified Dec 11, 2026)  
**As-Of Valuation Date**: December 27, 2026  
**Prepared For**: Pharma/Biotech BD&L Teams, Healthcare Hedge Funds, Generic Drug Manufacturers, Patent Litigation Counsel & PBM Formulary Analytics  
**Data Integrity**: 100% full-population ingestion (49,166 products · 22,833 patent listings · 2,480 exclusivity listings · 0 orphan records · 36/36 `verify.py` checks passed)

---

## Executive Summary

Analysis of the complete live US FDA Orange Book small-molecule universe — with strict **base-patent deduplication (stripping `*PED` pediatric extension suffixes)**, **exclusion of `delist_flag = 'Y'` patents**, **`*PED` substance-patent flag inheritance**, and **exact `(ingredient, df_route)` generic competition matching** — reveals a deeper **2027–2030 Loss-of-Exclusivity (LOE) wave** than ingredient-only screens detect:

- **Marketed Innovator Universe**: **2,589** active marketed NDAs (`RX`/`OTC`), of which **1,092 (42.2%)** carry at least one active non-delisted Orange Book base patent (`>= 2026-12-27`) and **458 (17.7%)** carry active FDA regulatory exclusivity. Across all 2,589 active NDAs, **1,194 (46.1%)** currently face **zero approved generic ANDAs** sharing their exact active ingredient, dosage form, and route (`df_route`).
- **2027–2030 US Patent Cliff Wave**: **237** active NDAs reach their effective Orange Book LOE between **2027 and 2030**, including **122 zero-generic monopoly NDAs** (`is_monopoly_cliff_2027_2030 = true`) — capturing major specialty/extended-release/device franchises (e.g., **Mirena**, **OxyContin**, **Nucynta ER**, **Iluvien**, **Nayzilam**, **Onureg**) that naive ingredient-only screens miss.
- **Second Wave Accelerates in 2031–2035**: An additional **356** active NDAs — including **250 monopoly NDAs** — reach effective LOE in 2031–2035.
- **True Deduplicated Patent Thickets & Evergreening**: After stripping `*PED` double-counts and delisted patents, top franchises still deploy **30–154 distinct active base patents** per NDA (led by Axsome's **Auvelity** at 154, **Symbravo** at 97, Amicus's **Galafold** at 65, and AbbVie's **Imbruvica** at 38/34/31 across formulations). Secondary patents extend Orange Book coverage **12 to 17+ years** past pediatric-adjusted drug-substance expiration (e.g., **Lynkuet** +17.66 yrs, **Otezla XR** +14.28 yrs, **Lynparza** +14.13 yrs, **Cardamyst** +14.07 yrs).

> **Scope Note**: The FDA Orange Book covers small-molecule NDAs and ANDAs. Biologics (BLAs) and biosimilars are governed by the FDA Purple Book and are excluded from Orange Book counts.

---

## 1. The 2027–2035 US Small-Molecule Patent Cliff Wave

The table below tracks every active marketed NDA by its **Effective LOE Year** (`MAX(latest_active_patent_exp, latest_active_exclusivity_exp)`), separating **Monopoly NDAs** (0 approved ANDAs on the exact `(ingredient, df_route)`) from **Genericized NDAs** (>=1 approved same-`df_route` ANDA):

| Effective LOE Year | Total NDAs Reaching LOE | Monopoly NDAs (0 ANDAs) | Genericized NDAs (>=1 ANDA) | Distinct Active Base Patents in Cohort |
|---:|---:|---:|---:|---:|
| **2027** | 47 | **18** | 29 | 66 |
| **2028** | 66 | **31** | 35 | 105 |
| **2029** | 68 | **39** | 29 | 156 |
| **2030** | 56 | **34** | 22 | 222 |
| **Subtotal 2027–2030** | **237** | **122** | **115** | **549** |
| **2031** | 82 | **58** | 24 | 362 |
| **2032** | 68 | **44** | 24 | 301 |
| **2033** | 69 | **44** | 25 | 419 |
| **2034** | 71 | **53** | 18 | 436 |
| **2035** | 66 | **51** | 15 | 450 |
| **Subtotal 2031–2035** | **356** | **250** | **106** | **1,968** |

---

## 2. Top Monopoly NDAs Facing 2027–2030 Patent Cliffs (Zero Approved Same-DF;Route ANDAs)

| Rank | NDA | Trade Name | Active Ingredient | Sponsor | Active Base Patents | Substance Patent Exp | Effective LOE | Active Exclusivities |
|---:|---|---|---|---|---:|---|---|---|
| 1 | `022272` | **OXYCONTIN** | OXYCODONE HYDROCHLORIDE | KNOA PHARMA LLC | **15** | — | **2030-03-29** | — |
| 2 | `206406` | **ENVARSUS XR** | TACROLIMUS | VELOXIS PHARMACEUTICALS INC | **10** | — | **2028-08-30** | — |
| 3 | `213690` | **ZILXI** | MINOCYCLINE HYDROCHLORIDE | JOURNEY MEDICAL CORP | **10** | — | **2030-10-01** | — |
| 4 | `203188` | **KALYDECO** | IVACAFTOR | Vertex Pharmaceuticals | **9** | 2027-11-20 | **2030-02-13** | ODE|PED |
| 5 | `202192` | **JAKAFI** | RUXOLITINIB PHOSPHATE | Incyte | **8** | 2028-12-12 | **2029-03-22** | ODE|PED |
| 6 | `214096` | **TEPMETKO** | TEPOTINIB HYDROCHLORIDE | Merck KGaA / EMD Serono | **8** | 2030-03-19 | **2030-03-19** | ODE |
| 7 | `206500` | **VARUBI** | ROLAPITANT HYDROCHLORIDE | TERSERA THERAPEUTICS LLC | **7** | 2028-08-19 | **2029-10-09** | — |
| 8 | `208462` | **NINLARO** | IXAZOMIB CITRATE | Takeda | **7** | 2029-11-20 | **2029-11-20** | — |
| 9 | `205435` | **SIVEXTRO** | TEDIZOLID PHOSPHATE | Merck | **7** | 2030-12-31 | **2030-12-31** | 3YR_CLINICAL |
| 10 | `205436` | **SIVEXTRO** | TEDIZOLID PHOSPHATE | Merck | **7** | 2030-12-31 | **2030-12-31** | 3YR_CLINICAL |
| 11 | `021964` | **RELISTOR** | METHYLNALTREXONE BROMIDE | Bausch Health | **6** | — | **2030-12-31** | — |
| 12 | `211415` | **QUZYTTIR** | CETIRIZINE HYDROCHLORIDE | ESTEVE PHARMACEUTICALS SA | **5** | — | **2030-02-28** | — |
| 13 | `204370` | **VRAYLAR** | CARIPRAZINE HYDROCHLORIDE | AbbVie | **5** | 2030-03-17 | **2030-03-17** | 3YR_CLINICAL|MISC_EXCLUSIVITY|PED |
| 14 | `213026` | **AMONDYS 45** | CASIMERSEN | Sarepta Therapeutics | **5** | 2030-11-12 | **2030-11-12** | ODE |
| 15 | `203975` | **ANORO ELLIPTA** | UMECLIDINIUM BROMIDE; VILANTEROL TRIFENATATE | GSK | **5** | 2027-12-18 | **2030-11-29** | — |
| 16 | `211321` | **NAYZILAM** | MIDAZOLAM | UCB | **4** | — | **2028-01-18** | — |
| 17 | `207071` | **FINACEA** | AZELAIC ACID | LEO PHARMA AS | **4** | — | **2029-02-28** | — |
| 18 | `204353` | **INVOKAMET** | CANAGLIFLOZIN; METFORMIN HYDROCHLORIDE | Johnson & Johnson | **4** | 2029-08-26 | **2030-07-06** | 3YR_CLINICAL|PED |
| 19 | `204017` | **TWIRLA** | ETHINYL ESTRADIOL; LEVONORGESTREL | AGILE THERAPEUTICS INC | **3** | — | **2028-08-26** | — |
| 20 | `206756` | **STIOLTO RESPIMAT** | OLODATEROL HYDROCHLORIDE; TIOTROPIUM BROMIDE | Boehringer Ingelheim | **3** | 2027-01-19 | **2028-09-13** | — |

---

## 3. Deepest Patent Thickets & Secondary Evergreening Gaps

### A. Deepest Active Patent Thickets (Top 12 NDAs — Deduplicated Base Patents)

| Rank | NDA | Trade Name | Sponsor | Active Base Patents | Total Base Patents | Substance Exp | Effective LOE | Evergreening Gap | Same-DF;Route ANDAs |
|---:|---|---|---|---:|---:|---|---|---:|---:|
| 1 | `215430` | **AUVELITY** | Axsome Therapeutics | **154** | 154 | — | 2043-11-28 | — | 0 |
| 2 | `215431` | **SYMBRAVO** | Axsome Therapeutics | **97** | 97 | — | 2045-03-10 | — | 0 |
| 3 | `208623` | **GALAFOLD** | AMICUS THERAPEUTICS US LLC | **65** | 66 | 2039-03-17 | 2042-01-11 | +2.82 yrs | 0 |
| 4 | `202057` | **VASCEPA** | AMARIN PHARMACEUTICALS IRELAND LTD | **61** | 61 | — | 2033-06-28 | — | 11 |
| 5 | `211675` | **RINVOQ** | AbbVie | **45** | 45 | 2036-10-17 | 2038-03-09 | +1.39 yrs | 0 |
| 6 | `213973` | **QINLOCK** | DECIPHERA PHARMACEUTICALS LLC | **42** | 42 | 2034-05-15 | 2042-10-06 | +8.39 yrs | 0 |
| 7 | `210563` | **IMBRUVICA** | AbbVie | **38** | 38 | 2034-04-30 | 2036-09-03 | +2.35 yrs | 0 |
| 8 | `211230` | **SUNOSI** | Axsome Therapeutics | **37** | 42 | 2038-11-01 | 2042-12-30 | +4.16 yrs | 1 |
| 9 | `205552` | **IMBRUVICA** | AbbVie | **34** | 34 | 2034-04-30 | 2035-04-24 | +0.98 yrs | 1 |
| 10 | `217660` | **TRIKAFTA (COPACKAGED)** | Vertex Pharmaceuticals | **33** | 34 | 2037-12-08 | 2038-07-17 | +0.61 yrs | 0 |
| 11 | `210365` | **EPIDIOLEX** | Jazz Pharmaceuticals | **33** | 33 | 2039-04-26 | 2042-09-24 | +3.41 yrs | 0 |
| 12 | `214755` | **LUMRYZ** | Alkermes | **33** | 33 | — | 2042-03-16 | — | 0 |

### B. Widest Evergreening Gaps (Secondary Patents Extending Past Pediatric-Adjusted Core Substance Patent)

| Rank | NDA | Trade Name | Sponsor | Active Base Patents | Core Substance Exp | Latest Active Patent Exp | Evergreening Gap | Same-DF;Route ANDAs |
|---:|---|---|---|---:|---|---|---:|---:|
| 1 | `219469` | **LYNKUET** | Bayer | 6 | 2027-09-15 | 2045-05-14 | **+17.66 yrs** | 0 |
| 2 | `202714` | **KYPROLIS** | Amgen | 5 | 2027-01-20 | 2041-10-29 | **+14.77 yrs** | 2 |
| 3 | `210745` | **OTEZLA XR** | Amgen | 5 | 2028-08-16 | 2042-11-27 | **+14.28 yrs** | 0 |
| 4 | `208558` | **LYNPARZA** | AstraZeneca | 11 | 2027-09-08 | 2041-10-25 | **+14.13 yrs** | 0 |
| 5 | `218571` | **CARDAMYST** | MILESTONE PHARMACEUTICALS USA INC | 6 | 2028-06-19 | 2042-07-15 | **+14.07 yrs** | 0 |
| 6 | `220073` | **ELIQUIS SPRINKLE** | Bristol Myers Squibb | 2 | 2027-05-21 | 2041-05-22 | **+14.00 yrs** | 0 |
| 7 | `219616` | **AVMAPKI FAKZYNJA CO-PACK (COPACKAGED)** | VERASTEM INC | 7 | 2029-08-21 | 2042-12-29 | **+13.36 yrs** | 0 |
| 8 | `214324` | **TYVASO DPI** | United Therapeutics | 10 | 2028-12-15 | 2042-02-03 | **+13.14 yrs** | 0 |
| 9 | `022387` | **TYVASO** | United Therapeutics | 8 | 2028-12-15 | 2042-02-03 | **+13.14 yrs** | 0 |
| 10 | `217389` | **OHTUVAYRE** | Merck | 6 | 2031-08-21 | 2044-06-25 | **+12.85 yrs** | 0 |
| 11 | `219908` | **REVTORPYK** | CELCUITY INC | 7 | 2029-12-17 | 2042-08-31 | **+12.70 yrs** | 0 |
| 12 | `213498` | **PONVORY** | VANDA PHARMACEUTICALS INC | 6 | 2032-05-06 | 2044-12-24 | **+12.64 yrs** | 0 |

---

## 4. Sponsor Benchmarks: Patent-Cliff Exposure, Thicket Depth & Generic Scale

### A. Top Innovator Sponsors by 2027–2030 Monopoly Cliff Exposure

| Rank | Sponsor | Active NDAs | Protected NDAs | 2027–2030 Monopoly Cliffs | Active Base Patents | Avg Thicket Depth |
|---:|---|---:|---:|---:|---:|---:|
| 1 | **GSK** | 49 | 22 | **7** | 75 | 3.41 |
| 2 | **Johnson & Johnson** | 42 | 27 | **6** | 135 | 5.00 |
| 3 | **Merck** | 34 | 27 | **6** | 89 | 3.30 |
| 4 | **Azurity Pharmaceuticals** | 40 | 27 | **5** | 137 | 5.07 |
| 5 | **Bayer** | 44 | 19 | **5** | 85 | 4.47 |
| 6 | **Takeda** | 35 | 18 | **5** | 75 | 4.17 |
| 7 | **Pfizer** | 163 | 29 | **3** | 111 | 3.83 |
| 8 | **Viatris** | 59 | 6 | **3** | 19 | 3.17 |
| 9 | **GE HealthCare** | 15 | 3 | **3** | 7 | 2.33 |
| 10 | **Bracco Diagnostics** | 19 | 1 | **3** | 3 | 3.00 |
| 11 | **AstraZeneca** | 32 | 20 | **2** | 121 | 6.05 |
| 12 | **Boehringer Ingelheim** | 21 | 16 | **2** | 120 | 7.50 |
| 13 | **MAYNE PHARMA LLC** | 9 | 9 | **2** | 98 | 10.89 |
| 14 | **HARROW EYE LLC** | 17 | 10 | **2** | 35 | 3.50 |
| 15 | **Sarepta Therapeutics** | 3 | 3 | **2** | 11 | 3.67 |

### B. Deepest Corporate Patent Portfolios (By Total Deduplicated Active Base Patents)

| Rank | Sponsor | Active NDAs | Protected NDAs | Active Base Patents | Active Exclusivities | Avg Thicket Depth |
|---:|---|---:|---:|---:|---:|---:|
| 1 | **AbbVie** | 75 | 35 | **317** | 30 | 9.06 |
| 2 | **Axsome Therapeutics** | 3 | 3 | **288** | 2 | 96.00 |
| 3 | **Gilead Sciences** | 30 | 24 | **198** | 31 | 8.25 |
| 4 | **Vertex Pharmaceuticals** | 9 | 9 | **187** | 27 | 20.78 |
| 5 | **Bausch Health** | 90 | 24 | **159** | 1 | 6.63 |
| 6 | **Novartis** | 60 | 29 | **146** | 47 | 5.03 |
| 7 | **Azurity Pharmaceuticals** | 40 | 27 | **137** | 2 | 5.07 |
| 8 | **Johnson & Johnson** | 42 | 27 | **135** | 30 | 5.00 |
| 9 | **AstraZeneca** | 32 | 20 | **121** | 36 | 6.05 |
| 10 | **Boehringer Ingelheim** | 21 | 16 | **120** | 5 | 7.50 |
| 11 | **Pfizer** | 163 | 29 | **111** | 32 | 3.83 |
| 12 | **MAYNE PHARMA LLC** | 9 | 9 | **98** | 0 | 10.89 |
| 13 | **VANDA PHARMACEUTICALS INC** | 6 | 6 | **91** | 5 | 15.17 |
| 14 | **Merck** | 34 | 27 | **89** | 29 | 3.30 |
| 15 | **Bayer** | 44 | 19 | **85** | 10 | 4.47 |

### C. Largest Generic Manufacturers (By Active Approved ANDAs)

| Rank | Sponsor | Active ANDAs | Active NDAs | Total Product Listings |
|---:|---|---:|---:|---:|
| 1 | **Aurobindo** | **612** | 4 | 1,540 |
| 2 | **Teva** | **558** | 35 | 4,060 |
| 3 | **Zydus** | **389** | 3 | 1,128 |
| 4 | **Hikma** | **348** | 38 | 1,193 |
| 5 | **Amneal** | **340** | 12 | 1,109 |
| 6 | **Dr. Reddy's** | **298** | 9 | 740 |
| 7 | **Chartwell** | **281** | 7 | 1,228 |
| 8 | **Alembic** | **219** | 3 | 541 |
| 9 | **Fresenius Kabi** | **218** | 38 | 582 |
| 10 | **Sun Pharma** | **214** | 18 | 1,520 |
| 11 | **Viatris** | **211** | 59 | 871 |
| 12 | **Sandoz** | **206** | 33 | 747 |

---

## 5. Regulatory Exclusivity Landscape (`>= 2026-12-27`)

| Exclusivity Category | Total Listings | Active Listings | Active NDAs Protected |
|---|---:|---:|---:|
| **ODE** | 712 | **587** | 222 |
| **NCE** | 457 | **369** | 173 |
| **PED** | 347 | **268** | 69 |
| **3YR_CLINICAL** | 365 | **247** | 126 |
| **NEW_INDICATION** | 247 | **180** | 71 |
| **MISC_EXCLUSIVITY** | 197 | **132** | 42 |
| **GAIN** | 46 | **46** | 37 |
| **CGT** | 44 | **8** | 6 |
| **OTHER** | 65 | **4** | 3 |

---

## 6. Molecule Competition Structure (2,775 Unique Active Ingredients)

| Market Structure | Unique Ingredients | Active NDAs | Active ANDAs |
|---|---:|---:|---:|
| **Discontinued / Off-Market** | 858 | 0 | 0 |
| **Monopoly Innovator** | 700 | 840 | 0 |
| **Generic-Only / Legacy** | 369 | 0 | 2,442 |
| **Hyper-Competitive Commodity (10+)** | 318 | 917 | 6,198 |
| **Duopoly / Limited Generic (1-3)** | 278 | 428 | 524 |
| **Competitive Generic (4-9)** | 252 | 407 | 1,601 |

---

## 7. Verification & Audit Summary

- **5-Way Exact Parity**: `fda_orangebook_intel.duckdb`, `fda_orangebook_intel.sqlite`, `data/*.parquet`, `data/nda_loe_calendar.jsonl`, `explorer/data.json`, and `reports/analytics_summary.json` are 100% synchronized.
- **Automated Regression Suite (`verify.py`)**: **36/36 checks PASSED (100.0%, 0 failures)**, including raw SHA-256 checksums, 0 orphan foreign keys, `*PED` base-patent deduplication, `delist_flag = 'Y'` exclusion, `*PED` substance-flag inheritance, exact `(ingredient, df_route)` ANDA competition matching, divested spin-off separation (Sandoz, Alcon, Haleon, Kenvue, Organon, Viatris, Merck KGaA), top-15 thicket & cliff raw spot-checks, and `node --check` on `explorer/index.html`.

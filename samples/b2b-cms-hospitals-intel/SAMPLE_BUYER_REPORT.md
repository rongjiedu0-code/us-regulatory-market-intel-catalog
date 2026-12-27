# Executive Intelligence Brief: US Medicare Hospital Quality, HRRP & HACRP Financial Penalty Exposure (FY 2026)

**Prepared from**: `US CMS Medicare Hospital Quality, HRRP & HACRP Financial Penalty Intelligence DB` (`cms_hospitals_intel.duckdb`)  
**Primary Data Sources**: Official US HHS/CMS Provider Data Catalog — Hospital General Information (`xubh-q36u`, modified `2026-10-26`), HRRP (`9n3s-kdb3`, modified `2026-01-26`), HACRP FY 2026 (`yq43-i98g`, modified `2026-01-26`), and MSPB (`rrqw-56er`, modified `2026-10-19`).  
**Verification Status**: 34/34 deterministic verification checks passed (100.0% raw-to-DB parity; see `reports/audit.json`).

---

## 1. Executive Summary & National KPIs

Across the full population of **5,435 US Medicare-certified hospitals**, Medicare quality and reimbursement penalties remain heavily concentrated among IPPS acute care providers. Combining CMS Star Ratings, HRRP excess readmission ratios, HACRP 1% Medicare payment reductions, and MSPB episode spending exposes a high-priority cohort of **604 High-Distress hospitals (3+ distress flags)** and **148 Maximum-Distress hospitals (4/4 flags)** that simultaneously suffer from low consumer quality ratings, federal readmission penalties, a 1% HACRP Medicare cut, and above-median episode costs.

| National KPI | Verified Value | Scope / Denominator |
|---|---:|---|
| **Total Medicare-Certified Hospitals** | **5,435** | 100% of CMS `xubh-q36u` (0 duplicates) |
| **Star-Rated Hospitals** | **3,166** (58.25%) | Mean **3.2075 stars**; 2,269 unrated (CAH, Psych, Children's, etc.) |
| **Low-Star Hospitals (1–2 Stars)** | **857** | **27.07%** of rated hospitals (198 one-star, 659 two-star) |
| **High-Star Hospitals (4–5 Stars)** | **1,328** | **41.95%** of rated hospitals (944 four-star, 384 five-star) |
| **HRRP-Penalized Hospitals (in Master)** | **2,336** | **83.31%** of 2,804 evaluated hospitals (`ERR > 1.0000` on >=1 condition) |
| **HACRP 1% Medicare Cut (in Master)** | **713** | **23.97%** of 2,975 evaluated hospitals (719 in raw FY 2026 CSV) |
| **Dual-Penalized (HRRP + HACRP 1% Cut)** | **571** | Simultaneously hit by readmission penalty AND 1% HACRP cut |
| **MSPB Above National Median (`> 1.00`)** | **1,178** | **41.25%** of 2,856 scored hospitals (national mean **0.9907**) |
| **High-Distress Targets (`3+` Flags)** | **604** | **456** with 3 flags + **148** with maximum 4/4 flags |

---

## 2. National CMS Star Rating & Composite Distress Distribution

### CMS Overall Hospital Star Rating Distribution
| Star Rating | Hospitals | % of Total (5,435) | % of Rated (3,166) |
|---|---:|---:|---:|
| **1 Star** | 198 | 3.64% | 6.25% |
| **2 Stars** | 659 | 12.13% | 20.81% |
| **3 Stars** | 981 | 18.05% | 30.99% |
| **4 Stars** | 944 | 17.37% | 29.82% |
| **5 Stars** | 384 | 7.07% | 12.13% |
| **Not Available** | 2,269 | 41.75% | — |

### Composite Distress Tier Distribution (0–4 Flags)
*(Flags: `is_low_star` [1–2 Stars], `hrrp_has_penalty`, `hacrp_payment_reduction`, `mspb_above_median`)*
- **0 Flags**: 2,679 hospitals (49.29% — includes non-IPPS exempt hospitals and clean performers)
- **1 Flag**: 1,180 hospitals (21.71%)
- **2 Flags**: 972 hospitals (17.88%)
- **3 Flags (High Distress)**: **456 hospitals** (8.39%)
- **4 Flags (Maximum Distress)**: **148 hospitals** (2.72% — prime turnaround & clinical-AI targets)

---

## 3. Ownership Gap Analysis: For-Profit vs. Non-Profit vs. Government

Comparing hospital performance by ownership reveals a striking structural divergence between consumer star ratings/cost efficiency and HACRP safety penalties:

| Ownership Group | Total | Rated | Avg Stars | % 1–2 Star | % 4–5 Star | HRRP Pen (% Eval) | HACRP 1% Cut (% Eval) | Dual Pen | Avg MSPB | High Distress (3+) | 4-Flag |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Voluntary Non-Profit** | 2,952 | 2,079 | **3.3160** | 22.22% | **45.70%** | 1,534 (84.29%) | 477 (25.60%) | 394 | 0.9859 | 342 | 90 |
| **Government (State / Local / Federal)** | 1,158 | 456 | 2.9189 | 36.62% | 31.36% | 320 (83.33%) | **136 (32.30%)** | 107 | 0.9808 | 104 | 25 |
| **Proprietary (For-Profit)** | 1,064 | 498 | **2.7871** | **43.78%** | 27.71% | **460 (85.34%)** | 93 (15.20%) | 68 | **1.0180** | 154 | 33 |
| **VA / DoD (Federal Health System)** | 164 | 112 | **4.1607** | 6.25% | **77.68%** | 0 (N/A) | 0 (N/A) | 0 | N/A | 0 | 0 |
| **Physician-Owned** | 80 | 18 | 3.5000 | 16.67% | 44.44% | **20 (35.71%)** | **5 (7.14%)** | 1 | 0.9605 | 4 | 0 |
| **Tribal** | 17 | 3 | 4.3333 | 0.00% | 66.67% | 2 (40.00%) | 2 (22.22%) | 1 | 0.8471 | 0 | 0 |

### Key Takeaways for Investors & Vendors
1. **Corporate For-Profit Quality, Readmission & Cost Deficit**: Once disaggregated from Physician-Owned specialty hospitals, corporate Proprietary (For-Profit) hospitals average **2.7871 stars** — a **0.53-star deficit** vs. Voluntary Non-Profits (3.3160) — with **43.78%** rated 1–2 stars (nearly **2×** Non-Profit's 22.22%), the **highest HRRP readmission penalty rate of any major ownership group (85.34%)**, and the **highest average MSPB cost ratio (1.0180)**. By contrast, **Physician-Owned** specialty hospitals average **3.5000 stars** with only **35.71%** HRRP and **7.14%** HACRP penalty rates.
2. **Civilian Safety-Net vs. VA/DoD & The HACRP Paradox**: Separating **VA / DoD (Federal Health System)** (164 hospitals, 4.1607 avg stars on 112 rated VA facilities, exempt from IPPS HRRP/HACRP) reveals that civilian **Government (State / Local / Federal)** safety-net hospitals average **2.9189 stars** and suffer the **highest HACRP 1% cut rate (32.30%)**, followed by **Voluntary Non-Profits (25.60%)** — together absorbing 613 of 713 HACRP cuts in master (86.0%). Corporate For-Profits sit at 15.20% HACRP despite worse stars/MSPB — making **Non-Profit and Civilian Government health systems the #1 enterprise buyer segment for HAI/sepsis prevention and clinical surveillance software**.

---

## 4. HRRP Readmission Penalty Concentration by Condition

Across all **18,330 raw HRRP rows** (3,055 IPPS hospitals × 6 statutory conditions), roughly **47%–50%** of evaluated hospitals exceed the `1.0000` Excess Readmission Ratio threshold in every single condition, resulting in **83.31%** of evaluated hospitals in `hospitals_master` receiving a penalty on at least one condition:

| Condition | Total Rows | Evaluated Hospitals | Penalized (`ERR > 1.0`) | Penalty Rate % | Mean ERR | Worst ERR |
|---|---:|---:|---:|---:|---:|---:|
| **CABG** (Coronary Artery Bypass Graft) | 3,055 | 878 | 438 | **49.89%** | 1.0018 | 1.4237 |
| **AMI** (Acute Myocardial Infarction) | 3,055 | 1,736 | 862 | **49.65%** | 1.0018 | 1.2639 |
| **HF** (Heart Failure) | 3,055 | 2,621 | **1,282** | 48.91% | 1.0014 | 1.3606 |
| **HIP-KNEE** (Elective Hip/Knee Arthroplasty) | 3,055 | 1,447 | 693 | 47.89% | **1.0040** | **1.6297** |
| **COPD** (Chronic Obstructive Pulmonary Disease) | 3,055 | 2,323 | 1,097 | 47.22% | 1.0011 | 1.2545 |
| **PN** (Pneumonia) | 3,055 | 2,715 | **1,271** | 46.81% | 1.0015 | 1.4255 |

- **Highest Volume Penalty Drivers**: **Heart Failure (1,282 penalized)**, **Pneumonia (1,271)**, and **COPD (1,097)** account for the broadest hospital-level exposure — ideal entry wedges for remote patient monitoring (RPM), transitional care management (TCM), and discharge-planning AI vendors.
- **Highest Tail-Risk Outlier**: **Hip/Knee Arthroplasty** exhibits the highest extreme Excess Readmission Ratio (**1.6297**) and highest mean ERR (**1.0040**).

---

## 5. Top-15 Maximum-Distress (4/4 Flags) Hospital Watchlist

Every facility below triggers **all 4 distress flags** simultaneously (1–2 Stars + HRRP Penalty + HACRP 1% Medicare Cut + MSPB > 1.00), ranked by penalized HRRP condition count and worst Excess Readmission Ratio. All 15 records were spot-checked directly against the 4 raw CMS CSVs in `verify.py` (0 discrepancies).

| CCN | Hospital Name | City, ST | Ownership | Stars | HRRP Pen | Max ERR | Penalized Conditions | HAC Score (1% Cut) | MSPB |
|---|---|---|---|---:|---:|---:|---|---:|---:|
| `220116` | **TUFTS MEDICAL CENTER** | BOSTON, MA | Voluntary Non-Profit | 2 | **6/6** | 1.3777 | AMI,CABG,COPD,HF,HIP-KNEE,PN | 1.1000 (Yes) | 1.03 |
| `330194` | **MAIMONIDES MEDICAL CENTER** | BROOKLYN, NY | Voluntary Non-Profit | 2 | **5/6** | 1.3011 | AMI,CABG,COPD,HF,PN | 0.5454 (Yes) | 1.07 |
| `220077` | **BAYSTATE MEDICAL CENTER** | SPRINGFIELD, MA | Voluntary Non-Profit | 2 | **5/6** | 1.2464 | AMI,CABG,COPD,HF,PN | 0.6795 (Yes) | 1.03 |
| `330028` | **RICHMOND UNIVERSITY MEDICAL CENTER** | STATEN ISLAND, NY | Voluntary Non-Profit | 1 | **5/5** | 1.2130 | AMI,COPD,HF,HIP-KNEE,PN | 0.8955 (Yes) | 1.01 |
| `050002` | **ST ROSE HOSPITAL** | HAYWARD, CA | Voluntary Non-Profit | 1 | **5/5** | 1.2013 | AMI,COPD,HF,HIP-KNEE,PN | 0.8753 (Yes) | 1.12 |
| `190160` | **GLENWOOD REGIONAL MEDICAL CENTER** | WEST MONROE, LA | Proprietary (For-Profit) | 2 | **5/6** | 1.1714 | AMI,COPD,HF,HIP-KNEE,PN | 0.4529 (Yes) | 1.08 |
| `050481` | **UCLA WEST VALLEY MEDICAL CENTER** | WEST HILLS, CA | Proprietary (For-Profit) | 2 | **5/6** | 1.1599 | AMI,CABG,COPD,HF,PN | 0.6598 (Yes) | 1.09 |
| `230020` | **BEAUMONT HOSPITAL - DEARBORN** | DEARBORN, MI | Voluntary Non-Profit | 2 | **5/6** | 1.1389 | AMI,COPD,HF,HIP-KNEE,PN | 0.9447 (Yes) | 1.05 |
| `450222` | **HCA HOUSTON HEALTHCARE CONROE** | CONROE, TX | Proprietary (For-Profit) | 2 | **5/5** | 1.1348 | AMI,CABG,COPD,HF,PN | 0.5000 (Yes) | 1.15 |
| `010016` | **SHELBY BAPTIST MEDICAL CENTER** | ALABASTER, AL | Voluntary Non-Profit | 2 | **5/6** | 1.1004 | AMI,CABG,HF,HIP-KNEE,PN | 0.6591 (Yes) | 1.02 |
| `250001` | **UNIVERSITY OF MISSISSIPPI MED CENTER** | JACKSON, MS | Government (State / Local / Federal) | 2 | **5/6** | 1.0865 | AMI,CABG,COPD,HF,PN | 0.6118 (Yes) | 1.01 |
| `010023` | **BAPTIST MEDICAL CENTER SOUTH** | MONTGOMERY, AL | Government (State / Local / Federal) | 2 | **5/6** | 1.0851 | AMI,CABG,COPD,HF,PN | 1.0846 (Yes) | 1.01 |
| `140007` | **SAINT JOSEPH MEDICAL CENTER** | JOLIET, IL | Voluntary Non-Profit | 1 | **5/6** | 1.0537 | AMI,COPD,HF,HIP-KNEE,PN | 1.4383 (Yes) | 1.07 |
| `140082` | **LOUIS A WEISS MEMORIAL HOSPITAL** | CHICAGO, IL | Proprietary (For-Profit) | 1 | **4/5** | **1.4155** | COPD,HF,HIP-KNEE,PN | **1.6627** (Yes) | 1.12 |
| `140011` | **HERRIN HOSPITAL** | HERRIN, IL | Voluntary Non-Profit | 1 | **4/4** | 1.3418 | COPD,HF,HIP-KNEE,PN | 0.6377 (Yes) | 1.01 |

---

## 6. State-Level Quality, Penalty & Cost Benchmarks

### Top 12 States by High-Distress Hospital Concentration (`3+` Flags)
| State | Total | Rated | Avg Stars | % 1–2 Star | HRRP Pen | HACRP 1% Cut | Dual Pen | Avg MSPB | High Distress (3+) | 4-Flag |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **CA** | 378 | 279 | 3.1004 | 31.54% | 224 | 76 | 57 | 1.0244 | **74** | **24** |
| **TX** | 470 | 217 | 3.3779 | 20.28% | 192 | 32 | 18 | 1.0337 | **47** | 5 |
| **NY** | 193 | 136 | 2.7721 | 48.53% | 106 | 45 | 43 | 0.9985 | **44** | 13 |
| **FL** | 223 | 168 | 3.0595 | 32.14% | 152 | 18 | 16 | 1.0204 | **41** | 5 |
| **IL** | 193 | 135 | 3.0296 | 32.59% | 100 | 30 | 28 | 1.0002 | **30** | 9 |
| **PA** | 188 | 130 | 3.4846 | 20.00% | 109 | 35 | 28 | 0.9846 | **30** | 5 |
| **LA** | 162 | 59 | 2.8136 | 35.59% | 54 | 25 | 19 | **1.0545** | **24** | 9 |
| **KY** | 103 | 67 | 2.7612 | 43.28% | 53 | 21 | 19 | 1.0071 | **23** | 7 |
| **MS** | 109 | 52 | **2.3269** | **59.62%** | 45 | 18 | 16 | 0.9940 | **22** | 11 |
| **GA** | 148 | 84 | 2.9405 | 35.71% | 74 | 27 | 23 | 0.9648 | **20** | 4 |
| **AL** | 99 | 57 | 2.7368 | 38.60% | 56 | 27 | 24 | 0.9811 | **18** | 7 |
| **MI** | 150 | 93 | 3.0968 | 29.03% | 70 | 29 | 23 | 0.9404 | **18** | 8 |

### Regional Quality Leaders vs. Laggards (States with >=25 Rated Hospitals)
- **Top 5 Quality & Efficiency States**: **Utah** (4.2414 avg stars, 79.31% 4–5 star, MSPB 0.9613, only 1 high-distress hospital), **Colorado** (3.9592, 73.47% 4–5 star), **Wisconsin** (3.7791, MSPB 0.9100), **Minnesota** (3.7679, MSPB 0.9041 — lowest-cost major state), and **Virginia** (3.6842).
- **Bottom 5 Quality States**: **Mississippi** (2.3269 avg stars, 59.62% 1–2 star, 11 four-flag hospitals), **Alabama** (2.7368), **Kentucky** (2.7612), **West Virginia** (2.7647), and **New York** (2.7721, 48.53% 1–2 star, 43 dual-penalized hospitals).

---

## 7. Actionable Commercial Playbooks

1. **Clinical-AI & Transitional Care Vendors**: Export the **571 dual-penalized hospitals** (or **148 four-flag targets**) from `explorer/index.html` or `data/hospitals_master.jsonl`, prioritizing California (24 four-flag), New York (13), Mississippi (11), Illinois (9), and Louisiana (9). Lead with condition-specific ROI calculators keyed to `hrrp_penalized_condition_list` (e.g., Heart Failure & Pneumonia readmission reduction).
2. **Healthcare PE & M&A Advisory**: Use `hospitals_master` to screen **For-Profit hospitals with 1–2 stars and MSPB > 1.05** for operational carve-out or turnaround value creation, while flagging **Non-Profit and Government systems with HACRP 1% cuts** as distressed partnership or management-services candidates.
3. **Medical Malpractice Underwriters**: Join `hacrp_scores` (`psi_90_composite_value`, `clabsi_sir`, `cauti_sir`, `ssi_sir`, `mrsa_sir`, `total_hac_score`) to policy books on 6-character `facility_id` to identify severity outliers (e.g., `total_hac_score > 1.0`) ahead of renewal.

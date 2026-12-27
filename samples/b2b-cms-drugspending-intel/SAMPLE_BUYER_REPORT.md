# Executive Intelligence Brief: US Medicare Part D & Part B Prescription Drug Spending, Price Inflation & 2027–2030 Patent Cliff Exposure (2020–2024)

**Prepared for**: Healthcare Hedge Funds, Pharma/Biotech BD&L Teams, PBM/Payer Formulary Analytics & IRA Drug-Price Negotiation Analysts  
**Primary Sources**: Official US HHS/CMS Open Data — *Medicare Part D Spending by Drug (2020–2024)* & *Medicare Part B Spending by Drug (2020–2024)* (CMS Release Modified `2026-06-25`), cross-walked deterministically to the *FDA Orange Book NDA LOE Calendar*  
**Verification Status**: 100% full-population ingestion (14,536 Part D raw rows + 799 Part B raw rows), **33/33 deterministic verification checks PASSED** (`reports/audit.json`), **$0.00** cent-level reconciliation spread across all 5 stores.

---

## 1. Executive Market Overview: A $349.5B Annual / $1.446T 5-Year Ecosystem

Gross Medicare prescription drug spending across Part D (retail/specialty pharmacy) and Part B (physician-administered biologics, infusions, oncology, ophthalmology, vaccines, and skin substitutes) reached **$349.51 Billion in 2024** — up **+50.73%** over 2020 ($231.87B). Cumulative 5-year spending (2020–2024) totaled **$1.446 Trillion**.

| Calendar Year | Medicare Part D Gross Spend | Medicare Part B Gross Spend | Combined Part D + Part B | Combined YoY Growth |
|---|---:|---:|---:|---:|
| **2020** | $194.09B | $37.78B | **$231.87B** | — |
| **2021** | $213.51B | $40.14B | **$253.65B** | +9.39% |
| **2022** | $239.78B | $44.24B | **$284.02B** | +11.97% |
| **2023** | $275.81B | $50.78B | **$326.58B** | +14.99% |
| **2024** | **$288.67B** | **$60.84B** | **$349.51B** | **+7.02%** |
| **5-Year Total (2020–2024)** | **$1,211.86B** | **$233.77B** | **$1,445.63B** | **+50.73% (20–24)** |

**Key Structural Takeaways**:
1. **Extreme Blockbuster Concentration**: Just **56 billion-dollar drugs** (48 Part D + 8 Part B, representing 1.27% of the 4,424 tracked drugs) account for **$176.01B** — **50.36%** of all 2024 Medicare Part D + Part B gross spending.
2. **Part B Inflection (+19.82% YoY in 2024)**: While Part D growth moderated to +4.66% YoY in 2024, Part B gross spending surged +$10.06B (+19.82%) in a single year — driven by oncology/ophthalmology biologics (`Keytruda`, `Darzalex Faspro`, `Vabysmo`) **and** an extraordinary multi-billion-dollar explosion in HCPCS Q-code skin substitutes.
3. **IRA Negotiation Target Pool**: Under our transparent single-source/Part B spending tiers, **26 Tier-1 Mega-Blockbusters (>=$2B)** represent **$127.43B** (36.46% of total Medicare drug spend), and **27 Tier-2 Major Blockbusters ($1B–$2B)** represent another **$40.56B** — giving CMS an immense levered base for annual IRA Maximum Fair Price (MFP) selection cycles.

*Note on Gross vs. Net*: CMS Part D and Part B spending figures represent gross spending prior to confidential PBM/manufacturer rebates and statutory discounts.

---

## 2. Top 25 Medicare Part D Blockbuster Drugs (2024)

| Rank | Brand Name | Generic Name | Manufacturer (Norm.) | 2024 Spend | 5-Yr Spend (20–24) | 2024 Benes | $/Bene | 5Y Price CAGR |
|---:|---|---|---|---:|---:|---:|---:|---:|
| 1 | **Eliquis** | Apixaban | Bristol Myers Squibb | **$20.77B** | $76.78B | 4,424,796 | $4,695 | +5.10% |
| 2 | **Ozempic** | Semaglutide | Novo Nordisk | **$12.97B** | $30.87B | 1,952,637 | $6,642 | -8.31% |
| 3 | **Jardiance** | Empagliflozin | Boehringer Ingelheim | **$11.44B** | $32.24B | 2,543,331 | $4,496 | +2.08% |
| 4 | **Mounjaro** | Tirzepatide | Eli Lilly | **$6.34B** | $8.84B | 894,581 | $7,084 | -0.27% |
| 5 | **Xarelto** | Rivaroxaban | Johnson & Johnson | **$6.23B** | $28.24B | 1,321,019 | $4,718 | +3.42% |
| 6 | **Trulicity** | Dulaglutide | Eli Lilly | **$5.45B** | $27.03B | 788,716 | $6,915 | +3.94% |
| 7 | **Trelegy Ellipta** | Fluticasone/Umeclidin/Vilanter | GSK | **$5.29B** | $16.97B | 1,268,914 | $4,172 | +1.98% |
| 8 | **Farxiga** | Dapagliflozin Propanediol | AstraZeneca | **$5.29B** | $14.38B | 1,269,216 | $4,168 | +1.63% |
| 9 | **Humira(Cf) Pen** | Adalimumab | AbbVie | **$4.33B** | $17.52B | 63,768 | $67,882 | +5.67% |
| 10 | **Revlimid** | Lenalidomide | Bristol Myers Squibb | **$4.18B** | $25.22B | 38,868 | $107,531 | +1.85% |
| 11 | **Entresto** | Sacubitril/Valsartan | Novartis | **$4.02B** | $12.87B | 795,291 | $5,055 | +4.78% |
| 12 | **Januvia** | Sitagliptin Phosphate | Merck | **$3.81B** | $19.92B | 828,288 | $4,597 | +3.25% |
| 13 | **Biktarvy** | Bictegrav/Emtricit/Tenofov Ala | Gilead Sciences | **$3.46B** | $13.29B | 92,246 | $37,466 | +4.26% |
| 14 | **Xtandi** | Enzalutamide | Astellas Pharma | **$3.40B** | $12.82B | 35,367 | $96,157 | **+10.28%** |
| 15 | **Stelara*** | Ustekinumab | Johnson & Johnson | **$3.38B** | $11.38B | 24,754 | $136,463 | +3.60% |
| 16 | **Vyndamax** | Tafamidis | Pfizer | **$2.83B** | $5.81B | 13,925 | $203,290 | +3.63% |
| 17 | **Lenalidomide** | Lenalidomide | Teva | **$2.64B** | $4.77B | 30,354 | $87,002 | -2.28% |
| 18 | **Enbrel Sureclick** | Etanercept | Amgen | **$2.34B** | $9.08B | 38,591 | $60,562 | **+6.93%** |
| 19 | **Myrbetriq** | Mirabegron | Astellas Pharma | **$2.30B** | $10.80B | 762,957 | $3,011 | +2.34% |
| 20 | **Imbruvica** | Ibrutinib | AbbVie | **$2.27B** | $13.61B | 15,351 | $147,629 | +5.08% |
| 21 | **Pomalyst** | Pomalidomide | Bristol Myers Squibb | **$2.15B** | $8.65B | 14,325 | $150,103 | +4.83% |
| 22 | **Ofev** | Nintedanib Esylate | Boehringer Ingelheim | **$2.09B** | $8.34B | 23,929 | $87,191 | +4.17% |
| 23 | **Jakafi** | Ruxolitinib Phosphate | Incyte | **$2.08B** | $8.57B | 15,713 | $132,549 | +4.55% |
| 24 | **Ibrance** | Palbociclib | Pfizer | **$2.04B** | $10.00B | 15,923 | $127,804 | +4.96% |
| 25 | **Linzess** | Linaclotide | AbbVie | **$1.98B** | $7.91B | 632,063 | $3,136 | +3.92% |

---

## 3. Top 25 Medicare Part B Clinic & Infusion Drugs (2024)

| Rank | HCPCS | Brand / Description | Generic Name | 2024 Spend | 5-Yr Spend | 2024 Benes | $/Bene | 2024 ASP | 5Y CAGR |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|
| 1 | `J9271` | **Keytruda** | Pembrolizumab | **$5.99B** | $23.83B | 75,361 | $79,464 | $56.98 | **+5.31%** |
| 2 | `J9144` | **Darzalex Faspro** | Daratumumab-Hyaluronidase-Fihj | **$2.53B** | $7.23B | 26,517 | $95,426 | $50.06 | +3.39% |
| 3 | `J0897` | **Prolia*** | Denosumab* | **$2.43B** | $10.03B | 700,724 | $3,469 | $26.02 | **+8.61%** |
| 4 | `J0178` | **Eylea** | Aflibercept | **$2.37B** | $15.48B | 293,280 | $8,065 | $840.20 | -2.71% |
| 5 | `J9299` | **Opdivo** | Nivolumab | **$1.93B** | $8.85B | 26,951 | $71,752 | $31.38 | +4.70% |
| 6 | `J2777` | **Vabysmo** | Faricimab-Svoa | **$1.92B** | $3.38B | 172,503 | $11,120 | $35.15 | -3.86% |
| 7 | `Q4205` | **Membrane graft / wrap (sq cm)** | *(Skin Substitute)* | **$1.44B** | $1.82B | 10,459 | $137,893 | $1,332.74 | **+37.58%** |
| 8 | `Q4271` | **Complete ft (sq cm)** | *(Skin Substitute)* | **$1.17B** | $1.17B | 5,091 | $229,484 | $1,696.47 | +0.79% |
| 9 | `J0129` | **Orencia*** | Abatacept* | **$0.93B** | $4.75B | 33,154 | $28,062 | $43.29 | -5.68% |
| 10 | `J9173` | **Imfinzi** | Durvalumab | **$0.84B** | $3.10B | 14,791 | $56,999 | $81.23 | +1.80% |
| 11 | `J3380` | **Entyvio** | Vedolizumab | **$0.77B** | $3.13B | 19,661 | $39,134 | $22.26 | +4.27% |
| 12 | `J1569` | **Gammagard Liquid** | Immun Glob G (IgG) | **$0.77B** | $3.03B | 26,102 | $29,310 | $45.53 | +4.58% |
| 13 | `J0896` | **Reblozyl** | Luspatercept-Aamt | **$0.76B** | $1.91B | 6,466 | $116,808 | $40.31 | +0.54% |
| 14 | `Q4191` | **Restorigin (sq cm)** | *(Skin Substitute)* | **$0.73B** | $0.74B | 5,256 | $139,204 | $1,447.96 | **+75.14%** |
| 15 | `91320` | **Comirnaty *** | Covid Vac (12up)/PF* | **$0.70B** | $1.14B | 4,283,296 | $163 | $137.30 | **+13.34%** |
| 16 | `J9022` | **Tecentriq** | Atezolizumab | **$0.68B** | $3.49B | 10,191 | $66,497 | $85.24 | +3.88% |
| 17 | `J2350` | **Ocrevus** | Ocrelizumab | **$0.67B** | $3.29B | 11,764 | $56,845 | $59.64 | +1.09% |
| 18 | `J0177` | **Eylea Hd** | Aflibercept | **$0.67B** | $0.67B | 66,767 | $9,972 | $337.05 | N/A |
| 19 | `J9177` | **Padcev** | Enfortumab Vedotin-Ejfv | **$0.64B** | $1.36B | 5,839 | $109,818 | $36.02 | **+6.04%** |
| 20 | `J3111` | **Evenity (2 Syringes)** | Romosozumab-Aqqg | **$0.64B** | $1.70B | 52,146 | $12,261 | $10.94 | +4.50% |
| 21 | `Q4164` | **Helicoll (sq cm)** | *(Skin Substitute)* | **$0.64B** | $0.69B | 2,421 | $263,250 | $1,523.78 | **+46.31%** |
| 22 | `J1303` | **Ultomiris** | Ravulizumab-Cwvz | **$0.61B** | $1.67B | 1,844 | $330,448 | $221.37 | -1.07% |
| 23 | `91322` | **Spikevax** | Covid Vac (12up)/PF | **$0.60B** | $1.11B | 3,479,068 | $172 | $149.85 | **+15.32%** |
| 24 | `J9358` | **Enhertu** | Fam-Trastuzumab Deruxtecan | **$0.58B** | $1.45B | 8,410 | $69,140 | $27.54 | +2.92% |
| 25 | `90662` | **Fluzone High-Dose *** | Flu Vacc TS(65yr Up)/PF* | **$0.56B** | $2.48B | 6,956,496 | $81 | $75.93 | **+8.64%** |

**Part B Alpha Signal — The $3.98B Skin-Substitute Surge**: Four Q-code skin substitutes (`Q4205` $1.44B, `Q4271` $1.17B, `Q4191` $0.73B, `Q4164` $0.64B) surged into the Part B Top 25 with **$137,893–$263,250 cost per beneficiary** and up to **+75.14% 5-year unit-price CAGR** — a prime target for CMS Local Coverage Determination (LCD) and ASP payment reform.

---

## 4. Fastest-Growing Therapeutic Franchises (GLP-1, Oncology, Immunology)

- **GLP-1 / Metabolic Boom**:
  - **Ozempic** (Novo Nordisk): **$1.46B (2020) -> $12.97B (2024)** (**+790.9%**); **Rybelsus**: **$73.4M -> $1.89B** (**+2,473.5%**).
  - **Mounjaro** (Eli Lilly): **$0 (2020) -> $144.0M (2022) -> $2.36B (2023) -> $6.34B (2024)** — fastest launch ramp in Part D history.
- **Next-Gen Oncology & ADCs**:
  - **Brukinsa** (BeiGene, BTK inhibitor): **$12.5M -> $1.72B** (**+13,685.2%**), rapidly capturing share from AbbVie's `Imbruvica` (-23.5% vs. 2020).
  - **Enhertu** (Part B ADC): **$37.2M -> $0.58B** (**+1,463.9%**); **Padcev** (Part B ADC): **$63.3M -> $0.64B** (**+912.3%**); **Nubeqa** (Bayer): **$99.9M -> $1.00B** (**+898.8%**).
- **Immunology & Cardiometabolic / Rare**:
  - **Dupixent Pen** (Sanofi): **$13.4M -> $1.80B** (**+13,382.3%**); **Skyrizi Pen** (AbbVie): **$594.7M (2022) -> $1.78B (2024)**; **Rinvoq** (AbbVie): **$191.3M -> $1.39B** (**+624.4%**).
  - **Vyndamax** (Pfizer, ATTR-CM): **$253.3M -> $2.83B** (**+1,017.7%**, $203,290/bene).
  - **Vabysmo** (Part B retinal): **$169.9M (2022) -> $1.92B (2024)**, pressuring incumbent **Eylea** ($2.37B, -2.71% CAGR) while **Eylea HD** launched to $0.67B in 2024.

---

## 5. IRA Price-Inflation Watchlist (Drugs >=$250M with >=5.0% 5-Year Unit-Price CAGR)

Across all 4,424 drugs, **521** full-5yr non-outlier drugs exhibit a 5-year unit-price CAGR >= 5.0%, including **93 major drugs >=$100M** representing **$77.12B** in 2024 gross spending. Drugs consistently outpacing CPI-U face statutory IRA Medicare Part D & Part B inflation rebates.

| Rank | Program | Brand Name | Manufacturer | 2024 Spend | 5-Yr Unit Price CAGR | 2023–24 YoY |
|---:|---|---|---|---:|---:|---:|
| 1 | Part B | **Restorigin** (`Q4191`) | — | $0.73B | **+75.14%** | +100.44% |
| 2 | Part B | **Helicoll** (`Q4164`) | — | $0.64B | **+46.31%** | +19.53% |
| 3 | Part B | **Membrane graft/wrap** (`Q4205`) | — | $1.44B | **+37.58%** | -8.54% |
| 4 | Part D | **Erleada** | Johnson & Johnson | $1.39B | **+21.95%** | +49.01% |
| 5 | Part D | **Wegovy** | Novo Nordisk | $0.30B | **+21.33%** | +21.33% |
| 6 | Part D | **Austedo XR** | Teva | $0.60B | **+16.65%** | +16.65% |
| 7 | Part B | **Spikevax** (`91322`) | — | $0.60B | **+15.32%** | +15.32% |
| 8 | Part B | **Comirnaty *** (`91320`) | — | $0.70B | **+13.34%** | +13.34% |
| 9 | Part D | **Xtandi** | Astellas Pharma | **$3.40B** | **+10.28%** | +2.71% |
| 10 | Part B | **Prolia*** (`J0897`) | — | **$2.43B** | **+8.61%** | +10.18% |
| 11 | Part D | **Nuplazid** | Acadia Pharmaceuticals | $0.66B | **+8.26%** | +2.29% |
| 12 | Part D | **Enbrel** (vial/syringe) | Amgen | $0.63B | **+8.16%** | +1.28% |
| 13 | Part B | **Kyprolis** | — | $0.40B | **+8.15%** | +5.22% |
| 14 | Part D | **Promacta** | Novartis | $0.67B | **+7.71%** | +2.61% |
| 15 | Part D | **Otezla** | Amgen | **$1.05B** | **+7.43%** | +1.19% |

*(Mega-blockbusters also above the 5.0% 5Y CAGR threshold: **Enbrel Sureclick** $2.34B at +6.93%, **Humira(Cf) Pen** $4.33B at +5.67%, **Keytruda** $5.99B at +5.31%, **Eliquis** $20.77B at +5.10%, **Imbruvica** $2.27B at +5.08%.)*

---

## 6. Top 15 Pharma Manufacturers by Medicare Part D Revenue Concentration

The top 15 normalized manufacturers account for **$199.93B (69.26%)** of all 2024 Medicare Part D gross spending. Divested entities (`Organon`, `Sandoz`, `Viatris / Mylan`) and JVs (`ViiV Healthcare`) are tracked separately.

| Rank | Manufacturer (Normalized) | 2024 Part D Spend | Share | 5-Yr Spend | $1B+ Drugs | Top Drug | Top-Drug Conc. | Spend-Wtd 5Y CAGR |
|---:|---|---:|---:|---:|---:|---|---:|---:|
| 1 | **Bristol Myers Squibb** | **$29.08B** | 10.07% | $118.38B | 3 | Eliquis | **71.4%** | +4.53% |
| 2 | **AbbVie** | **$21.25B** | 7.36% | $92.89B | 8 | Humira(Cf) Pen | 19.0% | +4.65% |
| 3 | **Novo Nordisk** | **$18.57B** | 6.43% | $73.74B | 2 | Ozempic | **69.8%** | -6.86% |
| 4 | **Johnson & Johnson** | **$18.44B** | 6.39% | $77.42B | 5 | Xarelto | 33.8% | +5.23% |
| 5 | **Boehringer Ingelheim** | **$18.08B** | 6.26% | $65.97B | 3 | Jardiance | **63.3%** | +2.18% |
| 6 | **Eli Lilly** | **$16.69B** | 5.78% | $62.98B | 3 | Mounjaro | 38.0% | +0.30% |
| 7 | **AstraZeneca** | **$14.16B** | 4.90% | $52.69B | 4 | Farxiga | 37.4% | +1.59% |
| 8 | **GSK** | **$11.56B** | 4.01% | $51.43B | 2 | Trelegy Ellipta | 45.8% | +0.82% |
| 9 | **Novartis** | **$9.94B** | 3.44% | $35.00B | 1 | Entresto | 40.4% | +5.13% |
| 10 | **Pfizer** | **$9.52B** | 3.30% | $34.00B | 2 | Vyndamax | 29.7% | +2.53% |
| 11 | **Amgen** | **$8.67B** | 3.00% | $30.18B | 3 | Enbrel Sureclick | 26.9% | +6.44% |
| 12 | **Merck** | **$6.30B** | 2.18% | $29.92B | 1 | Januvia | **60.4%** | +16.54% |
| 13 | **Gilead Sciences** | **$6.18B** | 2.14% | $28.68B | 1 | Biktarvy | 55.9% | +3.56% |
| 14 | **Sanofi** | **$6.07B** | 2.10% | $36.17B | 1 | Dupixent Pen | 29.8% | -1.54% |
| 15 | **Astellas Pharma** | **$5.98B** | 2.07% | $24.57B | 2 | Xtandi | 56.9% | +6.83% |

**Single-Asset IRA Concentration Risk**: **Bristol Myers Squibb** (71.4% in Eliquis), **Novo Nordisk** (69.8% in Ozempic), **Boehringer Ingelheim** (63.3% in Jardiance), and **Merck** (60.4% in Januvia) carry the highest single-drug Part D revenue concentration, whereas **AbbVie** ($21.25B across 8 billion-dollar drugs, only 19.0% top-drug concentration) is the most diversified.

---

## 7. 2027–2030 Medicare Part D Patent Cliff Exposure (FDA Orange Book Crosswalk)

Deterministic exact-match joining (`UPPER(TRIM(RTRIM(brand_name, '*'))) == UPPER(TRIM(trade_name))`) maps **1,200 Part D drugs** totaling **$184.83B (64.03% of all Part D spend)** to the FDA Orange Book `nda_loe_calendar`.

### Annual 2027–2030 LOE Exposure Summary
| Effective LOE Year | All Matched Drugs | All 2024 Part D Spend | Pure Monopoly Cliff Drugs (0 ANDAs) | Pure Monopoly 2024 Spend |
|---|---:|---:|---:|---:|
| **2027** | 32 | $5.38B | 9 | $0.42B |
| **2028** | 35 | $5.67B | 17 | $0.73B |
| **2029** | 43 | **$8.58B** | 23 | $3.03B |
| **2030** | 40 | $6.87B | 22 | **$3.91B** |
| **2027–2030 Window Total** | **150** | **$26.50B** | **66** | **$8.04B** |

*(Note: Strict monopoly cliff requires `latest_loe_year` in 2027–2030, zero approved ANDAs across all matched NDAs, and non-generic multi-source status, yielding exact year-sum parity of **66 drugs / $8.04B**.)*

### Top 15 Medicare Part D Drugs Hitting 2027–2030 Orange Book Patent Cliffs
| Rank | Brand Name | Manufacturer | NDA # | 2024 Part D Spend | Effective LOE | Approved ANDAs | Cliff Status |
|---:|---|---|---|---:|---|---:|---|
| 1 | **Revlimid** | Bristol Myers Squibb | `021880` | **$4.18B** | 2028-03-08 | 19 | ANDA Approved (Volume-Limited) |
| 2 | **Januvia** | Merck | `021995` | **$3.81B** | 2027-05-24 | 15 | ANDA Approved |
| 3 | **Myrbetriq** | Astellas Pharma | `202611` | **$2.30B** | 2030-03-28 | 8 | ANDA Approved |
| 4 | **Ofev** | Boehringer Ingelheim | `205832` | **$2.09B** | 2029-12-07 | 10 | ANDA Approved |
| 5 | **Jakafi** | Incyte | `202192` | **$2.08B** | 2029-03-22 | **0** | **Pure Monopoly Cliff** |
| 6 | **Opsumit** | Johnson & Johnson | `204410` | **$1.23B** | 2029-10-18 | 12 | ANDA Approved |
| 7 | **Xifaxan** | Bausch Health / Salix | `021361` | **$1.16B** | 2029-10-02 | 1 | ANDA Approved |
| 8 | **Vraylar** | AbbVie | `204370` | **$1.14B** | 2030-03-17 | **0** | **Pure Monopoly Cliff** |
| 9 | **Anoro Ellipta** | GSK | `203975` | **$0.82B** | 2030-11-29 | **0** | **Pure Monopoly Cliff** |
| 10 | **Janumet** | Merck | `022044` | **$0.71B** | 2029-01-21 | 13 | ANDA Approved |
| 11 | **Lumigan** | AbbVie | `022184` | **$0.65B** | 2027-06-13 | 9 | ANDA Approved |
| 12 | **Tivicay** | ViiV Healthcare | `204790` | **$0.63B** | 2030-06-08 | **0** | **Pure Monopoly Cliff** |
| 13 | **Triumeq** | ViiV Healthcare | `205551` | **$0.57B** | 2030-06-08 | **0** | **Pure Monopoly Cliff** |
| 14 | **Stiolto Respimat** | Boehringer Ingelheim | `206756` | **$0.45B** | 2028-09-13 | **0** | **Pure Monopoly Cliff** |
| 15 | **Incruse Ellipta** | GSK | `205382` | **$0.38B** | 2027-12-18 | **0** | **Pure Monopoly Cliff** |

---

*All figures in this brief are queried verbatim from `/workspace/b2b-cms-drugspending-intel/cms_drugspending_intel.duckdb` and verified against raw CMS Open Data files via `verify.py`.*

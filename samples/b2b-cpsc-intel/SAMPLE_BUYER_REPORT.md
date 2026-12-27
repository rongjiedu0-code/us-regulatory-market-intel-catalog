# Institutional B2B Buyer Intelligence Brief: US Consumer Product Safety Recalls & Supply-Chain Hazard Dynamics (2020–2026)

**Prepared For:** Retail Marketplace Trust & Safety Teams (Amazon, Walmart, Target, Home Depot), Product-Liability Insurers & Reinsurers, Supply-Chain QA Platforms, and Product-Liability Law Firms  
**Data Coverage:** Complete official US CPSC recall universe — **2,393 recalls** (`2020-01-09` through `2026-12-17`)  
**Verification Status:** 100% deterministic audit pass (`verify.py`: 29/29 checks, 5-way store parity across DuckDB, SQLite, Parquet, JSON, and Analytics Reports)

---

## Executive Summary

Between January 2020 and December 2026, the US Consumer Product Safety Commission (CPSC) executed **2,393 product recalls** affecting **489,170,101 US consumer units**, linked to **66,622 reported field incidents**, **4,195 injuries**, and **194 human fatalities** across **42 fatal recalls**.

Four structural risk shifts dominate the 2020–2026 cycle for B2B compliance and underwriting teams:

1. **Structural Surge in Enforcement Velocity (+124% since 2020):** Annual CPSC recall volume rose from **257 recalls in 2020** (and a 2021 trough of 219) to **420 recalls in 2025 (+37.7% YoY)** and a 7-year peak of **576 recalls in 2026 (+37.1% YoY)** — driven heavily by third-party e-commerce enforcement, mandatory infant-sleep / button-battery / furniture tip-over rules, and cross-border seller takedowns.
2. **Marketplace Concentration Risk (Amazon = 44.05% of All US Recalls):** **Amazon.com** appears as a distribution channel in **1,054 of 2,393 recalls (44.05%)**, representing **347.00 million affected US units** (note: multi-channel recalls count under each participating retailer). **Walmart** (312 recalls, 13.04%) and **Target** (166 recalls, 6.94%) rank #2 and #3 among named retail chains.
3. **Supply-Chain Origin Concentration (China = 62.22% of Recalls):** Products manufactured in **China** account for **1,489 recalls (62.22%)** and **257.81 million US units (52.7% of total units)**, followed by the **United States** (379 recalls, 15.84%), **Taiwan** (77 recalls, 3.22%), **Vietnam** (75 recalls, 3.13%), and **Mexico** (51 recalls, 2.13%).
4. **Severe Tail-Risk Bifurcation:** **Suffocation / Infant Sleep** accounts for just **6.94% of recalls (166)** yet **78.87% of all reported fatalities (153 of 194 deaths)**, whereas **Fire / Burn / Thermal** (568 recalls) and **Lithium-Ion Battery** (114 primary recalls; 125 total flagged) drive **60.9% of all reported injuries (2,556 of 4,195 injuries)**. Lithium-ion recalls surged **3.33x** from **9 in 2020** to **30 in 2026**.

---

## 1. Annual Recall & Unit Trends (2020–2026)

| Year | Recalls | YoY % | US Units Affected | Incidents | Injuries | Deaths | Li-Ion Recalls | Child/Infant Recalls | Fire/Burn Recalls |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **2020** | 257 | — | 20,078,368 | 4,593 | 304 | 1 | 9 | 41 | 71 |
| **2021** | 219 | -14.8% | 42,358,809 | 8,522 | 342 | 24 | 10 | 48 | 75 |
| **2022** | 292 | +33.3% | 69,145,871 | 8,281 | 625 | 7 | 13 | 101 | 92 |
| **2023** | 324 | +11.0% | 137,604,879 | 17,739 | 433 | 130 | 12 | 94 | 124 |
| **2024** | 305 | -5.9% | 77,388,720 | 10,710 | 801 | 15 | 21 | 94 | 120 |
| **2025** | 420 | +37.7% | 39,054,147 | 7,589 | 438 | 12 | 30 | 146 | 144 |
| **2026** | 576 | +37.1% | 103,539,307 | 9,188 | 1,252 | 5 | 30 | 228 | 204 |
| **Total** | **2,393** | **+124.1%** | **489,170,101** | **66,622** | **4,195** | **194** | **125** | **752** | **830** |

*Note on 2023 Fatalities (130):* 2023 includes two major CPSC re-announcements of prior inclined infant sleeper recalls — Fisher-Price Rock 'n Play Sleepers (`#23088`, ~100 cumulative reported fatalities) and Kids2 Rocking Sleepers (`#23089`, 15 cumulative reported fatalities). Excluding those two re-announcements, 2023 recorded 15 newly announced recall fatalities.

---

## 2. Retail Channel & Marketplace Exposure

Across 3,677 normalized retailer-recall links, third-party e-commerce marketplaces and mass-merchant omnichannel retailers bear the heaviest compliance workload:

| Rank | Retail Channel (Normalized) | Recalls | % of Universe | Cumulative US Units (Channel-Exposed) |
|---:|---|---:|---:|---:|
| 1 | **Amazon.com** | **1,054** | **44.05%** | 345,069,006 |
| 2 | Direct / Brand Website (Non-Marketplace) | 346 | 14.46% | 35,430,370 |
| 3 | **Walmart** | **312** | **13.04%** | 284,470,484 |
| 4 | Authorized Dealers / Distributors | 296 | 12.37% | 6,256,482 |
| 5 | Independent / Specialty Retailers | 200 | 8.36% | 11,843,949 |
| 6 | **Target** | **166** | **6.94%** | 212,570,281 |
| 7 | **Home Depot** | **142** | **5.93%** | 136,249,638 |
| 8 | **Lowe's** | **120** | **5.01%** | 86,627,162 |
| 9 | **Wayfair** | **83** | **3.47%** | 10,182,558 |
| 10 | **eBay** | **65** | **2.72%** | 7,167,517 |
| 11 | **Costco** | **65** | **2.72%** | 51,873,281 |
| 12 | **Best Buy** | **60** | **2.51%** | 53,990,523 |
| 13 | **TJX (T.J. Maxx / Marshalls / HomeGoods)** | **46** | **1.92%** | 10,478,754 |
| 14 | **REI** | **37** | **1.55%** | 1,096,787 |
| 15 | **QVC / HSN** | **34** | **1.42%** | 50,787,720 |

*B2B Takeaway:* Because a single national recall often spans Amazon + Walmart + Target simultaneously, marketplace trust & safety teams need automated recall-to-ASIN/SKU matching against CPSC's daily feed, especially for direct-to-consumer electronics, juvenile products, and off-brand lithium-ion accessories.

---

## 3. Supply-Chain Origin-Country Risk Concentration

| Rank | Primary Manufacturing Country | Recalls | Share of Recalls | US Units Affected |
|---:|---|---:|---:|---:|
| 1 | **China** | **1,489** | **62.22%** | 257,807,545 |
| 2 | **United States** | **379** | **15.84%** | 96,506,884 |
| 3 | **Taiwan** | **77** | **3.22%** | 7,440,803 |
| 4 | **Vietnam** | **75** | **3.13%** | 16,458,976 |
| 5 | **Mexico** | **51** | **2.13%** | 4,497,865 |
| 6 | **India** | **45** | **1.88%** | 999,630 |
| 7 | **Canada** | **36** | **1.50%** | 359,692 |
| 8 | **Japan** | **19** | **0.79%** | 898,627 |
| 9 | **Indonesia** | **16** | **0.67%** | 156,611 |
| 10 | **Thailand** | **16** | **0.67%** | 2,065,938 |

*Supply-Chain QA Implication:* While **China** remains the dominant origin of US recalls (62.22%), nearshoring and China+1 diversification hubs (**Vietnam** at 75 recalls / 16.46M units, **Taiwan** at 77 recalls, **Mexico** at 51 recalls, **India** at 45 recalls) now collectively generate **248 recalls (10.4%)** and **29.4M affected US units** — confirming that factory QA audits must follow sourcing shifts rather than remaining China-only.

---

## 4. Hazard Taxonomy, Fatality Severity & Injury-Rate Breakdown

| Primary Hazard Category | Recalls | US Units Affected | Incidents | Injuries | Deaths | Injuries / Recall |
|---|---:|---:|---:|---:|---:|---:|
| **Fire / Burn / Thermal** | **568** | 133,670,546 | 15,933 | 2,028 | 3 | 3.57 |
| **Ingestion / Choking / Button Battery** | **486** | 167,902,486 | 4,982 | 57 | 4 | 0.12 |
| **Laceration / Impact / Mechanical** | **451** | 58,071,194 | 24,624 | 560 | 15 | 1.24 |
| **Tip-Over / Entrapment / Fall** | **413** | 22,321,997 | 9,325 | 956 | 8 | 2.31 |
| **Suffocation / Infant Sleep** | **166** | 18,361,305 | 246 | 32 | 153 | 0.19 |
| **Lead / Chemical / Poisoning** | **129** | 70,515,470 | 7,168 | 21 | 5 | 0.16 |
| **Lithium-Ion Battery** | **114** | 14,359,771 | 3,945 | 528 | 5 | 4.63 |
| **Electrocution / Shock** | **51** | 3,523,711 | 126 | 5 | 0 | 0.10 |
| **Other** | **15** | 443,621 | 273 | 8 | 1 | 0.53 |
| **Total** | **2,393** | **489,170,101** | **66,622** | **4,195** | **194** | **1.75** |

### Underwriting & Litigation Highlights
- **Highest Injury Density — Lithium-Ion Batteries (4.63 injuries/recall):** Despite representing only 4.76% of primary hazard recalls (114 recalls; 125 total Li-ion flagged), Lithium-Ion Battery recalls exhibit the **highest average injury rate of any hazard class** (528 injuries, 5 fatalities, 3,945 incidents — exemplified by the 2026 OCOOPA hand warmer recall `#26659` with 1,480 overheating reports, 350 burn injuries, and 1 fatality, and the 2023 Jetson Rogue hoverboard recall `#23165` linked to 2 child fire fatalities).
- **Highest Fatality Concentration — Infant Sleep & Adult Bed Rails:** `Suffocation / Infant Sleep` accounts for **153 of 194 fatalities (78.9%)**, driven by inclined infant sleepers (Fisher-Price Rock 'n Play, Kids2 Rocking Sleepers, Boppy Newborn Lounger) and adult portable bed rails (Compass Health, Essential Medical Supply, Drive DeVilbiss, Medline, Vive Health, Platinum Health, Medical King, Xentrawave).
- **Remedy Cost Structure:** **51.19% of recalls (1,225)** require a full **Refund** (highest direct cash outflow for importers/retailers), **25.57% (612)** allow a **Repair** (kit/technician), **14.38% (344)** provide a **Replacement**, **7.94% (190)** offer **Multiple** remedies, and **0.92% (22)** are **Other** (disposal/label/instructions).

---

## 5. Largest Single US Recalls by Unit Volume (2020–2026)

| Rank | Recall # | Date | Official CPSC Recall Title | US Units Affected | Origin | Primary Hazard |
|---:|---|---|---|---:|---|---|
| 1 | `24001` | 2023-10-05 | Candy Dynamics Recalls 70 Million Slime Licker Sour Rolling Liquid Candies Due to Choking Hazard | **70,000,000** | Spain | Ingestion / Choking / Button Battery |
| 2 | `23022` | 2022-10-25 | Clorox® Recalls Pine-Sol® Scented Multi-Surface Cleaners, CloroxPro® Pine-Sol® All Purpose Cleaners, and Clorox® Professional™ Pine-Sol® Lemon Fresh Cleaners Due to Risk of Exposure to Bacteria | **37,000,000** | United States | Lead / Chemical / Poisoning |
| 3 | `27122` | 2026-12-10 | Capital Brands Recalls About 31.5 Million Nutribullet 600 and 900 Series Blenders Due to Laceration and Burn Hazards | **31,500,000** | China | Fire / Burn / Thermal |
| 4 | `24281` | 2024-06-25 | MGA Entertainment Recalls Miniverse Make It Mini Sets with Unused Liquid Resins Due to Risk of Skin, Eye and Respiratory Irritation and Sensitization; Violation of the Federal Hazardous Substances Act | **21,000,000** | China | Ingestion / Choking / Button Battery |
| 5 | `24122` | 2024-02-21 | Dynabook Americas Recalls 15.5 Million Toshiba Laptop AC Adapters Due to Burn and Fire Hazards | **15,500,000** | China | Fire / Burn / Thermal |
| 6 | `26339` | 2026-03-26 | Nexgrill Recalls Over 10.2 Million Metal Wire Bristle Grill Brushes Due to Ingestion Hazard; Sold at Home Depot | **10,200,000** | China | Ingestion / Choking / Button Battery |
| 7 | `21179` | 2021-08-17 | Zen Magnets and Neoballs Magnets Recalled Due to Ingestion Hazard | **10,000,000** | China | Ingestion / Choking / Button Battery |
| 8 | `24189` | 2024-04-05 | Procter & Gamble Recalls 8.2 Million Defective Bags of Tide, Gain, Ace and Ariel Laundry Detergent Packets Distributed in US Due to Risk of Serious Injury | **8,200,000** | United States | Ingestion / Choking / Button Battery |
| 9 | `26444` | 2026-04-30 | Thermos Recalls 8.2 Million Stainless King Food Jars and Bottles Due to Serious Impact Injury and Laceration Hazards | **8,100,000** | China | Laceration / Impact / Mechanical |
| 10 | `23058` | 2022-12-01 | The Laundress Recalls Laundry Detergent and Household Cleaning Products Due to Risk of Exposure to Bacteria | **8,000,000** | United States | Lead / Chemical / Poisoning |

---

## 6. Commercial Integration & Delivery Formats

All data backing this brief is delivered with **100% 5-way parity** in `/workspace/b2b-cpsc-intel/`:
- **Analytical SQL / BI:** `cpsc_intel.duckdb` & `data/*.parquet`
- **Application / Embedded SQL:** `cpsc_intel.sqlite`
- **Interactive Executive Explorer:** `explorer/index.html` + `explorer/data.json`
- **Raw Audit Trail:** `raw/cpsc_recalls_{2020..2026}.json` + `raw/manifest.json` (SHA-256 verified) + `reports/audit.json`

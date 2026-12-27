# Executive Intelligence Brief: US Catastrophe Loss & County-Level P&C Risk Benchmarks (2020–2026 YTD)

**Prepared For:** Property & Casualty (P&C) Insurers, Reinsurers, Catastrophe Bond / ILS Funds, CRE Climate-Risk & Agricultural Underwriting Teams  
**Data Source:** 100% Official US NOAA NCEI Storm Events Database (`c20261119` bulk archives, `2020-01-01` through `2026-08-31 21:30:00`)  
**Verification Status:** 33/33 deterministic checks passed (`100.0%`), cent-exact reconciliation across DuckDB, SQLite, Parquet, JSONL, and Explorer.

---

## 1. Executive Summary & Key Market Insights

Between **January 1, 2020 and August 31, 2026**, NOAA NCEI recorded **474,608 official severe weather events** clustered into **67,290 storm episodes** across **7,869 unique US counties and forecast zones**, generating **$116,295,487,040.00 ($116.30B)** in direct reported property (**$110.02B**, 94.61%) and crop (**$6.27B**, 5.39%) losses, alongside **7,462 fatalities** and **13,963 injuries**.

- **Extreme Tail Concentration:** Just **2,980 events (0.63% of all events)** crossed the `$1M+` material loss threshold, while **20 `$1B+` multi-county storm outbreaks** alone produced **$76.49B** (**65.77%** of all US catastrophe losses over the 7-year window).
- **Five Perils Drive 97.1% of Losses:** Tropical Cyclones / Hurricanes lead at **$61.41B (52.80%)**, followed by **Flood / Flash Flood** at **$16.56B (14.24%)**, **Severe Convective Storm (Hail/Tornado/Wind)** at **$16.54B (14.22%)** across **210,551 strictly convective events**, **Wildfire** at **$12.92B (11.11%)**, and **Non-Convective Wind / Dust** at **$5.46B (4.69%)** (led by the $3.95B Labor Day 2020 Pacific NW east-wind/wildfire outbreaks).
- **Geographic Concentration:** The top 5 states/territories account for **$75.43B (64.86%)** of total US losses, and the top 10 account for **$92.62B (79.64%)**. At the county/zone level, the top 20 counties/zones represent **$49.76B (42.79%)** of national losses.
- **Peak Seasonal Exposure:** **August and September** alone generate **$74.44B (64.01%)** of total catastrophe losses (peak tropical cyclone landfalls & western wildfires), while **March–June** accounts for **$21.93B (18.86%)** driven by Severe Convective Storm outbreaks.
- **Human Mortality Divergence:** While Tropical Cyclones dominate dollar losses, **Heat / Drought** is the #1 weather killer in the US (**3,250 deaths**, 43.55% of all weather fatalities), underscoring distinct life/health vs. property risk profiles.

---

## 2. Catastrophe Loss Breakdown by P&C Peril Group (2020–2026 YTD)

| P&C Peril Group | Events | Property Loss | Crop Loss | Total Loss | US Share | Max Single Event | Deaths |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tropical Cyclone / Hurricane | 3,241 | $59.10B | $2.30B | **$61.41B** | **52.80%** | $7.00B | 356 |
| Flood / Flash Flood | 53,265 | $16.23B | $0.32B | **$16.56B** | **14.24%** | $1.01B | 888 |
| Severe Convective Storm (Hail/Tornado/Wind) | 210,551 | $15.57B | $0.98B | **$16.54B** | **14.22%** | $1.60B | 820 |
| Wildfire | 2,682 | $12.61B | $0.30B | **$12.92B** | **11.11%** | $5.50B | 283 |
| Non-Convective Wind / Dust | 36,953 | $5.34B | $0.12B | **$5.46B** | **4.69%** | $2.00B | 216 |
| Heat / Drought | 61,357 | $0.06B | $1.65B | **$1.71B** | **1.47%** | $0.11B | 3,250 |
| Winter Storm / Freeze / Ice | 78,469 | $0.80B | $0.60B | **$1.40B** | **1.20%** | $0.31B | 974 |
| Coastal / Marine / Rip Current | 23,500 | $0.29B | $0.00B | **$0.30B** | **0.25%** | $0.05B | 580 |
| Other Weather | 4,590 | $0.01B | $0.00B | **$0.01B** | **0.01%** | $0.00B | 95 |

---

## 3. Annual Loss Trajectory (2020–2026 YTD)

| Year | Events | Property Loss | Crop Loss | Total Loss | SCS Loss | `$1M+` Events | Deaths |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2020 | 61,281 | $26.80B | $0.51B | **$27.31B** | $2.99B | 390 | 897 |
| 2021 | 61,389 | $19.11B | $0.85B | **$19.96B** | $1.59B | 465 | 1,260 |
| 2022 | 69,887 | $20.69B | $1.13B | **$21.82B** | $1.39B | 397 | 1,220 |
| 2023 | 75,593 | $16.63B | $1.09B | **$17.72B** | $4.37B | 539 | 1,463 |
| 2024 | 69,802 | $15.74B | $2.26B | **$18.00B** | $2.56B | 629 | 1,141 |
| 2025 | 73,505 | $4.63B | $0.27B | **$4.90B** | $2.31B | 303 | 926 |
| 2026 (YTD Aug 31) | 63,151 | $6.42B | $0.16B | **$6.58B** | $1.32B | 257 | 555 |

> *Note: 2026 covers Jan 1 – Aug 31, 2026 (`c20261119` compilation) due to NOAA's ~75-day QC lag; September–December 2026 tropical/winter losses are not yet published. SCS Loss reflects strictly convective thunderstorm perils (Tornado, Hail, Thunderstorm Wind, Lightning, Funnel Cloud).*

---

## 4. Top 20 Highest-Loss US States & Territories

| Rank | State / Territory | Events | Total Loss | Hurricane | SCS | Flood | Wildfire | `$100M+` Ep. | Deaths |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | LOUISIANA | 8,412 | **$27.87B** | $26.64B | $0.55B | $0.64B | $0.02B | 8 | 135 |
| 2 | FLORIDA | 8,768 | **$25.59B** | $23.00B | $0.97B | $1.50B | $0.11B | 13 | 339 |
| 3 | TEXAS | 37,444 | **$9.93B** | $2.63B | $3.67B | $2.23B | $0.33B | 17 | 588 |
| 4 | HAWAII | 2,640 | **$7.48B** | $0.60B | $0.00B | $1.32B | $5.56B | 3 | 115 |
| 5 | GUAM | 192 | **$4.56B** | $4.55B | $0.00B | $0.00B | $0.00B | 2 | 25 |
| 6 | WASHINGTON | 2,264 | **$4.41B** | $0.00B | $0.00B | $0.34B | $2.98B | 9 | 64 |
| 7 | OREGON | 2,164 | **$3.78B** | $0.00B | $0.00B | $0.04B | $0.01B | 1 | 237 |
| 8 | MISSOURI | 14,473 | **$3.18B** | $0.00B | $2.73B | $0.24B | $0.02B | 3 | 92 |
| 9 | GEORGIA | 11,295 | **$2.98B** | $2.83B | $0.10B | $0.01B | $0.03B | 2 | 82 |
| 10 | NORTH CAROLINA | 10,527 | **$2.83B** | $0.17B | $0.35B | $2.24B | $0.00B | 4 | 167 |
| 11 | COLORADO | 12,436 | **$2.78B** | $0.00B | $0.01B | $0.17B | $2.57B | 3 | 81 |
| 12 | TENNESSEE | 11,427 | **$2.39B** | $0.00B | $1.96B | $0.34B | $0.00B | 4 | 200 |
| 13 | CALIFORNIA | 15,707 | **$1.71B** | $0.00B | $0.01B | $1.11B | $0.33B | 4 | 400 |
| 14 | MICHIGAN | 5,997 | **$1.41B** | $0.00B | $0.38B | $0.95B | $0.00B | 4 | 45 |
| 15 | NEBRASKA | 13,234 | **$1.35B** | $0.00B | $1.21B | $0.05B | $0.05B | 3 | 19 |
| 16 | ILLINOIS | 16,694 | **$1.23B** | $0.00B | $0.10B | $1.13B | $0.00B | 3 | 87 |
| 17 | MISSISSIPPI | 10,238 | **$0.94B** | $0.14B | $0.65B | $0.04B | $0.00B | 4 | 105 |
| 18 | SOUTH DAKOTA | 15,048 | **$0.89B** | $0.00B | $0.02B | $0.11B | $0.00B | 3 | 46 |
| 19 | NEW MEXICO | 7,681 | **$0.86B** | $0.00B | $0.03B | $0.61B | $0.20B | 2 | 43 |
| 20 | NEW YORK | 14,440 | **$0.82B** | $0.02B | $0.06B | $0.65B | $0.00B | 1 | 127 |

---

## 5. Top 20 Highest-Loss US Counties & Forecast Zones

| Rank | State | County / Zone | Type | Total Loss | Events | SCS Events | `$1M+` Ev. | Active Loss Yrs |
|---:|---|---|---|---:|---:|---:|---:|---:|
| 1 | FLORIDA | COASTAL LEE | Z | **$7.08B** | 10 | 0 | 2 | 3 |
| 2 | LOUISIANA | CALCASIEU | Z | **$7.00B** | 5 | 0 | 2 | 1 |
| 3 | HAWAII | MAUI LEEWARD WEST | Z | **$5.50B** | 62 | 0 | 1 | 3 |
| 4 | GUAM | GUAM | Z | **$4.45B** | 32 | 0 | 3 | 3 |
| 5 | FLORIDA | COASTAL CHARLOTTE | Z | **$3.00B** | 13 | 0 | 1 | 2 |
| 6 | FLORIDA | COASTAL COLLIER COUNTY | Z | **$2.48B** | 34 | 0 | 3 | 2 |
| 7 | COLORADO | BOULDER & JEFFERSON COUNTIES BELOW 6000 FEET / W BROOMFIELD COUNTY | Z | **$2.04B** | 99 | 0 | 2 | 3 |
| 8 | FLORIDA | COASTAL SARASOTA | Z | **$2.00B** | 12 | 0 | 1 | 2 |
| 9 | OREGON | NORTH OREGON CASCADES FOOTHILLS | Z | **$2.00B** | 33 | 0 | 1 | 2 |
| 10 | MISSOURI | ST. LOUIS (C) | C | **$1.69B** | 50 | 38 | 2 | 5 |
| 11 | LOUISIANA | LOWER LAFOURCHE | Z | **$1.56B** | 41 | 0 | 5 | 3 |
| 12 | TEXAS | DALLAS | C | **$1.37B** | 383 | 267 | 9 | 7 |
| 13 | TEXAS | COLLIN | C | **$1.31B** | 279 | 256 | 10 | 7 |
| 14 | LOUISIANA | UPPER LAFOURCHE | Z | **$1.29B** | 37 | 0 | 5 | 3 |
| 15 | FLORIDA | LAFAYETTE | Z | **$1.21B** | 28 | 0 | 3 | 3 |
| 16 | FLORIDA | INLAND DIXIE | Z | **$1.18B** | 26 | 0 | 3 | 4 |
| 17 | FLORIDA | MADISON | Z | **$1.18B** | 30 | 0 | 3 | 4 |
| 18 | FLORIDA | INLAND TAYLOR | Z | **$1.18B** | 29 | 0 | 3 | 4 |
| 19 | TENNESSEE | DAVIDSON | C | **$1.14B** | 332 | 282 | 7 | 7 |
| 20 | TEXAS | ORANGE | Z | **$1.13B** | 5 | 0 | 2 | 1 |

---

## 6. All 20 Billion-Dollar (`$1B+`) Multi-County Storm Outbreaks (2020–2026)

| Rank | Episode ID | Year | Begin Date | Primary Peril | States | Counties | Events | Total Loss | Deaths |
|---:|---|---:|---|---|---|---:|---:|---:|---:|
| 1 | `174632` | 2022 | 2022-09-28 | Tropical Cyclone / Hurricane | FLORIDA | 24 | 24 | **$13.16B** | 90 |
| 2 | `162128` | 2021 | 2021-08-28 | Tropical Cyclone / Hurricane | LOUISIANA | 35 | 54 | **$12.15B** | 30 |
| 3 | `152321` | 2020 | 2020-08-26 | Tropical Cyclone / Hurricane | LOUISIANA | 18 | 18 | **$10.68B** | 23 |
| 4 | `183072` | 2023 | 2023-08-08 | Wildfire | HAWAII | 3 | 3 | **$5.55B** | 102 |
| 5 | `195637` | 2024 | 2024-09-25 | Tropical Cyclone / Hurricane | FLORIDA | 34 | 75 | **$5.41B** | 3 |
| 6 | `183342` | 2023 | 2023-05-23 | Tropical Cyclone / Hurricane | GUAM | 3 | 3 | **$4.01B** | 2 |
| 7 | `153297` | 2020 | 2020-09-07 | Non-Convective Wind / Dust | OREGON | 8 | 8 | **$3.62B** | 5 |
| 8 | `153528` | 2020 | 2020-10-09 | Tropical Cyclone / Hurricane | LOUISIANA | 18 | 18 | **$3.27B** | 4 |
| 9 | `174305` | 2022 | 2022-09-27 | Tropical Cyclone / Hurricane | FLORIDA | 18 | 28 | **$2.20B** | 12 |
| 10 | `195638` | 2024 | 2024-09-25 | Tropical Cyclone / Hurricane | GEORGIA | 33 | 47 | **$2.02B** | 3 |
| 11 | `164114` | 2021 | 2021-12-30 | Wildfire | COLORADO | 3 | 4 | **$2.00B** | 2 |
| 12 | `196694` | 2024 | 2024-09-25 | Flood / Flash Flood | NORTH CAROLINA | 52 | 86 | **$1.71B** | 83 |
| 13 | `152434` | 2020 | 2020-08-26 | Tropical Cyclone / Hurricane | TEXAS | 8 | 8 | **$1.71B** | 5 |
| 14 | `146901` | 2020 | 2020-03-02 | Severe Convective Storm (Hail/Tornado/Wind) | TENNESSEE | 7 | 15 | **$1.61B** | 24 |
| 15 | `202193` | 2025 | 2025-05-16 | Severe Convective Storm (Hail/Tornado/Wind) | MISSOURI | 11 | 96 | **$1.60B** | 5 |
| 16 | `173247` | 2022 | 2022-08-21 | Flood / Flash Flood | TEXAS | 6 | 34 | **$1.35B** | 1 |
| 17 | `180703` | 2023 | 2023-05-19 | Severe Convective Storm (Hail/Tornado/Wind) | TEXAS | 8 | 25 | **$1.30B** | 0 |
| 18 | `174569` | 2022 | 2022-09-27 | Flood / Flash Flood | FLORIDA | 30 | 46 | **$1.06B** | 16 |
| 19 | `153298` | 2020 | 2020-09-07 | Non-Convective Wind / Dust | WASHINGTON | 3 | 3 | **$1.05B** | 0 |
| 20 | `210954` | 2026 | 2026-03-20 | Flood / Flash Flood | HAWAII | 3 | 6 | **$1.03B** | 0 |

---

## 7. Severe Convective Storm (SCS) Underwriting Hotspots

### Top 10 Counties by EF3+ Violent Tornadoes (2020–2026)

| Rank | State | County | EF3+ Tornadoes | All Tornadoes | Total Loss | Deaths |
|---:|---|---|---:|---:|---:|---:|
| 1 | MISSISSIPPI | JEFFERSON DAVIS | **3** | 31 | $33.65M | 6 |
| 2 | ARKANSAS | CRAIGHEAD | **3** | 17 | $308.54M | 1 |
| 3 | MISSISSIPPI | COVINGTON | **3** | 17 | $44.48M | 2 |
| 4 | IOWA | POTTAWATTAMIE | **3** | 15 | $0.72M | 1 |
| 5 | MISSISSIPPI | WALTHALL | **3** | 9 | $10.20M | 6 |
| 6 | SOUTH CAROLINA | BARNWELL | **3** | 6 | $2.10M | 0 |
| 7 | MISSISSIPPI | JASPER | **2** | 23 | $23.17M | 2 |
| 8 | ALABAMA | HALE | **2** | 21 | $0.00M | 1 |
| 9 | OKLAHOMA | OKLAHOMA | **2** | 19 | $57.97M | 1 |
| 10 | MISSISSIPPI | MARION | **2** | 17 | $30.27M | 1 |

### Top 10 Counties by Giant Hail (`>= 2.0"` Diameter) Frequency (2020–2026)

| Rank | State | County | Giant Hail (`>=2"`) | Total SCS Events | Total Loss |
|---:|---|---|---:|---:|---:|
| 1 | SOUTH DAKOTA | PENNINGTON | **72** | 647 | $1.00M |
| 2 | TEXAS | TARRANT | **54** | 554 | $838.87M |
| 3 | COLORADO | WASHINGTON | **54** | 280 | $0.12M |
| 4 | COLORADO | LINCOLN | **52** | 226 | $0.06M |
| 5 | TEXAS | DENTON | **40** | 372 | $225.01M |
| 6 | OKLAHOMA | CLEVELAND | **39** | 508 | $63.47M |
| 7 | COLORADO | YUMA | **36** | 422 | $2.43M |
| 8 | TEXAS | TOM GREEN | **36** | 273 | $0.07M |
| 9 | OKLAHOMA | GRADY | **35** | 244 | $0.52M |
| 10 | WISCONSIN | DANE | **34** | 335 | $5.60M |

---

## 8. Seasonal Catastrophe Loss Concentration (Monthly Aggregation, 2020–2026)

| Month | Events | Total Loss | Share of US Losses | Deaths |
|---|---:|---:|---:|---:|
| Jan | 41,122 | **$1.20B** | 1.03% | 490 |
| Feb | 35,829 | **$1.69B** | 1.45% | 429 |
| Mar | 38,122 | **$5.42B** | 4.66% | 395 |
| Apr | 43,970 | **$4.61B** | 3.96% | 268 |
| May | 50,707 | **$9.44B** | 8.12% | 367 |
| Jun | 64,139 | **$2.46B** | 2.12% | 1,120 |
| Jul | 70,161 | **$5.47B** | 4.70% | 1,869 |
| Aug | 54,151 | **$37.88B** | 32.57% | 1,101 |
| Sep | 19,564 | **$36.55B** | 31.43% | 741 |
| Oct | 14,032 | **$7.56B** | 6.50% | 135 |
| Nov | 15,605 | **$1.25B** | 1.07% | 161 |
| Dec | 27,206 | **$2.76B** | 2.37% | 386 |

---

## 9. Upstream NOAA Source Transparency & Underwriting Caveats

1. **County (`C`) vs. NWS Forecast Zone (`Z`) Structure:** NOAA assigns convective perils (Tornado, Hail, Thunderstorm Wind, Flash Flood) to County FIPS (`CZ_TYPE = 'C'`: 263,715 events, $33.05B) and synoptic perils (Hurricane, Wildfire, Winter Storm, High Wind) to NWS Forecast Zones (`CZ_TYPE = 'Z'`: 210,891 events, $83.25B; plus 2 verbatim 2026 Arizona `High Wind` rows logged under `CZ_TYPE = '5'`, $0.00). Join portfolio exposures on `county_key` (`STATE|CZ_TYPE|CZ_FIPS`, 7,869 unique keys) with explicit awareness of `C` vs. `Z` boundaries.
2. **Verbatim NWS Uniform-Allocation Estimates:** Direct narrative audit of the top 25 property and top 10 crop loss events confirms 0 parser errors; however, NWS Tallahassee assigned uniform round estimates across multiple counties during Hurricane Helene (Sep 2024): `$1.00B` property + `$75.00M` crop each in 4 Florida zones (`INLAND DIXIE`, `MADISON`, `LAFAYETTE`, `INLAND TAYLOR` in `ep=195637`), and `$100.00M` crop each across 8 Georgia zones (`ep=195638`). Values are retained verbatim from official NOAA NCEI source files.
3. **Strict Convective vs. Non-Convective Wind Separation:** The Sep 2020 Pacific NW Labor Day east-wind/wildfire outbreaks (`ep=153297` OR $3.62B, `ep=153298` WA $1.05B) are classified under `Non-Convective Wind / Dust`, preserving pure convective SCS loss benchmarks for wind/hail deductible pricing.

---

## 10. How P&C & ILS Teams Use This Database

1. **County-Level Rate Filing & Deductible Tiering:** Join `county_risk_benchmarks` (`county_key` / FIPS) against policy TIV portfolios to price wind/hail percentage deductibles in top giant-hail (`>= 2.0"`) and EF3+ tornado corridors.
2. **Aggregate Stop-Loss & Cat-Bond Attachment Structuring:** Model multi-county outbreak clustering via `episodes_summary` (`112` `$100M+` and `20` `$1B+` episodes) to calibrate per-occurrence vs. annual aggregate reinsurance attachment points.
3. **Agricultural & Crop-Hail Portfolio Stress Testing:** Isolate the **`$6.27B`** crop-damage layer by county, state, and peril group (`storm_events.crop_damage_usd`) for MPCI and private crop-hail underwriting.
4. **CRE Climate-Risk Screening:** Combine `active_loss_years`, `material_loss_1m_events`, and `major_loss_events.jsonl` official narratives for asset-level physical risk due diligence.

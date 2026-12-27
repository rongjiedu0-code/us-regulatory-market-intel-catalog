# Executive Intelligence Brief: US Banking System Health, Uninsured Deposit Risk, CRE Concentration & M&A Velocity (Q3 2026)

**Prepared for**: Bank/Credit Hedge Funds, Corporate Treasurers, Commercial Real Estate Lenders & Regional Bank M&A Advisors  
**Primary Data Source**: 100% Live Official US FDIC BankFind Suite REST API (`REPDTE: 20260930`, 5-quarter panel Q3 2025 – Q3 2026, Failures 2001–2026, M&A 2020–2026)  
**Verification Status**: `32/32` deterministic reconciliation & unit-scale checks PASSED (`reports/audit.json`)

---

## 1. Executive Summary & Macro Takeaways

- **System Scale & Expansion**: As of Q3 2026 (`20260930`), the **4,190** active FDIC-insured US banks and thrifts hold **$26.738T** in total assets, **$20.950T** in total deposits, and **$2.562T** in total equity capital. Across all Call Report filers, system assets expanded **+6.24% YoY** (`Q3 2025 -> Q3 2026`) while total deposits grew **+5.91% YoY**.
- **Uninsured Deposits Remain Structurally Elevated**: Estimated uninsured deposits (`DEPUNINS`) stand at **$8.849T** (**42.24%** of total system deposits), growing **+11.74% YoY** across all filers. Across the industry, **254 banks** carry uninsured deposit ratios `>= 50%`.
- **CRE Concentration Risk Bifurcation**: Total US bank CRE exposure (`LNRECONS + LNREMULT + LNRENRES`) reaches **$3.101T** (**121.06%** of system equity). While G-SIB / Mega banks (`>= $250B`) maintain a low weighted CRE/Equity ratio, **1,551 active banks** (including **41 regional/mid-size banks >= $10B**) exceed the classic **300% CRE-to-Equity** supervisory watch threshold.
- **Compounding Multi-Flag Stress**: **365 active banks** trigger **2 or more** simultaneous deterministic risk flags (CRE >= 300%, Uninsured >= 50%, ROA < 0%, or NPL >= 2.0%), and **39 banks** trigger **3 or more** simultaneous risk flags.
- **Post-SVB Failure Regime Continues into 2026**: Between 2001 and 2026, **577 actual FDIC bank failures** generated **$1.256T** in failed assets and **$107.44B** in estimated DIF losses. The 2023–2026 post-SVB cohort accounts for **16 failures**, **$545.69B** in failed assets (**43.4%** of 26-year failed assets!), and **$34.88B** in DIF cost — including November 2026's failure of **United Fidelity Bank FSB** (`$5.92B` assets).
- **Regional Bank M&A Rebound**: After hitting a multi-year trough of **91 acquired banks in 2024**, FDIC-recorded bank consolidation surged **+51.6% in 2025 (138 targets)** and accelerated further to **152 acquired banks in 2026** — bringing 2020–2026 total acquired targets to **1,134**.

---

## 2. US Banking System 5-Quarter Trajectory (Q3 2025 – Q3 2026)

| Quarter (`REPDTE`) | Call Report Filers | Total Assets | Total Deposits | Uninsured Deposits | Uninsured % | Total CRE Loans | CRE / Equity % | Med NIM % | Med ROA % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `20250930` | 4,452 | $25.371T | $19.885T | $7.925T | 39.86% | $3.010T | 116.22% | 3.68% | 1.10% |
| `20251231` | 4,411 | $25.540T | $20.229T | $8.138T | 40.23% | $3.038T | 116.46% | 3.72% | 1.10% |
| `20260331` | 4,353 | $26.393T | $20.683T | $8.373T | 40.49% | $3.059T | 116.22% | 3.78% | 1.19% |
| `20260630` | 4,314 | $26.753T | $20.877T | $8.694T | 41.65% | $3.081T | 116.80% | 3.85% | 1.23% |
| `20260930` | 4,284 | $26.953T | $21.060T | $8.856T | 42.05% | $3.119T | 120.93% | 3.90% | 1.24% |

## 3. Asset-Tier Risk & Profitability Benchmarks (Q3 2026)

| Asset Tier | Banks | Total Assets | Total Deposits | Wtd Uninsured % | Wtd CRE / Eq % | Med NIM % | Med ROA % | CRE >=300% | Unins >=50% | Unprof | 2+ Flags |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| G-SIB / Mega >= $250B | 17 | $16.732T | $12.740T | 47.00% | 50.33% | 3.05% | 1.14% | 0 | 5 | 0 | 0 |
| Large Regional $50B–$250B | 34 | $4.064T | $3.302T | 38.22% | 141.20% | 3.42% | 1.29% | 4 | 10 | 0 | 2 |
| Mid-Size Regional $10B–$50B | 110 | $2.400T | $1.951T | 34.33% | 237.20% | 3.71% | 1.25% | 37 | 13 | 1 | 11 |
| Community $1B–$10B | 885 | $2.500T | $2.073T | 33.37% | 315.77% | 3.76% | 1.27% | 554 | 93 | 14 | 106 |
| Small Community < $1B | 3,144 | $1.042T | $882.78B | 26.87% | 247.94% | 3.97% | 1.22% | 956 | 133 | 159 | 246 |

## 4. Top 10 Largest US Banks (Q3 2026)

| CERT | Bank Name | ST | Total Assets | Total Deposits | Uninsured % | CRE / Eq % | NIM % | ROA % | YoY Dep % |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 628 | JPMorgan Chase Bank, National Association | OH | $4.175T | $2.901T | 49.52% | 54.94% | 2.90% | 1.48% | 9.51% |
| 3510 | Bank of America, National Association | NC | $2.657T | $2.127T | 43.24% | 35.97% | 2.56% | 1.09% | 1.55% |
| 7213 | Citibank, National Association | SD | $2.019T | $1.579T | 48.08% | 15.58% | 3.05% | 1.06% | 10.44% |
| 3511 | Wells Fargo Bank, National Association | SD | $1.915T | $1.570T | 51.55% | 75.73% | 3.13% | 1.40% | 10.20% |
| 33124 | Goldman Sachs Bank USA | NY | $789.72B | $519.09B | 43.61% | 26.12% | 1.79% | 1.16% | 22.21% |
| 6548 | U.S. Bank National Association | OH | $685.33B | $541.95B | 53.00% | 76.87% | 2.91% | 1.25% | 0.79% |
| 4297 | Capital One, National Association | VA | $661.46B | $512.01B | 21.50% | 25.92% | 8.66% | 1.87% | 2.61% |
| 6384 | PNC Bank, National Association | DE | $622.20B | $472.54B | 45.81% | 78.97% | 3.17% | 1.35% | 7.47% |
| 9846 | Truist Bank | NC | $546.61B | $421.81B | 46.57% | 83.84% | 3.15% | 0.99% | 4.39% |
| 32992 | Morgan Stanley Bank, National Association | UT | $430.13B | $276.18B | 42.74% | 20.58% | 1.41% | 1.55% | 36.99% |

## 5. Counterparty Treasury Watch: Highest Uninsured Deposit Exposure (`>= $10B` Assets)

Corporate treasurers monitoring uninsured deposit concentration should distinguish custody/trust G-SIBs (e.g., State Street, BNY Mellon, Deutsche Bank Trust) from commercial/regional banks carrying high uninsured funding alongside credit risk:

| CERT | Bank Name | ST | Assets | Deposits | Uninsured Deposits | Uninsured % | T1 Lev % | YoY Dep % |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| 623 | Deutsche Bank Trust Company Americas | NY | $42.45B | $30.78B | $28.54B | **92.70%** | 24.97% | 9.38% |
| 14 | State Street Bank and Trust Company | MA | $397.45B | $317.28B | $241.69B | **76.18%** | 5.82% | 10.93% |
| 57890 | HSBC Bank USA, National Association | VA | $163.38B | $133.50B | $91.65B | **68.65%** | 10.24% | -1.19% |
| 639 | The Bank of New York Mellon | NY | $392.89B | $338.88B | $227.25B | **67.06%** | 6.00% | 6.52% |
| 33306 | CIBC Bank USA | IL | $68.25B | $52.71B | $35.10B | **66.59%** | 13.79% | 9.11% |
| 57993 | ServisFirst Bank | AL | $18.32B | $14.11B | $9.21B | **65.24%** | 11.27% | -0.13% |
| 8273 | UMB Bank, National Association | MO | $72.36B | $60.44B | $39.24B | **64.93%** | 9.15% | -0.03% |
| 17281 | City National Bank | CA | $101.83B | $84.65B | $50.48B | **59.63%** | 9.76% | 5.52% |
| 34968 | Banco Popular de Puerto Rico | PR | $61.91B | $56.95B | $33.40B | **58.65%** | 7.39% | 3.66% |
| 1281 | Washington Trust Bank | WA | $10.68B | $9.04B | $5.21B | **57.60%** | 9.80% | 1.90% |

## 6. CRE Concentration Watchlist: `>= $10B` Banks Exceeding 300% CRE / Equity

Out of **1,551** active banks exceeding 300% CRE/Equity nationwide, **41** are regional/mid-size institutions with `>= $10B` in assets. Top 12 by CRE/Equity concentration:

| CERT | Bank Name | ST | Assets | Total CRE | CRE / Eq % | Const / Eq % | NPL % | ROA % | Watch Flags |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 57919 | ConnectOne Bank | NJ | $14.77B | $9.03B | **518.13%** | 52.42% | 0.55% | 1.15% | 1 |
| 58665 | Live Oak Banking Company | NC | $16.89B | $6.54B | **516.50%** | 81.40% | 4.12% | 0.89% | 2 |
| 12010 | Provident Bank | NJ | $25.81B | $14.99B | **467.61%** | 24.60% | 0.70% | 1.36% | 2 |
| 57993 | ServisFirst Bank | AL | $18.32B | $9.44B | **456.96%** | 75.83% | 1.11% | 1.89% | 2 |
| 11578 | Burke & Herbert Bank & Trust Company | VA | $11.00B | $5.66B | **449.41%** | 35.05% | 1.35% | 1.24% | 1 |
| 32541 | Flagstar Bank, National Association | NY | $87.41B | $34.15B | **446.75%** | 16.76% | 5.06% | 0.10% | 2 |
| 6976 | Dime Commercial Bank | NY | $15.54B | $7.51B | **442.60%** | 4.10% | 0.92% | 1.04% | 1 |
| 16068 | Apple Bank | NY | $19.96B | $6.79B | **426.21%** | 0.00% | 0.30% | 0.48% | 1 |
| 19977 | Israel Discount Bank of New York | NY | $14.54B | $5.93B | **404.33%** | 43.25% | 1.36% | 0.75% | 2 |
| 12854 | Centier Bank | IN | $10.57B | $3.88B | **396.52%** | 65.72% | 0.71% | 1.59% | 1 |
| 1225 | Farmers and Merchants Bank of Long Beach | CA | $11.30B | $5.44B | **396.39%** | 29.41% | 0.05% | 0.24% | 2 |
| 28359 | OceanFirst Bank, National Association | NJ | $23.28B | $10.44B | **387.26%** | 29.68% | 0.86% | 0.38% | 2 |

## 7. High-Priority Multi-Flag Watchlist (`>= 3` Simultaneous Risk Flags, Largest by Assets)

Only **39** active FDIC banks out of 4,190 simultaneously breach 3 or more deterministic risk thresholds (CRE >= 300%, Uninsured >= 50%, ROA < 0%, NPL >= 2.0%). Largest 10 by total assets:

| CERT | Bank Name | ST | Assets | Uninsured % | CRE / Eq % | NPL % | ROA % | T1 Lev % | Flags |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 24045 | Banc of California | CA | $34.86B | 27.92% | 309.75% | 2.57% | -0.23% | 9.77% | **3** |
| 33539 | Preferred Bank | CA | $7.82B | 51.09% | 483.03% | 2.68% | 1.69% | 10.78% | **3** |
| 34403 | Coastal Community Bank | WA | $5.27B | 19.17% | 300.50% | 2.02% | -0.36% | 9.30% | **3** |
| 20884 | Bank of Guam | GU | $3.21B | 67.49% | 469.56% | 2.40% | 0.50% | 8.49% | **3** |
| 35541 | BCB Community Bank | NJ | $3.02B | 44.90% | 608.31% | 2.03% | -5.80% | 8.99% | **3** |
| 58090 | FFB Bank | CA | $1.70B | 54.27% | 439.81% | 2.75% | 1.21% | 11.55% | **3** |
| 33928 | Patriot Bank, National Association | CT | $1.50B | 58.16% | 465.90% | 2.84% | 0.77% | 9.79% | **3** |
| 32203 | Summit State Bank | CA | $937.4M | 24.27% | 614.67% | 2.44% | -0.10% | 11.03% | **3** |
| 8889 | Midwest Regional Bank | MO | $920.4M | 26.18% | 567.60% | 8.41% | -1.00% | 10.05% | **3** |
| 58741 | Fieldpoint Private Bank & Trust | CT | $847.1M | 15.31% | 358.44% | 2.99% | -0.62% | 7.89% | **3** |

## 8. 2001–2026 FDIC Bank Failures & Complete 2023–2026 Post-SVB Ledger

- **26-Year Actual Failure Toll (2001–2026)**: **577** actual bank failures (`RESTYPE = 'FAILURE'`), **$1.256T** failed assets, **$970.36B** failed deposits, and **$107.44B** estimated DIF loss (excluding 13 Open Bank Assistance transactions from 2008–2009).
- **2023–2026 Post-SVB Cohort**: **16** actual failures totaling **$545.69B** in failed assets and **$34.88B** in estimated DIF loss:

| Fail Date | CERT | Failed Bank Name | Location | Failed Assets | Failed Deposits | Est. DIF Cost | Acquirer |
|---|---:|---|---|---:|---:|---:|---|
| 2026-11-27 | 29566 | UNITED FIDELITY BANK FSB | EVANSVILLE, IN | $5.92B | $5.37B | N/A | FIRST-CITIZENS BANK&TRUST CO |
| 2026-09-25 | 58590 | NANO BANC | IRVINE, CA | $736.2M | $685.8M | $114.1M | SUNWEST BANK |
| 2026-08-21 | 33802 | TIOGA-FRANKLIN SAVINGS BANK | PHILADELPHIA, PA | $68.4M | $66.6M | $5.4M | SECOND FEDERAL SAVINGS AND LOAN ASSOCIATION OF PHILADELP |
| 2026-07-17 | 25744 | SMALL BUSINESS BANK | LENEXA, KS | $72.9M | $68.8M | $5.7M | THE FARMERS STATE BANK OF OAKLEY, KANSAS |
| 2026-07-10 | 28722 | KENTLAND FS&LA | KENTLAND, IN | $3.8M | $3.7M | $1.2M | KENTLAND BANK |
| 2026-05-01 | 25796 | COMMUNITY BANK AND TRUST - WEST GEORGIA | LAGRANGE, GA | $305.7M | $296.4M | $97.3M | ANCHOR BANK |
| 2026-01-30 | 57488 | METROPOLITAN CAPITAL B&T | CHICAGO, IL | $261.2M | $212.2M | $18.6M | FIRST INDEPENDENCE BANK |
| 2025-06-27 | 5520 | SANTA ANNA NATIONAL BANK | SANTA ANNA, TX | $76.9M | $71.4M | $12.4M | COLEMAN COUNTY STATE BANK |
| 2025-01-17 | 28611 | PULASKI SAVINGS BANK | CHICAGO, IL | $49.5M | $42.7M | $31.6M | MILLENNIUM BANK |
| 2024-10-18 | 4134 | FIRST NB OF LINDSAY | LINDSAY, OK | $107.8M | $97.5M | $43.6M | FIRST BANK & TRUST CO. |
| 2024-04-26 | 27332 | REPUBLIC BANK | PHILADELPHIA, PA | $5.87B | $4.37B | $707.5M | FULTON BANK, NATIONAL ASSOCIATION |
| 2023-11-03 | 8758 | CITIZENS BANK | SAC CITY, IA | $60.4M | $52.3M | $12.3M | IOWA TRUST & SAVINGS BANK |
| 2023-07-28 | 25851 | HEARTLAND TRI-STATE BANK | ELKHART, KS | $139.4M | $130.1M | $42.3M | DREAM FIRST BANK,NATIONAL ASSOCIATION |
| 2023-05-01 | 59017 | FIRST REPUBLIC BANK | SAN FRANCISCO, CA | $212.64B | $176.44B | $15.17B | JPMORGAN CHASE BANK, N.A. |
| 2023-03-12 | 57053 | SIGNATURE BANK | NEW YORK, NY | $110.36B | $88.61B | $0 | FLAGSTAR BANK, N.A. |
| 2023-03-10 | 24735 | SILICON VALLEY BANK | SANTA CLARA, CA | $209.03B | $175.38B | $18.61B | FIRST-CITIZENS BANK & TRUST COMPANY |

## 9. Regional Bank M&A Consolidation Velocity (2020–2026)

Annual FDIC-recorded acquired/merged target bank count (`event_role = 'TARGET_ACQUIRED'`, `CHANGECODE` 221/222/223/224):

| Year | Acquired Target Banks | YoY Change |
|---|---:|---:|
| 2020 | **282** | — |
| 2021 | **226** | -19.9% |
| 2022 | **137** | -39.4% |
| 2023 | **108** | -21.2% |
| 2024 | **91** | -15.7% |
| 2025 | **138** | +51.6% |
| 2026 | **152** | +10.1% |

**Most Active Surviving Acquirers (2025–2026)**:

| Acquirer CERT | Surviving Acquirer Bank | Completed Target Acquisitions (2025–2026) |
|---:|---|---:|
| 11813 | CADENCE BANK | **7** |
| 5749 | Foresight Bank | **5** |
| 1027 | Fm Bank And Trust | **4** |
| 16835 | Prosperity Bank | **3** |
| 25858 | Equity Bank | **3** |
| 17798 | Beacon Bank and Trust | **3** |
| 14382 | Fidelity Bank & Trust | **3** |
| 35095 | TowneBank | **3** |

---

*All metrics, tables, and ratios in this report were programmatically generated from verified DuckDB tables (`fdic_banks_intel.duckdb`) reconciled 100% against SHA-256 archived US FDIC BankFind Suite API responses (`raw/manifest.json`).*

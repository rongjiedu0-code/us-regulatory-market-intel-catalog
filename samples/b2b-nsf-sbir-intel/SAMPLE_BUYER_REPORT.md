# Executive Intelligence Brief: US NSF SBIR/STTR Deep-Tech Non-Dilutive Capital (2020–2026)

**Prepared for:** Deep-Tech Venture Capital Funds, Corporate Venture Capital (CVC), Defense/Industrial Scouts, and Enterprise Cloud / GPU / EDA Vendors  
**Primary Data Source:** Official US National Science Foundation (NSF) Awards REST API (100% full-population commercial SBIR/STTR awards, `startDate` `2020-01-01` to `2026-12-15`, latest award notice `2026-12-14`)  
**Verification Status:** 31 / 31 deterministic reconciliation & SHA-256 integrity checks passed (`verify.py`).

---

## 1. Executive Summary: $1.512B Deployed Across 2,203 Commercial Deep-Tech Startups

Between 2020 and 2026 YTD, the National Science Foundation obligated **$1,511,996,561** in non-dilutive R&D capital across **2,772 commercial SBIR and STTR awards** to **2,203 unique US deep-tech startups** spanning **53 states and territories**.

Key structural signals for institutional deal-sourcing and enterprise tech sales:

1. **The Phase I -> Phase II Filter Works at Scale (28.06% Graduation Rate):** Out of **1,914** startups that won a Phase I award in 2020–2026, **537** (**28.06%**) successfully graduated to Phase II within the window, unlocking a **4.7x step-up in median check size** (from **$256,000** median in Phase I to **$1,199,999** median in SBIR Phase II and **$1,105,287** in STTR Phase II).
2. **Hidden Private-Capital Co-Investment Signal (+$143.56M Above Initial Ceilings):** Cumulative obligated capital (**$1,511,996,561**) exceeds initial estimated award ceilings (**$1,368,438,020**) by **+$143,558,541 (+10.49%)**. Because NSF Phase IIB supplements match qualified third-party equity investment or commercial revenue, Phase II startups whose obligated dollars significantly exceed their initial ceiling (e.g., `JUNEBRAIN`, `RHAEOS`, `LUCENDI`, `CELLDROP`, `UCHU BIOSENSORS`) are pre-validated candidates with active commercial or VC momentum.
3. **2025 Breakout in Hard-Tech Hardware & Compute:** While overall award volume moderated in 2025, three hard-tech verticals more than doubled YoY in obligated funding from 2024 to 2025: **Quantum Tech (+164.56% YoY)**, **Robotics & Autonomy (+116.81% YoY)**, and **Semiconductors & Photonics (+100.83% YoY)**.
4. **Launch of NSF SBIR/STTR Fast-Track (2025–2026):** NSF introduced Fast-Track awards in 2025–2026 (**22 awards**, **$27.90M** obligated across 17 SBIR + 5 STTR Fast-Tracks), delivering a **$1.55M median single award** directly to high-conviction deep-tech teams without waiting for sequential Phase I -> II cycles.

---

## 2. Annual Non-Dilutive Capital Deployment (2020–2026 YTD)

| Start Year | Commercial Awards | Unique Startups | Total Obligated USD | SBIR | STTR | Phase I | Phase II | Fast-Track / Other |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **2020** | 534 | 527 | $235,994,352 | 451 | 83 | 409 | 125 | 0 |
| **2021** | 525 | 525 | $254,699,439 | 446 | 79 | 403 | 122 | 0 |
| **2022** | 379 | 379 | $207,259,872 | 301 | 78 | 270 | 109 | 0 |
| **2023** | 443 | 443 | $255,750,725 | 381 | 62 | 304 | 139 | 0 |
| **2024** | 392 | 392 | $199,766,412 | 337 | 55 | 281 | 111 | 0 |
| **2025** | 311 | 310 | $209,245,423 | 248 | 63 | 189 | 110 | 12 |
| **2026*** | 188 | 188 | $149,280,338 | 163 | 25 | 85 | 93 | 10 |
| **Total** | **2,772** | **2,203** | **$1,511,996,561** | **2,327** | **445** | **1,941** | **809** | **22** |

**2026 reflects awards with `startDate` in 2026 posted to the NSF API through `2026-12-14`. Notice that in 2026 YTD, Phase II awards (93) outnumber Phase I awards (85), reflecting larger average check sizes ($794K/award vs. $442K/award in 2020).*

---

## 3. Program & Phase Check-Size Economics

| Program | Phase | Awards | Unique Startups | Total Obligated USD | Median Award | Mean Award | Max Single Award |
|---|---|---:|---:|---:|---:|---:|---:|
| **SBIR** | Phase I | 1,555 | 1,532 | $411,284,034 | $256,000 | $264,491 | $399,984 |
| **SBIR** | Phase II | 755 | 747 | $906,943,272 | $1,199,999 | $1,201,249 | $1,923,961 |
| **SBIR** | Phase IIB / Fast-Track / Other | 17 | 17 | $21,513,024 | $1,546,866 | $1,265,472 | $1,554,000 |
| **STTR** | Phase I | 386 | 384 | $102,191,764 | $256,000 | $264,746 | $344,965 |
| **STTR** | Phase II | 54 | 54 | $63,676,897 | $1,105,287 | $1,179,202 | $1,932,986 |
| **STTR** | Phase IIB / Fast-Track / Other | 5 | 5 | $6,387,570 | $1,553,239 | $1,277,514 | $1,555,000 |
| **Total** | **All Phases** | **2,772** | **2,203** | **$1,511,996,561** | — | **$545,453** | **$1,932,986** |

---

## 4. Deep-Tech Vertical Velocity (2020–2026)

*Verticals are multi-label deterministic classifications audited on award titles and abstracts (e.g., an AI-enabled surgical robot counts in both AI/ML and Robotics & Autonomy).*

| Deep-Tech Vertical | Awards | Unique Startups | Total Obligated USD | P1 / P2 | 2024 USD | 2025 USD | 2024–2025 YoY | 2026 YTD USD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **BioTech & MedTech** | 879 | 732 | $473,228,266 | 629 / 246 | $64,999,872 | $75,188,978 | **+15.68%** | $42,723,678 |
| **AI & Machine Learning** | 719 | 608 | $379,693,136 | 513 / 197 | $63,759,563 | $59,609,192 | -6.51% | $45,763,296 |
| **CleanTech, Energy & Adv. Materials** | 545 | 466 | $311,427,506 | 365 / 174 | $46,724,888 | $40,820,693 | -12.64% | $34,247,655 |
| **Robotics & Autonomy** | 277 | 229 | $152,750,062 | 187 / 84 | $12,464,470 | $27,023,646 | **+116.81%** | $15,283,470 |
| **Semiconductors & Photonics** | 269 | 228 | $141,460,357 | 195 / 68 | $16,894,566 | $33,929,296 | **+100.83%** | $18,289,634 |
| **Cybersecurity, Cloud & Ent. Software** | 123 | 109 | $57,320,468 | 93 / 30 | $9,585,974 | $8,608,415 | -10.20% | $1,966,717 |
| **Quantum Tech** | 26 | 25 | $10,168,967 | 22 / 4 | $1,374,753 | $3,637,001 | **+164.56%** | $304,905 |

**Strategic Takeaway for Enterprise Cloud/GPU & EDA Sales:**
- **AI & Machine Learning** represents **608 unique startups** ($379.69M) with strong 2026 YTD persistence ($45.76M, ~30.7% of all 2026 YTD NSF SBIR/STTR dollars).
- **Semiconductors & Photonics** (**228 startups**, $141.46M) doubled in 2025 ($33.93M vs. $16.89M in 2024), creating a concentrated high-ACV prospect pool for EDA software, foundry shuttle, and metrology vendors.
- **Robotics & Autonomy** (**229 startups**, $152.75M) similarly doubled in 2025 ($27.02M), signaling strong federal backing for physical-AI and industrial autonomy.

---

## 5. Top 15 US Deep-Tech Startup Hubs

| Rank | State | Top City (by USD) | Awards | Unique Startups | Total Obligated USD | P1 -> P2 Graduated | P2 Grad Rate |
|---:|---|---|---:|---:|---:|---:|---:|
| 1 | **CA** | SAN DIEGO | 595 | 458 | $334,345,529 | 129 / 406 | 31.77% |
| 2 | **MA** | CAMBRIDGE | 259 | 206 | $151,792,299 | 52 / 169 | 30.77% |
| 3 | **NY** | NEW YORK | 187 | 150 | $106,368,226 | 35 / 127 | 27.56% |
| 4 | **TX** | HOUSTON | 157 | 130 | $79,698,080 | 27 / 112 | 24.11% |
| 5 | **PA** | PHILADELPHIA | 103 | 83 | $60,536,444 | 20 / 68 | 29.41% |
| 6 | **CO** | BOULDER | 109 | 83 | $58,585,175 | 25 / 75 | **33.33%** |
| 7 | **NC** | DURHAM | 105 | 85 | $56,829,777 | 19 / 72 | 26.39% |
| 8 | **MD** | BALTIMORE | 100 | 83 | $49,066,220 | 14 / 73 | 19.18% |
| 9 | **FL** | ORLANDO | 91 | 73 | $47,546,923 | 17 / 64 | 26.56% |
| 10 | **WA** | SEATTLE | 79 | 62 | $43,351,988 | 17 / 55 | 30.91% |
| 11 | **IL** | CHICAGO | 76 | 59 | $42,545,423 | 15 / 51 | 29.41% |
| 12 | **MI** | ANN ARBOR | 70 | 57 | $38,516,266 | 13 / 48 | 27.08% |
| 13 | **AZ** | TUCSON | 63 | 47 | $37,277,802 | 15 / 40 | **37.50%** |
| 14 | **VA** | CHARLOTTESVILLE | 59 | 46 | $32,133,614 | 13 / 41 | 31.71% |
| 15 | **NJ** | PRINCETON | 54 | 44 | $28,747,912 | 10 / 40 | 25.00% |

**Hub Alpha Insight:** While CA ($334.35M) and MA ($151.79M) capture 32.15% of total capital, **Arizona (37.50% P2 graduation, anchored by Tucson photonics/optical spinouts)** and **Colorado (33.33% P2 graduation, anchored by Boulder quantum/materials/aerospace spinouts)** outperform every coastal hub in Phase I -> Phase II conversion efficiency.

---

## 6. Top 25 Highest-Funded NSF SBIR/STTR Deep-Tech Startups (2020–2026)

| Rank | Startup (`company_norm`) | UEI | HQ | Awards (P1/P2) | Total Obligated USD | Active Years | Verticals |
|---:|---|---|---|---:|---:|---|---|
| 1 | **SOWN TO GROW** | `GYZAA15MJKZ5` | OAKLAND, CA | 3 (1/2) | $3,061,497 | 2020–2026 | AI & Machine Learning |
| 2 | **SKYGIG** | `NKBPEH8K1587` | CAMPBELL, CA | 3 (1/2) | $2,624,998 | 2020–2023 | Semiconductors & Photonics |
| 3 | **AKANOCURE PHARMACEUTICALS** | `QMU8ZFLN2A34` | WEST LAFAYETTE, IN | 3 (1/2) | $2,205,999 | 2020–2024 | BioTech & MedTech |
| 4 | **HALOMINE** | `FT1LJN4UPKJ3` | ITHACA, NY | 3 (2/1) | $2,195,233 | 2020–2021 | CleanTech, Energy & Adv. Materials |
| 5 | **RHAEOS** | `M7AZFQWPZJ65` | CHICAGO, IL | 2 (1/1) | $2,173,961 | 2020–2021 | BioTech & MedTech |
| 6 | **CELLDROP** | `NJXGWEBDRJH5` | LARAMIE, WY | 2 (1/1) | $2,155,725 | 2021–2023 | BioTech & MedTech |
| 7 | **PSYONIC** | `C3GWZTCVJNY7` | SAN DIEGO, CA | 2 (0/2) | $2,143,154 | 2020–2022 | BioTech & MedTech |
| 8 | **UCHU BIOSENSORS** | `R3PNB11SWZ61` | CAMBRIDGE, MA | 2 (1/1) | $2,130,998 | 2020–2022 | Semiconductors & Photonics; BioTech & MedTech |
| 9 | **SENTIRE MEDICAL SYSTEMS** | `PN1YBCR5ENP3` | PALM BEACH GARDENS, FL | 3 (2/1) | $2,121,265 | 2020–2025 | Robotics & Autonomy; BioTech & MedTech |
| 10 | **ICORIUM ENGINEERING COMPANY** | `XLG7RKBUBM82` | LAWRENCE, KS | 2 (1/1) | $2,044,504 | 2023–2025 | CleanTech, Energy & Adv. Materials |
| 11 | **LELANTOS** | `P897EJD5VVM9` | NEW YORK, NY | 2 (1/1) | $1,997,578 | 2020–2021 | Semiconductors & Photonics; CleanTech; Cyber/Cloud |
| 12 | **VIVIFI MEDICAL** | `GT2FKG1Z3GM3` | HOUSTON, TX | 2 (1/1) | $1,990,999 | 2020–2022 | BioTech & MedTech |
| 13 | **NEW IRIDIUM** | `CD43MSX5VM25` | BOULDER, CO | 3 (2/1) | $1,980,999 | 2020–2023 | CleanTech, Energy & Adv. Materials; BioTech & MedTech |
| 14 | **CATHBUDDY** | `JJK1MMTLKBS7` | SYRACUSE, NY | 2 (1/1) | $1,975,999 | 2020–2022 | Other Deep-Tech |
| 15 | **INDRIO TECHNOLOGIES** | `G8LLBAQQBGE1` | RIVERSIDE, CA | 2 (1/1) | $1,975,998 | 2020–2022 | Other Deep-Tech |
| 16 | **CARTESIAN SYSTEMS** | `LE2UZ9EC2KQ4` | CAMBRIDGE, MA | 2 (1/1) | $1,974,488 | 2023–2024 | AI & Machine Learning |
| 17 | **NANOPATTERN TECHNOLOGIES** | `NELRAB8DDK27` | CHICAGO, IL | 2 (1/1) | $1,956,162 | 2020–2021 | Semiconductors & Photonics; CleanTech |
| 18 | **EMPO HEALTH** | `GK2MFTYWFK26` | SAN BRUNO, CA | 2 (1/1) | $1,955,999 | 2021–2024 | AI & Machine Learning |
| 19 | **WINTER INNOVATIONS** | `HN59XB7N2JE5` | KNOXVILLE, TN | 2 (1/1) | $1,955,990 | 2021–2023 | BioTech & MedTech |
| 20 | **MADISON SCIENTIFIC** | `QCUQVKDGECN7` | MADISON, WI | 2 (1/1) | $1,955,700 | 2020–2023 | BioTech & MedTech |
| 21 | **CANOPII** | `LX2YMERKNBL3` | SILVERTON, OR | 2 (1/1) | $1,955,061 | 2021–2023 | AI & Machine Learning; Robotics & Autonomy |
| 22 | **BLUESTEM BIOSCIENCES** | `GWTCKKY5TUN6` | OMAHA, NE | 2 (1/1) | $1,954,223 | 2024–2025 | CleanTech, Energy & Adv. Materials; BioTech & MedTech |
| 23 | **VIQI** | `Q9SJLEHFN2W7` | SANTA BARBARA, CA | 2 (1/1) | $1,952,345 | 2020–2022 | AI & Machine Learning; BioTech & MedTech |
| 24 | **RESUTURE** | `DD4NZFP3KVW8` | PHOENIX, AZ | 2 (1/1) | $1,951,725 | 2021–2023 | AI & Machine Learning; BioTech & MedTech |
| 25 | **INNATRIX** | `MC72EA9LJ9A5` | CARY, NC | 2 (1/1) | $1,951,681 | 2020–2023 | BioTech & MedTech |

---

## 7. Actionable Deal-Sourcing & Enterprise Go-To-Market Playbooks

- **Seed / Series A Deep-Tech VCs:** Query `company_profiles` for `latest_year >= 2025` AND `has_phase2_graduation = TRUE` (or `phase = 'Phase IIB / Fast-Track / Other'`) to surface freshly validated startups with $1.2M–$1.9M of non-dilutive runway right before their institutional Series A round.
- **Enterprise Cloud / GPU / EDA Account Executives:** Target the **228 Semiconductors & Photonics** startups, **608 AI/ML** startups, and **229 Robotics & Autonomy** startups directly via `data/company_profiles.jsonl` (includes exact UEI, HQ city/state, obligated budget, and active years) and join with `sbir_awards.pi_name` for technical buyer outreach.
- **Corporate Venture Capital & Defense Scouts:** Monitor non-coastal high-efficiency hubs (**Boulder CO, Tucson AZ, Ann Arbor MI, West Lafayette IN, Lawrence KS, Laramie WY**) where Phase II graduation rates rival or exceed Silicon Valley with significantly lower private-market valuation competition.

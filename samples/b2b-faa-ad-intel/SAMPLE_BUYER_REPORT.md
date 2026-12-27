# Executive Aviation Safety & Compliance Intelligence Brief (2020–2026)
### US FAA Airworthiness Directives (14 CFR Part 39): Fleet Exposure, OEM Compliance Burden & MRO Cost Drivers

**Prepared for**: Commercial Airline Technical Operations, Part 145 MRO Planners, Aircraft Lessors & Aviation Insurers  
**Data Source**: 100% Official US Federal Register REST API v1 & GPO XML Full-Text Archive (`faa_ad_intel.duckdb`)  
**Coverage**: January 1, 2020 – December 31, 2026 (**2,591** official FAA Final Rules; **35/35** `verify.py` checks passed)

---

## 1. Executive Summary

Between 2020 and 2026, the Federal Aviation Administration (FAA) issued **2,591** `14 CFR Part 39` Airworthiness Directive Final Rules imposing at least **$4.245 billion** (`$4,244,567,457`) in explicitly quantified US operator compliance costs across **2,294** costed directives and **1,068,352** cumulative affected US-registered aircraft, engines, propellers, and appliances.

Four structural findings stand out for fleet operators, MROs, lessors, and underwriters:

1. **Urgent (No-NPRM) Directives Rebounded to a 7-Year High in 2026**: Across the full 7-year window, **621 ADs (23.97%)** were issued as *Immediately Adopted ADs* (`Final rule; request for comments`), bypassing standard Notice of Proposed Rulemaking (NPRM) lead times. After declining from 27.02% (2020) to 20.00% (2024), urgency surged back to **24.61% in 2025** and **27.30% in 2026**—raising unscheduled AOG (Aircraft on Ground) and MRO slot-disruption risk.
2. **Boeing Carries the Highest Dollar Burden ($917.2M) While Airbus Leads in Volume (531 ADs)**: Airbus commercial airplanes account for 531 ADs ($777.1M total US cost; $1.46M average per AD), whereas Boeing accounts for 344 ADs and **$917.2M** in US fleet compliance costs ($2.67M average per AD), while Pratt & Whitney ranks #3 in total dollar burden at **$571.0M** across just 66 ADs—driven by the $151.7M GTF PW1100G hub replacement campaign (AD `2024-05-09` / `2024-06419`).
3. **Powerplant & Structural Fatigue Dominate Compliance Spend ($2.08B Combined)**: **Engine / Turbine / Powerplant** ($1337.3M across 415 ADs) and **Structural Fatigue / Cracking** ($746.7M across 360 ADs, with the highest median cost per AD at **$163,200**) represent **49.1%** of all quantified US compliance costs. Meanwhile, **Avionics / Flight Control / Software** exhibits the highest urgency rate (**32.92%** immediately adopted).
4. **73.79% of FAA ADs Harmonize Foreign MCAI—Creating a Built-In Early Warning Window**: **1,912 of 2,591** FAA Final Rules incorporate Mandatory Continuing Airworthiness Information (MCAI) originated by foreign aviation authorities—chiefly **EASA (1,381 ADs)**, **Transport Canada (400)**, **ANAC Brazil (63)**, and **UK CAA (22)**. Airlines and MROs monitoring foreign authority bulletins gain actionable lead time on parts procurement and hangar scheduling before FAA Final Rule publication.

---

## 2. Seven-Year FAA AD Volume, Urgency & Fleet Cost Trajectory (2020–2026)

| Year | Total FAA Rules | Immediately Adopted (Urgent) | Urgent Share | Foreign MCAI Count | Cumulative US Affected Units | Estimated US Fleet Cost (USD) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **2020** | 396 | 107 | 27.02% | 283 | 129,089 | $450,860,636 |
| **2021** | 489 | 117 | 23.93% | 370 | 126,337 | $491,983,156 |
| **2022** | 424 | 95 | 22.41% | 299 | 122,243 | $809,906,796 |
| **2023** | 348 | 76 | 21.84% | 263 | 149,184 | $547,359,015 |
| **2024** | 280 | 56 | 20.00% | 196 | 94,914 | $623,702,956 |
| **2025** | 317 | 78 | 24.61% | 246 | 298,341 | $684,350,190 |
| **2026** | 337 | 92 | 27.30% | 255 | 148,244 | $636,404,708 |
| **Total (2020–2026)** | **2,591** | **621** | **23.97%** | **1,912** | **1,068,352** | **$4,244,567,457** |

---

## 3. OEM Burden Comparison: Airframers, Rotorcraft & Propulsion

### Top 15 OEMs by FAA AD Volume (2020–2026)

| Rank | Canonical OEM | AD Count | Urgent ADs | Urgent % | Foreign MCAI | Cumulative US Units | Estimated US Fleet Cost (USD) | Top Unsafe Condition Category |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | **Airbus** | 531 | 111 | 20.90% | 530 | 193,522 | $777,132,898 | Other Safety Defect |
| 2 | **Boeing** | 344 | 74 | 21.51% | 22 | 133,071 | $917,236,791 | Structural Fatigue / Cracking |
| 3 | **Airbus Helicopters** | 311 | 73 | 23.47% | 309 | 64,997 | $130,251,334 | Rotor / Transmission / Drivetrain |
| 4 | **Bombardier** | 131 | 14 | 10.69% | 131 | 44,977 | $142,693,778 | Avionics / Flight Control / Software |
| 5 | **Leonardo** | 114 | 38 | 33.33% | 113 | 8,860 | $27,195,087 | Rotor / Transmission / Drivetrain |
| 6 | **Rolls-Royce** | 87 | 25 | 28.74% | 82 | 13,137 | $174,303,590 | Engine / Turbine / Powerplant |
| 7 | **GE Aerospace** | 86 | 17 | 19.77% | 20 | 21,781 | $207,425,071 | Engine / Turbine / Powerplant |
| 8 | **Bell Textron** | 81 | 26 | 32.10% | 61 | 22,165 | $27,239,501 | Rotor / Transmission / Drivetrain |
| 9 | **Dassault Aviation** | 72 | 7 | 9.72% | 72 | 11,493 | $33,395,721 | Other Safety Defect |
| 10 | **Embraer** | 68 | 27 | 39.71% | 67 | 13,515 | $187,042,122 | Avionics / Flight Control / Software |
| 11 | **Pratt & Whitney** | 66 | 16 | 24.24% | 15 | 14,797 | $570,997,473 | Engine / Turbine / Powerplant |
| 12 | **ATR** | 55 | 8 | 14.55% | 55 | 1,810 | $13,673,648 | Other Safety Defect |
| 13 | **De Havilland Canada / Viking Air** | 55 | 4 | 7.27% | 53 | 3,344 | $34,811,170 | Avionics / Flight Control / Software |
| 14 | **MHI RJ Aviation** | 48 | 4 | 8.33% | 48 | 25,410 | $153,978,720 | Other Safety Defect |
| 15 | **Pilatus Aircraft** | 40 | 3 | 7.50% | 39 | 5,917 | $9,924,898 | Avionics / Flight Control / Software |

### Commercial Aircraft & Engine Family Highlights
- **Narrowbody Workhorses**: **Airbus A320 Family** (161 ADs, 40 urgent, 160,869 cumulative US units, **$508.6M**) and **Boeing 737** (102 ADs, 28 urgent, 83,748 cumulative US units, **$372.8M**) together represent **$881.4M** in US compliance cost.
- **Widebody Fleet Exposure**: **Airbus A330** (95 ADs, **$164.6M**), **Boeing 777** (43 ADs, **$131.2M**), **Boeing 757** (35 ADs, **$122.1M**), **Boeing 787** (63 ADs, **$101.2M**), and **Airbus A350** (132 ADs, **$41.2M**).
- **Regional Jet Lessors Alert**: **Embraer E-Jet (ERJ 170/190)** logged 42 ADs with a **52.4% urgency rate** (22 immediately adopted) and **$171.0M** in US compliance costs; **MHI RJ CRJ (CL-600)** logged 0 ADs totaling **$0.0M**.
- **Propulsion OEMs**: **Pratt & Whitney** leads engine OEM compliance spend at **$571.0M** (66 ADs, 24.24% urgent), followed by **GE Aerospace** at **$207.4M** (86 ADs), **Rolls-Royce** at **$174.3M** (87 ADs, 28.74% urgent), and **CFM International** at **$169.3M** (33 ADs).

---

## 4. Unsafe Condition Root-Cause Benchmarks

| Unsafe Condition Category | AD Count | Urgent % | Cumulative US Units | Median Cost / AD (USD) | Total US Fleet Cost (USD) | Top OEM |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| **Engine / Turbine / Powerplant** | 415 | 26.75% | 194,790 | $89,760 | **$1,337,275,430** | GE Aerospace |
| **Structural Fatigue / Cracking** | 360 | 17.22% | 131,573 | $163,200 | **$746,652,737** | Airbus |
| **Fire / Fuel / Electrical Arcing** | 366 | 25.41% | 85,295 | $80,745 | **$511,471,198** | Airbus |
| **Landing Gear / Brakes / Hydraulics** | 183 | 24.59% | 53,747 | $72,420 | **$464,751,302** | Airbus |
| **Avionics / Flight Control / Software** | 325 | 32.92% | 145,433 | $57,800 | **$401,414,894** | Boeing |
| **Other Safety Defect** | 421 | 17.81% | 129,104 | $27,989 | **$317,670,250** | Airbus |
| **Cabin / Door / Pressurization / Oxygen** | 202 | 18.81% | 254,990 | $87,890 | **$285,256,307** | Airbus |
| **Rotor / Transmission / Drivetrain** | 275 | 28.00% | 66,726 | $21,505 | **$143,757,488** | Airbus Helicopters |
| **Corrosion / Manufacturing Defect** | 44 | 29.55% | 6,694 | $101,320 | **$36,317,852** | Bell Textron |

*Underwriting & MRO takeaway*: **Structural Fatigue / Cracking** has the highest median cost per AD ($163,200), because structural ADs typically mandate heavy-check hangar access and multi-hundred-hour teardown/modification campaigns. Conversely, **Avionics / Flight Control / Software** (32.92% urgent) and **Corrosion / Manufacturing Defect** (29.55% urgent) represent the highest-frequency short-notice compliance disruptions.

---

## 5. Top 10 Highest-Cost FAA Airworthiness Directives (2020–2026)

Every figure below is extracted verbatim from the official Federal Register `Costs of Compliance` section (including multi-row GPO tables where `$` is omitted on rows 2..N) and regression-tested in `verify.py`:

| Rank | FAA AD # | Pub Date | OEM | Family / Type | US Units | Est. US Fleet Cost (USD) | Unsafe Condition Category |
| ---: | --- | --- | --- | --- | ---: | ---: | --- |
| 1 | `2024-05-11` | 2024-03-27 | Pratt & Whitney | PW1100G / GTF Family | 430 | **$151,727,600** | Engine / Turbine / Powerplant |
| 2 | `2023-01-03` | 2023-02-02 | Airbus | Airbus A330 | 128 | **$122,602,880** | Landing Gear / Brakes / Hydraulics |
| 3 | `2025-02-11` | 2025-02-13 | Piper Aircraft | Airplanes | 30,992 | **$92,976,000** | Avionics / Flight Control / Software |
| 4 | `2025-04-03` | 2025-03-04 | Boeing | Boeing 737 | 1,215 | **$79,369,875** | Engine / Turbine / Powerplant |
| 5 | `2020-18-16` | 2020-10-06 | Boeing | Boeing 767 | 261 | **$78,822,000** | Fire / Fuel / Electrical Arcing |
| 6 | `2022-25-07` | 2022-12-19 | Embraer | Embraer E-Jet (ERJ 170/190) | 662 | **$76,474,240** | Structural Fatigue / Cracking |
| 7 | `2025-01-05` | 2025-02-10 | Embraer | Embraer E-Jet (ERJ 170/190) | 662 | **$76,474,240** | Structural Fatigue / Cracking |
| 8 | `2026-02-08` | 2026-01-21 | CFM International | CFM LEAP | 306 | **$74,576,790** | Engine / Turbine / Powerplant |
| 9 | `2022-10-06` | 2022-05-24 | Rolls-Royce | Engines | 3,769 | **$69,354,152** | Engine / Turbine / Powerplant |
| 10 | `2022-18-04` | 2022-09-07 | GE Aerospace | GE GEnx | 298 | **$69,249,985** | Fire / Fuel / Electrical Arcing |

*(Note: AD `2025-01-05` supersedes AD `2022-25-07` and carries forward the same $76.47M retained structural modification cost estimate in its Federal Register `Costs of Compliance` table; buyers modeling cumulative net-new cash outflow can join `supersedes_links` to deduplicate retained costs across superseding chains.)*

---

## 6. Actionable Use Cases by Buyer Persona

- **Commercial Airlines & Technical Operations**: Join `directives` with internal tail-number / engine serial registries via `oem_normalized` + `aircraft_or_engine_family` and monitor `is_foreign_authority_mca` (EASA/TCCA/ANAC/UK CAA) to pre-position rotable spares 30–90 days ahead of FAA adoption.
- **Part 145 MROs**: Prioritize hangar capacity and NDT (non-destructive testing) tooling around `Structural Fatigue / Cracking` ($163,200 median AD cost) and high-volume narrowbody/regional/propulsion fleets (A320, 737, PW1100G, LEAP, E-Jet, CRJ).
- **Aircraft Lessors**: Use `supersedes_links` and per-family compliance cost density to price maintenance-reserve adjustments and AD cost-sharing caps into lease redelivery clauses.
- **Aviation Insurers & Actuaries**: Track `immediately_adopted_share_pct` by OEM and failure category as leading indicators of operational disruption and hull/liability loss-frequency exposure.

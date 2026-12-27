# US SEC Form D Private Capital Markets Intelligence Brief (`2025Q4`–`2026Q3`)

**Prepared From**: US SEC DERA Form D Quarterly Data Sets (Official Primary Source)  
**Verification Gate**: `verify.py` — **25/25 deterministic checks passed (100.0%, 0 failures)** across DuckDB, SQLite, Parquet, JSON, and Interactive Explorer.

---

## 1. Executive Summary & Headline KPIs

| Metric | Verified Value |
|---|---:|
| Gross SEC Form D + D/A Filings (`2025Q4`–`2026Q3`) | **62,963** (22,828 amendments) |
| Deduplicated Unique Offerings (`is_latest_in_window = TRUE`) | **57,483** across **54,952** distinct CIKs |
| Gross Reported Capital Sold | **$12.57T** (`$12,574,824,998,235.00`) |
| Deduplicated Capital Sold | **$11.44T** (`$11,437,236,960,502.00`) |
| Amendment Double-Counting Eliminated | **$1.14T** (**9.05%** across 5,480 superseded filings) |
| Deduplicated Capital Excl. >$50B Cash Trusts (7 filings) | **$9.79T** |
| Pooled Investment Funds (Dedup) | **37,421** offerings \| **$10.84T** |
| Operating Companies (Dedup) | **20,062** offerings \| **$599.02B** |
| Rule 506(c) General Solicitation (Dedup) | **6,430** offerings (**11.19%**) \| **$857.13B** |
| Normalized Placement Agents (FINRA CRD Canonicalized) | **2,955** broker-dealers / finders |

---

## 2. Quarterly Private Capital Formation Trends

| Quarter | Gross Filings | Dedup Offerings | Gross Sold | Dedup Sold | Rule 506(c) | Pooled Funds | Operating Cos |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2025Q4 | 14,637 | 12,698 | $2189.68B | $1766.69B | 1,450 | 7,811 | 4,887 |
| 2026Q1 | 15,734 | 14,407 | $4683.60B | $4382.54B | 1,549 | 9,425 | 4,982 |
| 2026Q2 | 16,640 | 15,211 | $2971.60B | $2708.01B | 1,704 | 10,097 | 5,114 |
| 2026Q3 | 15,952 | 15,167 | $2729.94B | $2579.99B | 1,727 | 10,088 | 5,079 |

---

## 3. Top 12 Industry & Fund Type Benchmarks (Deduplicated)

| Rank | Industry Group | Fund / Entity Type | Offerings | Total Sold | Median Sold | Rule 506(c) % | Avg Investors |
|---:|---|---|---:|---:|---:|---:|---:|
| 1 | Pooled Investment Fund | Other Investment Fund | 8,767 | $4624.15B | $11.03M | 11.59% | 83.2 |
| 2 | Pooled Investment Fund | Hedge Fund | 9,507 | $4236.19B | $55.81M | 7.03% | 83.0 |
| 3 | Pooled Investment Fund | Private Equity Fund | 8,839 | $1844.31B | $1.44M | 10.10% | 44.0 |
| 4 | Pooled Investment Fund | Venture Capital Fund | 10,308 | $133.57B | $0.38M | 4.79% | 19.4 |
| 5 | Other | Operating Company | 4,498 | $96.50B | $0.60M | 10.49% | 43.0 |
| 6 | Other Technology | Operating Company | 3,780 | $93.01B | $1.31M | 4.63% | 12.5 |
| 7 | Insurance | Operating Company | 263 | $81.78B | $7.00M | 14.45% | 59.5 |
| 8 | Other Real Estate | Operating Company | 1,803 | $75.55B | $1.42M | 35.11% | 32.9 |
| 9 | REITS and Finance | Operating Company | 900 | $69.78B | $0.13M | 12.67% | 211.4 |
| 10 | Investing | Operating Company | 880 | $67.12B | $0.71M | 37.16% | 387.5 |
| 11 | Other Banking and Financial Services | Operating Company | 633 | $29.46B | $1.96M | 24.80% | 952.9 |
| 12 | Commercial | Operating Company | 1,945 | $18.51B | $1.25M | 34.34% | 20.0 |

---

## 4. Top 15 Placement Agents / Broker-Dealers (FINRA CRD Canonicalized)

| Rank | Placement Agent (Normalized) | FINRA CRD | Deals | Capital Raised | Distinct Issuers | Top Industry | 506(c) Deals |
|---:|---|---|---:|---:|---:|---|---:|
| 1 | J.P. MORGAN SECURITIES LLC | 79 | 464 | $616.79B | 464 | Pooled Investment Fund | 24 |
| 2 | MORGAN STANLEY SMITH BARNEY LLC | 149777 | 442 | $730.65B | 440 | Pooled Investment Fund | 12 |
| 3 | AQR INVESTMENTS LLC | 289244 | 418 | $125.03B | 417 | Pooled Investment Fund | 0 |
| 4 | GOLDMAN SACHS & CO. LLC | 361 | 402 | $462.49B | 396 | Pooled Investment Fund | 38 |
| 5 | ICA LLC | 145235 | 296 | $0.03B | 296 | REITS and Finance | 1 |
| 6 | H & L EQUITIES LLC | 113794 | 289 | $20.45B | 287 | REITS and Finance | 1 |
| 7 | UBS FINANCIAL SERVICES INC | 8174 | 278 | $352.16B | 277 | Pooled Investment Fund | 6 |
| 8 | EQUITYZEN SECURITIES LLC | 281820 | 209 | $0.30B | 209 | Pooled Investment Fund | 0 |
| 9 | EQUITYBEE SECURITIES LLC | 41896 | 192 | $3.03B | 190 | Pooled Investment Fund | 187 |
| 10 | MERRILL LYNCH, PIERCE, FENNER & SMITH INC | 7691 | 186 | $492.81B | 186 | Pooled Investment Fund | 4 |
| 11 | STIFEL, NICOLAUS & COMPANY INC | 793 | 174 | $174.26B | 174 | Pooled Investment Fund | 0 |
| 12 | RAYMOND JAMES & ASSOCIATES INC | 705 | 161 | $298.52B | 160 | Pooled Investment Fund | 5 |
| 13 | JEFFERIES LLC | 2347 | 158 | $104.05B | 158 | Pooled Investment Fund | 7 |
| 14 | PJT PARTNERS LP | 171058 | 147 | $54.48B | 147 | Pooled Investment Fund | 22 |
| 15 | FORGE SECURITIES LLC | 134596 | 140 | $2.21B | 140 | Pooled Investment Fund | 1 |

---

## 5. Top 15 Technology & Biotech Operating Company Raises (Deduplicated)

| Rank | Issuer Name | Industry Group | State | Filing Date | Amount Sold | Investors | Exemption |
|---:|---|---|---|---|---:|---:|---|
| 1 | X.AI Holdings Corp. | Other Technology | CA | 2026-01-06 | $16599.96M | 131 | 506(b) |
| 2 | Databricks, Inc. | Other Technology | CA | 2026-08-27 | $5000.00M | 136 | 506(c) |
| 3 | Databricks, Inc. | Other Technology | CA | 2025-12-31 | $4082.05M | 153 | 506(c) |
| 4 | Marvell Technology, Inc. | Other Technology | DE | 2026-02-17 | $2030.80M | 131 | 506(b) |
| 5 | SYNOPSYS INC | Other Technology | CA | 2025-12-08 | $2000.00M | 1 | 506(b) |
| 6 | Tenstorrent Holdings Inc. | Other Technology | TX | 2026-09-09 | $1286.83M | 134 | 506(b) |
| 7 | Kalshi Inc. | Other Technology | NY | 2026-08-25 | $1120.01M | 71 | 506(b) |
| 8 | Ineffable Intelligence Ltd | Other Technology | X0 | 2026-05-01 | $1104.87M | 33 | 506(b) |
| 9 | Baseten Labs, Inc. | Other Technology | CA | 2026-06-30 | $1096.45M | 41 | 506(b) |
| 10 | Saronic Technologies, Inc. | Other Technology | TX | 2026-04-09 | $1024.20M | 39 | 506(b) |
| 11 | Superhuman Platform Inc. | Other Technology | CA | 2026-04-06 | $1022.43M | 1292 | 506(b) |
| 12 | ZeroStack Corp. | Other Technology | TX | 2026-09-02 | $1000.00M | 2 | 506(b) |
| 13 | Fluidstack Ltd | Other Technology | X0 | 2026-05-12 | $842.48M | 30 | 506(b) |
| 14 | Quantinuum | Computers | CO | 2025-11-14 | $838.85M | 50 | 506(c) |
| 15 | Kalshi Inc. | Other Technology | NY | 2025-12-04 | $820.82M | 31 | 506(b) |

---

## 6. Top 10 States & Offshore Domiciles by Deduplicated Capital Sold

| Rank | State / Domicile | Dedup Offerings | Operating Cos | Rule 506(c) | Total Sold |
|---:|---|---:|---:|---:|---:|
| 1 | NY | 9,159 | 2,007 | 850 | $3662.29B |
| 2 | E9 | 2,806 | 30 | 119 | $1641.36B |
| 3 | CA | 7,073 | 2,707 | 865 | $804.75B |
| 4 | IL | 1,676 | 640 | 149 | $788.38B |
| 5 | MA | 2,088 | 681 | 127 | $663.24B |
| 6 | N4 | 764 | 17 | 79 | $508.29B |
| 7 | CT | 1,519 | 167 | 124 | $503.14B |
| 8 | DE | 4,539 | 687 | 234 | $430.10B |
| 9 | TX | 4,309 | 2,012 | 645 | $359.99B |
| 10 | FL | 3,393 | 1,289 | 534 | $239.66B |

---

## 7. Monetary Red-Team & Institutional Outlier Disclosure (`is_outlier_check`)

All **7 filings** reporting `total_amount_sold_usd > $50B` were audited directly against raw SEC `OFFERING.tsv` and `ISSUERS.tsv` records. **Zero SEC filer data-entry typos were found** — all 7 rows are legitimate institutional cash/money-market/series trusts reporting cumulative indefinite-offering sales since inception. They are preserved in `formd_offerings` with `is_outlier_check = TRUE` so buyers can cleanly toggle between full institutional volume ($11.44T) and ex-cash-trust volume ($9.79T).

| Issuer Name | Quarter | Filing Date | Amount Sold | Fund Type | Accession Number |
|---|---|---|---:|---|---|
| WESTERN ASSET INSTITUTIONAL CASH RESERVES, LTD. | 2026Q3 | 2026-07-09 | $184.41B | Other Investment Fund | `0001687541-26-000001` |
| ALEXANDER SERIES TRUST | 2026Q1 | 2026-03-26 | $591.31B | Other Investment Fund | `0000945621-26-000494` |
| Thrivent Core Funds | 2026Q1 | 2026-03-04 | $130.79B | Other Investment Fund | `0001193125-26-091000` |
| LIQUID ASSETS PORTFOLIO, a series of Northern Institutional Funds | 2026Q1 | 2026-03-03 | $296.32B | Other Investment Fund | `0001193125-26-087668` |
| Advisers Investment Trust | 2026Q1 | 2026-02-06 | $73.58B | Other Investment Fund | `0001516523-26-000001` |
| Current Asset Fund Ltd. | 2026Q1 | 2026-01-16 | $323.15B | Other Investment Fund | `0001570882-26-000004` |
| MCCARTHY INVESTMENT COMPANY, LLC | 2025Q4 | 2025-10-20 | $51.87B | Other Investment Fund | `0001586327-25-000002` |

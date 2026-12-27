# SEC EDGAR Form 8-K Cybersecurity Incident Intelligence Report (Phase 2)

**Coverage:** December 18, 2023 (Item 1.05 Effective Date) – December 21, 2026  
**Verification Standard:** 132 / 132 Verified Filings (**100.0% Deterministic Pass Rate**, 0 Failures)  
**Deliverables:** DuckDB (`sec_cyber_intel.duckdb`), SQLite (`sec_cyber_intel.sqlite`), Apache Parquet (`data/*.parquet`), Zero-Backend Static Explorer (`explorer/index.html`)

---

## Executive Summary

This institutional dataset captures **100% of the official US SEC EDGAR Form 8-K / 8-K/A Item 1.05 universe (87/87 filings)** since the SEC cybersecurity disclosure rule took effect on December 18, 2023, paired with **45 high-signal companion Item 8.01 voluntary cybersecurity incident filings** triggered by the SEC Division of Corporation Finance's May 2024 disclosure guidance.

Every single one of the **132 records** across **96 unique US public companies** and **98 distinct incident groups** has passed a 10-point deterministic verification gate (`verify.py`) checking raw HTML existence, exact SHA-256 checksums, SEC URL integrity, CIK/form-type parity, chronological date math, and **exact verbatim substring matching** of both scope and impact quotes directly against archived official `sec.gov` HTML.

| Metric | Verified Value |
| :--- | ---: |
| **Total Verified Filings** | **132** (102 Form 8-K, 30 Form 8-K/A) |
| **Item 1.05 Universe Coverage** | **87 / 87 (100.0%)** across 60 unique issuers |
| **Companion Item 8.01 Filings** | **45** across 40 unique issuers |
| **Unique Public Companies** | **96** |
| **Distinct Incident Groups** | **98** (including **26 multi-filing chains**) |
| **Median Initial Discovery-to-Filing Lag** | **7.0 days** (Mean: 15.6 days) |
| **Data Compromised Flagged** | **91 / 132 (68.9%)** |
| **Operational Disruption Flagged** | **78 / 132 (59.1%)** |
| **Law Enforcement Notified** | **86 / 132 (65.2%)** |
| **Cyber Insurance Mentioned** | **26 / 132 (19.7%)** |

---

## 1. Item 1.05 vs. Item 8.01: The Post-May-2024 Disclosure Split

A critical blind spot of legacy Item 1.05-only trackers is the migration of Fortune 500 cybersecurity disclosures into **Item 8.01 (Other Events)** when financial materiality is not yet determined. Our dual-item corpus quantifies this divergence:

| Disclosure Item | Filings | Unique Companies | Median Initial Lag | Material | Not Material | Not Yet Determined | Cyber Insurance | Law Enforcement |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Item 1.05** | 87 | 60 | 7.0 days | **26.4%** | 35.6% | 37.9% | 19.5% | 67.8% |
| **Item 8.01** | 45 | 40 | 6.0 days | **2.2%** | 60.0% | 37.8% | 20.0% | 60.0% |

**Key Takeaway:** Even inside Item 1.05 ("Material Cybersecurity Incidents"), **35.6%** of filings explicitly state the incident is *not* financially material (relying on qualitative materiality such as customer PII/PHI exposure or regulatory risk). Meanwhile, **4 cross-item escalation chains** began as voluntary Item 8.01 disclosures before escalating to Item 1.05: **Boston Scientific (BSX)**, **Stryker (SYK)**, **Sonic Automotive (SAH)**, and **Crimson Wine Group (CWGL)**.

---

## 2. Filing Volume by Year & Attack Vector Breakdown

### Annual Filing Cadence
| Year | Total Filings | Item 1.05 | Item 8.01 | Unique Incidents |
| :--- | ---: | ---: | ---: | ---: |
| **2023** (Dec 18–31) | 3 | 3 | 0 | 2 |
| **2024** | 57 | 38 | 19 | 40 |
| **2025** | 27 | 19 | 8 | 23 |
| **2026** | 45 | 27 | 18 | 37 |

### Attack Vector Distribution
| Incident Type | Filings | Unique Incidents | Share |
| :--- | ---: | ---: | ---: |
| **Data Exfiltration** | 41 | 36 | 31.1% |
| **Unauthorized Access** | 41 | 35 | 31.1% |
| **Ransomware** | 18 | 11 | 13.6% |
| **Service Disruption** | 17 | 11 | 12.9% |
| **Third-Party Vendor Compromise** | 13 | 11 | 9.8% |
| **Supply Chain** | 2 | 2 | 1.5% |

---

## 3. Most-Impacted Industries (SIC)

1. **State Commercial Banks** — 11 filings (6 companies)
2. **Surgical & Medical Instruments & Apparatus** — 9 filings (6 companies)
3. **Services — Prepackaged Software** — 5 filings (4 companies)
4. **Finance Services** — 5 filings (3 companies)
5. **Title Insurance** — 4 filings (2 companies)
6. **Hospital & Medical Service Plans** — 4 filings (2 companies)
7. **Semiconductors & Related Devices** — 4 filings (3 companies)
8. **Retail — Auto Dealers & Gasoline Stations** — 4 filings (2 companies)

---

## 4. Notable Quantified Financial Impacts & Landmark Disclosures

- **Coupang (CPNG, Item 1.05 8-K/A):** ~$1.2B customer compensation / remediation disclosure.
- **Coinbase (COIN, Item 1.05 8-K):** $180M–$400M estimated remediation and customer reimbursement range.
- **EVERTEC / Sinqia (EVTC, Item 8.01 8-K, 2025-09-02):** ~R$710M in unauthorized Brazilian Central Bank Pix real-time payment transactions via compromised IT vendor credentials; BCB suspended Sinqia Pix processing.
- **Key Tronic (KTCC, 3-filing Item 1.05 chain):** Escalated from *Not Material* (May 2024) to **$2.3M** direct expenses + **~$15M** unfulfilled Q4 FY2024 revenue (Aug 2024).
- **loanDepot (LDI, 3-filing Item 8.01 chain):** **$12M–$17M** Q1 2024 expenses net of expected cyber insurance recovery.
- **Lee Enterprises (LEE, Item 1.05 chain):** **$3.7M** creditor waiver and operational disruption.
- **NioCorp Developments (NB, Item 8.01):** **$0.5M** in misdirected vendor payments via email intrusion.
- **Data I/O (DAIO, Item 1.05 chain):** **$388,000** Q3 2025 remediation expense stemming from third-party firewall vulnerability.
- **iLearningEngines (AILE, Item 1.05):** **$250,000** misdirected wire payment + flagged ICFR material weakness.
- **CB Financial Services (CBFV, Item 1.05, 2026-05-11):** Landmark **Shadow AI** Item 1.05 disclosure involving employee handling of non-public bank customer data in an unauthorized AI-based software application.
- **River Financial (RVRF, 5-filing Item 1.05 chain, Jun–Jul 2026):** Longest amendment chain in the dataset, tracking ransomware deployment through data exfiltration and four consecutive class-action lawsuits.

---

## 5. Auditability & Verification Guarantee

Every record in `sec_cyber_intel.duckdb`, `sec_cyber_intel.sqlite`, `data/sec_cyber_intel_joined.parquet`, and `explorer/data.json` is backed by:
- Archived raw SEC EDGAR HTML (`raw/<accession_number>.htm`) and cryptographic `raw_sha256` hash.
- Exact verbatim `verbatim_quote_scope` and `verbatim_quote_impact` verified via `verify.py` against the raw HTML text.
- Direct clickable `sec.gov` filing URLs for one-click legal/compliance audit.

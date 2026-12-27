# Data Dictionary — US SEC Item 1.05 Material Cybersecurity Incident Disclosures DB

- **Slug**: `b2b-sec-intel`
- **Vertical**: Banking, Private Capital & Financial Enforcement
- **Primary Official Source**: U.S. Securities and Exchange Commission (SEC EDGAR 8-K / 6-K)
- **Total Verified Records (Base Tables)**: 270
- **Base Tables**: 2 (Views: 0)
- **Primary Analytical Table**: `incidents` (132 rows)
- **Date Coverage**: 2023-12-18 to 2026-12-21
- **Verification Gate**: 132/132 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `filings` | BASE TABLE | 138 | 14 |
| `incidents` | BASE TABLE | 132 | 21 |

## `filings` (138 rows, 14 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `accession_number` | `VARCHAR` | NO | 138 | 100.00% |
| 2 | `cik` | `VARCHAR` | NO | 138 | 100.00% |
| 3 | `company_name` | `VARCHAR` | NO | 138 | 100.00% |
| 4 | `ticker` | `VARCHAR` | YES | 136 | 98.55% |
| 5 | `sic_code` | `VARCHAR` | YES | 138 | 100.00% |
| 6 | `sic_description` | `VARCHAR` | YES | 138 | 100.00% |
| 7 | `form_type` | `VARCHAR` | NO | 138 | 100.00% |
| 8 | `disclosure_item` | `VARCHAR` | NO | 138 | 100.00% |
| 9 | `filing_date` | `DATE` | NO | 138 | 100.00% |
| 10 | `period_ending` | `DATE` | YES | 138 | 100.00% |
| 11 | `sec_url` | `VARCHAR` | NO | 138 | 100.00% |
| 12 | `raw_sha256` | `VARCHAR` | NO | 138 | 100.00% |
| 13 | `raw_bytes` | `INTEGER` | YES | 138 | 100.00% |
| 14 | `text_chars` | `INTEGER` | YES | 138 | 100.00% |

## `incidents` (132 rows, 21 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `incident_id` | `VARCHAR` | NO | 132 | 100.00% |
| 2 | `accession_number` | `VARCHAR` | NO | 132 | 100.00% |
| 3 | `incident_group_id` | `VARCHAR` | NO | 132 | 100.00% |
| 4 | `disclosure_item` | `VARCHAR` | NO | 132 | 100.00% |
| 5 | `is_amendment` | `BOOLEAN` | NO | 132 | 100.00% |
| 6 | `amends_accession_number` | `VARCHAR` | YES | 31 | 23.48% |
| 7 | `discovery_date` | `DATE` | YES | 115 | 87.12% |
| 8 | `materiality_determination_date` | `DATE` | YES | 11 | 8.33% |
| 9 | `days_discovery_to_filing` | `INTEGER` | YES | 115 | 87.12% |
| 10 | `incident_type` | `VARCHAR` | NO | 132 | 100.00% |
| 11 | `threat_actor_named` | `VARCHAR` | YES | 12 | 9.09% |
| 12 | `systems_affected` | `VARCHAR` | NO | 132 | 100.00% |
| 13 | `data_compromised_flag` | `BOOLEAN` | NO | 132 | 100.00% |
| 14 | `operational_disruption_flag` | `BOOLEAN` | NO | 132 | 100.00% |
| 15 | `financial_impact_disclosed` | `VARCHAR` | YES | 96 | 72.73% |
| 16 | `cyber_insurance_mentioned` | `BOOLEAN` | NO | 132 | 100.00% |
| 17 | `law_enforcement_notified` | `BOOLEAN` | NO | 132 | 100.00% |
| 18 | `material_impact_assessment` | `VARCHAR` | NO | 132 | 100.00% |
| 19 | `verbatim_quote_scope` | `VARCHAR` | NO | 132 | 100.00% |
| 20 | `verbatim_quote_impact` | `VARCHAR` | NO | 132 | 100.00% |
| 21 | `analyst_notes` | `VARCHAR` | YES | 132 | 100.00% |

# Data Dictionary — US Federal GovCon IT, AI, Cybersecurity & Cloud Prime Contracts DB

- **Slug**: `b2b-govcon-intel`
- **Vertical**: Federal GovCon & Deep-Tech Capital
- **Primary Official Source**: U.S. Treasury USAspending.gov API
- **Total Verified Records (Base Tables)**: 11,700
- **Base Tables**: 3 (Views: 0)
- **Primary Analytical Table**: `govcon_awards` (9,862 rows)
- **Date Coverage**: 2001-02-01 to 2027-02-01
- **Verification Gate**: 21/21 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `govcon_agency_benchmarks` | BASE TABLE | 44 | 8 |
| `govcon_awards` | BASE TABLE | 9,862 | 24 |
| `govcon_contractors` | BASE TABLE | 1,794 | 9 |

## `govcon_agency_benchmarks` (44 rows, 8 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `awarding_agency` | `VARCHAR` | YES | 44 | 100.00% |
| 2 | `contract_count` | `INTEGER` | YES | 44 | 100.00% |
| 3 | `total_obligated_usd` | `DOUBLE` | YES | 44 | 100.00% |
| 4 | `avg_contract_usd` | `DOUBLE` | YES | 44 | 100.00% |
| 5 | `distinct_contractors` | `INTEGER` | YES | 44 | 100.00% |
| 6 | `cyber_usd` | `DOUBLE` | YES | 44 | 100.00% |
| 7 | `ai_usd` | `DOUBLE` | YES | 44 | 100.00% |
| 8 | `cloud_usd` | `DOUBLE` | YES | 44 | 100.00% |

## `govcon_awards` (9,862 rows, 24 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `generated_internal_id` | `VARCHAR` | YES | 9,862 | 100.00% |
| 2 | `award_id` | `VARCHAR` | YES | 9,862 | 100.00% |
| 3 | `recipient_name_raw` | `VARCHAR` | YES | 9,862 | 100.00% |
| 4 | `contractor_parent_normalized` | `VARCHAR` | YES | 9,862 | 100.00% |
| 5 | `recipient_uei` | `VARCHAR` | YES | 9,862 | 100.00% |
| 6 | `award_amount_usd` | `DOUBLE` | YES | 9,862 | 100.00% |
| 7 | `start_date` | `VARCHAR` | YES | 9,862 | 100.00% |
| 8 | `end_date` | `VARCHAR` | YES | 9,862 | 100.00% |
| 9 | `fiscal_year_start` | `INTEGER` | YES | 9,862 | 100.00% |
| 10 | `awarding_agency` | `VARCHAR` | YES | 9,862 | 100.00% |
| 11 | `awarding_sub_agency` | `VARCHAR` | YES | 9,862 | 100.00% |
| 12 | `funding_agency` | `VARCHAR` | YES | 9,862 | 100.00% |
| 13 | `naics_code` | `VARCHAR` | YES | 9,862 | 100.00% |
| 14 | `naics_description` | `VARCHAR` | YES | 9,862 | 100.00% |
| 15 | `psc_code` | `VARCHAR` | YES | 9,862 | 100.00% |
| 16 | `psc_description` | `VARCHAR` | YES | 9,862 | 100.00% |
| 17 | `contract_award_type` | `VARCHAR` | YES | 9,862 | 100.00% |
| 18 | `place_of_performance_state` | `VARCHAR` | YES | 9,862 | 100.00% |
| 19 | `description` | `VARCHAR` | YES | 9,862 | 100.00% |
| 20 | `is_cybersecurity` | `BOOLEAN` | YES | 9,862 | 100.00% |
| 21 | `is_ai_or_ml` | `BOOLEAN` | YES | 9,862 | 100.00% |
| 22 | `is_cloud_or_saas` | `BOOLEAN` | YES | 9,862 | 100.00% |
| 23 | `is_dod_or_intel` | `BOOLEAN` | YES | 9,862 | 100.00% |
| 24 | `source_url` | `VARCHAR` | YES | 9,862 | 100.00% |

## `govcon_contractors` (1,794 rows, 9 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `contractor_parent_normalized` | `VARCHAR` | YES | 1,794 | 100.00% |
| 2 | `contract_count` | `INTEGER` | YES | 1,794 | 100.00% |
| 3 | `total_obligated_usd` | `DOUBLE` | YES | 1,794 | 100.00% |
| 4 | `avg_contract_usd` | `DOUBLE` | YES | 1,794 | 100.00% |
| 5 | `distinct_agencies` | `INTEGER` | YES | 1,794 | 100.00% |
| 6 | `dod_share_pct` | `DOUBLE` | YES | 1,794 | 100.00% |
| 7 | `cyber_contract_count` | `INTEGER` | YES | 1,794 | 100.00% |
| 8 | `ai_contract_count` | `INTEGER` | YES | 1,794 | 100.00% |
| 9 | `cloud_contract_count` | `INTEGER` | YES | 1,794 | 100.00% |

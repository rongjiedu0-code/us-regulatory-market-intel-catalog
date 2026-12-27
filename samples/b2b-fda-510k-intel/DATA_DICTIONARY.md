# Data Dictionary — US FDA 510(k) MedTech Clearances, AI/ML & Surgical Robotics DB

- **Slug**: `b2b-fda-510k-intel`
- **Vertical**: Healthcare, Pharma & Biotech
- **Primary Official Source**: U.S. Food & Drug Administration (openFDA 510(k) Registry)
- **Total Verified Records (Base Tables)**: 31,464
- **Base Tables**: 4 (Views: 0)
- **Primary Analytical Table**: `clearances` (22,092 rows)
- **Date Coverage**: 2020-01-02 to 2026-12-13
- **Verification Gate**: 32/32 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `applicants_summary` | BASE TABLE | 7,675 | 21 |
| `clearances` | BASE TABLE | 22,092 | 34 |
| `panel_benchmarks` | BASE TABLE | 20 | 22 |
| `product_code_benchmarks` | BASE TABLE | 1,677 | 12 |

## `applicants_summary` (7,675 rows, 21 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `applicant_normalized` | `VARCHAR` | YES | 7,675 | 100.00% |
| 2 | `clearance_count` | `BIGINT` | YES | 7,675 | 100.00% |
| 3 | `clearances_2020` | `BIGINT` | YES | 7,675 | 100.00% |
| 4 | `clearances_2021` | `BIGINT` | YES | 7,675 | 100.00% |
| 5 | `clearances_2022` | `BIGINT` | YES | 7,675 | 100.00% |
| 6 | `clearances_2023` | `BIGINT` | YES | 7,675 | 100.00% |
| 7 | `clearances_2024` | `BIGINT` | YES | 7,675 | 100.00% |
| 8 | `clearances_2025` | `BIGINT` | YES | 7,675 | 100.00% |
| 9 | `clearances_2026` | `BIGINT` | YES | 7,675 | 100.00% |
| 10 | `median_review_days` | `DOUBLE` | YES | 7,675 | 100.00% |
| 11 | `mean_review_days` | `DOUBLE` | YES | 7,675 | 100.00% |
| 12 | `special_510k_share_pct` | `DOUBLE` | YES | 7,675 | 100.00% |
| 13 | `third_party_share_pct` | `DOUBLE` | YES | 7,675 | 100.00% |
| 14 | `ai_ml_count` | `BIGINT` | YES | 7,675 | 100.00% |
| 15 | `samd_count` | `BIGINT` | YES | 7,675 | 100.00% |
| 16 | `surgical_robotics_count` | `BIGINT` | YES | 7,675 | 100.00% |
| 17 | `rpm_wearable_cgm_count` | `BIGINT` | YES | 7,675 | 100.00% |
| 18 | `top_advisory_committee` | `VARCHAR` | YES | 7,675 | 100.00% |
| 19 | `top_advisory_committee_description` | `VARCHAR` | YES | 7,675 | 100.00% |
| 20 | `primary_country_code` | `VARCHAR` | YES | 7,675 | 100.00% |
| 21 | `primary_country_name` | `VARCHAR` | YES | 7,675 | 100.00% |

## `clearances` (22,092 rows, 34 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `k_number` | `VARCHAR` | YES | 22,092 | 100.00% |
| 2 | `device_name` | `VARCHAR` | YES | 22,092 | 100.00% |
| 3 | `applicant_raw` | `VARCHAR` | YES | 22,092 | 100.00% |
| 4 | `applicant_normalized` | `VARCHAR` | YES | 22,092 | 100.00% |
| 5 | `contact_name` | `VARCHAR` | YES | 22,092 | 100.00% |
| 6 | `date_received` | `VARCHAR` | YES | 22,092 | 100.00% |
| 7 | `decision_date` | `VARCHAR` | YES | 22,092 | 100.00% |
| 8 | `decision_year` | `BIGINT` | YES | 22,092 | 100.00% |
| 9 | `decision_quarter` | `VARCHAR` | YES | 22,092 | 100.00% |
| 10 | `review_days` | `BIGINT` | YES | 22,092 | 100.00% |
| 11 | `decision_code` | `VARCHAR` | YES | 22,092 | 100.00% |
| 12 | `decision_description` | `VARCHAR` | YES | 22,092 | 100.00% |
| 13 | `clearance_type` | `VARCHAR` | YES | 22,092 | 100.00% |
| 14 | `third_party_flag` | `BOOLEAN` | YES | 22,092 | 100.00% |
| 15 | `expedited_review_flag` | `BOOLEAN` | YES | 22,092 | 100.00% |
| 16 | `advisory_committee` | `VARCHAR` | YES | 22,092 | 100.00% |
| 17 | `advisory_committee_description` | `VARCHAR` | YES | 22,092 | 100.00% |
| 18 | `product_code` | `VARCHAR` | YES | 22,092 | 100.00% |
| 19 | `product_code_name` | `VARCHAR` | YES | 22,092 | 100.00% |
| 20 | `device_class` | `VARCHAR` | YES | 22,092 | 100.00% |
| 21 | `regulation_number` | `VARCHAR` | YES | 22,092 | 100.00% |
| 22 | `medical_specialty_description` | `VARCHAR` | YES | 22,092 | 100.00% |
| 23 | `country_code` | `VARCHAR` | YES | 22,092 | 100.00% |
| 24 | `country_name` | `VARCHAR` | YES | 22,092 | 100.00% |
| 25 | `state` | `VARCHAR` | YES | 22,092 | 100.00% |
| 26 | `city` | `VARCHAR` | YES | 22,092 | 100.00% |
| 27 | `is_us_applicant` | `BOOLEAN` | YES | 22,092 | 100.00% |
| 28 | `is_china_applicant` | `BOOLEAN` | YES | 22,092 | 100.00% |
| 29 | `is_ai_ml_cad` | `BOOLEAN` | YES | 22,092 | 100.00% |
| 30 | `is_samd_software` | `BOOLEAN` | YES | 22,092 | 100.00% |
| 31 | `is_surgical_robotics` | `BOOLEAN` | YES | 22,092 | 100.00% |
| 32 | `is_rpm_wearable_cgm` | `BOOLEAN` | YES | 22,092 | 100.00% |
| 33 | `is_implantable_or_stent` | `BOOLEAN` | YES | 22,092 | 100.00% |
| 34 | `source_url` | `VARCHAR` | YES | 22,092 | 100.00% |

## `panel_benchmarks` (20 rows, 22 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `advisory_committee` | `VARCHAR` | YES | 20 | 100.00% |
| 2 | `advisory_committee_description` | `VARCHAR` | YES | 20 | 100.00% |
| 3 | `clearance_count` | `BIGINT` | YES | 20 | 100.00% |
| 4 | `p25_review_days` | `DOUBLE` | YES | 20 | 100.00% |
| 5 | `median_review_days` | `DOUBLE` | YES | 20 | 100.00% |
| 6 | `p75_review_days` | `DOUBLE` | YES | 20 | 100.00% |
| 7 | `p90_review_days` | `DOUBLE` | YES | 20 | 100.00% |
| 8 | `mean_review_days` | `DOUBLE` | YES | 20 | 100.00% |
| 9 | `special_510k_share_pct` | `DOUBLE` | YES | 20 | 100.00% |
| 10 | `third_party_share_pct` | `DOUBLE` | YES | 20 | 100.00% |
| 11 | `ai_ml_count` | `BIGINT` | YES | 20 | 100.00% |
| 12 | `ai_ml_share_pct` | `DOUBLE` | YES | 20 | 100.00% |
| 13 | `samd_share_pct` | `DOUBLE` | YES | 20 | 100.00% |
| 14 | `us_share_pct` | `DOUBLE` | YES | 20 | 100.00% |
| 15 | `china_share_pct` | `DOUBLE` | YES | 20 | 100.00% |
| 16 | `clearances_2020` | `BIGINT` | YES | 20 | 100.00% |
| 17 | `clearances_2021` | `BIGINT` | YES | 20 | 100.00% |
| 18 | `clearances_2022` | `BIGINT` | YES | 20 | 100.00% |
| 19 | `clearances_2023` | `BIGINT` | YES | 20 | 100.00% |
| 20 | `clearances_2024` | `BIGINT` | YES | 20 | 100.00% |
| 21 | `clearances_2025` | `BIGINT` | YES | 20 | 100.00% |
| 22 | `clearances_2026` | `BIGINT` | YES | 20 | 100.00% |

## `product_code_benchmarks` (1,677 rows, 12 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `product_code` | `VARCHAR` | YES | 1,677 | 100.00% |
| 2 | `product_code_name` | `VARCHAR` | YES | 1,677 | 100.00% |
| 3 | `advisory_committee` | `VARCHAR` | YES | 1,677 | 100.00% |
| 4 | `advisory_committee_description` | `VARCHAR` | YES | 1,677 | 100.00% |
| 5 | `device_class` | `VARCHAR` | YES | 1,677 | 100.00% |
| 6 | `clearance_count` | `BIGINT` | YES | 1,677 | 100.00% |
| 7 | `median_review_days` | `DOUBLE` | YES | 1,677 | 100.00% |
| 8 | `p75_review_days` | `DOUBLE` | YES | 1,677 | 100.00% |
| 9 | `mean_review_days` | `DOUBLE` | YES | 1,677 | 100.00% |
| 10 | `top_applicant` | `VARCHAR` | YES | 1,677 | 100.00% |
| 11 | `ai_ml_count` | `BIGINT` | YES | 1,677 | 100.00% |
| 12 | `samd_count` | `BIGINT` | YES | 1,677 | 100.00% |

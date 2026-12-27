# Data Dictionary — US OSHA Severe Injury Intelligence, Employer Rollups & NAICS Benchmarks DB

- **Slug**: `b2b-osha-intel`
- **Vertical**: Aviation, Auto, Consumer & Workplace Safety
- **Primary Official Source**: Occupational Safety and Health Administration (OSHA Severe Injury Reports)
- **Total Verified Records (Base Tables)**: 63,011
- **Base Tables**: 3 (Views: 0)
- **Primary Analytical Table**: `osha_incidents` (37,486 rows)
- **Date Coverage**: 2022-01-01 to 2026-01-31
- **Verification Gate**: 40/40 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `osha_employer_rollups` | BASE TABLE | 25,401 | 10 |
| `osha_incidents` | BASE TABLE | 37,486 | 27 |
| `osha_naics_benchmarks` | BASE TABLE | 124 | 8 |

## `osha_employer_rollups` (25,401 rows, 10 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `employer_normalized` | `VARCHAR` | YES | 25,401 | 100.00% |
| 2 | `total_incidents` | `BIGINT` | YES | 25,401 | 100.00% |
| 3 | `total_hospitalized` | `BIGINT` | YES | 25,401 | 100.00% |
| 4 | `total_amputations` | `BIGINT` | YES | 25,401 | 100.00% |
| 5 | `total_eye_losses` | `BIGINT` | YES | 25,401 | 100.00% |
| 6 | `amputation_rate_pct` | `DOUBLE` | YES | 25,401 | 100.00% |
| 7 | `distinct_states` | `BIGINT` | YES | 25,401 | 100.00% |
| 8 | `primary_naics_sector` | `VARCHAR` | YES | 25,401 | 100.00% |
| 9 | `first_event_date` | `VARCHAR` | YES | 25,401 | 100.00% |
| 10 | `last_event_date` | `VARCHAR` | YES | 25,401 | 100.00% |

## `osha_incidents` (37,486 rows, 27 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `incident_id` | `VARCHAR` | YES | 37,486 | 100.00% |
| 2 | `upa_id` | `VARCHAR` | YES | 37,486 | 100.00% |
| 3 | `event_date` | `VARCHAR` | YES | 37,486 | 100.00% |
| 4 | `event_year` | `BIGINT` | YES | 37,486 | 100.00% |
| 5 | `employer_raw` | `VARCHAR` | YES | 37,486 | 100.00% |
| 6 | `employer_normalized` | `VARCHAR` | YES | 37,486 | 100.00% |
| 7 | `city` | `VARCHAR` | YES | 37,486 | 100.00% |
| 8 | `state_code` | `VARCHAR` | YES | 37,486 | 100.00% |
| 9 | `zip_code` | `VARCHAR` | YES | 37,486 | 100.00% |
| 10 | `latitude` | `DOUBLE` | YES | 37,432 | 99.86% |
| 11 | `longitude` | `DOUBLE` | YES | 37,432 | 99.86% |
| 12 | `naics_code` | `VARCHAR` | YES | 37,486 | 100.00% |
| 13 | `naics_2digit_sector` | `VARCHAR` | YES | 37,486 | 100.00% |
| 14 | `hospitalized_count` | `BIGINT` | YES | 37,486 | 100.00% |
| 15 | `amputation_count` | `BIGINT` | YES | 37,486 | 100.00% |
| 16 | `loss_of_eye_count` | `BIGINT` | YES | 37,486 | 100.00% |
| 17 | `nature_title` | `VARCHAR` | YES | 37,486 | 100.00% |
| 18 | `part_of_body_title` | `VARCHAR` | YES | 37,486 | 100.00% |
| 19 | `event_title` | `VARCHAR` | YES | 37,486 | 100.00% |
| 20 | `source_title` | `VARCHAR` | YES | 37,486 | 100.00% |
| 21 | `is_amputation` | `BOOLEAN` | YES | 37,486 | 100.00% |
| 22 | `is_loss_of_eye` | `BOOLEAN` | YES | 37,486 | 100.00% |
| 23 | `is_machinery_or_entanglement` | `BOOLEAN` | YES | 37,486 | 100.00% |
| 24 | `is_fall_or_elevation` | `BOOLEAN` | YES | 37,486 | 100.00% |
| 25 | `is_forklift_or_vehicle` | `BOOLEAN` | YES | 37,486 | 100.00% |
| 26 | `is_heat_or_thermal_burn` | `BOOLEAN` | YES | 37,486 | 100.00% |
| 27 | `final_narrative` | `VARCHAR` | YES | 37,486 | 100.00% |

## `osha_naics_benchmarks` (124 rows, 8 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `naics_code` | `VARCHAR` | YES | 124 | 100.00% |
| 2 | `naics_level` | `VARCHAR` | YES | 124 | 100.00% |
| 3 | `sector_name` | `VARCHAR` | YES | 124 | 100.00% |
| 4 | `total_incidents` | `BIGINT` | YES | 124 | 100.00% |
| 5 | `total_hospitalized` | `BIGINT` | YES | 124 | 100.00% |
| 6 | `total_amputations` | `BIGINT` | YES | 124 | 100.00% |
| 7 | `total_eye_losses` | `BIGINT` | YES | 124 | 100.00% |
| 8 | `amputation_rate_pct` | `DOUBLE` | YES | 124 | 100.00% |

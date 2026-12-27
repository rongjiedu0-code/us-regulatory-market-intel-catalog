# Data Dictionary — US NHTSA Deduplicated Vehicle Recalls, EV Battery, ADAS & OTA Remedy DB

- **Slug**: `b2b-nhtsa-intel`
- **Vertical**: Aviation, Auto, Consumer & Workplace Safety
- **Primary Official Source**: National Highway Traffic Safety Administration (NHTSA Flat Files)
- **Total Verified Records (Base Tables)**: 23,419
- **Base Tables**: 3 (Views: 0)
- **Primary Analytical Table**: `nhtsa_recalls` (2,997 rows)
- **Date Coverage**: 2024-01-03 to 2026-12-18
- **Verification Gate**: 46/46 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `nhtsa_affected_vehicles` | BASE TABLE | 16,841 | 5 |
| `nhtsa_component_links` | BASE TABLE | 3,581 | 4 |
| `nhtsa_recalls` | BASE TABLE | 2,997 | 21 |

## `nhtsa_affected_vehicles` (16,841 rows, 5 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `vehicle_record_id` | `BIGINT` | YES | 16,841 | 100.00% |
| 2 | `campaign_id` | `VARCHAR` | YES | 16,841 | 100.00% |
| 3 | `make` | `VARCHAR` | YES | 16,841 | 100.00% |
| 4 | `model` | `VARCHAR` | YES | 16,841 | 100.00% |
| 5 | `model_year` | `INTEGER` | YES | 16,841 | 100.00% |

## `nhtsa_component_links` (3,581 rows, 4 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `component_link_id` | `BIGINT` | YES | 3,581 | 100.00% |
| 2 | `campaign_id` | `VARCHAR` | YES | 3,581 | 100.00% |
| 3 | `component_full_name` | `VARCHAR` | YES | 3,581 | 100.00% |
| 4 | `component_major_group` | `VARCHAR` | YES | 3,581 | 100.00% |

## `nhtsa_recalls` (2,997 rows, 21 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `campaign_id` | `VARCHAR` | YES | 2,997 | 100.00% |
| 2 | `report_received_date` | `VARCHAR` | YES | 2,997 | 100.00% |
| 3 | `record_creation_date` | `VARCHAR` | YES | 2,997 | 100.00% |
| 4 | `recall_year` | `INTEGER` | YES | 2,997 | 100.00% |
| 5 | `recall_type` | `VARCHAR` | YES | 2,997 | 100.00% |
| 6 | `manufacturer_name` | `VARCHAR` | YES | 2,997 | 100.00% |
| 7 | `raw_manufacturer_name` | `VARCHAR` | YES | 2,997 | 100.00% |
| 8 | `potential_units_affected` | `BIGINT` | YES | 2,997 | 100.00% |
| 9 | `affected_model_year_count` | `INTEGER` | YES | 2,997 | 100.00% |
| 10 | `primary_component_category` | `VARCHAR` | YES | 2,997 | 100.00% |
| 11 | `is_ota_software_remedy` | `BOOLEAN` | YES | 2,997 | 100.00% |
| 12 | `is_fire_or_thermal_risk` | `BOOLEAN` | YES | 2,997 | 100.00% |
| 13 | `is_park_outside_or_do_not_drive` | `BOOLEAN` | YES | 2,997 | 100.00% |
| 14 | `is_ev_or_hybrid_battery` | `BOOLEAN` | YES | 2,997 | 100.00% |
| 15 | `is_adas_or_autonomy` | `BOOLEAN` | YES | 2,997 | 100.00% |
| 16 | `fmvss_standard` | `VARCHAR` | YES | 2,997 | 100.00% |
| 17 | `defect_summary` | `VARCHAR` | YES | 2,997 | 100.00% |
| 18 | `consequence_summary` | `VARCHAR` | YES | 2,997 | 100.00% |
| 19 | `remedy_summary` | `VARCHAR` | YES | 2,997 | 100.00% |
| 20 | `notes_summary` | `VARCHAR` | YES | 2,997 | 100.00% |
| 21 | `source_url` | `VARCHAR` | YES | 2,997 | 100.00% |

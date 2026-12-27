# Data Dictionary — US CPSC Consumer Product Recalls, Hazards, Injuries & Retailer Links DB

- **Slug**: `b2b-cpsc-intel`
- **Vertical**: Aviation, Auto, Consumer & Workplace Safety
- **Primary Official Source**: U.S. Consumer Product Safety Commission (CPSC Recalls API)
- **Total Verified Records (Base Tables)**: 8,461
- **Base Tables**: 3 (Views: 0)
- **Primary Analytical Table**: `cpsc_recalls` (2,393 rows)
- **Date Coverage**: 2020-01-09 to 2026-12-17
- **Verification Gate**: 29/29 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `cpsc_hazard_links` | BASE TABLE | 2,391 | 4 |
| `cpsc_recalls` | BASE TABLE | 2,393 | 24 |
| `cpsc_retailer_links` | BASE TABLE | 3,677 | 3 |

## `cpsc_hazard_links` (2,391 rows, 4 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `recall_id` | `BIGINT` | YES | 2,391 | 100.00% |
| 2 | `hazard_category` | `VARCHAR` | YES | 2,391 | 100.00% |
| 3 | `hazard_type_id` | `VARCHAR` | YES | 2,391 | 100.00% |
| 4 | `hazard_text` | `VARCHAR` | YES | 2,391 | 100.00% |

## `cpsc_recalls` (2,393 rows, 24 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `recall_id` | `BIGINT` | YES | 2,393 | 100.00% |
| 2 | `recall_number` | `VARCHAR` | YES | 2,393 | 100.00% |
| 3 | `recall_date` | `VARCHAR` | YES | 2,393 | 100.00% |
| 4 | `recall_year` | `INTEGER` | YES | 2,393 | 100.00% |
| 5 | `title` | `VARCHAR` | YES | 2,393 | 100.00% |
| 6 | `description` | `VARCHAR` | YES | 2,393 | 100.00% |
| 7 | `product_category` | `VARCHAR` | YES | 2,393 | 100.00% |
| 8 | `units_affected_us` | `BIGINT` | YES | 2,393 | 100.00% |
| 9 | `units_affected_raw` | `VARCHAR` | YES | 2,393 | 100.00% |
| 10 | `primary_manufacturer` | `VARCHAR` | YES | 2,393 | 100.00% |
| 11 | `origin_country` | `VARCHAR` | YES | 2,393 | 100.00% |
| 12 | `all_origin_countries` | `VARCHAR` | YES | 2,393 | 100.00% |
| 13 | `primary_hazard_category` | `VARCHAR` | YES | 2,393 | 100.00% |
| 14 | `is_lithium_ion_battery` | `BOOLEAN` | YES | 2,393 | 100.00% |
| 15 | `is_child_or_infant_product` | `BOOLEAN` | YES | 2,393 | 100.00% |
| 16 | `is_fire_or_burn_hazard` | `BOOLEAN` | YES | 2,393 | 100.00% |
| 17 | `is_joint_canada_or_mexico` | `BOOLEAN` | YES | 2,393 | 100.00% |
| 18 | `incidents_reported` | `BIGINT` | YES | 2,393 | 100.00% |
| 19 | `injuries_reported` | `BIGINT` | YES | 2,393 | 100.00% |
| 20 | `deaths_reported` | `BIGINT` | YES | 2,393 | 100.00% |
| 21 | `injuries_raw_text` | `VARCHAR` | YES | 2,393 | 100.00% |
| 22 | `remedy_type` | `VARCHAR` | YES | 2,393 | 100.00% |
| 23 | `remedy_text` | `VARCHAR` | YES | 2,393 | 100.00% |
| 24 | `source_url` | `VARCHAR` | YES | 2,393 | 100.00% |

## `cpsc_retailer_links` (3,677 rows, 3 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `recall_id` | `BIGINT` | YES | 3,677 | 100.00% |
| 2 | `retailer_name_normalized` | `VARCHAR` | YES | 3,677 | 100.00% |
| 3 | `retailer_name_raw` | `VARCHAR` | YES | 3,677 | 100.00% |

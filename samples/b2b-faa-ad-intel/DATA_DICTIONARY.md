# Data Dictionary — US FAA Airworthiness Directives (AD), OEM Reliability & Fleet Cost DB

- **Slug**: `b2b-faa-ad-intel`
- **Vertical**: Aviation, Auto, Consumer & Workplace Safety
- **Primary Official Source**: Federal Aviation Administration (Federal Register / FAA DRS)
- **Total Verified Records (Base Tables)**: 3,195
- **Base Tables**: 4 (Views: 0)
- **Primary Analytical Table**: `directives` (2,591 rows)
- **Date Coverage**: 2020-01-06 to 2026-12-28
- **Verification Gate**: 35/35 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `category_benchmarks` | BASE TABLE | 9 | 9 |
| `directives` | BASE TABLE | 2,591 | 32 |
| `oem_summary` | BASE TABLE | 108 | 12 |
| `supersedes_links` | BASE TABLE | 487 | 3 |

## `category_benchmarks` (9 rows, 9 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `unsafe_condition_category` | `VARCHAR` | YES | 9 | 100.00% |
| 2 | `ad_count` | `BIGINT` | YES | 9 | 100.00% |
| 3 | `immediately_adopted_count` | `BIGINT` | YES | 9 | 100.00% |
| 4 | `immediately_adopted_share_pct` | `DOUBLE` | YES | 9 | 100.00% |
| 5 | `total_us_affected_units` | `BIGINT` | YES | 9 | 100.00% |
| 6 | `ads_with_cost_count` | `BIGINT` | YES | 9 | 100.00% |
| 7 | `total_estimated_us_fleet_cost_usd` | `DOUBLE` | YES | 9 | 100.00% |
| 8 | `median_cost_per_ad_usd` | `DOUBLE` | YES | 9 | 100.00% |
| 9 | `top_oem` | `VARCHAR` | YES | 9 | 100.00% |

## `directives` (2,591 rows, 32 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `document_number` | `VARCHAR` | YES | 2,591 | 100.00% |
| 2 | `ad_number` | `VARCHAR` | YES | 2,586 | 99.81% |
| 3 | `docket_number` | `VARCHAR` | YES | 2,591 | 100.00% |
| 4 | `rule_subtype` | `VARCHAR` | YES | 2,591 | 100.00% |
| 5 | `title` | `VARCHAR` | YES | 2,591 | 100.00% |
| 6 | `action` | `VARCHAR` | YES | 2,591 | 100.00% |
| 7 | `publication_date` | `VARCHAR` | YES | 2,591 | 100.00% |
| 8 | `publication_year` | `BIGINT` | YES | 2,591 | 100.00% |
| 9 | `effective_date` | `VARCHAR` | YES | 2,589 | 99.92% |
| 10 | `citation` | `VARCHAR` | YES | 2,591 | 100.00% |
| 11 | `html_url` | `VARCHAR` | YES | 2,591 | 100.00% |
| 12 | `product_type` | `VARCHAR` | YES | 2,591 | 100.00% |
| 13 | `oem_raw` | `VARCHAR` | YES | 2,591 | 100.00% |
| 14 | `oem_normalized` | `VARCHAR` | YES | 2,591 | 100.00% |
| 15 | `aircraft_or_engine_family` | `VARCHAR` | YES | 1,825 | 70.44% |
| 16 | `is_immediately_adopted` | `BOOLEAN` | YES | 2,591 | 100.00% |
| 17 | `is_superseding_ad` | `BOOLEAN` | YES | 2,591 | 100.00% |
| 18 | `superseded_ad_numbers_json` | `VARCHAR` | YES | 2,591 | 100.00% |
| 19 | `is_foreign_authority_mca` | `BOOLEAN` | YES | 2,591 | 100.00% |
| 20 | `foreign_authority` | `VARCHAR` | YES | 1,906 | 73.56% |
| 21 | `unsafe_condition_category` | `VARCHAR` | YES | 2,591 | 100.00% |
| 22 | `remediation_type` | `VARCHAR` | YES | 2,591 | 100.00% |
| 23 | `unsafe_condition_quote` | `VARCHAR` | YES | 2,589 | 99.92% |
| 24 | `unsafe_condition_quote_start` | `BIGINT` | YES | 2,561 | 98.84% |
| 25 | `unsafe_condition_quote_end` | `BIGINT` | YES | 2,561 | 98.84% |
| 26 | `us_affected_units` | `BIGINT` | YES | 2,507 | 96.76% |
| 27 | `cost_per_product_usd` | `DOUBLE` | YES | 2,117 | 81.71% |
| 28 | `estimated_us_fleet_cost_usd` | `DOUBLE` | YES | 2,294 | 88.54% |
| 29 | `estimated_us_fleet_cost_min_usd` | `DOUBLE` | YES | 2,294 | 88.54% |
| 30 | `estimated_us_fleet_cost_max_usd` | `DOUBLE` | YES | 2,294 | 88.54% |
| 31 | `cost_parse_method` | `VARCHAR` | YES | 2,591 | 100.00% |
| 32 | `costs_section_excerpt` | `VARCHAR` | YES | 2,538 | 97.95% |

## `oem_summary` (108 rows, 12 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `oem_normalized` | `VARCHAR` | YES | 108 | 100.00% |
| 2 | `ad_count` | `BIGINT` | YES | 108 | 100.00% |
| 3 | `immediately_adopted_count` | `BIGINT` | YES | 108 | 100.00% |
| 4 | `immediately_adopted_share_pct` | `DOUBLE` | YES | 108 | 100.00% |
| 5 | `superseding_count` | `BIGINT` | YES | 108 | 100.00% |
| 6 | `foreign_mca_count` | `BIGINT` | YES | 108 | 100.00% |
| 7 | `ads_with_us_units_count` | `BIGINT` | YES | 108 | 100.00% |
| 8 | `total_us_affected_units` | `BIGINT` | YES | 108 | 100.00% |
| 9 | `ads_with_cost_count` | `BIGINT` | YES | 108 | 100.00% |
| 10 | `total_estimated_us_fleet_cost_usd` | `DOUBLE` | YES | 108 | 100.00% |
| 11 | `top_unsafe_condition_category` | `VARCHAR` | YES | 108 | 100.00% |
| 12 | `yearly_trend_json` | `VARCHAR` | YES | 108 | 100.00% |

## `supersedes_links` (487 rows, 3 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `document_number` | `VARCHAR` | YES | 487 | 100.00% |
| 2 | `ad_number` | `VARCHAR` | YES | 487 | 100.00% |
| 3 | `superseded_ad_number` | `VARCHAR` | YES | 487 | 100.00% |

# Data Dictionary — US FDA Food Safety & Enforcement Recall Intelligence DB (openFDA)

- **Slug**: `b2b-fda-food-recall-intel`
- **Vertical**: Aviation, Auto, Consumer & Workplace Safety
- **Primary Official Source**: U.S. Food & Drug Administration (openFDA Food Enforcement Bulk Archive)
- **Total Verified Records (Base Tables)**: 590,037
- **Base Tables**: 5 (Views: 0)
- **Primary Analytical Table**: `recalls` (29,717 rows)
- **Date Coverage**: 2008-02-22 to 2026-11-27
- **Verification Gate**: 13/13 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `firm_risk_profiles` | BASE TABLE | 5,205 | 14 |
| `hazard_annual_trends` | BASE TABLE | 422 | 7 |
| `recall_state_exposure` | BASE TABLE | 554,641 | 3 |
| `recalls` | BASE TABLE | 29,717 | 29 |
| `state_exposure_summary` | BASE TABLE | 52 | 8 |

## `firm_risk_profiles` (5,205 rows, 14 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `firm_normalized` | `VARCHAR` | YES | 5,205 | 100.00% |
| 2 | `sample_firm_name` | `VARCHAR` | YES | 5,205 | 100.00% |
| 3 | `total_recalls` | `BIGINT` | YES | 5,205 | 100.00% |
| 4 | `unique_events` | `BIGINT` | YES | 5,205 | 100.00% |
| 5 | `class_i_recalls` | `HUGEINT` | YES | 5,205 | 100.00% |
| 6 | `class_ii_recalls` | `HUGEINT` | YES | 5,205 | 100.00% |
| 7 | `class_iii_recalls` | `HUGEINT` | YES | 5,205 | 100.00% |
| 8 | `ongoing_recalls` | `HUGEINT` | YES | 5,205 | 100.00% |
| 9 | `nationwide_recalls` | `HUGEINT` | YES | 5,205 | 100.00% |
| 10 | `first_recall_date` | `DATE` | YES | 5,205 | 100.00% |
| 11 | `latest_recall_date` | `DATE` | YES | 5,205 | 100.00% |
| 12 | `class_i_pct` | `DOUBLE` | YES | 5,205 | 100.00% |
| 13 | `primary_hazard` | `VARCHAR` | YES | 5,205 | 100.00% |
| 14 | `is_repeat_offender` | `BOOLEAN` | YES | 5,205 | 100.00% |

## `hazard_annual_trends` (422 rows, 7 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `initiation_year` | `INTEGER` | YES | 422 | 100.00% |
| 2 | `hazard_category` | `VARCHAR` | YES | 422 | 100.00% |
| 3 | `classification` | `VARCHAR` | YES | 422 | 100.00% |
| 4 | `recall_count` | `BIGINT` | YES | 422 | 100.00% |
| 5 | `unique_events` | `BIGINT` | YES | 422 | 100.00% |
| 6 | `nationwide_count` | `HUGEINT` | YES | 422 | 100.00% |
| 7 | `median_classification_lag_days` | `DOUBLE` | YES | 421 | 99.76% |

## `recall_state_exposure` (554,641 rows, 3 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `recall_uid` | `VARCHAR` | NO | 554,641 | 100.00% |
| 2 | `state_code` | `VARCHAR` | NO | 554,641 | 100.00% |
| 3 | `via_nationwide` | `BOOLEAN` | NO | 554,641 | 100.00% |

## `recalls` (29,717 rows, 29 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `recall_uid` | `VARCHAR` | NO | 29,717 | 100.00% |
| 2 | `recall_number` | `VARCHAR` | YES | 29,716 | 100.00% |
| 3 | `event_id` | `VARCHAR` | YES | 29,717 | 100.00% |
| 4 | `status` | `VARCHAR` | NO | 29,717 | 100.00% |
| 5 | `classification` | `VARCHAR` | NO | 29,717 | 100.00% |
| 6 | `severity_rank` | `INTEGER` | NO | 29,717 | 100.00% |
| 7 | `recalling_firm` | `VARCHAR` | NO | 29,717 | 100.00% |
| 8 | `firm_normalized` | `VARCHAR` | NO | 29,717 | 100.00% |
| 9 | `city` | `VARCHAR` | YES | 29,717 | 100.00% |
| 10 | `state` | `VARCHAR` | YES | 29,475 | 99.19% |
| 11 | `country` | `VARCHAR` | YES | 29,717 | 100.00% |
| 12 | `postal_code` | `VARCHAR` | YES | 29,717 | 100.00% |
| 13 | `voluntary_mandated` | `VARCHAR` | YES | 29,716 | 100.00% |
| 14 | `initial_firm_notification` | `VARCHAR` | YES | 29,714 | 99.99% |
| 15 | `recall_initiation_date` | `DATE` | YES | 29,717 | 100.00% |
| 16 | `center_classification_date` | `DATE` | YES | 29,716 | 100.00% |
| 17 | `report_date` | `DATE` | YES | 29,717 | 100.00% |
| 18 | `termination_date` | `DATE` | YES | 28,247 | 95.05% |
| 19 | `initiation_year` | `INTEGER` | YES | 29,717 | 100.00% |
| 20 | `classification_lag_days` | `INTEGER` | YES | 29,716 | 100.00% |
| 21 | `hazard_category` | `VARCHAR` | NO | 29,717 | 100.00% |
| 22 | `allergen_subtype` | `VARCHAR` | NO | 29,717 | 100.00% |
| 23 | `is_nationwide` | `BOOLEAN` | NO | 29,717 | 100.00% |
| 24 | `state_count_mentioned` | `INTEGER` | NO | 29,717 | 100.00% |
| 25 | `product_description` | `VARCHAR` | YES | 29,717 | 100.00% |
| 26 | `product_quantity` | `VARCHAR` | YES | 29,280 | 98.53% |
| 27 | `reason_for_recall` | `VARCHAR` | YES | 29,717 | 100.00% |
| 28 | `distribution_pattern` | `VARCHAR` | YES | 29,717 | 100.00% |
| 29 | `code_info` | `VARCHAR` | YES | 29,688 | 99.90% |

## `state_exposure_summary` (52 rows, 8 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `state_code` | `VARCHAR` | YES | 52 | 100.00% |
| 2 | `total_recall_exposures` | `BIGINT` | YES | 52 | 100.00% |
| 3 | `targeted_state_exposures` | `HUGEINT` | YES | 52 | 100.00% |
| 4 | `class_i_exposures` | `HUGEINT` | YES | 52 | 100.00% |
| 5 | `listeria_exposures` | `HUGEINT` | YES | 52 | 100.00% |
| 6 | `salmonella_exposures` | `HUGEINT` | YES | 52 | 100.00% |
| 7 | `allergen_exposures` | `HUGEINT` | YES | 52 | 100.00% |
| 8 | `unique_recalling_firms` | `BIGINT` | YES | 52 | 100.00% |

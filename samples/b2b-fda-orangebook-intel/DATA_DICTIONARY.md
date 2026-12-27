# Data Dictionary — US FDA Orange Book Patent Cliffs, Exclusivities & Generic Competition DB

- **Slug**: `b2b-fda-orangebook-intel`
- **Vertical**: Healthcare, Pharma & Biotech
- **Primary Official Source**: U.S. Food & Drug Administration (FDA CDER)
- **Total Verified Records (Base Tables)**: 81,414
- **Base Tables**: 6 (Views: 0)
- **Primary Analytical Table**: `nda_loe_calendar` (2,589 rows)
- **Date Coverage**: 2027-01-01 to 2046-01-13
- **Verification Gate**: 36/36 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `exclusivities` | BASE TABLE | 2,480 | 7 |
| `molecule_competition` | BASE TABLE | 2,775 | 12 |
| `nda_loe_calendar` | BASE TABLE | 2,589 | 23 |
| `patents` | BASE TABLE | 22,833 | 12 |
| `products` | BASE TABLE | 49,166 | 18 |
| `sponsor_benchmarks` | BASE TABLE | 1,571 | 10 |

## `exclusivities` (2,480 rows, 7 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `appl_type` | `VARCHAR` | YES | 2,480 | 100.00% |
| 2 | `appl_no` | `VARCHAR` | YES | 2,480 | 100.00% |
| 3 | `product_no` | `VARCHAR` | YES | 2,480 | 100.00% |
| 4 | `exclusivity_code` | `VARCHAR` | YES | 2,480 | 100.00% |
| 5 | `exclusivity_category` | `VARCHAR` | YES | 2,480 | 100.00% |
| 6 | `exclusivity_date_iso` | `VARCHAR` | YES | 2,480 | 100.00% |
| 7 | `is_active_exclusivity` | `BOOLEAN` | YES | 2,480 | 100.00% |

## `molecule_competition` (2,775 rows, 12 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `ingredient` | `VARCHAR` | YES | 2,775 | 100.00% |
| 2 | `active_nda_count` | `INTEGER` | YES | 2,775 | 100.00% |
| 3 | `active_anda_count` | `INTEGER` | YES | 2,775 | 100.00% |
| 4 | `discontinued_count` | `INTEGER` | YES | 2,775 | 100.00% |
| 5 | `total_product_count` | `INTEGER` | YES | 2,775 | 100.00% |
| 6 | `market_structure` | `VARCHAR` | YES | 2,775 | 100.00% |
| 7 | `active_patent_count` | `INTEGER` | YES | 2,775 | 100.00% |
| 8 | `earliest_active_patent_exp` | `VARCHAR` | YES | 989 | 35.64% |
| 9 | `latest_active_patent_exp` | `VARCHAR` | YES | 989 | 35.64% |
| 10 | `active_exclusivity_count` | `INTEGER` | YES | 2,775 | 100.00% |
| 11 | `earliest_active_exclusivity_exp` | `VARCHAR` | YES | 424 | 15.28% |
| 12 | `latest_active_exclusivity_exp` | `VARCHAR` | YES | 424 | 15.28% |

## `nda_loe_calendar` (2,589 rows, 23 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `appl_no` | `VARCHAR` | YES | 2,589 | 100.00% |
| 2 | `trade_name` | `VARCHAR` | YES | 2,589 | 100.00% |
| 3 | `ingredient` | `VARCHAR` | YES | 2,589 | 100.00% |
| 4 | `sponsor_norm` | `VARCHAR` | YES | 2,589 | 100.00% |
| 5 | `market_status` | `VARCHAR` | YES | 2,589 | 100.00% |
| 6 | `approval_date_iso` | `VARCHAR` | YES | 2,360 | 91.15% |
| 7 | `is_pre_1982` | `BOOLEAN` | YES | 2,589 | 100.00% |
| 8 | `product_count` | `INTEGER` | YES | 2,589 | 100.00% |
| 9 | `active_patent_count` | `INTEGER` | YES | 2,589 | 100.00% |
| 10 | `total_patent_count` | `INTEGER` | YES | 2,589 | 100.00% |
| 11 | `earliest_active_patent_exp` | `VARCHAR` | YES | 1,092 | 42.18% |
| 12 | `latest_active_patent_exp` | `VARCHAR` | YES | 1,092 | 42.18% |
| 13 | `latest_substance_patent_exp` | `VARCHAR` | YES | 515 | 19.89% |
| 14 | `active_exclusivity_count` | `INTEGER` | YES | 2,589 | 100.00% |
| 15 | `latest_active_exclusivity_exp` | `VARCHAR` | YES | 458 | 17.69% |
| 16 | `exclusivity_types` | `VARCHAR` | YES | 458 | 17.69% |
| 17 | `effective_loe_date` | `VARCHAR` | YES | 1,136 | 43.88% |
| 18 | `core_substance_loe_date` | `VARCHAR` | YES | 670 | 25.88% |
| 19 | `loe_year` | `INTEGER` | YES | 1,136 | 43.88% |
| 20 | `evergreening_gap_years` | `DOUBLE` | YES | 515 | 19.89% |
| 21 | `approved_anda_count` | `INTEGER` | YES | 2,589 | 100.00% |
| 22 | `has_generic_competition` | `BOOLEAN` | YES | 2,589 | 100.00% |
| 23 | `is_monopoly_cliff_2027_2030` | `BOOLEAN` | YES | 2,223 | 85.86% |

## `patents` (22,833 rows, 12 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `appl_type` | `VARCHAR` | YES | 22,833 | 100.00% |
| 2 | `appl_no` | `VARCHAR` | YES | 22,833 | 100.00% |
| 3 | `product_no` | `VARCHAR` | YES | 22,833 | 100.00% |
| 4 | `patent_no` | `VARCHAR` | YES | 22,833 | 100.00% |
| 5 | `patent_expire_date_iso` | `VARCHAR` | YES | 22,833 | 100.00% |
| 6 | `drug_substance_flag` | `VARCHAR` | YES | 22,833 | 100.00% |
| 7 | `drug_product_flag` | `VARCHAR` | YES | 22,833 | 100.00% |
| 8 | `patent_use_code` | `VARCHAR` | YES | 14,402 | 63.08% |
| 9 | `delist_flag` | `VARCHAR` | YES | 22,833 | 100.00% |
| 10 | `submission_date_iso` | `VARCHAR` | YES | 20,002 | 87.60% |
| 11 | `is_pediatric_extension` | `BOOLEAN` | YES | 22,833 | 100.00% |
| 12 | `is_active_patent` | `BOOLEAN` | YES | 22,833 | 100.00% |

## `products` (49,166 rows, 18 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `appl_type` | `VARCHAR` | YES | 49,166 | 100.00% |
| 2 | `appl_no` | `VARCHAR` | YES | 49,166 | 100.00% |
| 3 | `product_no` | `VARCHAR` | YES | 49,166 | 100.00% |
| 4 | `ingredient` | `VARCHAR` | YES | 49,166 | 100.00% |
| 5 | `df_route` | `VARCHAR` | YES | 49,166 | 100.00% |
| 6 | `dosage_form` | `VARCHAR` | YES | 49,166 | 100.00% |
| 7 | `route` | `VARCHAR` | YES | 49,166 | 100.00% |
| 8 | `trade_name` | `VARCHAR` | YES | 49,166 | 100.00% |
| 9 | `strength` | `VARCHAR` | YES | 49,166 | 100.00% |
| 10 | `applicant_raw` | `VARCHAR` | YES | 49,166 | 100.00% |
| 11 | `applicant_full_name` | `VARCHAR` | YES | 49,166 | 100.00% |
| 12 | `sponsor_norm` | `VARCHAR` | YES | 49,166 | 100.00% |
| 13 | `te_code` | `VARCHAR` | YES | 22,138 | 45.03% |
| 14 | `approval_date_iso` | `VARCHAR` | YES | 43,293 | 88.05% |
| 15 | `is_pre_1982` | `BOOLEAN` | YES | 49,166 | 100.00% |
| 16 | `rld` | `BOOLEAN` | YES | 49,166 | 100.00% |
| 17 | `rs` | `BOOLEAN` | YES | 49,166 | 100.00% |
| 18 | `market_status` | `VARCHAR` | YES | 49,166 | 100.00% |

## `sponsor_benchmarks` (1,571 rows, 10 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `sponsor_norm` | `VARCHAR` | YES | 1,571 | 100.00% |
| 2 | `active_nda_count` | `INTEGER` | YES | 1,571 | 100.00% |
| 3 | `active_anda_count` | `INTEGER` | YES | 1,571 | 100.00% |
| 4 | `discontinued_count` | `INTEGER` | YES | 1,571 | 100.00% |
| 5 | `total_product_count` | `INTEGER` | YES | 1,571 | 100.00% |
| 6 | `active_patent_count` | `INTEGER` | YES | 1,571 | 100.00% |
| 7 | `active_exclusivity_count` | `INTEGER` | YES | 1,571 | 100.00% |
| 8 | `protected_nda_count` | `INTEGER` | YES | 1,571 | 100.00% |
| 9 | `monopoly_cliff_2027_2030_count` | `INTEGER` | YES | 1,571 | 100.00% |
| 10 | `avg_patent_thicket_depth` | `DOUBLE` | YES | 1,571 | 100.00% |

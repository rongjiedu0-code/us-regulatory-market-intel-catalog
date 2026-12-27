# Data Dictionary — US CMS Medicare Part D & Part B Drug Spending × FDA Patent Cliff DB

- **Slug**: `b2b-cms-drugspending-intel`
- **Vertical**: Healthcare, Pharma & Biotech
- **Primary Official Source**: Centers for Medicare & Medicaid Services (CMS) + FDA Orange Book
- **Total Verified Records (Base Tables)**: 21,754
- **Base Tables**: 6 (Views: 0)
- **Primary Analytical Table**: `unified_blockbuster_drugs` (4,424 rows)
- **Date Coverage**: 2024
- **Verification Gate**: 33/33 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `manufacturer_benchmarks` | BASE TABLE | 795 | 17 |
| `orangebook_patent_crosswalk` | BASE TABLE | 1,200 | 28 |
| `part_b_drug_totals` | BASE TABLE | 799 | 58 |
| `part_d_drug_totals` | BASE TABLE | 3,625 | 57 |
| `part_d_manufacturer_rows` | BASE TABLE | 10,911 | 57 |
| `unified_blockbuster_drugs` | BASE TABLE | 4,424 | 30 |

## `manufacturer_benchmarks` (795 rows, 17 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `manufacturer_norm` | `VARCHAR` | YES | 795 | 100.00% |
| 2 | `raw_entity_count` | `BIGINT` | YES | 795 | 100.00% |
| 3 | `drug_row_count` | `BIGINT` | YES | 795 | 100.00% |
| 4 | `billion_dollar_drug_count` | `BIGINT` | YES | 795 | 100.00% |
| 5 | `high_inflation_drug_count` | `BIGINT` | YES | 795 | 100.00% |
| 6 | `spending_2020_usd` | `DOUBLE` | YES | 795 | 100.00% |
| 7 | `spending_2021_usd` | `DOUBLE` | YES | 795 | 100.00% |
| 8 | `spending_2022_usd` | `DOUBLE` | YES | 795 | 100.00% |
| 9 | `spending_2023_usd` | `DOUBLE` | YES | 795 | 100.00% |
| 10 | `spending_2024_usd` | `DOUBLE` | YES | 795 | 100.00% |
| 11 | `latest_year_spending_usd` | `DOUBLE` | YES | 795 | 100.00% |
| 12 | `five_year_total_spending_usd` | `DOUBLE` | YES | 795 | 100.00% |
| 13 | `part_d_market_share_2024_pct` | `DOUBLE` | YES | 795 | 100.00% |
| 14 | `top_drug_brand` | `VARCHAR` | YES | 795 | 100.00% |
| 15 | `top_drug_spending_2024_usd` | `DOUBLE` | YES | 795 | 100.00% |
| 16 | `top_drug_concentration_pct` | `DOUBLE` | YES | 795 | 100.00% |
| 17 | `spend_weighted_cagr_5yr_pct` | `DOUBLE` | YES | 743 | 93.46% |

## `orangebook_patent_crosswalk` (1,200 rows, 28 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `brand_name` | `VARCHAR` | YES | 1,200 | 100.00% |
| 2 | `brand_name_clean` | `VARCHAR` | YES | 1,200 | 100.00% |
| 3 | `generic_name` | `VARCHAR` | YES | 1,200 | 100.00% |
| 4 | `primary_manufacturer_norm` | `VARCHAR` | YES | 1,200 | 100.00% |
| 5 | `latest_year_spending_usd` | `DOUBLE` | YES | 1,200 | 100.00% |
| 6 | `five_year_total_spending_usd` | `DOUBLE` | YES | 1,200 | 100.00% |
| 7 | `latest_beneficiaries` | `BIGINT` | YES | 1,133 | 94.42% |
| 8 | `unit_price_cagr_5yr_pct` | `DOUBLE` | YES | 1,144 | 95.33% |
| 9 | `tot_mftr` | `BIGINT` | YES | 1,200 | 100.00% |
| 10 | `match_method` | `VARCHAR` | YES | 1,200 | 100.00% |
| 11 | `matched_nda_count` | `BIGINT` | YES | 1,200 | 100.00% |
| 12 | `matched_appl_nos` | `VARCHAR` | YES | 1,200 | 100.00% |
| 13 | `primary_appl_no` | `VARCHAR` | YES | 1,200 | 100.00% |
| 14 | `ob_trade_name` | `VARCHAR` | YES | 1,200 | 100.00% |
| 15 | `ob_ingredient` | `VARCHAR` | YES | 1,200 | 100.00% |
| 16 | `ob_sponsor_norm` | `VARCHAR` | YES | 1,200 | 100.00% |
| 17 | `earliest_effective_loe_date` | `VARCHAR` | YES | 650 | 54.17% |
| 18 | `latest_effective_loe_date` | `VARCHAR` | YES | 650 | 54.17% |
| 19 | `earliest_loe_year` | `BIGINT` | YES | 650 | 54.17% |
| 20 | `latest_loe_year` | `BIGINT` | YES | 650 | 54.17% |
| 21 | `core_substance_loe_date` | `VARCHAR` | YES | 381 | 31.75% |
| 22 | `total_active_patents` | `BIGINT` | YES | 1,200 | 100.00% |
| 23 | `max_approved_anda_count` | `BIGINT` | YES | 1,200 | 100.00% |
| 24 | `any_has_generic_competition` | `BOOLEAN` | YES | 1,200 | 100.00% |
| 25 | `all_have_generic_competition` | `BOOLEAN` | YES | 1,200 | 100.00% |
| 26 | `is_generic_named_multisource` | `BOOLEAN` | YES | 1,200 | 100.00% |
| 27 | `any_monopoly_cliff_2027_2030` | `BOOLEAN` | YES | 1,200 | 100.00% |
| 28 | `is_loe_2027_2030_window` | `BOOLEAN` | YES | 1,200 | 100.00% |

## `part_b_drug_totals` (799 rows, 58 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `hcpcs_code` | `VARCHAR` | YES | 799 | 100.00% |
| 2 | `hcpcs_desc` | `VARCHAR` | YES | 799 | 100.00% |
| 3 | `brand_name` | `VARCHAR` | YES | 799 | 100.00% |
| 4 | `brand_name_clean` | `VARCHAR` | YES | 799 | 100.00% |
| 5 | `generic_name` | `VARCHAR` | YES | 799 | 100.00% |
| 6 | `tot_spndng_2020` | `DOUBLE` | YES | 568 | 71.09% |
| 7 | `tot_dsg_unts_2020` | `DOUBLE` | YES | 568 | 71.09% |
| 8 | `tot_clms_2020` | `BIGINT` | YES | 568 | 71.09% |
| 9 | `tot_benes_2020` | `BIGINT` | YES | 553 | 69.21% |
| 10 | `avg_spnd_per_dsg_unt_2020` | `DOUBLE` | YES | 568 | 71.09% |
| 11 | `avg_spnd_per_clm_2020` | `DOUBLE` | YES | 568 | 71.09% |
| 12 | `avg_spnd_per_bene_2020` | `DOUBLE` | YES | 553 | 69.21% |
| 13 | `outlier_flag_2020` | `BIGINT` | YES | 568 | 71.09% |
| 14 | `tot_spndng_2021` | `DOUBLE` | YES | 602 | 75.34% |
| 15 | `tot_dsg_unts_2021` | `DOUBLE` | YES | 602 | 75.34% |
| 16 | `tot_clms_2021` | `BIGINT` | YES | 602 | 75.34% |
| 17 | `tot_benes_2021` | `BIGINT` | YES | 585 | 73.22% |
| 18 | `avg_spnd_per_dsg_unt_2021` | `DOUBLE` | YES | 602 | 75.34% |
| 19 | `avg_spnd_per_clm_2021` | `DOUBLE` | YES | 602 | 75.34% |
| 20 | `avg_spnd_per_bene_2021` | `DOUBLE` | YES | 585 | 73.22% |
| 21 | `outlier_flag_2021` | `BIGINT` | YES | 602 | 75.34% |
| 22 | `tot_spndng_2022` | `DOUBLE` | YES | 636 | 79.60% |
| 23 | `tot_dsg_unts_2022` | `DOUBLE` | YES | 636 | 79.60% |
| 24 | `tot_clms_2022` | `BIGINT` | YES | 636 | 79.60% |
| 25 | `tot_benes_2022` | `BIGINT` | YES | 617 | 77.22% |
| 26 | `avg_spnd_per_dsg_unt_2022` | `DOUBLE` | YES | 636 | 79.60% |
| 27 | `avg_spnd_per_clm_2022` | `DOUBLE` | YES | 636 | 79.60% |
| 28 | `avg_spnd_per_bene_2022` | `DOUBLE` | YES | 617 | 77.22% |
| 29 | `outlier_flag_2022` | `BIGINT` | YES | 636 | 79.60% |
| 30 | `tot_spndng_2023` | `DOUBLE` | YES | 717 | 89.74% |
| 31 | `tot_dsg_unts_2023` | `DOUBLE` | YES | 717 | 89.74% |
| 32 | `tot_clms_2023` | `BIGINT` | YES | 717 | 89.74% |
| 33 | `tot_benes_2023` | `BIGINT` | YES | 689 | 86.23% |
| 34 | `avg_spnd_per_dsg_unt_2023` | `DOUBLE` | YES | 717 | 89.74% |
| 35 | `avg_spnd_per_clm_2023` | `DOUBLE` | YES | 717 | 89.74% |
| 36 | `avg_spnd_per_bene_2023` | `DOUBLE` | YES | 689 | 86.23% |
| 37 | `outlier_flag_2023` | `BIGINT` | YES | 717 | 89.74% |
| 38 | `tot_spndng_2024` | `DOUBLE` | YES | 799 | 100.00% |
| 39 | `tot_dsg_unts_2024` | `DOUBLE` | YES | 799 | 100.00% |
| 40 | `tot_clms_2024` | `BIGINT` | YES | 799 | 100.00% |
| 41 | `tot_benes_2024` | `BIGINT` | YES | 768 | 96.12% |
| 42 | `avg_spnd_per_dsg_unt_2024` | `DOUBLE` | YES | 799 | 100.00% |
| 43 | `avg_spnd_per_clm_2024` | `DOUBLE` | YES | 799 | 100.00% |
| 44 | `avg_spnd_per_bene_2024` | `DOUBLE` | YES | 768 | 96.12% |
| 45 | `outlier_flag_2024` | `BIGINT` | YES | 799 | 100.00% |
| 46 | `avg_dy24_asp_price` | `DOUBLE` | YES | 799 | 100.00% |
| 47 | `chg_avg_spndng_per_dsg_unt_23_24` | `DOUBLE` | YES | 717 | 89.74% |
| 48 | `cagr_avg_spnd_per_dsg_unt_20_24` | `DOUBLE` | YES | 724 | 90.61% |
| 49 | `latest_year` | `BIGINT` | YES | 799 | 100.00% |
| 50 | `latest_year_spending_usd` | `DOUBLE` | YES | 799 | 100.00% |
| 51 | `five_year_total_spending_usd` | `DOUBLE` | YES | 799 | 100.00% |
| 52 | `spend_growth_20_24_pct` | `DOUBLE` | YES | 568 | 71.09% |
| 53 | `unit_price_cagr_5yr_pct` | `DOUBLE` | YES | 724 | 90.61% |
| 54 | `unit_price_yoy_23_24_pct` | `DOUBLE` | YES | 717 | 89.74% |
| 55 | `cagr_base_year` | `BIGINT` | YES | 724 | 90.61% |
| 56 | `has_full_5yr_history` | `BOOLEAN` | YES | 799 | 100.00% |
| 57 | `is_billion_dollar_drug` | `BOOLEAN` | YES | 799 | 100.00% |
| 58 | `is_high_inflation_flag` | `BOOLEAN` | YES | 799 | 100.00% |

## `part_d_drug_totals` (3,625 rows, 57 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `brand_name` | `VARCHAR` | YES | 3,625 | 100.00% |
| 2 | `brand_name_clean` | `VARCHAR` | YES | 3,625 | 100.00% |
| 3 | `generic_name` | `VARCHAR` | YES | 3,625 | 100.00% |
| 4 | `tot_mftr` | `BIGINT` | YES | 3,625 | 100.00% |
| 5 | `tot_spndng_2020` | `DOUBLE` | YES | 2,887 | 79.64% |
| 6 | `tot_dsg_unts_2020` | `DOUBLE` | YES | 2,887 | 79.64% |
| 7 | `tot_clms_2020` | `BIGINT` | YES | 2,887 | 79.64% |
| 8 | `tot_benes_2020` | `BIGINT` | YES | 2,959 | 81.63% |
| 9 | `avg_spnd_per_dsg_unt_2020` | `DOUBLE` | YES | 2,887 | 79.64% |
| 10 | `avg_spnd_per_clm_2020` | `DOUBLE` | YES | 2,887 | 79.64% |
| 11 | `avg_spnd_per_bene_2020` | `DOUBLE` | YES | 2,828 | 78.01% |
| 12 | `outlier_flag_2020` | `BIGINT` | YES | 2,884 | 79.56% |
| 13 | `tot_spndng_2021` | `DOUBLE` | YES | 3,054 | 84.25% |
| 14 | `tot_dsg_unts_2021` | `DOUBLE` | YES | 3,054 | 84.25% |
| 15 | `tot_clms_2021` | `BIGINT` | YES | 3,054 | 84.25% |
| 16 | `tot_benes_2021` | `BIGINT` | YES | 3,047 | 84.06% |
| 17 | `avg_spnd_per_dsg_unt_2021` | `DOUBLE` | YES | 3,054 | 84.25% |
| 18 | `avg_spnd_per_clm_2021` | `DOUBLE` | YES | 3,054 | 84.25% |
| 19 | `avg_spnd_per_bene_2021` | `DOUBLE` | YES | 2,980 | 82.21% |
| 20 | `outlier_flag_2021` | `BIGINT` | YES | 3,051 | 84.17% |
| 21 | `tot_spndng_2022` | `DOUBLE` | YES | 3,221 | 88.86% |
| 22 | `tot_dsg_unts_2022` | `DOUBLE` | YES | 3,221 | 88.86% |
| 23 | `tot_clms_2022` | `BIGINT` | YES | 3,221 | 88.86% |
| 24 | `tot_benes_2022` | `BIGINT` | YES | 3,159 | 87.14% |
| 25 | `avg_spnd_per_dsg_unt_2022` | `DOUBLE` | YES | 3,221 | 88.86% |
| 26 | `avg_spnd_per_clm_2022` | `DOUBLE` | YES | 3,221 | 88.86% |
| 27 | `avg_spnd_per_bene_2022` | `DOUBLE` | YES | 3,126 | 86.23% |
| 28 | `outlier_flag_2022` | `BIGINT` | YES | 3,213 | 88.63% |
| 29 | `tot_spndng_2023` | `DOUBLE` | YES | 3,405 | 93.93% |
| 30 | `tot_dsg_unts_2023` | `DOUBLE` | YES | 3,405 | 93.93% |
| 31 | `tot_clms_2023` | `BIGINT` | YES | 3,405 | 93.93% |
| 32 | `tot_benes_2023` | `BIGINT` | YES | 3,294 | 90.87% |
| 33 | `avg_spnd_per_dsg_unt_2023` | `DOUBLE` | YES | 3,405 | 93.93% |
| 34 | `avg_spnd_per_clm_2023` | `DOUBLE` | YES | 3,405 | 93.93% |
| 35 | `avg_spnd_per_bene_2023` | `DOUBLE` | YES | 3,288 | 90.70% |
| 36 | `outlier_flag_2023` | `BIGINT` | YES | 3,400 | 93.79% |
| 37 | `tot_spndng_2024` | `DOUBLE` | YES | 3,625 | 100.00% |
| 38 | `tot_dsg_unts_2024` | `DOUBLE` | YES | 3,625 | 100.00% |
| 39 | `tot_clms_2024` | `BIGINT` | YES | 3,625 | 100.00% |
| 40 | `tot_benes_2024` | `BIGINT` | YES | 3,426 | 94.51% |
| 41 | `avg_spnd_per_dsg_unt_2024` | `DOUBLE` | YES | 3,625 | 100.00% |
| 42 | `avg_spnd_per_clm_2024` | `DOUBLE` | YES | 3,625 | 100.00% |
| 43 | `avg_spnd_per_bene_2024` | `DOUBLE` | YES | 3,426 | 94.51% |
| 44 | `outlier_flag_2024` | `BIGINT` | YES | 3,607 | 99.50% |
| 45 | `chg_avg_spnd_per_dsg_unt_23_24` | `DOUBLE` | YES | 3,405 | 93.93% |
| 46 | `cagr_avg_spnd_per_dsg_unt_20_24` | `DOUBLE` | YES | 3,428 | 94.57% |
| 47 | `latest_year` | `BIGINT` | YES | 3,625 | 100.00% |
| 48 | `latest_year_spending_usd` | `DOUBLE` | YES | 3,625 | 100.00% |
| 49 | `five_year_total_spending_usd` | `DOUBLE` | YES | 3,625 | 100.00% |
| 50 | `spend_growth_20_24_pct` | `DOUBLE` | YES | 2,887 | 79.64% |
| 51 | `unit_price_cagr_5yr_pct` | `DOUBLE` | YES | 3,428 | 94.57% |
| 52 | `unit_price_yoy_23_24_pct` | `DOUBLE` | YES | 3,405 | 93.93% |
| 53 | `cagr_base_year` | `BIGINT` | YES | 3,428 | 94.57% |
| 54 | `has_full_5yr_history` | `BOOLEAN` | YES | 3,625 | 100.00% |
| 55 | `is_billion_dollar_drug` | `BOOLEAN` | YES | 3,625 | 100.00% |
| 56 | `is_high_inflation_flag` | `BOOLEAN` | YES | 3,625 | 100.00% |
| 57 | `is_single_source` | `BOOLEAN` | YES | 3,625 | 100.00% |

## `part_d_manufacturer_rows` (10,911 rows, 57 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `brand_name` | `VARCHAR` | YES | 10,911 | 100.00% |
| 2 | `brand_name_clean` | `VARCHAR` | YES | 10,911 | 100.00% |
| 3 | `generic_name` | `VARCHAR` | YES | 10,911 | 100.00% |
| 4 | `tot_mftr` | `BIGINT` | YES | 10,911 | 100.00% |
| 5 | `tot_spndng_2020` | `DOUBLE` | YES | 7,416 | 67.97% |
| 6 | `tot_dsg_unts_2020` | `DOUBLE` | YES | 7,416 | 67.97% |
| 7 | `tot_clms_2020` | `BIGINT` | YES | 7,416 | 67.97% |
| 8 | `tot_benes_2020` | `BIGINT` | YES | 7,263 | 66.57% |
| 9 | `avg_spnd_per_dsg_unt_2020` | `DOUBLE` | YES | 7,416 | 67.97% |
| 10 | `avg_spnd_per_clm_2020` | `DOUBLE` | YES | 7,416 | 67.97% |
| 11 | `avg_spnd_per_bene_2020` | `DOUBLE` | YES | 7,263 | 66.57% |
| 12 | `outlier_flag_2020` | `BIGINT` | YES | 7,416 | 67.97% |
| 13 | `tot_spndng_2021` | `DOUBLE` | YES | 8,144 | 74.64% |
| 14 | `tot_dsg_unts_2021` | `DOUBLE` | YES | 8,144 | 74.64% |
| 15 | `tot_clms_2021` | `BIGINT` | YES | 8,144 | 74.64% |
| 16 | `tot_benes_2021` | `BIGINT` | YES | 7,955 | 72.91% |
| 17 | `avg_spnd_per_dsg_unt_2021` | `DOUBLE` | YES | 8,144 | 74.64% |
| 18 | `avg_spnd_per_clm_2021` | `DOUBLE` | YES | 8,144 | 74.64% |
| 19 | `avg_spnd_per_bene_2021` | `DOUBLE` | YES | 7,955 | 72.91% |
| 20 | `outlier_flag_2021` | `BIGINT` | YES | 8,144 | 74.64% |
| 21 | `tot_spndng_2022` | `DOUBLE` | YES | 8,901 | 81.58% |
| 22 | `tot_dsg_unts_2022` | `DOUBLE` | YES | 8,901 | 81.58% |
| 23 | `tot_clms_2022` | `BIGINT` | YES | 8,901 | 81.58% |
| 24 | `tot_benes_2022` | `BIGINT` | YES | 8,672 | 79.48% |
| 25 | `avg_spnd_per_dsg_unt_2022` | `DOUBLE` | YES | 8,901 | 81.58% |
| 26 | `avg_spnd_per_clm_2022` | `DOUBLE` | YES | 8,901 | 81.58% |
| 27 | `avg_spnd_per_bene_2022` | `DOUBLE` | YES | 8,672 | 79.48% |
| 28 | `outlier_flag_2022` | `BIGINT` | YES | 8,901 | 81.58% |
| 29 | `tot_spndng_2023` | `DOUBLE` | YES | 9,841 | 90.19% |
| 30 | `tot_dsg_unts_2023` | `DOUBLE` | YES | 9,841 | 90.19% |
| 31 | `tot_clms_2023` | `BIGINT` | YES | 9,841 | 90.19% |
| 32 | `tot_benes_2023` | `BIGINT` | YES | 9,539 | 87.43% |
| 33 | `avg_spnd_per_dsg_unt_2023` | `DOUBLE` | YES | 9,841 | 90.19% |
| 34 | `avg_spnd_per_clm_2023` | `DOUBLE` | YES | 9,841 | 90.19% |
| 35 | `avg_spnd_per_bene_2023` | `DOUBLE` | YES | 9,539 | 87.43% |
| 36 | `outlier_flag_2023` | `BIGINT` | YES | 9,841 | 90.19% |
| 37 | `tot_spndng_2024` | `DOUBLE` | YES | 10,911 | 100.00% |
| 38 | `tot_dsg_unts_2024` | `DOUBLE` | YES | 10,911 | 100.00% |
| 39 | `tot_clms_2024` | `BIGINT` | YES | 10,911 | 100.00% |
| 40 | `tot_benes_2024` | `BIGINT` | YES | 10,328 | 94.66% |
| 41 | `avg_spnd_per_dsg_unt_2024` | `DOUBLE` | YES | 10,911 | 100.00% |
| 42 | `avg_spnd_per_clm_2024` | `DOUBLE` | YES | 10,911 | 100.00% |
| 43 | `avg_spnd_per_bene_2024` | `DOUBLE` | YES | 10,328 | 94.66% |
| 44 | `outlier_flag_2024` | `BIGINT` | YES | 10,911 | 100.00% |
| 45 | `chg_avg_spnd_per_dsg_unt_23_24` | `DOUBLE` | YES | 9,841 | 90.19% |
| 46 | `cagr_avg_spnd_per_dsg_unt_20_24` | `DOUBLE` | YES | 9,948 | 91.17% |
| 47 | `latest_year` | `BIGINT` | YES | 10,911 | 100.00% |
| 48 | `latest_year_spending_usd` | `DOUBLE` | YES | 10,911 | 100.00% |
| 49 | `five_year_total_spending_usd` | `DOUBLE` | YES | 10,911 | 100.00% |
| 50 | `spend_growth_20_24_pct` | `DOUBLE` | YES | 7,416 | 67.97% |
| 51 | `unit_price_cagr_5yr_pct` | `DOUBLE` | YES | 9,948 | 91.17% |
| 52 | `unit_price_yoy_23_24_pct` | `DOUBLE` | YES | 9,841 | 90.19% |
| 53 | `cagr_base_year` | `BIGINT` | YES | 9,948 | 91.17% |
| 54 | `has_full_5yr_history` | `BOOLEAN` | YES | 10,911 | 100.00% |
| 55 | `manufacturer_raw` | `VARCHAR` | YES | 10,911 | 100.00% |
| 56 | `manufacturer_norm` | `VARCHAR` | YES | 10,911 | 100.00% |
| 57 | `drug_market_share_2024_pct` | `DOUBLE` | YES | 10,911 | 100.00% |

## `unified_blockbuster_drugs` (4,424 rows, 30 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `drug_id` | `VARCHAR` | YES | 4,424 | 100.00% |
| 2 | `program` | `VARCHAR` | YES | 4,424 | 100.00% |
| 3 | `brand_name` | `VARCHAR` | YES | 4,424 | 100.00% |
| 4 | `brand_name_clean` | `VARCHAR` | YES | 4,424 | 100.00% |
| 5 | `generic_name` | `VARCHAR` | YES | 4,424 | 100.00% |
| 6 | `hcpcs_code` | `VARCHAR` | YES | 799 | 18.06% |
| 7 | `hcpcs_desc` | `VARCHAR` | YES | 799 | 18.06% |
| 8 | `tot_mftr` | `BIGINT` | YES | 3,625 | 81.94% |
| 9 | `primary_manufacturer_norm` | `VARCHAR` | YES | 3,625 | 81.94% |
| 10 | `latest_year` | `BIGINT` | YES | 4,424 | 100.00% |
| 11 | `latest_year_spending_usd` | `DOUBLE` | YES | 4,424 | 100.00% |
| 12 | `five_year_total_spending_usd` | `DOUBLE` | YES | 4,424 | 100.00% |
| 13 | `spending_2020_usd` | `DOUBLE` | YES | 3,455 | 78.10% |
| 14 | `spending_2021_usd` | `DOUBLE` | YES | 3,656 | 82.64% |
| 15 | `spending_2022_usd` | `DOUBLE` | YES | 3,857 | 87.18% |
| 16 | `spending_2023_usd` | `DOUBLE` | YES | 4,122 | 93.17% |
| 17 | `spending_2024_usd` | `DOUBLE` | YES | 4,424 | 100.00% |
| 18 | `latest_claims` | `BIGINT` | YES | 4,424 | 100.00% |
| 19 | `latest_beneficiaries` | `BIGINT` | YES | 4,194 | 94.80% |
| 20 | `latest_cost_per_beneficiary_usd` | `DOUBLE` | YES | 4,194 | 94.80% |
| 21 | `latest_avg_unit_price_usd` | `DOUBLE` | YES | 4,424 | 100.00% |
| 22 | `avg_dy24_asp_price` | `DOUBLE` | YES | 799 | 18.06% |
| 23 | `unit_price_yoy_23_24_pct` | `DOUBLE` | YES | 4,122 | 93.17% |
| 24 | `unit_price_cagr_5yr_pct` | `DOUBLE` | YES | 4,152 | 93.85% |
| 25 | `spend_growth_20_24_pct` | `DOUBLE` | YES | 3,455 | 78.10% |
| 26 | `cagr_base_year` | `BIGINT` | YES | 4,152 | 93.85% |
| 27 | `has_full_5yr_history` | `BOOLEAN` | YES | 4,424 | 100.00% |
| 28 | `is_billion_dollar_drug` | `BOOLEAN` | YES | 4,424 | 100.00% |
| 29 | `is_high_inflation_flag` | `BOOLEAN` | YES | 4,424 | 100.00% |
| 30 | `ira_negotiation_candidate_tier` | `VARCHAR` | YES | 4,424 | 100.00% |

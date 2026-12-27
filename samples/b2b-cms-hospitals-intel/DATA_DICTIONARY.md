# Data Dictionary — US CMS Hospital Quality, HRRP Readmission & HACRP Penalty Distress DB

- **Slug**: `b2b-cms-hospitals-intel`
- **Vertical**: Healthcare, Pharma & Biotech
- **Primary Official Source**: Centers for Medicare & Medicaid Services (CMS Care Compare)
- **Total Verified Records (Base Tables)**: 31,505
- **Base Tables**: 6 (Views: 0)
- **Primary Analytical Table**: `hospitals_master` (5,435 rows)
- **Date Coverage**: 06/30/2024
- **Verification Gate**: 34/34 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `hacrp_scores` | BASE TABLE | 3,055 | 27 |
| `hospitals_master` | BASE TABLE | 5,435 | 46 |
| `hrrp_measures` | BASE TABLE | 18,330 | 16 |
| `mspb_efficiency` | BASE TABLE | 4,623 | 15 |
| `ownership_benchmarks` | BASE TABLE | 6 | 22 |
| `state_benchmarks` | BASE TABLE | 56 | 22 |

## `hacrp_scores` (3,055 rows, 27 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `facility_id` | `VARCHAR` | YES | 3,055 | 100.00% |
| 2 | `facility_name` | `VARCHAR` | YES | 3,055 | 100.00% |
| 3 | `state` | `VARCHAR` | YES | 3,055 | 100.00% |
| 4 | `fiscal_year` | `BIGINT` | YES | 3,055 | 100.00% |
| 5 | `psi_90_composite_value` | `DOUBLE` | YES | 2,809 | 91.95% |
| 6 | `psi_90_w_z_score` | `DOUBLE` | YES | 2,809 | 91.95% |
| 7 | `clabsi_sir` | `DOUBLE` | YES | 2,182 | 71.42% |
| 8 | `clabsi_w_z_score` | `DOUBLE` | YES | 2,189 | 71.65% |
| 9 | `cauti_sir` | `DOUBLE` | YES | 2,355 | 77.09% |
| 10 | `cauti_w_z_score` | `DOUBLE` | YES | 2,362 | 77.32% |
| 11 | `ssi_sir` | `DOUBLE` | YES | 2,270 | 74.30% |
| 12 | `ssi_w_z_score` | `DOUBLE` | YES | 2,319 | 75.91% |
| 13 | `cdi_sir` | `DOUBLE` | YES | 2,767 | 90.57% |
| 14 | `cdi_w_z_score` | `DOUBLE` | YES | 2,795 | 91.49% |
| 15 | `mrsa_sir` | `DOUBLE` | YES | 2,068 | 67.69% |
| 16 | `mrsa_w_z_score` | `DOUBLE` | YES | 2,096 | 68.61% |
| 17 | `total_hac_score` | `DOUBLE` | YES | 2,929 | 95.88% |
| 18 | `total_hac_score_footnote` | `VARCHAR` | YES | 3,055 | 100.00% |
| 19 | `payment_reduction_raw` | `VARCHAR` | YES | 3,055 | 100.00% |
| 20 | `payment_reduction_bool` | `BOOLEAN` | YES | 3,012 | 98.59% |
| 21 | `hacrp_evaluated` | `BOOLEAN` | YES | 3,055 | 100.00% |
| 22 | `payment_reduction_footnote` | `VARCHAR` | YES | 3,055 | 100.00% |
| 23 | `psi_90_start_date` | `VARCHAR` | YES | 3,055 | 100.00% |
| 24 | `psi_90_end_date` | `VARCHAR` | YES | 3,055 | 100.00% |
| 25 | `hai_start_date` | `VARCHAR` | YES | 3,055 | 100.00% |
| 26 | `hai_end_date` | `VARCHAR` | YES | 3,055 | 100.00% |
| 27 | `in_hospitals_master` | `BOOLEAN` | YES | 3,055 | 100.00% |

## `hospitals_master` (5,435 rows, 46 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `facility_id` | `VARCHAR` | YES | 5,435 | 100.00% |
| 2 | `facility_name` | `VARCHAR` | YES | 5,435 | 100.00% |
| 3 | `address` | `VARCHAR` | YES | 5,435 | 100.00% |
| 4 | `city` | `VARCHAR` | YES | 5,435 | 100.00% |
| 5 | `state` | `VARCHAR` | YES | 5,435 | 100.00% |
| 6 | `zip_code` | `VARCHAR` | YES | 5,435 | 100.00% |
| 7 | `county_name` | `VARCHAR` | YES | 5,435 | 100.00% |
| 8 | `phone_number` | `VARCHAR` | YES | 5,435 | 100.00% |
| 9 | `hospital_type` | `VARCHAR` | YES | 5,435 | 100.00% |
| 10 | `ownership_raw` | `VARCHAR` | YES | 5,435 | 100.00% |
| 11 | `ownership_group` | `VARCHAR` | YES | 5,435 | 100.00% |
| 12 | `emergency_services` | `BOOLEAN` | YES | 5,435 | 100.00% |
| 13 | `birthing_friendly` | `BOOLEAN` | YES | 5,435 | 100.00% |
| 14 | `star_rating` | `BIGINT` | YES | 3,166 | 58.25% |
| 15 | `has_star_rating` | `BOOLEAN` | YES | 5,435 | 100.00% |
| 16 | `mort_measures_total` | `BIGINT` | YES | 4,082 | 75.11% |
| 17 | `mort_measures_better` | `BIGINT` | YES | 4,082 | 75.11% |
| 18 | `mort_measures_no_different` | `BIGINT` | YES | 4,082 | 75.11% |
| 19 | `mort_measures_worse` | `BIGINT` | YES | 4,082 | 75.11% |
| 20 | `safety_measures_total` | `BIGINT` | YES | 3,334 | 61.34% |
| 21 | `safety_measures_better` | `BIGINT` | YES | 3,334 | 61.34% |
| 22 | `safety_measures_no_different` | `BIGINT` | YES | 3,334 | 61.34% |
| 23 | `safety_measures_worse` | `BIGINT` | YES | 3,334 | 61.34% |
| 24 | `readm_measures_total` | `BIGINT` | YES | 4,249 | 78.18% |
| 25 | `readm_measures_better` | `BIGINT` | YES | 4,249 | 78.18% |
| 26 | `readm_measures_no_different` | `BIGINT` | YES | 4,249 | 78.18% |
| 27 | `readm_measures_worse` | `BIGINT` | YES | 4,249 | 78.18% |
| 28 | `pt_exp_measures_total` | `BIGINT` | YES | 3,452 | 63.51% |
| 29 | `te_measures_total` | `BIGINT` | YES | 4,480 | 82.43% |
| 30 | `hrrp_in_program` | `BOOLEAN` | YES | 5,435 | 100.00% |
| 31 | `hrrp_measures_evaluated` | `BIGINT` | YES | 5,435 | 100.00% |
| 32 | `hrrp_penalized_conditions` | `BIGINT` | YES | 5,435 | 100.00% |
| 33 | `hrrp_has_penalty` | `BOOLEAN` | YES | 5,435 | 100.00% |
| 34 | `hrrp_max_err` | `DOUBLE` | YES | 2,804 | 51.59% |
| 35 | `hrrp_avg_err` | `DOUBLE` | YES | 2,804 | 51.59% |
| 36 | `hrrp_penalized_condition_list` | `VARCHAR` | YES | 5,435 | 100.00% |
| 37 | `hacrp_in_program` | `BOOLEAN` | YES | 5,435 | 100.00% |
| 38 | `hacrp_total_score` | `DOUBLE` | YES | 2,904 | 53.43% |
| 39 | `hacrp_payment_reduction` | `BOOLEAN` | YES | 5,435 | 100.00% |
| 40 | `hacrp_evaluated` | `BOOLEAN` | YES | 5,435 | 100.00% |
| 41 | `mspb_score` | `DOUBLE` | YES | 2,856 | 52.55% |
| 42 | `mspb_above_median` | `BOOLEAN` | YES | 5,435 | 100.00% |
| 43 | `is_low_star` | `BOOLEAN` | YES | 5,435 | 100.00% |
| 44 | `is_dual_penalized` | `BOOLEAN` | YES | 5,435 | 100.00% |
| 45 | `distress_flag_count` | `BIGINT` | YES | 5,435 | 100.00% |
| 46 | `is_high_distress_target` | `BOOLEAN` | YES | 5,435 | 100.00% |

## `hrrp_measures` (18,330 rows, 16 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `facility_id` | `VARCHAR` | YES | 18,330 | 100.00% |
| 2 | `facility_name` | `VARCHAR` | YES | 18,330 | 100.00% |
| 3 | `state` | `VARCHAR` | YES | 18,330 | 100.00% |
| 4 | `measure_name` | `VARCHAR` | YES | 18,330 | 100.00% |
| 5 | `condition_code` | `VARCHAR` | YES | 18,330 | 100.00% |
| 6 | `number_of_discharges` | `BIGINT` | YES | 8,242 | 44.96% |
| 7 | `footnote` | `VARCHAR` | YES | 18,330 | 100.00% |
| 8 | `excess_readmission_ratio` | `DOUBLE` | YES | 11,720 | 63.94% |
| 9 | `predicted_readmission_rate` | `DOUBLE` | YES | 11,720 | 63.94% |
| 10 | `expected_readmission_rate` | `DOUBLE` | YES | 11,720 | 63.94% |
| 11 | `number_of_readmissions` | `BIGINT` | YES | 8,037 | 43.85% |
| 12 | `readmissions_raw` | `VARCHAR` | YES | 18,330 | 100.00% |
| 13 | `start_date` | `VARCHAR` | YES | 18,330 | 100.00% |
| 14 | `end_date` | `VARCHAR` | YES | 18,330 | 100.00% |
| 15 | `is_excess_above_1` | `BOOLEAN` | YES | 18,330 | 100.00% |
| 16 | `in_hospitals_master` | `BOOLEAN` | YES | 18,330 | 100.00% |

## `mspb_efficiency` (4,623 rows, 15 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `facility_id` | `VARCHAR` | YES | 4,623 | 100.00% |
| 2 | `facility_name` | `VARCHAR` | YES | 4,623 | 100.00% |
| 3 | `address` | `VARCHAR` | YES | 4,623 | 100.00% |
| 4 | `city` | `VARCHAR` | YES | 4,623 | 100.00% |
| 5 | `state` | `VARCHAR` | YES | 4,623 | 100.00% |
| 6 | `zip_code` | `VARCHAR` | YES | 4,623 | 100.00% |
| 7 | `county_name` | `VARCHAR` | YES | 4,623 | 100.00% |
| 8 | `measure_id` | `VARCHAR` | YES | 4,623 | 100.00% |
| 9 | `measure_name` | `VARCHAR` | YES | 4,623 | 100.00% |
| 10 | `mspb_score` | `DOUBLE` | YES | 2,856 | 61.78% |
| 11 | `mspb_above_median` | `BOOLEAN` | YES | 4,623 | 100.00% |
| 12 | `footnote` | `VARCHAR` | YES | 4,623 | 100.00% |
| 13 | `start_date` | `VARCHAR` | YES | 4,623 | 100.00% |
| 14 | `end_date` | `VARCHAR` | YES | 4,623 | 100.00% |
| 15 | `in_hospitals_master` | `BOOLEAN` | YES | 4,623 | 100.00% |

## `ownership_benchmarks` (6 rows, 22 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `ownership_group` | `VARCHAR` | YES | 6 | 100.00% |
| 2 | `total_hospitals` | `BIGINT` | YES | 6 | 100.00% |
| 3 | `rated_hospitals` | `BIGINT` | YES | 6 | 100.00% |
| 4 | `avg_star_rating` | `DOUBLE` | YES | 6 | 100.00% |
| 5 | `low_star_count` | `BIGINT` | YES | 6 | 100.00% |
| 6 | `pct_low_star` | `DOUBLE` | YES | 6 | 100.00% |
| 7 | `high_star_count` | `BIGINT` | YES | 6 | 100.00% |
| 8 | `pct_high_star` | `DOUBLE` | YES | 6 | 100.00% |
| 9 | `hrrp_evaluated_hospitals` | `BIGINT` | YES | 6 | 100.00% |
| 10 | `hrrp_penalized_count` | `BIGINT` | YES | 6 | 100.00% |
| 11 | `hrrp_penalized_pct_of_total` | `DOUBLE` | YES | 6 | 100.00% |
| 12 | `hrrp_penalized_pct_of_evaluated` | `DOUBLE` | YES | 5 | 83.33% |
| 13 | `hacrp_evaluated_hospitals` | `BIGINT` | YES | 6 | 100.00% |
| 14 | `hacrp_cut_count` | `BIGINT` | YES | 6 | 100.00% |
| 15 | `hacrp_cut_pct_of_total` | `DOUBLE` | YES | 6 | 100.00% |
| 16 | `hacrp_cut_pct_of_evaluated` | `DOUBLE` | YES | 5 | 83.33% |
| 17 | `dual_penalized_count` | `BIGINT` | YES | 6 | 100.00% |
| 18 | `mspb_evaluated_hospitals` | `BIGINT` | YES | 6 | 100.00% |
| 19 | `avg_mspb_score` | `DOUBLE` | YES | 5 | 83.33% |
| 20 | `mspb_above_median_count` | `BIGINT` | YES | 6 | 100.00% |
| 21 | `high_distress_count` | `BIGINT` | YES | 6 | 100.00% |
| 22 | `four_flag_distress_count` | `BIGINT` | YES | 6 | 100.00% |

## `state_benchmarks` (56 rows, 22 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `state` | `VARCHAR` | YES | 56 | 100.00% |
| 2 | `total_hospitals` | `BIGINT` | YES | 56 | 100.00% |
| 3 | `rated_hospitals` | `BIGINT` | YES | 56 | 100.00% |
| 4 | `avg_star_rating` | `DOUBLE` | YES | 54 | 96.43% |
| 5 | `low_star_count` | `BIGINT` | YES | 56 | 100.00% |
| 6 | `pct_low_star` | `DOUBLE` | YES | 54 | 96.43% |
| 7 | `high_star_count` | `BIGINT` | YES | 56 | 100.00% |
| 8 | `pct_high_star` | `DOUBLE` | YES | 54 | 96.43% |
| 9 | `hrrp_evaluated_hospitals` | `BIGINT` | YES | 56 | 100.00% |
| 10 | `hrrp_penalized_count` | `BIGINT` | YES | 56 | 100.00% |
| 11 | `hrrp_penalized_pct_of_total` | `DOUBLE` | YES | 56 | 100.00% |
| 12 | `hrrp_penalized_pct_of_evaluated` | `DOUBLE` | YES | 51 | 91.07% |
| 13 | `hacrp_evaluated_hospitals` | `BIGINT` | YES | 56 | 100.00% |
| 14 | `hacrp_cut_count` | `BIGINT` | YES | 56 | 100.00% |
| 15 | `hacrp_cut_pct_of_total` | `DOUBLE` | YES | 56 | 100.00% |
| 16 | `hacrp_cut_pct_of_evaluated` | `DOUBLE` | YES | 50 | 89.29% |
| 17 | `dual_penalized_count` | `BIGINT` | YES | 56 | 100.00% |
| 18 | `mspb_evaluated_hospitals` | `BIGINT` | YES | 56 | 100.00% |
| 19 | `avg_mspb_score` | `DOUBLE` | YES | 50 | 89.29% |
| 20 | `mspb_above_median_count` | `BIGINT` | YES | 56 | 100.00% |
| 21 | `high_distress_count` | `BIGINT` | YES | 56 | 100.00% |
| 22 | `four_flag_distress_count` | `BIGINT` | YES | 56 | 100.00% |

# Data Dictionary — US NSF SBIR/STTR Deep-Tech Commercial Startup Grants Intelligence DB

- **Slug**: `b2b-nsf-sbir-intel`
- **Vertical**: Federal GovCon & Deep-Tech Capital
- **Primary Official Source**: National Science Foundation (NSF Award Search API)
- **Total Verified Records (Base Tables)**: 5,075
- **Base Tables**: 6 (Views: 0)
- **Primary Analytical Table**: `sbir_awards` (2,772 rows)
- **Date Coverage**: 2020-01-01 to 2026-12-15
- **Verification Gate**: 31/31 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `company_profiles` | BASE TABLE | 2,203 | 14 |
| `excluded_non_commercial_awards` | BASE TABLE | 34 | 9 |
| `phase_benchmarks` | BASE TABLE | 6 | 8 |
| `sbir_awards` | BASE TABLE | 2,772 | 25 |
| `state_hub_benchmarks` | BASE TABLE | 53 | 10 |
| `vertical_benchmarks` | BASE TABLE | 7 | 23 |

## `company_profiles` (2,203 rows, 14 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `company_norm` | `VARCHAR` | YES | 2,203 | 100.00% |
| 2 | `uei_number` | `VARCHAR` | YES | 2,201 | 99.91% |
| 3 | `hq_city` | `VARCHAR` | YES | 2,203 | 100.00% |
| 4 | `hq_state` | `VARCHAR` | YES | 2,203 | 100.00% |
| 5 | `award_count` | `BIGINT` | YES | 2,203 | 100.00% |
| 6 | `phase1_count` | `BIGINT` | YES | 2,203 | 100.00% |
| 7 | `phase2_count` | `BIGINT` | YES | 2,203 | 100.00% |
| 8 | `has_phase2_graduation` | `BOOLEAN` | YES | 2,203 | 100.00% |
| 9 | `total_obligated_usd` | `BIGINT` | YES | 2,203 | 100.00% |
| 10 | `max_single_award_usd` | `BIGINT` | YES | 2,203 | 100.00% |
| 11 | `first_year` | `BIGINT` | YES | 2,203 | 100.00% |
| 12 | `latest_year` | `BIGINT` | YES | 2,203 | 100.00% |
| 13 | `verticals_list` | `VARCHAR` | YES | 2,203 | 100.00% |
| 14 | `is_multi_grant_winner` | `BOOLEAN` | YES | 2,203 | 100.00% |

## `excluded_non_commercial_awards` (34 rows, 9 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `award_id` | `VARCHAR` | YES | 34 | 100.00% |
| 2 | `start_date_iso` | `VARCHAR` | YES | 34 | 100.00% |
| 3 | `awardee_name_raw` | `VARCHAR` | YES | 34 | 100.00% |
| 4 | `uei_number` | `VARCHAR` | YES | 30 | 88.24% |
| 5 | `state` | `VARCHAR` | YES | 34 | 100.00% |
| 6 | `funds_obligated_usd` | `BIGINT` | YES | 34 | 100.00% |
| 7 | `fund_program_name` | `VARCHAR` | YES | 34 | 100.00% |
| 8 | `title` | `VARCHAR` | YES | 34 | 100.00% |
| 9 | `exclusion_reason` | `VARCHAR` | YES | 34 | 100.00% |

## `phase_benchmarks` (6 rows, 8 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `program_type` | `VARCHAR` | YES | 6 | 100.00% |
| 2 | `phase` | `VARCHAR` | YES | 6 | 100.00% |
| 3 | `award_count` | `BIGINT` | YES | 6 | 100.00% |
| 4 | `unique_companies` | `BIGINT` | YES | 6 | 100.00% |
| 5 | `total_obligated_usd` | `BIGINT` | YES | 6 | 100.00% |
| 6 | `median_award_usd` | `DOUBLE` | YES | 6 | 100.00% |
| 7 | `mean_award_usd` | `DOUBLE` | YES | 6 | 100.00% |
| 8 | `max_award_usd` | `BIGINT` | YES | 6 | 100.00% |

## `sbir_awards` (2,772 rows, 25 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `award_id` | `VARCHAR` | YES | 2,772 | 100.00% |
| 2 | `start_year` | `BIGINT` | YES | 2,772 | 100.00% |
| 3 | `start_date_iso` | `VARCHAR` | YES | 2,772 | 100.00% |
| 4 | `exp_date_iso` | `VARCHAR` | YES | 2,772 | 100.00% |
| 5 | `award_date_iso` | `VARCHAR` | YES | 2,772 | 100.00% |
| 6 | `program_type` | `VARCHAR` | YES | 2,772 | 100.00% |
| 7 | `phase` | `VARCHAR` | YES | 2,772 | 100.00% |
| 8 | `funds_obligated_usd` | `BIGINT` | YES | 2,772 | 100.00% |
| 9 | `estimated_total_usd` | `BIGINT` | YES | 2,772 | 100.00% |
| 10 | `awardee_name_raw` | `VARCHAR` | YES | 2,772 | 100.00% |
| 11 | `uei_number` | `VARCHAR` | YES | 2,770 | 99.93% |
| 12 | `company_norm` | `VARCHAR` | YES | 2,772 | 100.00% |
| 13 | `city` | `VARCHAR` | YES | 2,772 | 100.00% |
| 14 | `state` | `VARCHAR` | YES | 2,772 | 100.00% |
| 15 | `zip_code` | `VARCHAR` | YES | 2,772 | 100.00% |
| 16 | `pi_name` | `VARCHAR` | YES | 2,772 | 100.00% |
| 17 | `title` | `VARCHAR` | YES | 2,772 | 100.00% |
| 18 | `fund_program_name` | `VARCHAR` | YES | 2,772 | 100.00% |
| 19 | `is_ai_ml` | `BOOLEAN` | YES | 2,772 | 100.00% |
| 20 | `is_semiconductor_photonics` | `BOOLEAN` | YES | 2,772 | 100.00% |
| 21 | `is_robotics_autonomy` | `BOOLEAN` | YES | 2,772 | 100.00% |
| 22 | `is_quantum` | `BOOLEAN` | YES | 2,772 | 100.00% |
| 23 | `is_cleantech_energy_materials` | `BOOLEAN` | YES | 2,772 | 100.00% |
| 24 | `is_cyber_cloud_software` | `BOOLEAN` | YES | 2,772 | 100.00% |
| 25 | `is_bio_medtech` | `BOOLEAN` | YES | 2,772 | 100.00% |

## `state_hub_benchmarks` (53 rows, 10 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `state` | `VARCHAR` | YES | 53 | 100.00% |
| 2 | `award_count` | `BIGINT` | YES | 53 | 100.00% |
| 3 | `unique_companies` | `BIGINT` | YES | 53 | 100.00% |
| 4 | `total_obligated_usd` | `BIGINT` | YES | 53 | 100.00% |
| 5 | `phase1_awards` | `BIGINT` | YES | 53 | 100.00% |
| 6 | `phase2_awards` | `BIGINT` | YES | 53 | 100.00% |
| 7 | `graduated_companies` | `BIGINT` | YES | 53 | 100.00% |
| 8 | `phase1_cohort_companies` | `BIGINT` | YES | 53 | 100.00% |
| 9 | `phase2_graduation_rate_pct` | `DOUBLE` | YES | 53 | 100.00% |
| 10 | `top_city` | `VARCHAR` | YES | 53 | 100.00% |

## `vertical_benchmarks` (7 rows, 23 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `vertical_key` | `VARCHAR` | YES | 7 | 100.00% |
| 2 | `vertical_name` | `VARCHAR` | YES | 7 | 100.00% |
| 3 | `award_count` | `BIGINT` | YES | 7 | 100.00% |
| 4 | `unique_companies` | `BIGINT` | YES | 7 | 100.00% |
| 5 | `total_obligated_usd` | `BIGINT` | YES | 7 | 100.00% |
| 6 | `phase1_count` | `BIGINT` | YES | 7 | 100.00% |
| 7 | `phase2_count` | `BIGINT` | YES | 7 | 100.00% |
| 8 | `other_phase_count` | `BIGINT` | YES | 7 | 100.00% |
| 9 | `usd_2020` | `BIGINT` | YES | 7 | 100.00% |
| 10 | `usd_2021` | `BIGINT` | YES | 7 | 100.00% |
| 11 | `usd_2022` | `BIGINT` | YES | 7 | 100.00% |
| 12 | `usd_2023` | `BIGINT` | YES | 7 | 100.00% |
| 13 | `usd_2024` | `BIGINT` | YES | 7 | 100.00% |
| 14 | `usd_2025` | `BIGINT` | YES | 7 | 100.00% |
| 15 | `usd_2026_ytd` | `BIGINT` | YES | 7 | 100.00% |
| 16 | `awards_2020` | `BIGINT` | YES | 7 | 100.00% |
| 17 | `awards_2021` | `BIGINT` | YES | 7 | 100.00% |
| 18 | `awards_2022` | `BIGINT` | YES | 7 | 100.00% |
| 19 | `awards_2023` | `BIGINT` | YES | 7 | 100.00% |
| 20 | `awards_2024` | `BIGINT` | YES | 7 | 100.00% |
| 21 | `awards_2025` | `BIGINT` | YES | 7 | 100.00% |
| 22 | `awards_2026_ytd` | `BIGINT` | YES | 7 | 100.00% |
| 23 | `yoy_2024_2025_pct` | `DOUBLE` | YES | 7 | 100.00% |

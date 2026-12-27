# Data Dictionary — US NTSB Aviation Accidents, Incidents & OEM Safety Intelligence DB

- **Slug**: `b2b-ntsb-aviation-intel`
- **Vertical**: Aviation, Auto, Consumer & Workplace Safety
- **Primary Official Source**: National Transportation Safety Board (NTSB Carol / avall.mdb)
- **Total Verified Records (Base Tables)**: 206,275
- **Base Tables**: 8 (Views: 0)
- **Primary Analytical Table**: `events` (31,551 rows)
- **Date Coverage**: 2008-01-01 to 2026-11-30
- **Verification Gate**: 16/16 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `aircraft` | BASE TABLE | 32,111 | 22 |
| `annual_aviation_trends` | BASE TABLE | 19 | 7 |
| `engines` | BASE TABLE | 28,910 | 11 |
| `events` | BASE TABLE | 31,551 | 22 |
| `findings` | BASE TABLE | 73,631 | 7 |
| `narratives` | BASE TABLE | 28,760 | 5 |
| `oem_safety_profiles` | BASE TABLE | 4,052 | 11 |
| `probable_cause_summary` | BASE TABLE | 7,241 | 5 |

## `aircraft` (32,111 rows, 22 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `ev_id` | `VARCHAR` | YES | 32,111 | 100.00% |
| 2 | `aircraft_key` | `BIGINT` | YES | 32,111 | 100.00% |
| 3 | `ntsb_no` | `VARCHAR` | YES | 32,111 | 100.00% |
| 4 | `regis_no` | `VARCHAR` | YES | 32,067 | 99.86% |
| 5 | `acft_make` | `VARCHAR` | YES | 32,069 | 99.87% |
| 6 | `make_normalized` | `VARCHAR` | YES | 32,111 | 100.00% |
| 7 | `acft_model` | `VARCHAR` | YES | 32,058 | 99.83% |
| 8 | `acft_series` | `VARCHAR` | YES | 11,723 | 36.51% |
| 9 | `acft_year` | `BIGINT` | YES | 17,230 | 53.66% |
| 10 | `acft_category` | `VARCHAR` | YES | 31,678 | 98.65% |
| 11 | `far_part` | `VARCHAR` | YES | 31,389 | 97.75% |
| 12 | `damage` | `VARCHAR` | YES | 29,872 | 93.03% |
| 13 | `homebuilt` | `VARCHAR` | YES | 32,111 | 100.00% |
| 14 | `unmanned` | `BOOLEAN` | YES | 32,111 | 100.00% |
| 15 | `num_eng` | `BIGINT` | YES | 27,400 | 85.33% |
| 16 | `total_seats` | `BIGINT` | YES | 25,168 | 78.38% |
| 17 | `afm_hrs` | `DOUBLE` | YES | 20,614 | 64.20% |
| 18 | `oper_name` | `VARCHAR` | YES | 16,168 | 50.35% |
| 19 | `type_fly` | `VARCHAR` | YES | 25,597 | 79.71% |
| 20 | `acft_fire` | `VARCHAR` | YES | 31,822 | 99.10% |
| 21 | `acft_expl` | `VARCHAR` | YES | 30,997 | 96.53% |
| 22 | `air_medical` | `VARCHAR` | YES | 28,116 | 87.56% |

## `annual_aviation_trends` (19 rows, 7 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `ev_year` | `BIGINT` | YES | 19 | 100.00% |
| 2 | `total_events` | `BIGINT` | YES | 19 | 100.00% |
| 3 | `accidents` | `HUGEINT` | YES | 19 | 100.00% |
| 4 | `incidents` | `HUGEINT` | YES | 19 | 100.00% |
| 5 | `fatal_events` | `HUGEINT` | YES | 19 | 100.00% |
| 6 | `total_fatalities` | `HUGEINT` | YES | 19 | 100.00% |
| 7 | `imc_weather_events` | `HUGEINT` | YES | 19 | 100.00% |

## `engines` (28,910 rows, 11 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `ev_id` | `VARCHAR` | YES | 28,910 | 100.00% |
| 2 | `aircraft_key` | `BIGINT` | YES | 28,910 | 100.00% |
| 3 | `eng_no` | `BIGINT` | YES | 28,910 | 100.00% |
| 4 | `eng_type` | `VARCHAR` | YES | 28,647 | 99.09% |
| 5 | `eng_mfgr` | `VARCHAR` | YES | 28,549 | 98.75% |
| 6 | `eng_model` | `VARCHAR` | YES | 28,273 | 97.80% |
| 7 | `hp_or_lbs` | `VARCHAR` | YES | 25,458 | 88.06% |
| 8 | `power_units` | `DOUBLE` | YES | 25,731 | 89.00% |
| 9 | `eng_time_total` | `DOUBLE` | YES | 28,910 | 100.00% |
| 10 | `eng_time_overhaul` | `DOUBLE` | YES | 28,910 | 100.00% |
| 11 | `carb_fuel_injection` | `VARCHAR` | YES | 21,360 | 73.88% |

## `events` (31,551 rows, 22 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `ev_id` | `VARCHAR` | YES | 31,551 | 100.00% |
| 2 | `ntsb_no` | `VARCHAR` | YES | 31,551 | 100.00% |
| 3 | `ev_type` | `VARCHAR` | YES | 31,551 | 100.00% |
| 4 | `ev_date` | `DATE` | YES | 31,551 | 100.00% |
| 5 | `ev_year` | `BIGINT` | YES | 31,551 | 100.00% |
| 6 | `ev_month` | `BIGINT` | YES | 31,551 | 100.00% |
| 7 | `ev_city` | `VARCHAR` | YES | 31,538 | 99.96% |
| 8 | `ev_state` | `VARCHAR` | YES | 26,826 | 85.02% |
| 9 | `ev_country` | `VARCHAR` | YES | 31,547 | 99.99% |
| 10 | `apt_name` | `VARCHAR` | YES | 19,437 | 61.61% |
| 11 | `dec_latitude` | `DOUBLE` | YES | 28,095 | 89.05% |
| 12 | `dec_longitude` | `DOUBLE` | YES | 28,096 | 89.05% |
| 13 | `wx_cond_basic` | `VARCHAR` | YES | 26,124 | 82.80% |
| 14 | `light_cond` | `VARCHAR` | YES | 25,791 | 81.74% |
| 15 | `ev_highest_injury` | `VARCHAR` | YES | 31,551 | 100.00% |
| 16 | `inj_tot_f` | `BIGINT` | YES | 31,551 | 100.00% |
| 17 | `inj_tot_s` | `BIGINT` | YES | 31,551 | 100.00% |
| 18 | `inj_tot_m` | `BIGINT` | YES | 31,551 | 100.00% |
| 19 | `inj_tot_n` | `BIGINT` | YES | 31,551 | 100.00% |
| 20 | `mid_air` | `VARCHAR` | YES | 487 | 1.54% |
| 21 | `on_ground_collision` | `VARCHAR` | YES | 487 | 1.54% |
| 22 | `invest_agy` | `VARCHAR` | YES | 31,327 | 99.29% |

## `findings` (73,631 rows, 7 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `ev_id` | `VARCHAR` | YES | 73,631 | 100.00% |
| 2 | `aircraft_key` | `BIGINT` | YES | 73,631 | 100.00% |
| 3 | `finding_no` | `BIGINT` | YES | 73,631 | 100.00% |
| 4 | `finding_code` | `VARCHAR` | YES | 73,631 | 100.00% |
| 5 | `finding_description` | `VARCHAR` | YES | 73,629 | 100.00% |
| 6 | `cause_factor` | `VARCHAR` | YES | 43,520 | 59.11% |
| 7 | `cm_in_pc` | `"NULL"` | YES | 0 | 0.00% |

## `narratives` (28,760 rows, 5 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `ev_id` | `VARCHAR` | YES | 28,760 | 100.00% |
| 2 | `aircraft_key` | `BIGINT` | YES | 28,760 | 100.00% |
| 3 | `narr_cause` | `VARCHAR` | YES | 25,209 | 87.65% |
| 4 | `narr_accp` | `VARCHAR` | YES | 24,495 | 85.17% |
| 5 | `narr_accf` | `VARCHAR` | YES | 25,226 | 87.71% |

## `oem_safety_profiles` (4,052 rows, 11 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `make_normalized` | `VARCHAR` | YES | 4,052 | 100.00% |
| 2 | `aircraft_events` | `BIGINT` | YES | 4,052 | 100.00% |
| 3 | `unique_events` | `BIGINT` | YES | 4,052 | 100.00% |
| 4 | `fatal_events` | `HUGEINT` | YES | 4,052 | 100.00% |
| 5 | `total_fatalities` | `HUGEINT` | YES | 4,052 | 100.00% |
| 6 | `destroyed_hulls` | `HUGEINT` | YES | 4,052 | 100.00% |
| 7 | `substantial_damage` | `HUGEINT` | YES | 4,052 | 100.00% |
| 8 | `fatal_rate_pct` | `DOUBLE` | YES | 4,052 | 100.00% |
| 9 | `median_airframe_hrs` | `DOUBLE` | YES | 3,073 | 75.84% |
| 10 | `first_event_date` | `DATE` | YES | 4,052 | 100.00% |
| 11 | `latest_event_date` | `DATE` | YES | 4,052 | 100.00% |

## `probable_cause_summary` (7,241 rows, 5 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `finding_description` | `VARCHAR` | YES | 7,241 | 100.00% |
| 2 | `finding_count` | `BIGINT` | YES | 7,241 | 100.00% |
| 3 | `unique_events` | `BIGINT` | YES | 7,241 | 100.00% |
| 4 | `probable_cause_count` | `HUGEINT` | YES | 7,241 | 100.00% |
| 5 | `fatal_finding_links` | `HUGEINT` | YES | 7,241 | 100.00% |

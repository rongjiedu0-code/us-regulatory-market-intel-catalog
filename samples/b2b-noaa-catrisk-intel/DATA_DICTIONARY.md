# Data Dictionary — US NOAA Storm Events County-Level Catastrophe & P&C Insurance Loss DB

- **Slug**: `b2b-noaa-catrisk-intel`
- **Vertical**: Climate, Catastrophe & P&C Insurance Risk
- **Primary Official Source**: NOAA National Centers for Environmental Information (NCEI Storm Events)
- **Total Verified Records (Base Tables)**: 549,845
- **Base Tables**: 5 (Views: 0)
- **Primary Analytical Table**: `storm_events` (474,608 rows)
- **Date Coverage**: 2020-01-01 00:00:00 to 2026-08-31 21:30:00
- **Verification Gate**: 33/33 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `county_risk_benchmarks` | BASE TABLE | 7,869 | 17 |
| `episodes_summary` | BASE TABLE | 67,290 | 16 |
| `peril_benchmarks` | BASE TABLE | 9 | 17 |
| `state_benchmarks` | BASE TABLE | 69 | 15 |
| `storm_events` | BASE TABLE | 474,608 | 34 |

## `county_risk_benchmarks` (7,869 rows, 17 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `state` | `VARCHAR` | YES | 7,869 | 100.00% |
| 2 | `cz_type` | `VARCHAR` | YES | 7,869 | 100.00% |
| 3 | `cz_fips` | `VARCHAR` | YES | 7,869 | 100.00% |
| 4 | `cz_name` | `VARCHAR` | YES | 7,869 | 100.00% |
| 5 | `county_key` | `VARCHAR` | YES | 7,869 | 100.00% |
| 6 | `total_events` | `BIGINT` | YES | 7,869 | 100.00% |
| 7 | `scs_events` | `BIGINT` | YES | 7,869 | 100.00% |
| 8 | `tornado_count` | `BIGINT` | YES | 7,869 | 100.00% |
| 9 | `ef3_plus_tornado_count` | `BIGINT` | YES | 7,869 | 100.00% |
| 10 | `giant_hail_2in_count` | `BIGINT` | YES | 7,869 | 100.00% |
| 11 | `property_damage_usd` | `DOUBLE` | YES | 7,869 | 100.00% |
| 12 | `crop_damage_usd` | `DOUBLE` | YES | 7,869 | 100.00% |
| 13 | `total_damage_usd` | `DOUBLE` | YES | 7,869 | 100.00% |
| 14 | `deaths_total` | `BIGINT` | YES | 7,869 | 100.00% |
| 15 | `injuries_total` | `BIGINT` | YES | 7,869 | 100.00% |
| 16 | `active_loss_years` | `BIGINT` | YES | 7,869 | 100.00% |
| 17 | `material_loss_1m_events` | `BIGINT` | YES | 7,869 | 100.00% |

## `episodes_summary` (67,290 rows, 16 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `episode_id` | `BIGINT` | YES | 67,290 | 100.00% |
| 2 | `year` | `BIGINT` | YES | 67,290 | 100.00% |
| 3 | `begin_date_iso` | `VARCHAR` | YES | 67,290 | 100.00% |
| 4 | `end_date_iso` | `VARCHAR` | YES | 67,290 | 100.00% |
| 5 | `primary_peril_group` | `VARCHAR` | YES | 67,290 | 100.00% |
| 6 | `states_list` | `VARCHAR` | YES | 67,290 | 100.00% |
| 7 | `states_count` | `BIGINT` | YES | 67,290 | 100.00% |
| 8 | `counties_count` | `BIGINT` | YES | 67,290 | 100.00% |
| 9 | `events_count` | `BIGINT` | YES | 67,290 | 100.00% |
| 10 | `property_damage_usd` | `DOUBLE` | YES | 67,290 | 100.00% |
| 11 | `crop_damage_usd` | `DOUBLE` | YES | 67,290 | 100.00% |
| 12 | `total_damage_usd` | `DOUBLE` | YES | 67,290 | 100.00% |
| 13 | `deaths_total` | `BIGINT` | YES | 67,290 | 100.00% |
| 14 | `injuries_total` | `BIGINT` | YES | 67,290 | 100.00% |
| 15 | `is_100m_outbreak` | `BOOLEAN` | YES | 67,290 | 100.00% |
| 16 | `is_1b_outbreak` | `BOOLEAN` | YES | 67,290 | 100.00% |

## `peril_benchmarks` (9 rows, 17 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `peril_group` | `VARCHAR` | YES | 9 | 100.00% |
| 2 | `total_events` | `BIGINT` | YES | 9 | 100.00% |
| 3 | `property_damage_usd` | `DOUBLE` | YES | 9 | 100.00% |
| 4 | `crop_damage_usd` | `DOUBLE` | YES | 9 | 100.00% |
| 5 | `total_damage_usd` | `DOUBLE` | YES | 9 | 100.00% |
| 6 | `share_of_total_us_losses_pct` | `DOUBLE` | YES | 9 | 100.00% |
| 7 | `deaths_total` | `BIGINT` | YES | 9 | 100.00% |
| 8 | `injuries_total` | `BIGINT` | YES | 9 | 100.00% |
| 9 | `mean_event_loss_usd` | `DOUBLE` | YES | 9 | 100.00% |
| 10 | `max_event_loss_usd` | `DOUBLE` | YES | 9 | 100.00% |
| 11 | `loss_2020_usd` | `DOUBLE` | YES | 9 | 100.00% |
| 12 | `loss_2021_usd` | `DOUBLE` | YES | 9 | 100.00% |
| 13 | `loss_2022_usd` | `DOUBLE` | YES | 9 | 100.00% |
| 14 | `loss_2023_usd` | `DOUBLE` | YES | 9 | 100.00% |
| 15 | `loss_2024_usd` | `DOUBLE` | YES | 9 | 100.00% |
| 16 | `loss_2025_usd` | `DOUBLE` | YES | 9 | 100.00% |
| 17 | `loss_2026_ytd_usd` | `DOUBLE` | YES | 9 | 100.00% |

## `state_benchmarks` (69 rows, 15 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `state` | `VARCHAR` | YES | 69 | 100.00% |
| 2 | `total_events` | `BIGINT` | YES | 69 | 100.00% |
| 3 | `property_damage_usd` | `DOUBLE` | YES | 69 | 100.00% |
| 4 | `crop_damage_usd` | `DOUBLE` | YES | 69 | 100.00% |
| 5 | `total_damage_usd` | `DOUBLE` | YES | 69 | 100.00% |
| 6 | `scs_damage_usd` | `DOUBLE` | YES | 69 | 100.00% |
| 7 | `flood_damage_usd` | `DOUBLE` | YES | 69 | 100.00% |
| 8 | `hurricane_damage_usd` | `DOUBLE` | YES | 69 | 100.00% |
| 9 | `wildfire_damage_usd` | `DOUBLE` | YES | 69 | 100.00% |
| 10 | `winter_damage_usd` | `DOUBLE` | YES | 69 | 100.00% |
| 11 | `heat_drought_damage_usd` | `DOUBLE` | YES | 69 | 100.00% |
| 12 | `deaths_total` | `BIGINT` | YES | 69 | 100.00% |
| 13 | `injuries_total` | `BIGINT` | YES | 69 | 100.00% |
| 14 | `episodes_100m_count` | `BIGINT` | YES | 69 | 100.00% |
| 15 | `material_loss_1m_events` | `BIGINT` | YES | 69 | 100.00% |

## `storm_events` (474,608 rows, 34 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `event_id` | `BIGINT` | YES | 474,608 | 100.00% |
| 2 | `episode_id` | `BIGINT` | YES | 474,608 | 100.00% |
| 3 | `year` | `BIGINT` | YES | 474,608 | 100.00% |
| 4 | `month_num` | `BIGINT` | YES | 474,608 | 100.00% |
| 5 | `begin_date_iso` | `VARCHAR` | YES | 474,608 | 100.00% |
| 6 | `end_date_iso` | `VARCHAR` | YES | 474,608 | 100.00% |
| 7 | `state` | `VARCHAR` | YES | 474,608 | 100.00% |
| 8 | `state_fips` | `VARCHAR` | YES | 474,608 | 100.00% |
| 9 | `cz_type` | `VARCHAR` | YES | 474,608 | 100.00% |
| 10 | `cz_fips` | `VARCHAR` | YES | 474,608 | 100.00% |
| 11 | `cz_name` | `VARCHAR` | YES | 474,608 | 100.00% |
| 12 | `county_key` | `VARCHAR` | YES | 474,608 | 100.00% |
| 13 | `event_type` | `VARCHAR` | YES | 474,608 | 100.00% |
| 14 | `peril_group` | `VARCHAR` | YES | 474,608 | 100.00% |
| 15 | `raw_damage_property` | `VARCHAR` | YES | 368,876 | 77.72% |
| 16 | `raw_damage_crops` | `VARCHAR` | YES | 367,433 | 77.42% |
| 17 | `has_property_damage_reported` | `BOOLEAN` | YES | 474,608 | 100.00% |
| 18 | `has_crop_damage_reported` | `BOOLEAN` | YES | 474,608 | 100.00% |
| 19 | `property_damage_usd` | `DOUBLE` | YES | 474,608 | 100.00% |
| 20 | `crop_damage_usd` | `DOUBLE` | YES | 474,608 | 100.00% |
| 21 | `total_damage_usd` | `DOUBLE` | YES | 474,608 | 100.00% |
| 22 | `deaths_direct` | `BIGINT` | YES | 474,608 | 100.00% |
| 23 | `deaths_indirect` | `BIGINT` | YES | 474,608 | 100.00% |
| 24 | `deaths_total` | `BIGINT` | YES | 474,608 | 100.00% |
| 25 | `injuries_direct` | `BIGINT` | YES | 474,608 | 100.00% |
| 26 | `injuries_indirect` | `BIGINT` | YES | 474,608 | 100.00% |
| 27 | `injuries_total` | `BIGINT` | YES | 474,608 | 100.00% |
| 28 | `magnitude` | `DOUBLE` | YES | 250,753 | 52.83% |
| 29 | `magnitude_type` | `VARCHAR` | YES | 192,005 | 40.46% |
| 30 | `tor_f_scale` | `VARCHAR` | YES | 10,880 | 2.29% |
| 31 | `begin_lat` | `DOUBLE` | YES | 283,249 | 59.68% |
| 32 | `begin_lon` | `DOUBLE` | YES | 283,249 | 59.68% |
| 33 | `has_material_loss_1m` | `BOOLEAN` | YES | 474,608 | 100.00% |
| 34 | `is_scs` | `BOOLEAN` | YES | 474,608 | 100.00% |

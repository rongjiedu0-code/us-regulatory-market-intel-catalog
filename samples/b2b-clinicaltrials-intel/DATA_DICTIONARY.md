# Data Dictionary — US ClinicalTrials.gov Industry Phase 2/3 Pipeline & Catalyst Intelligence DB

- **Slug**: `b2b-clinicaltrials-intel`
- **Vertical**: Healthcare, Pharma & Biotech
- **Primary Official Source**: NIH National Library of Medicine (ClinicalTrials.gov API v2)
- **Total Verified Records (Base Tables)**: 41,165
- **Base Tables**: 5 (Views: 0)
- **Primary Analytical Table**: `trials` (7,721 rows)
- **Date Coverage**: 2024-01 to 2026-12-31
- **Verification Gate**: 31/31 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `conditions` | BASE TABLE | 12,284 | 3 |
| `interventions` | BASE TABLE | 18,755 | 5 |
| `sponsors_summary` | BASE TABLE | 2,393 | 13 |
| `therapeutic_benchmarks` | BASE TABLE | 12 | 20 |
| `trials` | BASE TABLE | 7,721 | 45 |

## `conditions` (12,284 rows, 3 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `nct_id` | `VARCHAR` | YES | 12,284 | 100.00% |
| 2 | `condition_idx` | `BIGINT` | YES | 12,284 | 100.00% |
| 3 | `condition_name` | `VARCHAR` | YES | 12,284 | 100.00% |

## `interventions` (18,755 rows, 5 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `nct_id` | `VARCHAR` | YES | 18,755 | 100.00% |
| 2 | `intervention_idx` | `BIGINT` | YES | 18,755 | 100.00% |
| 3 | `intervention_type` | `VARCHAR` | YES | 18,755 | 100.00% |
| 4 | `intervention_name` | `VARCHAR` | YES | 18,755 | 100.00% |
| 5 | `is_placebo` | `BOOLEAN` | YES | 18,755 | 100.00% |

## `sponsors_summary` (2,393 rows, 13 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `lead_sponsor_normalized` | `VARCHAR` | YES | 2,393 | 100.00% |
| 2 | `trial_count` | `BIGINT` | YES | 2,393 | 100.00% |
| 3 | `phase3_count` | `BIGINT` | YES | 2,393 | 100.00% |
| 4 | `phase3_share_pct` | `DOUBLE` | YES | 2,393 | 100.00% |
| 5 | `total_enrollment` | `BIGINT` | YES | 2,393 | 100.00% |
| 6 | `avg_enrollment` | `DOUBLE` | YES | 2,393 | 100.00% |
| 7 | `oncology_count` | `BIGINT` | YES | 2,393 | 100.00% |
| 8 | `metabolic_count` | `BIGINT` | YES | 2,393 | 100.00% |
| 9 | `immunology_count` | `BIGINT` | YES | 2,393 | 100.00% |
| 10 | `terminated_withdrawn_count` | `BIGINT` | YES | 2,393 | 100.00% |
| 11 | `upcoming_2027_catalyst_count` | `BIGINT` | YES | 2,393 | 100.00% |
| 12 | `multiregional_count` | `BIGINT` | YES | 2,393 | 100.00% |
| 13 | `multiregional_share_pct` | `DOUBLE` | YES | 2,393 | 100.00% |

## `therapeutic_benchmarks` (12 rows, 20 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `therapeutic_area` | `VARCHAR` | YES | 12 | 100.00% |
| 2 | `trial_count` | `BIGINT` | YES | 12 | 100.00% |
| 3 | `phase3_count` | `BIGINT` | YES | 12 | 100.00% |
| 4 | `phase3_share_pct` | `DOUBLE` | YES | 12 | 100.00% |
| 5 | `median_enrollment` | `DOUBLE` | YES | 12 | 100.00% |
| 6 | `mean_enrollment` | `DOUBLE` | YES | 12 | 100.00% |
| 7 | `randomized_double_blind_share_pct` | `DOUBLE` | YES | 12 | 100.00% |
| 8 | `placebo_controlled_share_pct` | `DOUBLE` | YES | 12 | 100.00% |
| 9 | `termination_rate_pct` | `DOUBLE` | YES | 12 | 100.00% |
| 10 | `stopped_rate_pct` | `DOUBLE` | YES | 12 | 100.00% |
| 11 | `median_planned_duration_days` | `DOUBLE` | YES | 12 | 100.00% |
| 12 | `glp1_incretin_count` | `BIGINT` | YES | 12 | 100.00% |
| 13 | `adc_count` | `BIGINT` | YES | 12 | 100.00% |
| 14 | `bispecific_tce_count` | `BIGINT` | YES | 12 | 100.00% |
| 15 | `cell_gene_therapy_count` | `BIGINT` | YES | 12 | 100.00% |
| 16 | `rna_oligo_count` | `BIGINT` | YES | 12 | 100.00% |
| 17 | `mab_count` | `BIGINT` | YES | 12 | 100.00% |
| 18 | `us_share_pct` | `DOUBLE` | YES | 12 | 100.00% |
| 19 | `china_share_pct` | `DOUBLE` | YES | 12 | 100.00% |
| 20 | `multiregional_share_pct` | `DOUBLE` | YES | 12 | 100.00% |

## `trials` (7,721 rows, 45 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `nct_id` | `VARCHAR` | YES | 7,721 | 100.00% |
| 2 | `brief_title` | `VARCHAR` | YES | 7,721 | 100.00% |
| 3 | `official_title` | `VARCHAR` | YES | 7,721 | 100.00% |
| 4 | `acronym` | `VARCHAR` | YES | 2,242 | 29.04% |
| 5 | `lead_sponsor_raw` | `VARCHAR` | YES | 7,721 | 100.00% |
| 6 | `lead_sponsor_normalized` | `VARCHAR` | YES | 7,721 | 100.00% |
| 7 | `has_collaborators` | `BOOLEAN` | YES | 7,721 | 100.00% |
| 8 | `collaborator_count` | `BIGINT` | YES | 7,721 | 100.00% |
| 9 | `overall_status` | `VARCHAR` | YES | 7,721 | 100.00% |
| 10 | `why_stopped` | `VARCHAR` | YES | 411 | 5.32% |
| 11 | `stop_reason_category` | `VARCHAR` | YES | 413 | 5.35% |
| 12 | `phase_raw` | `VARCHAR` | YES | 7,721 | 100.00% |
| 13 | `highest_phase` | `VARCHAR` | YES | 7,721 | 100.00% |
| 14 | `is_pivotal_phase3` | `BOOLEAN` | YES | 7,721 | 100.00% |
| 15 | `allocation` | `VARCHAR` | YES | 7,721 | 100.00% |
| 16 | `masking` | `VARCHAR` | YES | 7,721 | 100.00% |
| 17 | `primary_purpose` | `VARCHAR` | YES | 7,721 | 100.00% |
| 18 | `is_randomized_double_blind` | `BOOLEAN` | YES | 7,721 | 100.00% |
| 19 | `enrollment_count` | `BIGINT` | YES | 7,721 | 100.00% |
| 20 | `enrollment_type` | `VARCHAR` | YES | 7,721 | 100.00% |
| 21 | `start_date` | `VARCHAR` | YES | 7,721 | 100.00% |
| 22 | `start_year` | `BIGINT` | YES | 7,721 | 100.00% |
| 23 | `primary_completion_date` | `VARCHAR` | YES | 7,721 | 100.00% |
| 24 | `primary_completion_year` | `BIGINT` | YES | 7,721 | 100.00% |
| 25 | `completion_date` | `VARCHAR` | YES | 7,721 | 100.00% |
| 26 | `planned_duration_days` | `BIGINT` | YES | 7,721 | 100.00% |
| 27 | `is_upcoming_2027_catalyst` | `BOOLEAN` | YES | 7,721 | 100.00% |
| 28 | `has_results_posted` | `BOOLEAN` | YES | 7,721 | 100.00% |
| 29 | `therapeutic_area` | `VARCHAR` | YES | 7,721 | 100.00% |
| 30 | `is_glp1_incretin` | `BOOLEAN` | YES | 7,721 | 100.00% |
| 31 | `is_adc` | `BOOLEAN` | YES | 7,721 | 100.00% |
| 32 | `is_bispecific_or_tce` | `BOOLEAN` | YES | 7,721 | 100.00% |
| 33 | `is_cell_or_gene_therapy` | `BOOLEAN` | YES | 7,721 | 100.00% |
| 34 | `is_rna_oligo` | `BOOLEAN` | YES | 7,721 | 100.00% |
| 35 | `is_monoclonal_antibody` | `BOOLEAN` | YES | 7,721 | 100.00% |
| 36 | `is_placebo_controlled` | `BOOLEAN` | YES | 7,721 | 100.00% |
| 37 | `location_count` | `BIGINT` | YES | 7,721 | 100.00% |
| 38 | `country_count` | `BIGINT` | YES | 7,721 | 100.00% |
| 39 | `countries_json` | `VARCHAR` | YES | 7,721 | 100.00% |
| 40 | `includes_us` | `BOOLEAN` | YES | 7,721 | 100.00% |
| 41 | `includes_china` | `BOOLEAN` | YES | 7,721 | 100.00% |
| 42 | `includes_eu_uk` | `BOOLEAN` | YES | 7,721 | 100.00% |
| 43 | `is_multiregional` | `BOOLEAN` | YES | 7,721 | 100.00% |
| 44 | `primary_outcome_measure` | `VARCHAR` | YES | 7,721 | 100.00% |
| 45 | `source_url` | `VARCHAR` | YES | 7,721 | 100.00% |

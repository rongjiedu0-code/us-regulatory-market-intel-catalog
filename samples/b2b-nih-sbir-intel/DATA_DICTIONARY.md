# Data Dictionary — US NIH SBIR/STTR Non-Dilutive Biotech & MedTech Grant Intelligence DB

- **Slug**: `b2b-nih-sbir-intel`
- **Vertical**: Healthcare, Pharma & Biotech
- **Primary Official Source**: National Institutes of Health (NIH RePORTER API)
- **Total Verified Records (Base Tables)**: 17,162
- **Base Tables**: 5 (Views: 0)
- **Primary Analytical Table**: `sbir_awards` (13,158 rows)
- **Date Coverage**: 2019-11-08 to 2026-12-11
- **Verification Gate**: 32/32 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `company_profiles` | BASE TABLE | 3,920 | 20 |
| `institute_benchmarks` | BASE TABLE | 24 | 13 |
| `modality_benchmarks` | BASE TABLE | 7 | 13 |
| `sbir_awards` | BASE TABLE | 13,158 | 37 |
| `state_hub_benchmarks` | BASE TABLE | 53 | 8 |

## `company_profiles` (3,920 rows, 20 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `company_norm` | `VARCHAR` | YES | 3,920 | 100.00% |
| 2 | `org_uei` | `VARCHAR` | YES | 3,919 | 99.97% |
| 3 | `hq_city` | `VARCHAR` | YES | 3,920 | 100.00% |
| 4 | `hq_state` | `VARCHAR` | YES | 3,920 | 100.00% |
| 5 | `hq_country` | `VARCHAR` | YES | 3,920 | 100.00% |
| 6 | `award_count` | `INTEGER` | YES | 3,920 | 100.00% |
| 7 | `unique_projects_count` | `INTEGER` | YES | 3,920 | 100.00% |
| 8 | `phase1_count` | `INTEGER` | YES | 3,920 | 100.00% |
| 9 | `phase2_count` | `INTEGER` | YES | 3,920 | 100.00% |
| 10 | `crp_count` | `INTEGER` | YES | 3,920 | 100.00% |
| 11 | `has_phase2_graduation` | `BOOLEAN` | YES | 3,920 | 100.00% |
| 12 | `graduated_projects_count` | `INTEGER` | YES | 3,920 | 100.00% |
| 13 | `has_project_level_graduation` | `BOOLEAN` | YES | 3,920 | 100.00% |
| 14 | `total_funding_usd` | `BIGINT` | YES | 3,920 | 100.00% |
| 15 | `max_single_award_usd` | `BIGINT` | YES | 3,920 | 100.00% |
| 16 | `first_fy` | `INTEGER` | YES | 3,920 | 100.00% |
| 17 | `latest_fy` | `INTEGER` | YES | 3,920 | 100.00% |
| 18 | `primary_ic` | `VARCHAR` | YES | 3,920 | 100.00% |
| 19 | `modalities_list` | `VARCHAR` | YES | 3,920 | 100.00% |
| 20 | `is_mega_recipient_10m` | `BOOLEAN` | YES | 3,920 | 100.00% |

## `institute_benchmarks` (24 rows, 13 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `agency_ic_code` | `VARCHAR` | YES | 24 | 100.00% |
| 2 | `agency_ic_name` | `VARCHAR` | YES | 24 | 100.00% |
| 3 | `award_count` | `INTEGER` | YES | 24 | 100.00% |
| 4 | `unique_companies` | `INTEGER` | YES | 24 | 100.00% |
| 5 | `total_funding_usd` | `BIGINT` | YES | 24 | 100.00% |
| 6 | `phase1_award_count` | `INTEGER` | YES | 24 | 100.00% |
| 7 | `phase1_funding_usd` | `BIGINT` | YES | 24 | 100.00% |
| 8 | `phase2_award_count` | `INTEGER` | YES | 24 | 100.00% |
| 9 | `phase2_funding_usd` | `BIGINT` | YES | 24 | 100.00% |
| 10 | `crp_award_count` | `INTEGER` | YES | 24 | 100.00% |
| 11 | `crp_funding_usd` | `BIGINT` | YES | 24 | 100.00% |
| 12 | `median_phase1_award_usd` | `BIGINT` | YES | 24 | 100.00% |
| 13 | `median_phase2_award_usd` | `BIGINT` | YES | 24 | 100.00% |

## `modality_benchmarks` (7 rows, 13 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `modality` | `VARCHAR` | YES | 7 | 100.00% |
| 2 | `modality_label` | `VARCHAR` | YES | 7 | 100.00% |
| 3 | `award_count` | `INTEGER` | YES | 7 | 100.00% |
| 4 | `unique_companies` | `INTEGER` | YES | 7 | 100.00% |
| 5 | `total_funding_usd` | `BIGINT` | YES | 7 | 100.00% |
| 6 | `fy2020_funding_usd` | `BIGINT` | YES | 7 | 100.00% |
| 7 | `fy2021_funding_usd` | `BIGINT` | YES | 7 | 100.00% |
| 8 | `fy2022_funding_usd` | `BIGINT` | YES | 7 | 100.00% |
| 9 | `fy2023_funding_usd` | `BIGINT` | YES | 7 | 100.00% |
| 10 | `fy2024_funding_usd` | `BIGINT` | YES | 7 | 100.00% |
| 11 | `fy2025_funding_usd` | `BIGINT` | YES | 7 | 100.00% |
| 12 | `fy2026_funding_usd` | `BIGINT` | YES | 7 | 100.00% |
| 13 | `yoy_fy2024_to_fy2025_pct` | `DOUBLE` | YES | 7 | 100.00% |

## `sbir_awards` (13,158 rows, 37 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `appl_id` | `BIGINT` | YES | 13,158 | 100.00% |
| 2 | `project_num` | `VARCHAR` | YES | 13,158 | 100.00% |
| 3 | `core_project_num` | `VARCHAR` | YES | 13,158 | 100.00% |
| 4 | `fiscal_year` | `INTEGER` | YES | 13,158 | 100.00% |
| 5 | `award_notice_date_iso` | `VARCHAR` | YES | 13,158 | 100.00% |
| 6 | `project_start_date_iso` | `VARCHAR` | YES | 13,158 | 100.00% |
| 7 | `project_end_date_iso` | `VARCHAR` | YES | 13,158 | 100.00% |
| 8 | `activity_code` | `VARCHAR` | YES | 13,158 | 100.00% |
| 9 | `program_type` | `VARCHAR` | YES | 13,158 | 100.00% |
| 10 | `phase` | `VARCHAR` | YES | 13,158 | 100.00% |
| 11 | `subproject_id` | `VARCHAR` | YES | 2 | 0.02% |
| 12 | `is_subproject` | `BOOLEAN` | YES | 13,158 | 100.00% |
| 13 | `raw_award_amount_usd` | `BIGINT` | YES | 13,158 | 100.00% |
| 14 | `award_amount_usd` | `BIGINT` | YES | 13,158 | 100.00% |
| 15 | `direct_cost_amt` | `BIGINT` | YES | 13,152 | 99.95% |
| 16 | `indirect_cost_amt` | `BIGINT` | YES | 13,085 | 99.45% |
| 17 | `has_award_amount` | `BOOLEAN` | YES | 13,158 | 100.00% |
| 18 | `agency_ic_code` | `VARCHAR` | YES | 13,158 | 100.00% |
| 19 | `agency_ic_name` | `VARCHAR` | YES | 13,158 | 100.00% |
| 20 | `org_name_raw` | `VARCHAR` | YES | 13,158 | 100.00% |
| 21 | `org_uei` | `VARCHAR` | YES | 13,153 | 99.96% |
| 22 | `org_duns` | `VARCHAR` | YES | 11,937 | 90.72% |
| 23 | `company_norm` | `VARCHAR` | YES | 13,158 | 100.00% |
| 24 | `org_city` | `VARCHAR` | YES | 13,158 | 100.00% |
| 25 | `org_state` | `VARCHAR` | YES | 13,155 | 99.98% |
| 26 | `org_country` | `VARCHAR` | YES | 13,158 | 100.00% |
| 27 | `org_zipcode` | `VARCHAR` | YES | 13,158 | 100.00% |
| 28 | `contact_pi_name` | `VARCHAR` | YES | 13,158 | 100.00% |
| 29 | `project_title` | `VARCHAR` | YES | 13,158 | 100.00% |
| 30 | `spending_categories_desc` | `VARCHAR` | YES | 13,158 | 100.00% |
| 31 | `is_ai_ml_digital_health` | `BOOLEAN` | YES | 13,158 | 100.00% |
| 32 | `is_oncology` | `BOOLEAN` | YES | 13,158 | 100.00% |
| 33 | `is_neuro_cns` | `BOOLEAN` | YES | 13,158 | 100.00% |
| 34 | `is_gene_cell_rna` | `BOOLEAN` | YES | 13,158 | 100.00% |
| 35 | `is_diagnostics_ivd` | `BOOLEAN` | YES | 13,158 | 100.00% |
| 36 | `is_medtech_device` | `BOOLEAN` | YES | 13,158 | 100.00% |
| 37 | `is_infectious_vaccine` | `BOOLEAN` | YES | 13,158 | 100.00% |

## `state_hub_benchmarks` (53 rows, 8 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `org_state` | `VARCHAR` | YES | 53 | 100.00% |
| 2 | `award_count` | `INTEGER` | YES | 53 | 100.00% |
| 3 | `unique_companies` | `INTEGER` | YES | 53 | 100.00% |
| 4 | `total_funding_usd` | `BIGINT` | YES | 53 | 100.00% |
| 5 | `phase1_companies` | `INTEGER` | YES | 53 | 100.00% |
| 6 | `graduated_companies` | `INTEGER` | YES | 53 | 100.00% |
| 7 | `phase2_graduation_rate_pct` | `DOUBLE` | YES | 53 | 100.00% |
| 8 | `top_city` | `VARCHAR` | YES | 53 | 100.00% |

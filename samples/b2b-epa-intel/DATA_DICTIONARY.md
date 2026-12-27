# Data Dictionary — US EPA Federal Environmental Enforcement, Penalties & SEP Remediation DB

- **Slug**: `b2b-epa-intel`
- **Vertical**: Trade Sanctions, Privacy & Environmental Enforcement
- **Primary Official Source**: U.S. Environmental Protection Agency (EPA ECHO)
- **Total Verified Records (Base Tables)**: 3,507
- **Base Tables**: 3 (Views: 0)
- **Primary Analytical Table**: `epa_cases` (537 rows)
- **Date Coverage**: 2020-01-15 to 2026-11-19
- **Verification Gate**: 26/26 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `epa_case_penalties_and_remediation` | BASE TABLE | 1,994 | 10 |
| `epa_cases` | BASE TABLE | 537 | 24 |
| `statute_links` | BASE TABLE | 976 | 4 |

## `epa_case_penalties_and_remediation` (1,994 rows, 10 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `record_id` | `VARCHAR` | YES | 1,994 | 100.00% |
| 2 | `case_id` | `VARCHAR` | YES | 1,994 | 100.00% |
| 3 | `record_type` | `VARCHAR` | YES | 1,994 | 100.00% |
| 4 | `statute_code` | `VARCHAR` | YES | 1,994 | 100.00% |
| 5 | `section_cited` | `VARCHAR` | YES | 1,994 | 100.00% |
| 6 | `description` | `VARCHAR` | YES | 1,994 | 100.00% |
| 7 | `amount_usd` | `DOUBLE` | YES | 1,006 | 50.45% |
| 8 | `pollutant_name` | `VARCHAR` | YES | 988 | 49.55% |
| 9 | `source_field_path` | `VARCHAR` | YES | 1,994 | 100.00% |
| 10 | `verbatim_excerpt` | `VARCHAR` | YES | 1,994 | 100.00% |

## `epa_cases` (537 rows, 24 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `case_id` | `VARCHAR` | YES | 537 | 100.00% |
| 2 | `case_name` | `VARCHAR` | YES | 537 | 100.00% |
| 3 | `primary_defendant` | `VARCHAR` | YES | 537 | 100.00% |
| 4 | `activity_type` | `VARCHAR` | YES | 537 | 100.00% |
| 5 | `case_status` | `VARCHAR` | YES | 537 | 100.00% |
| 6 | `filed_date` | `VARCHAR` | YES | 515 | 95.90% |
| 7 | `settlement_date` | `VARCHAR` | YES | 537 | 100.00% |
| 8 | `concluded_date` | `VARCHAR` | YES | 537 | 100.00% |
| 9 | `epa_region` | `VARCHAR` | YES | 537 | 100.00% |
| 10 | `state_code` | `VARCHAR` | YES | 537 | 100.00% |
| 11 | `primary_naics_code` | `VARCHAR` | YES | 378 | 70.39% |
| 12 | `primary_naics_sector` | `VARCHAR` | YES | 537 | 100.00% |
| 13 | `primary_statute` | `VARCHAR` | YES | 537 | 100.00% |
| 14 | `fed_penalty_assessed_usd` | `DOUBLE` | YES | 537 | 100.00% |
| 15 | `state_local_penalty_usd` | `DOUBLE` | YES | 537 | 100.00% |
| 16 | `sep_cost_usd` | `DOUBLE` | YES | 537 | 100.00% |
| 17 | `complying_action_cost_usd` | `DOUBLE` | YES | 537 | 100.00% |
| 18 | `cost_recovery_usd` | `DOUBLE` | YES | 537 | 100.00% |
| 19 | `total_monetary_obligation_usd` | `DOUBLE` | YES | 537 | 100.00% |
| 20 | `has_sep` | `BOOLEAN` | YES | 537 | 100.00% |
| 21 | `has_injunctive_relief` | `BOOLEAN` | YES | 537 | 100.00% |
| 22 | `source_url` | `VARCHAR` | YES | 537 | 100.00% |
| 23 | `raw_file` | `VARCHAR` | YES | 537 | 100.00% |
| 24 | `raw_sha256` | `VARCHAR` | YES | 537 | 100.00% |

## `statute_links` (976 rows, 4 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `case_id` | `VARCHAR` | YES | 976 | 100.00% |
| 2 | `statute_code` | `VARCHAR` | YES | 976 | 100.00% |
| 3 | `statute_full_name` | `VARCHAR` | YES | 976 | 100.00% |
| 4 | `section_cited` | `VARCHAR` | YES | 976 | 100.00% |

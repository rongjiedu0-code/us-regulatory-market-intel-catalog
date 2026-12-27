# Data Dictionary — US Treasury OFAC Sanctions Enforcement, Penalties & Aggravating Factors DB

- **Slug**: `b2b-ofac-intel`
- **Vertical**: Trade Sanctions, Privacy & Environmental Enforcement
- **Primary Official Source**: U.S. Dept. of the Treasury (OFAC Enforcement Releases)
- **Total Verified Records (Base Tables)**: 1,552
- **Base Tables**: 3 (Views: 2)
- **Primary Analytical Table**: `enforcement_actions` (147 rows)
- **Date Coverage**: 2017-01-12 to 2026-10-27
- **Verification Gate**: 6,161/6,161 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `enforcement_actions` | BASE TABLE | 147 | 23 |
| `enforcement_factors` | BASE TABLE | 1,122 | 7 |
| `sanctions_program_links` | BASE TABLE | 283 | 4 |
| `v_program_exposure` | VIEW | 24 | 5 |
| `v_yearly_summary` | VIEW | 10 | 7 |

## `enforcement_actions` (147 rows, 23 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `action_id` | `VARCHAR` | YES | 147 | 100.00% |
| 2 | `release_date` | `VARCHAR` | YES | 147 | 100.00% |
| 3 | `year` | `BIGINT` | YES | 147 | 100.00% |
| 4 | `respondent_name` | `VARCHAR` | YES | 147 | 100.00% |
| 5 | `respondent_country` | `VARCHAR` | YES | 147 | 100.00% |
| 6 | `respondent_industry` | `VARCHAR` | YES | 147 | 100.00% |
| 7 | `action_type` | `VARCHAR` | YES | 147 | 100.00% |
| 8 | `sanctions_programs` | `VARCHAR[]` | YES | 147 | 100.00% |
| 9 | `cfr_citations` | `VARCHAR[]` | YES | 147 | 100.00% |
| 10 | `settlement_amount_usd` | `DOUBLE` | YES | 147 | 100.00% |
| 11 | `statutory_max_penalty_usd` | `DOUBLE` | YES | 114 | 77.55% |
| 12 | `base_penalty_usd` | `DOUBLE` | YES | 138 | 93.88% |
| 13 | `penalty_discount_pct` | `DOUBLE` | YES | 138 | 93.88% |
| 14 | `voluntary_self_disclosure` | `BOOLEAN` | YES | 142 | 96.60% |
| 15 | `egregious_case` | `BOOLEAN` | YES | 138 | 93.88% |
| 16 | `apparent_violation_count` | `BIGINT` | YES | 87 | 59.18% |
| 17 | `violation_period_start` | `VARCHAR` | YES | 123 | 83.67% |
| 18 | `violation_period_end` | `VARCHAR` | YES | 123 | 83.67% |
| 19 | `enforcement_url` | `VARCHAR` | YES | 147 | 100.00% |
| 20 | `raw_file` | `VARCHAR` | YES | 147 | 100.00% |
| 21 | `raw_sha256` | `VARCHAR` | YES | 147 | 100.00% |
| 22 | `summary_verbatim_quote` | `VARCHAR` | YES | 147 | 100.00% |
| 23 | `summary_quote_char_offset` | `BIGINT` | YES | 147 | 100.00% |

## `enforcement_factors` (1,122 rows, 7 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `factor_id` | `VARCHAR` | YES | 1,122 | 100.00% |
| 2 | `action_id` | `VARCHAR` | YES | 1,122 | 100.00% |
| 3 | `factor_type` | `VARCHAR` | YES | 1,122 | 100.00% |
| 4 | `category` | `VARCHAR` | YES | 1,122 | 100.00% |
| 5 | `description` | `VARCHAR` | YES | 1,122 | 100.00% |
| 6 | `verbatim_quote` | `VARCHAR` | YES | 1,122 | 100.00% |
| 7 | `quote_char_offset` | `BIGINT` | YES | 1,122 | 100.00% |

## `sanctions_program_links` (283 rows, 4 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `action_id` | `VARCHAR` | YES | 283 | 100.00% |
| 2 | `program_code` | `VARCHAR` | YES | 283 | 100.00% |
| 3 | `program_name` | `VARCHAR` | YES | 283 | 100.00% |
| 4 | `cfr_part` | `VARCHAR` | YES | 283 | 100.00% |

## `v_program_exposure` (24 rows, 5 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `program_code` | `VARCHAR` | YES | 24 | 100.00% |
| 2 | `program_name` | `VARCHAR` | YES | 24 | 100.00% |
| 3 | `cfr_part` | `VARCHAR` | YES | 24 | 100.00% |
| 4 | `action_count` | `BIGINT` | YES | 24 | 100.00% |
| 5 | `total_penalties_usd` | `DOUBLE` | YES | 24 | 100.00% |

## `v_yearly_summary` (10 rows, 7 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `year` | `BIGINT` | YES | 10 | 100.00% |
| 2 | `action_count` | `BIGINT` | YES | 10 | 100.00% |
| 3 | `total_penalties_usd` | `DOUBLE` | YES | 10 | 100.00% |
| 4 | `avg_penalty_usd` | `DOUBLE` | YES | 10 | 100.00% |
| 5 | `median_penalty_usd` | `DOUBLE` | YES | 10 | 100.00% |
| 6 | `vsd_count` | `HUGEINT` | YES | 10 | 100.00% |
| 7 | `egregious_count` | `HUGEINT` | YES | 10 | 100.00% |

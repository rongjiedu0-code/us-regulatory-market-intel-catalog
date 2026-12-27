# Data Dictionary — US FTC Privacy, AI, Dark Patterns & Consumer Protection Orders DB

- **Slug**: `b2b-ftc-intel`
- **Vertical**: Trade Sanctions, Privacy & Environmental Enforcement
- **Primary Official Source**: Federal Trade Commission (FTC Legal Library)
- **Total Verified Records (Base Tables)**: 794
- **Base Tables**: 3 (Views: 0)
- **Primary Analytical Table**: `enforcement_cases` (96 rows)
- **Date Coverage**: 2015-04-13 to 2026-05-28
- **Verification Gate**: 2,860/2,860 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `enforcement_cases` | BASE TABLE | 96 | 23 |
| `order_obligations` | BASE TABLE | 596 | 6 |
| `statutory_links` | BASE TABLE | 102 | 3 |

## `enforcement_cases` (96 rows, 23 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `case_id` | `VARCHAR` | NO | 96 | 100.00% |
| 2 | `matter_number` | `VARCHAR` | NO | 96 | 100.00% |
| 3 | `case_name` | `VARCHAR` | NO | 96 | 100.00% |
| 4 | `respondent_names` | `VARCHAR` | NO | 96 | 100.00% |
| 5 | `respondent_industry` | `VARCHAR` | NO | 96 | 100.00% |
| 6 | `filing_or_order_date` | `VARCHAR` | NO | 96 | 100.00% |
| 7 | `year` | `INTEGER` | NO | 96 | 100.00% |
| 8 | `case_status` | `VARCHAR` | NO | 96 | 100.00% |
| 9 | `enforcement_themes` | `VARCHAR` | NO | 96 | 100.00% |
| 10 | `statutory_authorities` | `VARCHAR` | NO | 96 | 100.00% |
| 11 | `monetary_relief_usd` | `DOUBLE` | NO | 96 | 100.00% |
| 12 | `civil_penalty_usd` | `DOUBLE` | NO | 96 | 100.00% |
| 13 | `suspended_amount_usd` | `DOUBLE` | NO | 96 | 100.00% |
| 14 | `order_duration_years` | `INTEGER` | YES | 50 | 52.08% |
| 15 | `has_algorithmic_or_data_deletion` | `BOOLEAN` | NO | 96 | 100.00% |
| 16 | `has_biennial_assessment` | `BOOLEAN` | NO | 96 | 100.00% |
| 17 | `has_exec_certification` | `BOOLEAN` | NO | 96 | 100.00% |
| 18 | `case_url` | `VARCHAR` | NO | 96 | 100.00% |
| 19 | `citation` | `VARCHAR` | YES | 96 | 100.00% |
| 20 | `raw_file` | `VARCHAR` | NO | 96 | 100.00% |
| 21 | `raw_sha256` | `VARCHAR` | NO | 96 | 100.00% |
| 22 | `summary_verbatim_quote` | `VARCHAR` | NO | 96 | 100.00% |
| 23 | `summary_quote_char_offset` | `INTEGER` | NO | 96 | 100.00% |

## `order_obligations` (596 rows, 6 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `obligation_id` | `VARCHAR` | NO | 596 | 100.00% |
| 2 | `case_id` | `VARCHAR` | NO | 596 | 100.00% |
| 3 | `obligation_type` | `VARCHAR` | NO | 596 | 100.00% |
| 4 | `description` | `VARCHAR` | NO | 596 | 100.00% |
| 5 | `verbatim_quote` | `VARCHAR` | NO | 596 | 100.00% |
| 6 | `quote_char_offset` | `INTEGER` | NO | 596 | 100.00% |

## `statutory_links` (102 rows, 3 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `case_id` | `VARCHAR` | NO | 102 | 100.00% |
| 2 | `statute_code` | `VARCHAR` | NO | 102 | 100.00% |
| 3 | `statute_name` | `VARCHAR` | NO | 102 | 100.00% |

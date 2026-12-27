# Data Dictionary — US CFPB Consumer Finance, Bank & Fintech Enforcement Intelligence DB

- **Slug**: `b2b-cfpb-intel`
- **Vertical**: Banking, Private Capital & Financial Enforcement
- **Primary Official Source**: Consumer Financial Protection Bureau (CFPB Enforcement)
- **Total Verified Records (Base Tables)**: 1,448
- **Base Tables**: 3 (Views: 1)
- **Primary Analytical Table**: `cfpb_actions` (200 rows)
- **Date Coverage**: 2017-06-27 to 2025-08-21
- **Verification Gate**: 7,019/7,019 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `cfpb_actions` | BASE TABLE | 200 | 22 |
| `cfpb_violations_and_orders` | BASE TABLE | 918 | 7 |
| `statute_links` | BASE TABLE | 330 | 3 |
| `v_yearly_enforcement` | VIEW | 9 | 5 |

## `cfpb_actions` (200 rows, 22 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `action_id` | `VARCHAR` | YES | 200 | 100.00% |
| 2 | `action_date` | `VARCHAR` | YES | 200 | 100.00% |
| 3 | `year` | `INTEGER` | YES | 200 | 100.00% |
| 4 | `case_title` | `VARCHAR` | YES | 200 | 100.00% |
| 5 | `docket_number` | `VARCHAR` | YES | 200 | 100.00% |
| 6 | `respondents` | `VARCHAR` | YES | 200 | 100.00% |
| 7 | `primary_respondent` | `VARCHAR` | YES | 200 | 100.00% |
| 8 | `product_category` | `VARCHAR` | YES | 200 | 100.00% |
| 9 | `official_products` | `VARCHAR` | YES | 200 | 100.00% |
| 10 | `forum_type` | `VARCHAR` | YES | 200 | 100.00% |
| 11 | `status` | `VARCHAR` | YES | 200 | 100.00% |
| 12 | `statutory_authorities` | `VARCHAR` | YES | 200 | 100.00% |
| 13 | `consumer_redress_usd` | `DOUBLE` | YES | 88 | 44.00% |
| 14 | `civil_penalty_usd` | `DOUBLE` | YES | 156 | 78.00% |
| 15 | `total_monetary_usd` | `DOUBLE` | YES | 167 | 83.50% |
| 16 | `has_industry_ban_or_injunction` | `BOOLEAN` | YES | 200 | 100.00% |
| 17 | `has_compliance_plan` | `BOOLEAN` | YES | 200 | 100.00% |
| 18 | `source_url` | `VARCHAR` | YES | 200 | 100.00% |
| 19 | `raw_file` | `VARCHAR` | YES | 200 | 100.00% |
| 20 | `raw_sha256` | `VARCHAR` | YES | 200 | 100.00% |
| 21 | `summary_verbatim_quote` | `VARCHAR` | YES | 200 | 100.00% |
| 22 | `summary_quote_char_offset` | `INTEGER` | YES | 200 | 100.00% |

## `cfpb_violations_and_orders` (918 rows, 7 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `item_id` | `VARCHAR` | YES | 918 | 100.00% |
| 2 | `action_id` | `VARCHAR` | YES | 918 | 100.00% |
| 3 | `item_type` | `VARCHAR` | YES | 918 | 100.00% |
| 4 | `category` | `VARCHAR` | YES | 918 | 100.00% |
| 5 | `description` | `VARCHAR` | YES | 918 | 100.00% |
| 6 | `verbatim_quote` | `VARCHAR` | YES | 918 | 100.00% |
| 7 | `quote_char_offset` | `INTEGER` | YES | 918 | 100.00% |

## `statute_links` (330 rows, 3 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `action_id` | `VARCHAR` | YES | 330 | 100.00% |
| 2 | `statute_code` | `VARCHAR` | YES | 330 | 100.00% |
| 3 | `statute_name` | `VARCHAR` | YES | 330 | 100.00% |

## `v_yearly_enforcement` (9 rows, 5 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `year` | `INTEGER` | YES | 9 | 100.00% |
| 2 | `action_count` | `BIGINT` | YES | 9 | 100.00% |
| 3 | `total_redress_usd` | `DOUBLE` | YES | 9 | 100.00% |
| 4 | `total_cmp_usd` | `DOUBLE` | YES | 9 | 100.00% |
| 5 | `total_monetary_usd` | `DOUBLE` | YES | 9 | 100.00% |

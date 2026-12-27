# Data Dictionary — US SEC Accounting & Auditing Enforcement Releases (AAER) Intelligence DB

- **Slug**: `b2b-sec-aaer-intel`
- **Vertical**: Banking, Private Capital & Financial Enforcement
- **Primary Official Source**: U.S. Securities and Exchange Commission (SEC AAER)
- **Total Verified Records (Base Tables)**: 2,053
- **Base Tables**: 3 (Views: 0)
- **Primary Analytical Table**: `aaer_actions` (250 rows)
- **Date Coverage**: 2022-09-30 to 2026-12-21
- **Verification Gate**: 8,670/8,670 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `aaer_actions` | BASE TABLE | 250 | 22 |
| `aaer_findings_and_sanctions` | BASE TABLE | 591 | 7 |
| `statute_links` | BASE TABLE | 1,212 | 3 |

## `aaer_actions` (250 rows, 22 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `aaer_number` | `VARCHAR` | YES | 250 | 100.00% |
| 2 | `release_number` | `VARCHAR` | YES | 250 | 100.00% |
| 3 | `release_date` | `VARCHAR` | YES | 250 | 100.00% |
| 4 | `year` | `BIGINT` | YES | 250 | 100.00% |
| 5 | `proceeding_type` | `VARCHAR` | YES | 250 | 100.00% |
| 6 | `respondents` | `VARCHAR` | YES | 250 | 100.00% |
| 7 | `respondent_category` | `VARCHAR` | YES | 250 | 100.00% |
| 8 | `primary_issuer_or_firm` | `VARCHAR` | YES | 250 | 100.00% |
| 9 | `accounting_violation_themes` | `VARCHAR` | YES | 250 | 100.00% |
| 10 | `disgorgement_usd` | `DOUBLE` | YES | 33 | 13.20% |
| 11 | `prejudgment_interest_usd` | `DOUBLE` | YES | 31 | 12.40% |
| 12 | `civil_penalty_usd` | `DOUBLE` | YES | 89 | 35.60% |
| 13 | `total_monetary_usd` | `DOUBLE` | YES | 250 | 100.00% |
| 14 | `has_rule_102e_suspension` | `BOOLEAN` | YES | 250 | 100.00% |
| 15 | `has_officer_director_bar` | `BOOLEAN` | YES | 250 | 100.00% |
| 16 | `has_cease_and_desist` | `BOOLEAN` | YES | 250 | 100.00% |
| 17 | `statutory_citations` | `VARCHAR` | YES | 250 | 100.00% |
| 18 | `source_url` | `VARCHAR` | YES | 250 | 100.00% |
| 19 | `raw_file` | `VARCHAR` | YES | 250 | 100.00% |
| 20 | `raw_sha256` | `VARCHAR` | YES | 250 | 100.00% |
| 21 | `summary_verbatim_quote` | `VARCHAR` | YES | 250 | 100.00% |
| 22 | `summary_quote_char_offset` | `BIGINT` | YES | 250 | 100.00% |

## `aaer_findings_and_sanctions` (591 rows, 7 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `item_id` | `VARCHAR` | YES | 591 | 100.00% |
| 2 | `aaer_number` | `VARCHAR` | YES | 591 | 100.00% |
| 3 | `item_type` | `VARCHAR` | YES | 591 | 100.00% |
| 4 | `category` | `VARCHAR` | YES | 591 | 100.00% |
| 5 | `description` | `VARCHAR` | YES | 591 | 100.00% |
| 6 | `verbatim_quote` | `VARCHAR` | YES | 591 | 100.00% |
| 7 | `quote_char_offset` | `BIGINT` | YES | 591 | 100.00% |

## `statute_links` (1,212 rows, 3 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `aaer_number` | `VARCHAR` | YES | 1,212 | 100.00% |
| 2 | `statute_code` | `VARCHAR` | YES | 1,212 | 100.00% |
| 3 | `statute_family` | `VARCHAR` | YES | 1,212 | 100.00% |

# Data Dictionary — US SEC Form D Private Placements, Fund Flows & Placement Agents DB

- **Slug**: `b2b-sec-formd-intel`
- **Vertical**: Banking, Private Capital & Financial Enforcement
- **Primary Official Source**: U.S. Securities and Exchange Commission (SEC EDGAR Form D)
- **Total Verified Records (Base Tables)**: 65,956
- **Base Tables**: 3 (Views: 0)
- **Primary Analytical Table**: `formd_offerings` (62,963 rows)
- **Date Coverage**: 2025-10-01 to 2026-09-30
- **Verification Gate**: 25/25 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `formd_industry_benchmarks` | BASE TABLE | 38 | 8 |
| `formd_offerings` | BASE TABLE | 62,963 | 26 |
| `formd_placement_agents` | BASE TABLE | 2,955 | 7 |

## `formd_industry_benchmarks` (38 rows, 8 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `benchmark_key` | `VARCHAR` | NO | 38 | 100.00% |
| 2 | `industry_group_type` | `VARCHAR` | NO | 38 | 100.00% |
| 3 | `pooled_fund_type` | `VARCHAR` | YES | 4 | 10.53% |
| 4 | `offering_count` | `BIGINT` | NO | 38 | 100.00% |
| 5 | `total_sold_usd` | `DOUBLE` | NO | 38 | 100.00% |
| 6 | `median_sold_usd` | `DOUBLE` | NO | 38 | 100.00% |
| 7 | `rule_506c_pct` | `DOUBLE` | NO | 38 | 100.00% |
| 8 | `avg_investors` | `DOUBLE` | NO | 38 | 100.00% |

## `formd_offerings` (62,963 rows, 26 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `accession_number` | `VARCHAR` | NO | 62,963 | 100.00% |
| 2 | `quarter_label` | `VARCHAR` | NO | 62,963 | 100.00% |
| 3 | `filing_date` | `VARCHAR` | NO | 62,963 | 100.00% |
| 4 | `cik` | `VARCHAR` | NO | 62,963 | 100.00% |
| 5 | `issuer_name` | `VARCHAR` | NO | 62,963 | 100.00% |
| 6 | `issuer_entity_type` | `VARCHAR` | YES | 62,963 | 100.00% |
| 7 | `issuer_state_or_country` | `VARCHAR` | YES | 62,963 | 100.00% |
| 8 | `issuer_city` | `VARCHAR` | YES | 62,963 | 100.00% |
| 9 | `industry_group_type` | `VARCHAR` | NO | 62,963 | 100.00% |
| 10 | `pooled_fund_type` | `VARCHAR` | YES | 40,485 | 64.30% |
| 11 | `is_amendment` | `BOOLEAN` | NO | 62,963 | 100.00% |
| 12 | `is_latest_in_window` | `BOOLEAN` | NO | 62,963 | 100.00% |
| 13 | `is_outlier_check` | `BOOLEAN` | NO | 62,963 | 100.00% |
| 14 | `first_sale_date` | `VARCHAR` | YES | 51,682 | 82.08% |
| 15 | `federal_exemptions` | `VARCHAR` | YES | 62,963 | 100.00% |
| 16 | `is_rule_506c_general_solicitation` | `BOOLEAN` | NO | 62,963 | 100.00% |
| 17 | `is_indefinite_offering` | `BOOLEAN` | NO | 62,963 | 100.00% |
| 18 | `total_offering_amount_usd` | `DOUBLE` | YES | 33,927 | 53.88% |
| 19 | `total_amount_sold_usd` | `DOUBLE` | NO | 62,963 | 100.00% |
| 20 | `total_remaining_usd` | `DOUBLE` | YES | 33,927 | 53.88% |
| 21 | `minimum_investment_usd` | `DOUBLE` | YES | 62,963 | 100.00% |
| 22 | `total_investors_already_invested` | `BIGINT` | YES | 62,963 | 100.00% |
| 23 | `has_non_accredited_investors` | `BOOLEAN` | NO | 62,963 | 100.00% |
| 24 | `sales_commission_usd` | `DOUBLE` | NO | 62,963 | 100.00% |
| 25 | `finders_fees_usd` | `DOUBLE` | NO | 62,963 | 100.00% |
| 26 | `source_url` | `VARCHAR` | NO | 62,963 | 100.00% |

## `formd_placement_agents` (2,955 rows, 7 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `agent_name_normalized` | `VARCHAR` | NO | 2,955 | 100.00% |
| 2 | `crd_number` | `VARCHAR` | YES | 1,566 | 52.99% |
| 3 | `deal_count` | `BIGINT` | NO | 2,955 | 100.00% |
| 4 | `total_capital_raised_usd` | `DOUBLE` | NO | 2,955 | 100.00% |
| 5 | `distinct_issuers` | `BIGINT` | NO | 2,955 | 100.00% |
| 6 | `top_industry_group` | `VARCHAR` | NO | 2,955 | 100.00% |
| 7 | `rule_506c_deal_count` | `BIGINT` | NO | 2,955 | 100.00% |

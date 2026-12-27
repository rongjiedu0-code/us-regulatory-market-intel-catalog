# Data Dictionary — US CFTC Derivatives, Commodities & Crypto Enforcement Intelligence DB

- **Slug**: `b2b-cftc-enforcement-intel`
- **Vertical**: Banking, Private Capital & Financial Enforcement
- **Primary Official Source**: U.S. Commodity Futures Trading Commission (CFTC)
- **Total Verified Records (Base Tables)**: 5,877
- **Base Tables**: 5 (Views: 0)
- **Primary Analytical Table**: `enforcement_actions` (2,608 rows)
- **Date Coverage**: 1995-07-27 to 2026-12-22
- **Verification Gate**: 14/14 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `annual_enforcement_trends` | BASE TABLE | 31 | 8 |
| `asset_class_summary` | BASE TABLE | 9 | 7 |
| `enforcement_actions` | BASE TABLE | 2,608 | 16 |
| `enforcement_documents` | BASE TABLE | 3,221 | 5 |
| `violation_summary` | BASE TABLE | 8 | 5 |

## `annual_enforcement_trends` (31 rows, 8 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `action_year` | `INTEGER` | YES | 31 | 100.00% |
| 2 | `action_count` | `BIGINT` | YES | 31 | 100.00% |
| 3 | `crypto_actions` | `HUGEINT` | YES | 31 | 100.00% |
| 4 | `manipulation_spoofing_actions` | `HUGEINT` | YES | 31 | 100.00% |
| 5 | `fraud_actions` | `HUGEINT` | YES | 31 | 100.00% |
| 6 | `whistleblower_awards` | `HUGEINT` | YES | 31 | 100.00% |
| 7 | `trading_ban_actions` | `HUGEINT` | YES | 31 | 100.00% |
| 8 | `headline_disclosed_usd` | `DOUBLE` | YES | 31 | 100.00% |

## `asset_class_summary` (9 rows, 7 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `asset_class` | `VARCHAR` | YES | 9 | 100.00% |
| 2 | `action_count` | `BIGINT` | YES | 9 | 100.00% |
| 3 | `share_pct` | `DOUBLE` | YES | 9 | 100.00% |
| 4 | `headline_disclosed_usd` | `DOUBLE` | YES | 9 | 100.00% |
| 5 | `trading_ban_count` | `HUGEINT` | YES | 9 | 100.00% |
| 6 | `first_action_date` | `DATE` | YES | 9 | 100.00% |
| 7 | `latest_action_date` | `DATE` | YES | 9 | 100.00% |

## `enforcement_actions` (2,608 rows, 16 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `action_uid` | `VARCHAR` | NO | 2,608 | 100.00% |
| 2 | `press_release_id` | `VARCHAR` | YES | 2,608 | 100.00% |
| 3 | `action_date` | `DATE` | YES | 2,608 | 100.00% |
| 4 | `action_timestamp_utc` | `VARCHAR` | YES | 2,608 | 100.00% |
| 5 | `action_year` | `INTEGER` | YES | 2,608 | 100.00% |
| 6 | `title` | `VARCHAR` | NO | 2,608 | 100.00% |
| 7 | `press_release_url` | `VARCHAR` | NO | 2,608 | 100.00% |
| 8 | `source_page` | `INTEGER` | NO | 2,608 | 100.00% |
| 9 | `doc_count` | `INTEGER` | NO | 2,608 | 100.00% |
| 10 | `action_type` | `VARCHAR` | NO | 2,608 | 100.00% |
| 11 | `asset_class` | `VARCHAR` | NO | 2,608 | 100.00% |
| 12 | `violation_category` | `VARCHAR` | NO | 2,608 | 100.00% |
| 13 | `disclosed_penalty_usd` | `DOUBLE` | YES | 1,307 | 50.12% |
| 14 | `has_trading_ban` | `BOOLEAN` | NO | 2,608 | 100.00% |
| 15 | `has_criminal_referral` | `BOOLEAN` | NO | 2,608 | 100.00% |
| 16 | `is_crypto_related` | `BOOLEAN` | NO | 2,608 | 100.00% |

## `enforcement_documents` (3,221 rows, 5 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `doc_uid` | `VARCHAR` | NO | 3,221 | 100.00% |
| 2 | `action_uid` | `VARCHAR` | NO | 3,221 | 100.00% |
| 3 | `doc_title` | `VARCHAR` | YES | 3,221 | 100.00% |
| 4 | `doc_url` | `VARCHAR` | NO | 3,221 | 100.00% |
| 5 | `doc_type` | `VARCHAR` | NO | 3,221 | 100.00% |

## `violation_summary` (8 rows, 5 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `violation_category` | `VARCHAR` | YES | 8 | 100.00% |
| 2 | `action_count` | `BIGINT` | YES | 8 | 100.00% |
| 3 | `share_pct` | `DOUBLE` | YES | 8 | 100.00% |
| 4 | `headline_disclosed_usd` | `DOUBLE` | YES | 8 | 100.00% |
| 5 | `trading_ban_count` | `HUGEINT` | YES | 8 | 100.00% |

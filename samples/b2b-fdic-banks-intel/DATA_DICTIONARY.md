# Data Dictionary — US FDIC Bank Call Reports, CRE Concentration, Uninsured Deposits & M&A DB

- **Slug**: `b2b-fdic-banks-intel`
- **Vertical**: Banking, Private Capital & Financial Enforcement
- **Primary Official Source**: Federal Deposit Insurance Corporation (FDIC BankFind Suite API)
- **Total Verified Records (Base Tables)**: 28,924
- **Base Tables**: 6 (Views: 0)
- **Primary Analytical Table**: `banks_latest` (4,190 rows)
- **Date Coverage**: 2001-02-02 to 2026-11-27
- **Verification Gate**: 32/32 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `asset_tier_benchmarks` | BASE TABLE | 5 | 19 |
| `bank_failures` | BASE TABLE | 590 | 21 |
| `banks_latest` | BASE TABLE | 4,190 | 70 |
| `ma_events` | BASE TABLE | 2,270 | 18 |
| `quarterly_financials` | BASE TABLE | 21,814 | 49 |
| `state_benchmarks` | BASE TABLE | 55 | 19 |

## `asset_tier_benchmarks` (5 rows, 19 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `asset_tier` | `VARCHAR` | YES | 5 | 100.00% |
| 2 | `bank_count` | `BIGINT` | YES | 5 | 100.00% |
| 3 | `total_assets_usd` | `DOUBLE` | YES | 5 | 100.00% |
| 4 | `total_deposits_usd` | `DOUBLE` | YES | 5 | 100.00% |
| 5 | `total_equity_usd` | `DOUBLE` | YES | 5 | 100.00% |
| 6 | `total_uninsured_deposits_usd` | `DOUBLE` | YES | 5 | 100.00% |
| 7 | `total_cre_loans_usd` | `DOUBLE` | YES | 5 | 100.00% |
| 8 | `weighted_uninsured_deposit_pct` | `DOUBLE` | YES | 5 | 100.00% |
| 9 | `median_uninsured_deposit_pct` | `DOUBLE` | YES | 5 | 100.00% |
| 10 | `weighted_cre_to_equity_pct` | `DOUBLE` | YES | 5 | 100.00% |
| 11 | `median_cre_to_equity_pct` | `DOUBLE` | YES | 5 | 100.00% |
| 12 | `median_nim_pct` | `DOUBLE` | YES | 5 | 100.00% |
| 13 | `median_roa_pct` | `DOUBLE` | YES | 5 | 100.00% |
| 14 | `median_tier1_leverage_pct` | `DOUBLE` | YES | 5 | 100.00% |
| 15 | `high_cre_300pct_count` | `BIGINT` | YES | 5 | 100.00% |
| 16 | `high_uninsured_50pct_count` | `BIGINT` | YES | 5 | 100.00% |
| 17 | `unprofitable_count` | `BIGINT` | YES | 5 | 100.00% |
| 18 | `high_npl_2pct_count` | `BIGINT` | YES | 5 | 100.00% |
| 19 | `multi_flag_count` | `BIGINT` | YES | 5 | 100.00% |

## `bank_failures` (590 rows, 21 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `failure_id` | `VARCHAR` | YES | 590 | 100.00% |
| 2 | `cert` | `BIGINT` | YES | 590 | 100.00% |
| 3 | `bank_name` | `VARCHAR` | YES | 590 | 100.00% |
| 4 | `city` | `VARCHAR` | YES | 590 | 100.00% |
| 5 | `state` | `VARCHAR` | YES | 590 | 100.00% |
| 6 | `city_state` | `VARCHAR` | YES | 590 | 100.00% |
| 7 | `fail_date` | `VARCHAR` | YES | 590 | 100.00% |
| 8 | `fail_year` | `BIGINT` | YES | 590 | 100.00% |
| 9 | `insurance_fund` | `VARCHAR` | YES | 590 | 100.00% |
| 10 | `resolution_type` | `VARCHAR` | YES | 590 | 100.00% |
| 11 | `resolution_subtype` | `VARCHAR` | YES | 590 | 100.00% |
| 12 | `charter_class` | `VARCHAR` | YES | 590 | 100.00% |
| 13 | `failed_assets_thousands_usd` | `DOUBLE` | YES | 590 | 100.00% |
| 14 | `failed_assets_usd` | `DOUBLE` | YES | 590 | 100.00% |
| 15 | `failed_deposits_thousands_usd` | `DOUBLE` | YES | 590 | 100.00% |
| 16 | `failed_deposits_usd` | `DOUBLE` | YES | 590 | 100.00% |
| 17 | `estimated_dif_cost_thousands_usd` | `DOUBLE` | YES | 576 | 97.63% |
| 18 | `estimated_dif_cost_usd` | `DOUBLE` | YES | 576 | 97.63% |
| 19 | `acquirer_name` | `VARCHAR` | YES | 546 | 92.54% |
| 20 | `acquirer_city` | `VARCHAR` | YES | 546 | 92.54% |
| 21 | `acquirer_state` | `VARCHAR` | YES | 546 | 92.54% |

## `banks_latest` (4,190 rows, 70 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `cert` | `BIGINT` | YES | 4,190 | 100.00% |
| 2 | `bank_name` | `VARCHAR` | YES | 4,190 | 100.00% |
| 3 | `holding_company_raw` | `VARCHAR` | YES | 3,521 | 84.03% |
| 4 | `holding_company_normalized` | `VARCHAR` | YES | 3,521 | 84.03% |
| 5 | `rssdhcr` | `VARCHAR` | YES | 3,521 | 84.03% |
| 6 | `city` | `VARCHAR` | YES | 4,190 | 100.00% |
| 7 | `state` | `VARCHAR` | YES | 4,190 | 100.00% |
| 8 | `state_name` | `VARCHAR` | YES | 4,190 | 100.00% |
| 9 | `zip` | `VARCHAR` | YES | 4,190 | 100.00% |
| 10 | `bank_class` | `VARCHAR` | YES | 4,190 | 100.00% |
| 11 | `charter_agent` | `VARCHAR` | YES | 4,190 | 100.00% |
| 12 | `primary_regulator` | `VARCHAR` | YES | 4,190 | 100.00% |
| 13 | `specialty_group` | `VARCHAR` | YES | 4,186 | 99.90% |
| 14 | `established_date` | `VARCHAR` | YES | 4,190 | 100.00% |
| 15 | `offices_count` | `BIGINT` | YES | 4,187 | 99.93% |
| 16 | `is_community_bank` | `BIGINT` | YES | 4,176 | 99.67% |
| 17 | `latest_repdte` | `VARCHAR` | YES | 4,186 | 99.90% |
| 18 | `total_assets_thousands_usd` | `DOUBLE` | YES | 4,186 | 99.90% |
| 19 | `total_assets_usd` | `DOUBLE` | YES | 4,186 | 99.90% |
| 20 | `total_deposits_thousands_usd` | `DOUBLE` | YES | 4,186 | 99.90% |
| 21 | `total_deposits_usd` | `DOUBLE` | YES | 4,186 | 99.90% |
| 22 | `domestic_deposits_usd` | `DOUBLE` | YES | 4,186 | 99.90% |
| 23 | `total_equity_usd` | `DOUBLE` | YES | 4,176 | 99.67% |
| 24 | `asset_tier` | `VARCHAR` | YES | 4,190 | 100.00% |
| 25 | `uninsured_deposits_usd` | `DOUBLE` | YES | 4,186 | 99.90% |
| 26 | `depuna_reported_usd` | `DOUBLE` | YES | 4,186 | 99.90% |
| 27 | `insured_deposits_usd` | `DOUBLE` | YES | 4,186 | 99.90% |
| 28 | `brokered_deposits_usd` | `DOUBLE` | YES | 4,176 | 99.67% |
| 29 | `core_deposits_usd` | `DOUBLE` | YES | 4,176 | 99.67% |
| 30 | `net_loans_usd` | `DOUBLE` | YES | 4,186 | 99.90% |
| 31 | `real_estate_loans_usd` | `DOUBLE` | YES | 4,186 | 99.90% |
| 32 | `construction_loans_usd` | `DOUBLE` | YES | 4,186 | 99.90% |
| 33 | `multifamily_loans_usd` | `DOUBLE` | YES | 4,186 | 99.90% |
| 34 | `nonfarm_nonres_cre_loans_usd` | `DOUBLE` | YES | 4,186 | 99.90% |
| 35 | `ag_real_estate_loans_usd` | `DOUBLE` | YES | 4,186 | 99.90% |
| 36 | `cre_loans_usd` | `DOUBLE` | YES | 4,186 | 99.90% |
| 37 | `ci_loans_usd` | `DOUBLE` | YES | 4,186 | 99.90% |
| 38 | `consumer_loans_usd` | `DOUBLE` | YES | 4,176 | 99.67% |
| 39 | `noncurrent_loans_usd` | `DOUBLE` | YES | 4,186 | 99.90% |
| 40 | `allowance_credit_losses_usd` | `DOUBLE` | YES | 4,176 | 99.67% |
| 41 | `securities_usd` | `DOUBLE` | YES | 4,186 | 99.90% |
| 42 | `mbs_securities_usd` | `DOUBLE` | YES | 4,176 | 99.67% |
| 43 | `cash_balances_usd` | `DOUBLE` | YES | 4,186 | 99.90% |
| 44 | `net_income_usd` | `DOUBLE` | YES | 4,176 | 99.67% |
| 45 | `interest_income_usd` | `DOUBLE` | YES | 4,176 | 99.67% |
| 46 | `interest_expense_usd` | `DOUBLE` | YES | 4,176 | 99.67% |
| 47 | `uninsured_deposit_ratio_pct` | `DOUBLE` | YES | 4,186 | 99.90% |
| 48 | `uninsured_to_domestic_deposits_pct` | `DOUBLE` | YES | 4,186 | 99.90% |
| 49 | `foreign_deposit_share_pct` | `DOUBLE` | YES | 4,186 | 99.90% |
| 50 | `cre_to_equity_pct` | `DOUBLE` | YES | 4,172 | 99.57% |
| 51 | `cre_to_equity_plus_acl_pct` | `DOUBLE` | YES | 4,173 | 99.59% |
| 52 | `construction_to_equity_pct` | `DOUBLE` | YES | 4,172 | 99.57% |
| 53 | `loan_to_deposit_pct` | `DOUBLE` | YES | 4,186 | 99.90% |
| 54 | `brokered_deposit_share_pct` | `DOUBLE` | YES | 4,176 | 99.67% |
| 55 | `noncurrent_loan_ratio_pct` | `DOUBLE` | YES | 4,152 | 99.09% |
| 56 | `tier1_leverage_ratio_pct` | `DOUBLE` | YES | 4,186 | 99.90% |
| 57 | `cet1_ratio_pct` | `DOUBLE` | YES | 4,186 | 99.90% |
| 58 | `tier1_rbc_ratio_pct` | `DOUBLE` | YES | 4,186 | 99.90% |
| 59 | `nim_pct` | `DOUBLE` | YES | 4,186 | 99.90% |
| 60 | `roa_pct` | `DOUBLE` | YES | 4,186 | 99.90% |
| 61 | `roe_pct` | `DOUBLE` | YES | 4,175 | 99.64% |
| 62 | `efficiency_ratio_pct` | `DOUBLE` | YES | 4,186 | 99.90% |
| 63 | `yoy_deposit_growth_pct` | `DOUBLE` | YES | 4,172 | 99.57% |
| 64 | `yoy_asset_growth_pct` | `DOUBLE` | YES | 4,172 | 99.57% |
| 65 | `qoq_deposit_growth_pct` | `DOUBLE` | YES | 4,180 | 99.76% |
| 66 | `is_high_cre_300pct` | `BIGINT` | YES | 4,190 | 100.00% |
| 67 | `is_high_uninsured_50pct` | `BIGINT` | YES | 4,190 | 100.00% |
| 68 | `is_unprofitable` | `BIGINT` | YES | 4,190 | 100.00% |
| 69 | `is_high_npl_2pct` | `BIGINT` | YES | 4,190 | 100.00% |
| 70 | `risk_watch_flags_count` | `BIGINT` | YES | 4,190 | 100.00% |

## `ma_events` (2,270 rows, 18 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `event_id` | `VARCHAR` | YES | 2,270 | 100.00% |
| 2 | `transnum` | `BIGINT` | YES | 2,270 | 100.00% |
| 3 | `cert` | `BIGINT` | YES | 2,069 | 91.15% |
| 4 | `bank_name` | `VARCHAR` | YES | 1,059 | 46.65% |
| 5 | `event_role` | `VARCHAR` | YES | 2,270 | 100.00% |
| 6 | `changecode` | `BIGINT` | YES | 2,270 | 100.00% |
| 7 | `changecode_desc` | `VARCHAR` | YES | 2,270 | 100.00% |
| 8 | `eff_date` | `VARCHAR` | YES | 2,270 | 100.00% |
| 9 | `eff_year` | `BIGINT` | YES | 2,270 | 100.00% |
| 10 | `proc_date` | `VARCHAR` | YES | 2,270 | 100.00% |
| 11 | `state` | `VARCHAR` | YES | 2,270 | 100.00% |
| 12 | `bank_class` | `VARCHAR` | YES | 2,270 | 100.00% |
| 13 | `regulator` | `VARCHAR` | YES | 2,270 | 100.00% |
| 14 | `uninum` | `BIGINT` | YES | 2,270 | 100.00% |
| 15 | `acq_uninum` | `BIGINT` | YES | 2,270 | 100.00% |
| 16 | `out_uninum` | `BIGINT` | YES | 2,270 | 100.00% |
| 17 | `counterparty_cert` | `BIGINT` | YES | 2,067 | 91.06% |
| 18 | `counterparty_name` | `VARCHAR` | YES | 1,057 | 46.56% |

## `quarterly_financials` (21,814 rows, 49 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `cert` | `BIGINT` | YES | 21,814 | 100.00% |
| 2 | `repdte` | `VARCHAR` | YES | 21,814 | 100.00% |
| 3 | `bank_name` | `VARCHAR` | YES | 21,814 | 100.00% |
| 4 | `state` | `VARCHAR` | YES | 21,814 | 100.00% |
| 5 | `is_active_institution` | `BIGINT` | YES | 21,814 | 100.00% |
| 6 | `total_assets_thousands_usd` | `DOUBLE` | YES | 21,814 | 100.00% |
| 7 | `total_assets_usd` | `DOUBLE` | YES | 21,814 | 100.00% |
| 8 | `total_deposits_thousands_usd` | `DOUBLE` | YES | 21,814 | 100.00% |
| 9 | `total_deposits_usd` | `DOUBLE` | YES | 21,814 | 100.00% |
| 10 | `domestic_deposits_usd` | `DOUBLE` | YES | 21,814 | 100.00% |
| 11 | `total_equity_usd` | `DOUBLE` | YES | 21,729 | 99.61% |
| 12 | `uninsured_deposits_usd` | `DOUBLE` | YES | 21,814 | 100.00% |
| 13 | `depuna_reported_usd` | `DOUBLE` | YES | 21,814 | 100.00% |
| 14 | `insured_deposits_usd` | `DOUBLE` | YES | 21,814 | 100.00% |
| 15 | `brokered_deposits_usd` | `DOUBLE` | YES | 21,729 | 99.61% |
| 16 | `core_deposits_usd` | `DOUBLE` | YES | 21,729 | 99.61% |
| 17 | `net_loans_usd` | `DOUBLE` | YES | 21,814 | 100.00% |
| 18 | `real_estate_loans_usd` | `DOUBLE` | YES | 21,814 | 100.00% |
| 19 | `construction_loans_usd` | `DOUBLE` | YES | 21,814 | 100.00% |
| 20 | `multifamily_loans_usd` | `DOUBLE` | YES | 21,814 | 100.00% |
| 21 | `nonfarm_nonres_cre_loans_usd` | `DOUBLE` | YES | 21,814 | 100.00% |
| 22 | `ag_real_estate_loans_usd` | `DOUBLE` | YES | 21,814 | 100.00% |
| 23 | `cre_loans_usd` | `DOUBLE` | YES | 21,814 | 100.00% |
| 24 | `ci_loans_usd` | `DOUBLE` | YES | 21,814 | 100.00% |
| 25 | `consumer_loans_usd` | `DOUBLE` | YES | 21,729 | 99.61% |
| 26 | `noncurrent_loans_usd` | `DOUBLE` | YES | 21,814 | 100.00% |
| 27 | `allowance_credit_losses_usd` | `DOUBLE` | YES | 21,729 | 99.61% |
| 28 | `securities_usd` | `DOUBLE` | YES | 21,814 | 100.00% |
| 29 | `mbs_securities_usd` | `DOUBLE` | YES | 21,729 | 99.61% |
| 30 | `cash_balances_usd` | `DOUBLE` | YES | 21,814 | 100.00% |
| 31 | `net_income_usd` | `DOUBLE` | YES | 21,729 | 99.61% |
| 32 | `interest_income_usd` | `DOUBLE` | YES | 21,729 | 99.61% |
| 33 | `interest_expense_usd` | `DOUBLE` | YES | 21,729 | 99.61% |
| 34 | `uninsured_deposit_ratio_pct` | `DOUBLE` | YES | 21,520 | 98.65% |
| 35 | `uninsured_to_domestic_deposits_pct` | `DOUBLE` | YES | 21,520 | 98.65% |
| 36 | `foreign_deposit_share_pct` | `DOUBLE` | YES | 21,520 | 98.65% |
| 37 | `cre_to_equity_pct` | `DOUBLE` | YES | 21,719 | 99.56% |
| 38 | `cre_to_equity_plus_acl_pct` | `DOUBLE` | YES | 21,722 | 99.58% |
| 39 | `construction_to_equity_pct` | `DOUBLE` | YES | 21,719 | 99.56% |
| 40 | `loan_to_deposit_pct` | `DOUBLE` | YES | 21,520 | 98.65% |
| 41 | `brokered_deposit_share_pct` | `DOUBLE` | YES | 21,440 | 98.29% |
| 42 | `noncurrent_loan_ratio_pct` | `DOUBLE` | YES | 21,351 | 97.88% |
| 43 | `tier1_leverage_ratio_pct` | `DOUBLE` | YES | 21,814 | 100.00% |
| 44 | `cet1_ratio_pct` | `DOUBLE` | YES | 21,814 | 100.00% |
| 45 | `tier1_rbc_ratio_pct` | `DOUBLE` | YES | 21,814 | 100.00% |
| 46 | `nim_pct` | `DOUBLE` | YES | 21,814 | 100.00% |
| 47 | `roa_pct` | `DOUBLE` | YES | 21,814 | 100.00% |
| 48 | `roe_pct` | `DOUBLE` | YES | 21,722 | 99.58% |
| 49 | `efficiency_ratio_pct` | `DOUBLE` | YES | 21,814 | 100.00% |

## `state_benchmarks` (55 rows, 19 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `state` | `VARCHAR` | YES | 55 | 100.00% |
| 2 | `bank_count` | `BIGINT` | YES | 55 | 100.00% |
| 3 | `total_assets_usd` | `DOUBLE` | YES | 55 | 100.00% |
| 4 | `total_deposits_usd` | `DOUBLE` | YES | 55 | 100.00% |
| 5 | `total_equity_usd` | `DOUBLE` | YES | 55 | 100.00% |
| 6 | `total_uninsured_deposits_usd` | `DOUBLE` | YES | 55 | 100.00% |
| 7 | `total_cre_loans_usd` | `DOUBLE` | YES | 55 | 100.00% |
| 8 | `weighted_uninsured_deposit_pct` | `DOUBLE` | YES | 55 | 100.00% |
| 9 | `median_uninsured_deposit_pct` | `DOUBLE` | YES | 55 | 100.00% |
| 10 | `weighted_cre_to_equity_pct` | `DOUBLE` | YES | 55 | 100.00% |
| 11 | `median_cre_to_equity_pct` | `DOUBLE` | YES | 55 | 100.00% |
| 12 | `median_nim_pct` | `DOUBLE` | YES | 55 | 100.00% |
| 13 | `median_roa_pct` | `DOUBLE` | YES | 55 | 100.00% |
| 14 | `median_tier1_leverage_pct` | `DOUBLE` | YES | 55 | 100.00% |
| 15 | `high_cre_300pct_count` | `BIGINT` | YES | 55 | 100.00% |
| 16 | `high_uninsured_50pct_count` | `BIGINT` | YES | 55 | 100.00% |
| 17 | `unprofitable_count` | `BIGINT` | YES | 55 | 100.00% |
| 18 | `high_npl_2pct_count` | `BIGINT` | YES | 55 | 100.00% |
| 19 | `multi_flag_count` | `BIGINT` | YES | 55 | 100.00% |

# Data Dictionary — US FDA Warning Letters, cGMP Violations & Recall Enforcement Links DB

- **Slug**: `b2b-fda-intel`
- **Vertical**: Healthcare, Pharma & Biotech
- **Primary Official Source**: U.S. Food & Drug Administration (FDA Warning Letters & Enforcement)
- **Total Verified Records (Base Tables)**: 1,877
- **Base Tables**: 3 (Views: 0)
- **Primary Analytical Table**: `warning_letters` (455 rows)
- **Date Coverage**: 2024-01-26 to 2026-12-15
- **Verification Gate**: 13,607/13,607 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `enforcement_links` | BASE TABLE | 327 | 13 |
| `violations` | BASE TABLE | 1,095 | 10 |
| `warning_letters` | BASE TABLE | 455 | 12 |

## `enforcement_links` (327 rows, 13 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `link_id` | `VARCHAR` | YES | 327 | 100.00% |
| 2 | `letter_id` | `VARCHAR` | YES | 327 | 100.00% |
| 3 | `openfda_domain` | `VARCHAR` | YES | 327 | 100.00% |
| 4 | `recall_number` | `VARCHAR` | YES | 327 | 100.00% |
| 5 | `event_id` | `VARCHAR` | YES | 327 | 100.00% |
| 6 | `recalling_firm` | `VARCHAR` | YES | 327 | 100.00% |
| 7 | `classification` | `VARCHAR` | YES | 327 | 100.00% |
| 8 | `status` | `VARCHAR` | YES | 327 | 100.00% |
| 9 | `report_date` | `VARCHAR` | YES | 327 | 100.00% |
| 10 | `recall_initiation_date` | `VARCHAR` | YES | 327 | 100.00% |
| 11 | `reason_for_recall` | `VARCHAR` | YES | 327 | 100.00% |
| 12 | `match_confidence` | `VARCHAR` | YES | 327 | 100.00% |
| 13 | `source_api` | `VARCHAR` | YES | 327 | 100.00% |

## `violations` (1,095 rows, 10 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `violation_id` | `VARCHAR` | YES | 1,095 | 100.00% |
| 2 | `letter_id` | `VARCHAR` | YES | 1,095 | 100.00% |
| 3 | `cfr_citations` | `VARCHAR` | YES | 1,095 | 100.00% |
| 4 | `statutory_citations` | `VARCHAR` | YES | 1,095 | 100.00% |
| 5 | `violation_category` | `VARCHAR` | YES | 1,095 | 100.00% |
| 6 | `severity_signal` | `VARCHAR` | YES | 1,095 | 100.00% |
| 7 | `root_cause_summary` | `VARCHAR` | YES | 1,095 | 100.00% |
| 8 | `required_remediation` | `VARCHAR` | YES | 1,095 | 100.00% |
| 9 | `verbatim_quote` | `VARCHAR` | YES | 1,095 | 100.00% |
| 10 | `quote_char_offset` | `BIGINT` | YES | 1,095 | 100.00% |

## `warning_letters` (455 rows, 12 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `letter_id` | `VARCHAR` | YES | 455 | 100.00% |
| 2 | `company_name` | `VARCHAR` | YES | 455 | 100.00% |
| 3 | `issuing_office` | `VARCHAR` | YES | 455 | 100.00% |
| 4 | `issue_date` | `VARCHAR` | YES | 455 | 100.00% |
| 5 | `posted_date` | `VARCHAR` | YES | 455 | 100.00% |
| 6 | `closeout_date` | `VARCHAR` | YES | 37 | 8.13% |
| 7 | `product_category` | `VARCHAR` | YES | 455 | 100.00% |
| 8 | `facility_country` | `VARCHAR` | YES | 455 | 100.00% |
| 9 | `subject` | `VARCHAR` | YES | 455 | 100.00% |
| 10 | `overall_severity` | `VARCHAR` | YES | 455 | 100.00% |
| 11 | `source_url` | `VARCHAR` | YES | 455 | 100.00% |
| 12 | `raw_sha256` | `VARCHAR` | YES | 455 | 100.00% |

# Data Dictionary — US HHS OCR HIPAA Breach Enforcement, CAPs & Financial Settlements DB

- **Slug**: `b2b-hipaa-intel`
- **Vertical**: Healthcare, Pharma & Biotech
- **Primary Official Source**: U.S. Dept. of Health & Human Services (HHS OCR)
- **Total Verified Records (Base Tables)**: 1,292
- **Base Tables**: 3 (Views: 0)
- **Primary Analytical Table**: `hipaa_actions` (160 rows)
- **Date Coverage**: 2008-07-16 to 2026-12-17
- **Verification Gate**: 7,173/7,173 PASS (100.0%)

## Table Inventory

| Table | Type | Rows | Columns |
|---|---|---:|---:|
| `cfr_links` | BASE TABLE | 629 | 3 |
| `hipaa_actions` | BASE TABLE | 160 | 19 |
| `hipaa_obligations_and_findings` | BASE TABLE | 503 | 7 |

## `cfr_links` (629 rows, 3 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `action_id` | `VARCHAR` | YES | 629 | 100.00% |
| 2 | `cfr_section` | `VARCHAR` | YES | 629 | 100.00% |
| 3 | `rule_family` | `VARCHAR` | YES | 629 | 100.00% |

## `hipaa_actions` (160 rows, 19 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `action_id` | `VARCHAR` | YES | 160 | 100.00% |
| 2 | `announcement_date` | `VARCHAR` | YES | 160 | 100.00% |
| 3 | `year` | `BIGINT` | YES | 160 | 100.00% |
| 4 | `entity_name` | `VARCHAR` | YES | 160 | 100.00% |
| 5 | `entity_type` | `VARCHAR` | YES | 160 | 100.00% |
| 6 | `entity_state` | `VARCHAR` | YES | 100 | 62.50% |
| 7 | `action_type` | `VARCHAR` | YES | 160 | 100.00% |
| 8 | `enforcement_initiative` | `VARCHAR` | YES | 160 | 100.00% |
| 9 | `settlement_or_cmp_usd` | `BIGINT` | YES | 159 | 99.38% |
| 10 | `individuals_affected` | `BIGINT` | YES | 46 | 28.75% |
| 11 | `ransomware_or_hacking` | `BOOLEAN` | YES | 160 | 100.00% |
| 12 | `has_cap` | `BOOLEAN` | YES | 160 | 100.00% |
| 13 | `cap_duration_years` | `DOUBLE` | YES | 60 | 37.50% |
| 14 | `cfr_citations` | `VARCHAR` | YES | 160 | 100.00% |
| 15 | `source_url` | `VARCHAR` | YES | 160 | 100.00% |
| 16 | `raw_file` | `VARCHAR` | YES | 160 | 100.00% |
| 17 | `raw_sha256` | `VARCHAR` | YES | 160 | 100.00% |
| 18 | `summary_verbatim_quote` | `VARCHAR` | YES | 160 | 100.00% |
| 19 | `summary_quote_char_offset` | `BIGINT` | YES | 160 | 100.00% |

## `hipaa_obligations_and_findings` (503 rows, 7 columns)

| # | Column | DuckDB Type | Nullable | Non-Null Rows | Completeness % |
|---:|---|---|---|---:|---:|
| 1 | `item_id` | `VARCHAR` | YES | 503 | 100.00% |
| 2 | `action_id` | `VARCHAR` | YES | 503 | 100.00% |
| 3 | `item_type` | `VARCHAR` | YES | 503 | 100.00% |
| 4 | `category` | `VARCHAR` | YES | 503 | 100.00% |
| 5 | `description` | `VARCHAR` | YES | 503 | 100.00% |
| 6 | `verbatim_quote` | `VARCHAR` | YES | 503 | 100.00% |
| 7 | `quote_char_offset` | `BIGINT` | YES | 503 | 100.00% |

---
name: free-ad-audit
description: "Read-only cross-platform ad audit guide for wasted spend, ROAS, pacing, tracking truth, creative fatigue, and structure hygiene. Reuses existing scoped skills without mutating live accounts."
---

# Free Ad Audit (Read-Only Router)

Orchestrates safe, read-only performance, tracking, creative, and structure audits across connected ad platforms via Synter MCP. Never mutates campaigns, budgets, bids, negatives, audiences, or pixels; outputs prioritized findings for human review.

## 1. Workspace & Account Selection (Mandatory First Step)

Never hardcode workspace, customer, or account IDs, and never guess why a workspace looks empty.

1. **Verify workspace context**: Call `get_workspaces()` when the user names a client/team workspace or when initial reads return empty balances or zero accounts. If the connection points to the wrong workspace, switch via `update active workspace (read-only advisory) (workspace="<id or exact name>")`.
2. **Inventory connected platforms**: Call `get_connection_status()` and `list_connected_accounts()` (hosted MCP, paginated via `page`/`limit`) or `list ad accounts (read-only advisory) ()` (stdio alias). Record each platform's status (`ACTIVE`, `EXPIRED`, `REVOKED`, or missing).
3. **Disambiguate multiple accounts**: When a platform has multiple ad accounts or returns unexpected zeros, call `verify_platform_accounts()` (hosted) to check whether the primary default account is dormant while a sibling account has active spend. Pass an explicit `account id` (or `customer id` in `run_gaql_query`) to per-platform reads, or switch the workspace primary via `select account (read-only advisory) (platform="...", account id="...")`.

## 2. Unavailable / Disconnected vs. Verified Zero (Reporting Rule)

Never collapse missing, errored, or disconnected metrics into `$0` spend or `0` conversions:

| Observed State | Meaning | Required Output |
|---|---|---|
| Platform absent from `get_connection_status()` | Not connected in active workspace | Report `Not connected` (`N/A`); omit from totals |
| Connection `EXPIRED`/`REVOKED` or read returns `401`/`403`/`error`/`no performance read` | Auth, permission, or API read failure | Report `Unavailable` with exact status/error; do not report `0` |
| Platform read omits a metric (`null`/`None`) | Platform endpoint does not report that field | Keep `null` / `N/A`; note `partial metrics` on blended sums |
| `ACTIVE` connection + successful read + `spend == 0` (after `verify_platform_accounts()`) | Verified zero delivery in date window | Report `$0.00` spend (`Verified 0`) |
| `ACTIVE` spend > 0 + `conversions == 0` | Ambiguous until tracking & objective checked | Check `get_pixel_health()` / `diagnose tracking (read-only advisory) ()` and campaign objective (`AWARENESS`/`REACH` vs `CONVERSION`) before calling it waste |

## 3. Reuse Existing Scoped Read-Only Skills (Six Workflows)

Do not duplicate specialized audit logic inline. Route each of the 6 read-only workflows (mirrored in `open-source/synter-ads-mcp/prompts/AUDIT_PROMPTS.md`) to the existing scoped skill and real MCP tools:

| # | Workflow | Reused Scoped Skills | Real Read-Only MCP Tools |
|---|---|---|---|
| 1 | **Wasted Spend & Placement Leaks** | `google-wasted-spend-finder`, `cross-platform-account-audit` | `get_paid_media_report`, `run_gaql_query` (`search term view`, `keyword view`), `audit_campaign_waste` |
| 2 | **Multi-Platform ROAS & Unit Economics** | `roas-calculator`, `campaign-analysis-grounding` | `get_paid_media_report`, `get performance`, `list_campaigns` (inspect `bidding strategy type` first), `forecast_campaign` |
| 3 | **Budget Pacing & Spend Anomalies** | `budget-pacing`, `anomaly-detector` | `get_paid_media_report`, `get_daily_spend`, `get performance` (stdio also has `pacing report`) |
| 4 | **Tracking, Pixel & Attribution Truth** | `conversion-health`, `conversion-tracking` | `get_pixel_health`, `verify pixel ownership`, `ga4_get_report`, `ga4_get_conversions`, `get_spend_reconciliation` (stdio: `diagnose tracking`, `list conversions`) |
| 5 | **Creative Fatigue & Placement Audit** | `creative-fatigue-detector`, `meta-ads-placement-audit`, `rsa-headline-diversity-audit` | `get performance` (`level="ad"` where supported), `run_gaql_query` (`ad group ad`), `audit_campaign_waste` |
| 6 | **Campaign Structure & Channel Hygiene** | `campaign-structure-auditor`, `auditing-performance-max`, `utm-builder` | `audit_account_structure`, `list_campaigns`, `run_gaql_query` (Search / PMax / RSA coverage) |

## 4. Tool Surface & Parameter Notes

- **Cross-platform baseline**: On hosted MCP, prefer `get_paid_media_report(days=30)` (supports optional `platform`, `days` 1-365) because it keeps unqueried/errored accounts distinct from zero and preserves `partial metrics`. On stdio MCP, call `list ad accounts (read-only advisory) ()` then `get performance (read-only advisory) (platform=..., date range="LAST_30_DAYS")` per connected platform.
- **Per-platform drill-down**: `get performance` accepts `platform` (required), `date range` (`TODAY`, `YESTERDAY`, `LAST_7_DAYS`, `LAST_30_DAYS`, `THIS_MONTH`, `LAST_MONTH`), `start date`/`end date` (`YYYY-MM-DD`), `level`, `campaign id`, `limit`, `offset`, plus `account id` on hosted MCP. Note that `campaign id`, `level`, and pagination support vary by platform; check tool errors instead of assuming universal support.
- **Google-specific deep queries**: Use `run_gaql_query` (`SELECT ...`) with `account id`/`customer id` on hosted MCP (never pass an MCC manager ID when querying campaign/search-term metrics). Exclude partial `"today"` rows when evaluating CVR or anomaly baselines to avoid attribution lag false positives.
- **Read-only guarantee**: Never call write tools (`pause campaign`, `update campaign budget`, `add negative keywords`, `select account` unless the user explicitly asks to switch primary account, etc.) during an audit. Present exact entity IDs, verified metrics, and recommended actions in a structured summary table.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).

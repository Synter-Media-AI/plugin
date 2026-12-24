---
name: dv360-mcp
description: "Create, inspect, and update Display & Video 360 campaigns, insertion orders, line items, and DBM reports via DV360 API v4 scripts. Use when the user asks to build non-serving DV360 trees, update IO budgets or flight dates, target CTV DRAX inventory, or pull DV360 metrics; do not use for 1,000-row batch uploads (use dv360-sdf-bulk-ops) or direct creative file uploads."
---

# Display & Video 360 (DV360) MCP

Manage programmatic Display, Online Video, Audio, and CTV (including Hulu/Disney+ via DRAX Direct) hierarchies (`Partner -> Advertiser -> Campaign -> Insertion Order -> Line Item`) and DBM v2 reports against `displayvideo.googleapis.com/v4` via `run ppc script`.

## Hard Safety & Structural Rules - Read First

1. **Non-serving status on every create + mandatory readback**:
   - Pass explicit non-serving statuses at every level (status does **not** inherit downward):
     - `dv360 create campaign`: `--entity-status ENTITY_STATUS_PAUSED` (`DRAFT` is invalid on DV360 campaigns).
     - `dv360 create insertion order`: `--entity-status ENTITY_STATUS_DRAFT` (never leave an IO `ACTIVE` just because its line item is draft - active IOs hold live budget segments).
     - `dv360 create line item`: `--entity-status ENTITY_STATUS_DRAFT`.
   - **Readback after every create**: Inspect `entity status` on the create response AND list back the tree (`dv360 list insertion orders`, `dv360 list line items`). If anything returned `ENTITY_STATUS_ACTIVE` unexpectedly, immediately pause it (`dv360 pause campaign`, `dv360 update insertion order`, `dv360 update line item`) and notify the user.
2. **Budgets live on Insertion Orders, never Campaigns**: Campaigns hold flight dates and goals only. Total planned spend comes from IO budget segments (`1 USD = 1,000,000 micros`); a line item's `maxAmount` is an allocation within its parent IO.
3. **Currency flag exclusivity**: Pass `--budget-amount 1000.00` **OR** `--budget-amount-micros 1000000000` (and `--bid-amount` **OR** `--bid-amount-micros`) - never pass both in one call.
4. **Creative boundary**: No `dv360 create creative` script exists in the whitelist. Build the `Campaign -> IO -> Line Item` tree here, and state clearly that creative upload/association happens in the DV360 UI or via `dv360-sdf-bulk-ops`. (Note: SA360 and CM360 are read-only and cannot mutate DV360 flights.)

## Prerequisites & Inputs

- Active `DV360` Nango connection (`DV360_PARTNER_ID` / `DV360_ADVERTISER_ID`). Discover advertisers first via `dv360 list advertisers` if `--advertiser-id` is unknown; send disconnected workspaces to `/settings/credentials`.

---

## Available Scripts & In-Place Updates

Edit live DV360 entities in place - never recreate a campaign or IO to change pacing, dates, or budget:

| Scope | Scripts & Key Operations |
|-------|--------------------------|
| **Advertisers & Campaigns** | `dv360 list advertisers`, `dv360 list campaigns`, `dv360 create campaign`, `dv360 pause campaign` (`--action pause` / activate) |
| **Insertion Orders** | `dv360 list insertion orders`, `dv360 create insertion order`, `dv360 update insertion order` (pause, enable, archive, budget, pacing, or `--action update-flight --start-date YYYY-MM-DD --end-date YYYY-MM-DD`), `dv360 update io budget` (`--total-budget` on single active segment, or `--start` + `--end` to replace segments) |
| **Line Items** | `dv360 list line items`, `dv360 create line item`, `dv360 update line item` (status, budget, bid) |
| **Reporting** | `pull dv360` (`--days 30`, async DBM IO-level performance report) |

---

## Execution Workflow: Full Non-Serving Campaign Tree Build

### Step 1: Discover Advertiser & Inspect Existing Entities
```json
{"script name": "dv360 list advertisers", "platform": "DV360", "args": []}
{"script name": "dv360 list campaigns", "platform": "DV360", "args": ["--advertiser-id", "12345"]}
```

### Step 2: Create Paused Campaign -> Draft IO -> Draft Line Item (Sequentially)
```json
{
  "script name": "dv360 create campaign",
  "platform": "DV360",
  "args": [
    "--display-name", "TOF | DV360 | Display | 2026-Q3",
    "--campaign-goal-type", "CAMPAIGN_GOAL_TYPE_BRAND_AWARENESS",
    "--performance-goal-type", "PERFORMANCE_GOAL_TYPE_CPM",
    "--performance-goal-amount-micros", "4500000",
    "--start-date", "2026-09-01", "--end-date", "2026-09-30",
    "--entity-status", "ENTITY_STATUS_PAUSED",
    "--frequency-cap-max-impressions", "5",
    "--time-unit", "TIME_UNIT_DAYS", "--time-unit-count", "7"
  ]
}
```
```json
{
  "script name": "dv360 create insertion order",
  "platform": "DV360",
  "args": [
    "--campaign-id", "<CAMPAIGN_ID>",
    "--display-name", "TOF | DV360 | Display | IO | Prospecting",
    "--insertion-order-type", "INSERTION_ORDER_TYPE_STANDARD",
    "--entity-status", "ENTITY_STATUS_DRAFT",
    "--budget-amount", "25000.00",
    "--pacing-period", "PACING_PERIOD_FLIGHT", "--pacing-type", "PACING_TYPE_EVEN",
    "--start-date", "2026-09-01", "--end-date", "2026-09-30",
    "--kpi-type", "KPI_TYPE_CPM", "--kpi-amount-micros", "4500000"
  ]
}
```
```json
{
  "script name": "dv360 create line item",
  "platform": "DV360",
  "args": [
    "--insertion-order-id", "<IO_ID>",
    "--display-name", "TOF | DV360 | Display | LI | US | InMarket",
    "--line-item-type", "LINE_ITEM_TYPE_DISPLAY_DEFAULT",
    "--entity-status", "ENTITY_STATUS_DRAFT",
    "--budget-amount", "25000.00",
    "--bid-type", "fixed", "--bid-amount", "4.50",
    "--pacing-period", "PACING_PERIOD_DAILY", "--pacing-type", "PACING_TYPE_EVEN",
    "--daily-max-amount", "1000.00",
    "--contains-eu-political-ads", "DOES_NOT_CONTAIN_EU_POLITICAL_ADVERTISING"
  ]
}
```

### Step 3: Read Back Tree & Gate Live Activation
Call `dv360 list insertion orders` and `dv360 list line items` to verify every `entityStatus` is non-serving before reporting IDs. Enabling `ENTITY_STATUS_ACTIVE` or updating live IO budgets (`dv360 update io budget`) requires explicit user approval.

---

## Error Recovery & Fallback

- **0 or >1 active budget segments on `dv360 update io budget`**: Amount-only updates fail when segment selection is ambiguous - pass explicit `--start YYYY-MM-DD` and `--end YYYY-MM-DD`.
- **`401` / `403` / `NO_ADVERTISER_IDS` / `429` / Report timeout**: Reconnect at `/settings/credentials` (`401`), verify Standard/Admin DV360 role (`403`) or Partner ID (`NO_ADVERTISER_IDS`), rely on backoff (`429`), or narrow DBM date/dimension scope on report timeouts.

## Reference Documentation

- DV360 Targeting, DBM Reporting, CTV Isolation & Creative Specs
- Companion skills: `dv360-sdf-bulk-ops`, `dv360-reach-frequency-planner`, `synthetic-media-disclosure`
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).

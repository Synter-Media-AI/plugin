---
name: budget-pacing
description: "Reconciles planned campaign budgets from BigQuery synter pacing plan or Google Sheets against live spend to flag over or under-pacing. Use when checking monthly or flight pacing, projecting end-of-period spend, or proposing daily budget adjustments to hit plan; recommend-only by default."
---

# Budget Pacing

Reconciles **planned period budgets** against **live cross-platform spend**, computes end-of-period projections, and recommends bounded daily budget adjustments so every flight lands on plan. **Recommend-only by default** (`approval: required`); scheduled instances start paused until an admin explicitly resumes them.

> **Google Scope Invariant**: Never request restricted `drive` or `drive.readonly` scopes. Prefer read-only dataset-allowlisted **BigQuery** (`synter pacing plan`); use `drive.file` Picker-attached Google Sheets strictly as the legacy fallback when no warehouse is connected.

## Execution Workflow

### Step 1: Load the Authoritative Pacing Plan
#### Path A - BigQuery First (Preferred)
1. Call `describe bigquery schema` (no args) to inspect allowlisted datasets, then verify columns via `describe bigquery schema (read-only advisory) (dataset=..., table="synter pacing plan")`.
2. Run `query bigquery` with **`dry run=true`** first to verify scanned bytes, then execute:
   ```sql
   SELECT period start, period end, platform, account id, campaign id,
          campaign name, planned budget, currency
   FROM `<project>.<dataset>.synter pacing plan`
   WHERE CURRENT_DATE() BETWEEN period start AND period end
   ORDER BY platform, account id, campaign name
   ```
- **Missing View Recovery**: Never guess arbitrary customer warehouse tables. Provide this contract view template instead:
  ```sql
  CREATE VIEW `<project>.<dataset>.synter pacing plan` AS
  SELECT DATE '2026-10-01' AS period start, DATE '2026-10-31' AS period end,
         'google' AS platform, '123456789' AS account id, '<CAMPAIGN_ID>' AS campaign id,
         'US_Brand_Search' AS campaign name, NUMERIC '15000.00' AS planned budget, 'USD' AS currency;
  ```

#### Path B - Picker-Attached Google Sheet (Legacy Fallback Only)
When no BigQuery connection exists, call `list google drive files` and `read google drive file (read-only advisory) (file id=...)`. Map columns by case-insensitive header text (never hard-coded column letters) across `platform`, `account`, `campaign`, `planned budget`, `actual spend`, and `period`; skip blank/subtotal rows and ask the user to confirm any ambiguous column mapping before computing pace.

### Step 2: Pull Live Period-to-Date Actuals
Query period-to-date spend via connected `pull-action-ads-performance` tools and cross-check coverage against `query ad metrics`.
- **Join & Non-Fabrication Checkpoint**: Join on `platform + account id + campaign id` (fall back to unique `campaign name` only with explicit disclosure). Verify `currency` matches before comparing numbers. If a planned platform is disconnected, report **`actuals unavailable - platform not connected`** - never fabricate `$0.00` spend.

### Step 3: Compute Pacing Index & Bounded Recommendations
```text
elapsed fraction = days elapsed / days in period
expected spend   = planned budget * elapsed fraction
pace index       = actual spend / expected spend      # 1.00 = on pace
projected eop    = actual spend / elapsed fraction
```

| `pace index` | State | Action |
|---|---|---|
| `>= 1.20` | Over-pacing | Trim daily budget so `projected eop ≈ planned budget` |
| `>= 1.05 and < 1.20` | Slightly hot | Trim daily budget proportionally |
| `>= 0.95 and < 1.05` | On pace | Hold current daily budget |
| `>= 0.80 and < 0.95` | Slightly soft | Lift daily budget within `kill-scale-rules` step cap |
| `< 0.80` | Under-pacing | Lift daily budget up to step cap; flag if full recovery is unreachable |

### Step 4: Approval Gate & Post-Update Readback
Surface the pacing table in-thread (and Slack when `notify channels` is configured). Only after explicit user approval (or an explicitly relaxed schedule mode), apply changes via `update campaign budget` / `optimize budget` honoring `kill-scale-rules` max-step caps (for CPA-driven cuts, use `budget-optimizer`), then re-read campaign budgets to confirm persistence.

## Pacing Report Example

| Platform | Campaign | Planned | Expected | Actual | Pace Index | Projected EOP | Recommended Daily Budget |
|---|---|---|---|---|---|---|---|
| Google | `US_Brand_Search` | $15,000 | $7,500 | $9,300 | `1.24` (Over) | $18,600 | `$490 -> $380/day` (Requires approval) |
| LinkedIn | `Enterprise_ABM` | $10,000 | $5,000 | - | Unavailable | - | Reconnect LinkedIn account |
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).

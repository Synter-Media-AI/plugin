---
name: building-campaign-dashboards
description: "Builds and arranges live Campaign IDE dashboards with reconciled KPI cards, funnels, experiment views, and creative or page tables. Use when creating, updating, or laying out Campaign IDE dashboard widgets across ad platforms, GA4, PostHog, and CRM truth; never fabricate missing metrics."
---

# Building Campaign Dashboards

Builds live, source-bound Campaign IDE dashboards that answer five operator questions: what happened, where the funnel broke, which source is authoritative, what experiment is running, and what decision is due next.

Load the bundled layout and blueprint references when composing a board:
- **View Compositions (Executive, Funnel, Experiment, Creative × Page, PMax, Pacing)** → references/dashboard-blueprints.md
- **1240px / 8px-Grid Band Geometry** → references/standard-report-structure.md

## Mandatory 6-Step Build Loop

1. **Inspect Existing Board First**: Call `dashboard list widgets` before inserting anything. Update existing widgets that already cover the requested slice instead of creating duplicate cards or tables.
2. **Enumerate All Accounts & Conversion-Lag Windows**: Discover every connected account, exhaust pagination, and query exact `7d`, `30d`, and extended lag windows (`conversion window days`: `30`, `60`, `90`, up to `730`). Never populate any widget from memory or static text.
3. **Reconcile Live Data Sources Before Selecting Visuals**:
   - **Ad Platform APIs**: Live delivery, spend, clicks, and provider-reported conversions.
   - **Timescale/warehouse** (`query ad metrics`, `get top creatives`, `get top landing pages`, `get pipeline performance`): Normalized cross-channel spend, creative hit rates, landing-page ROAS, and >7d lag cohorts.
   - **GA4**: Sessions, engaged sessions, and web key events.
   - **PostHog**: Product activation, funnel progression, and retention cohorts.
   - **CRM/billing** (`get pipeline performance`, `get product purchase truth`, `get signup attribution`): Qualified MQL/SQL pipeline, paying customers, and received cash revenue.
4. **Stamp Provenance on Every Widget**: Include exact date window, authoritative source reader, `refreshed at` timestamp, denominator, and attribution basis. Explicitly label static rule-based platform conversion values as `synthetic`.
5. **Insert & Arrange on the 1240px / 8px Grid in One Pass**:
   - Insert/update widgets using dedicated `insert-action` tools (`insert kpi row`, `insert spend chart`, `insert custom bar chart`, `insert custom donut chart`, `insert conversion funnel`, `insert custom funnel`, `insert custom table`, `insert creative table`, `insert landing page table`, `insert journey sankey`, `insert insight card`, `insert approval queue`).
   - Call `dashboard list widgets` again to collect **all** widget IDs on the page, then execute **one complete `dashboard arrange` call** specifying non-overlapping coordinates (`1240px` width, `8px` grid, `24px` gaps per references/standard-report-structure.md). Omitted widgets keep stale coordinates and cause overlaps.
6. **Post-Arrange Verification Checkpoint**: Verify row totals against the source query for the exact date boundary, check empty/truncated states, and place mutating recommendations strictly inside a full-width bottom `insert approval queue` widget (never auto-mutating campaigns from a dashboard build).

## Widget Selection & High-Volume Table Rules

| Operator Need | Required Widget Tool | Guardrail |
|---|---|---|
| Top-level KPIs | `insert kpi row` | Up to four 292×220 KPI cards per row; 6 KPIs = 2 rows of 3 |
| Spend / KPI over time | `insert spend chart` / line chart | Never use pie/donut charts for time series |
| Channel / segment rank | `insert custom bar chart` | Align window boundaries across all compared channels |
| Share split (2-6 buckets) | `insert custom donut chart` | Use bar/table instead if >6 categories |
| Stage drop-off | `insert conversion funnel` / `insert custom funnel` | Include stage count, step conversion %, denominator, and lag |
| Multi-path flow | `insert journey sankey` | Only when path counts are additive and verified; else use funnel/table |
| Creatives / Landing Pages | `insert creative table` / `insert landing page table` | Full-width (`1240×410`) thumbnail rows, never side-by-side card walls |
| Diagnosis / Pending Actions | `insert insight card` + `insert approval queue` | 3 insight cards across (`397×220`); approval queue last (`1240×360`) |

**High-Volume Creative & Landing-Page Binding**:
- For workspaces with hundreds of creatives or landing pages, request up to 500 rows sorted with active tests, anomalies, and highest spend first, showing `spend` and `sample size` columns **before** rate metrics (`CTR`, `CVR`, `ROAS`).
- Pass exact `days`, `platform`, `limit`, `sort by`, `source`, and `refreshed at` (plus `page source` as `'synter'`, `'site'`, or `'all'` on landing-page tables - never mix sources on refresh when built from one).
- If the underlying dataset exceeds 500 rows, label the widget as truncated with the active filter - never label a capped query complete.

## Data Truth & Failure Recovery Gates

- **True Financial Metrics**: `True CAC = total ad spend / verified paying customers`; `Cash ROAS / MER = received billing/CRM revenue / total ad spend` (never flat synthetic pixel values).
- **Disagreement Transparency**: When ad-platform conversions and GA4/CRM counts diverge, display both columns and a reconciliation delta rather than picking the more flattering number.
- **Zero Fabrication on Missing or Failed Sources**: If GA4, PostHog, CRM, or an ad account fails to respond or is disconnected, render the state as `not connected` or `unavailable` (or stale with last-read timestamp) - **never** coerce missing or failed source reads to `0`! Refuse custom metric widgets that lack a supported live source binding.

## Example Layout Sequence (Executive Control Board)

1. `insert kpi row` (`y=0`, `4 × 292×220`): Verified Customers, Total Spend, True CAC, Monthly Pacing %.
2. `insert insight card` (`x=0, y=244, 400×220`) + `insert spend chart` (`x=424, y=244, 816×220`): Pacing status + Plan vs Actual daily spend.
3. `insert conversion funnel` (`x=0, y=488, 608×390`) + `insert custom table` (`x=632, y=488, 608×390`): Click → Session → Signup → Paying Customer funnel + Source Reconciliation table.
4. `insert creative table` (`x=0, y=902, 1240×410`) + `insert approval queue` (`x=0, y=1336, 1240×360`), finalized with a single `dashboard arrange` call covering all 8 widget IDs.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).

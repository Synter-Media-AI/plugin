---
name: home-depot-ads-mcp
description: "Audit Home Depot Retail Media+ performance, spend reconciliation, and ROAS via Synter MCP (read-only)."
---

# Home Depot Ads / Retail Media+ (Read-Only MCP)

Evaluate Home Depot retail media spend, sales return, and cross-channel parity. This plugin surface is read-only; live campaign edits run in the full Synter product at https://synterai.com/pricing.

## Workflow

1. Confirm workspace and connection with `list_connected_accounts`.
2. Pull campaign metrics via `pull_home_depot_ads_performance` for a stated date range.
3. Reconcile reported spend and conversions against blended channel totals using `get_paid_media_report` and `get_spend_reconciliation`.

## Output Checklist

- Account identity, date range, and attribution window.
- Spend, impressions, clicks, attributed sales, ROAS, and CPC by campaign where available.
- Reconciliation notes flagging discrepancies or missing metrics without inventing values.
- Prioritized optimizations handed off to the account owner or full Synter product.

---
name: google-analytics-mcp
description: "Query Google Analytics 4 (GA4) properties, traffic/revenue reports, and conversion events, and reconcile against ad spend via Synter MCP (read-only)."
---

# Google Analytics 4 (Read-Only MCP)

Audit GA4 properties, channel performance, conversion events, and cross-channel attribution against paid ad networks. This plugin surface is read-only; tag or property configuration changes happen in GA4 or GTM.

## Workflow

1. Confirm workspace and GA4 access with `list_connected_accounts` and `ga4_get_properties`.
2. Inspect configured conversion events using `ga4_get_conversions` to separate primary revenue goals from micro-conversions.
3. Pull session, engagement, conversion, and revenue breakdowns via `ga4_get_report` over an explicit date window.
4. Reconcile GA4 outcomes against ad-network reporting with `get_attribution` and `get_spend_reconciliation`.

## Output Checklist

- Exact GA4 property ID and date range.
- Channel grouping summary (sessions, engaged sessions, conversions, revenue, conversion rate).
- Discrepancies versus platform-reported conversions, noting attribution model differences and any zero-volume tracking gaps.
- Actionable tracking or landing-page recommendations handed off to the account owner.

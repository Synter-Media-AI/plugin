---
name: weekly-digest
description: "Generate a copy-ready Slack or leadership email KPI scorecard covering spend, conversions, ROAS/MER, pacing, and top 3 actions."
argument-hint: "[slack | email | board] [7d | 30d]"
---

Create a copy-ready executive KPI digest (following the **executive-slack-digest** skill). Reads only; never posts messages or sends emails.

1. Confirm connected accounts with `list_connected_accounts` (or format any pasted weekly CSV/screenshot via **csv-screenshot-ad-audit**).
2. Pull `get_paid_media_report`, `get_account_spend_summary`, `get_daily_spend`, `audit_campaign_waste`, `get_spend_reconciliation`, `ga4_get_report`, `shopify_get_sales_summary` (for e-commerce), `get_crm_deals` (for B2B pipeline context, deals only), `get_account_changelog`, and `get_pixel_health`.
3. Output a concise, paste-ready digest under 200 words for Slack (or 300 words for email): headline result + WoW delta, compact channel table, 1-2 wins, 1-2 risks, top 3 owner-applied next actions, and an auditable date-window + Account ID footnote.

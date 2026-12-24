---
name: morning-audit
description: "Run a 60-second daily cross-channel ad briefing covering pacing, ROAS, CPA anomalies, and pixel health."
argument-hint: "[optional date-range or account]"
---

Run a read-only 60-second morning audit across all connected ad accounts (following the **morning-audit** skill).

1. Confirm active workspace and accounts with `get_connection_status` and `list_connected_accounts`. Cite **Platform**, **Account Name**, and **Account ID**. If no accounts are connected, offer an instant audit from a pasted CSV/screenshot (**csv-screenshot-ad-audit**) or `get_connect_link`.
2. Pull yesterday vs trailing 7-day baseline using `get_paid_media_report`, `get_account_spend_summary`, `get_daily_spend`, `audit_campaign_waste`, `list_campaign_guardrails`, `get_account_changelog`, `get_pixel_health`, and `ga4_get_report` (plus `shopify_get_sales_summary` when connected).
3. Lead with a one-sentence headline verdict, an account summary table (`On Track`, `Watch`, `Action Needed`), top 3 priorities by dollar impact, and read-only recommended actions for the account owner to apply in platform UIs or at https://synterai.com.

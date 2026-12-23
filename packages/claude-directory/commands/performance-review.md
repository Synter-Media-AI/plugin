---
name: performance-review
description: "Run a cross-channel week-over-week or month-over-month ad performance review reconciled with GA4 and attribution."
argument-hint: "[7d | 14d | 30d]"
---

Run a read-only cross-channel performance review (following the **weekly-ad-review** and **report** skills).

1. Confirm workspace and accounts with `get_connection_status` and `list_connected_accounts`. Cite **Platform**, **Account Name**, and **Account ID**. If no accounts are connected, analyze a pasted CSV/screenshot (**csv-screenshot-ad-audit**) or share `get_connect_link`.
2. Pull the requested period against the prior equal period (excluding partial today) using `get_paid_media_report`, `get_account_spend_summary`, `get_daily_spend`, `audit_campaign_waste`, `get_account_changelog`, and connected platform pulls (`pull_google_ads_performance`, `pull_meta_ads_performance`, `pull_tiktok_ads_performance`, `pull_linkedin_ads_performance`, `pull_microsoft_ads_performance`, `pull_reddit_ads_performance`, `pull_x_ads_performance`, `pull_amazon_ads_performance`).
3. Reconcile against `ga4_get_report`, `shopify_get_sales_summary` (where connected), `get_attribution`, `get_spend_reconciliation`, and `get_pixel_health`. Deliver blended KPIs, channel scorecard, top 3 winners and drags, and next 3 owner-applied priorities.

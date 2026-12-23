---
name: roas
description: "Calculate true channel ROAS, blended MER, break-even ROAS, and contribution profit reconciled against GA4 and Shopify."
argument-hint: "[gross-margin-%] [7d | 30d]"
---

Run a read-only ROAS, blended MER, and contribution-profit audit (following the **ecommerce-roas-audit** and **roas-calculator** skills).

1. Confirm accounts with `list_connected_accounts` and confirm **gross margin percentage** (ask if not supplied; never invent margin). If no accounts are connected, calculate unit economics from any pasted CSV or screenshot (**csv-screenshot-ad-audit**).
2. Pull paid spend and revenue across connected channels via `get_paid_media_report`, `get_account_spend_summary`, `pull_google_ads_performance`, `pull_meta_ads_performance`, `pull_tiktok_ads_performance`, `pull_amazon_ads_performance`, `run_gaql_query`, and `get_spend_reconciliation`.
3. Reconcile platform revenue against `shopify_get_sales_summary`, `shopify_get_product_sales`, `shopify_get_inventory_status`, `ga4_get_conversions`, `ga4_get_report`, `get_attribution`, and `get_pixel_health`.
4. Output Break-Even ROAS (`1 / margin`), Platform ROAS vs Reconciled ROAS, Blended MER, Contribution Profit, and top 3 read-only reallocation actions.

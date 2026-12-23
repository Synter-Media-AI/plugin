---
name: pixel-check
description: "Audit pixel health, server CAPI deduplication, Consent Mode v2 signal loss, GA4 conversions, and UTM hygiene."
argument-hint: "[optional platform or domain]"
---

Run a read-only tracking, pixel, and CAPI health audit (following the **pixel-capi-auditor** and **cookie-consent-signal-loss** skills).

1. Confirm accounts with `list_connected_accounts` and `verify_platform_accounts`. Cite **Platform**, **Account Name**, and **Account ID**.
2. Inspect `get_pixel_health`, `get_account_changelog`, `ga4_get_properties`, `ga4_get_conversions`, `ga4_get_report`, `shopify_get_sales_summary` (when connected), `get_product_analytics`, `get_attribution`, and `get_spend_reconciliation`.
3. Check for deduplication failures (`event_id`, `order_id`, `transaction_id`, `conversion_id`), Consent Mode v2 gaps (`ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`), click-ID loss (`li_fat_id`, `rdt_cid`), and broken UTMs (`utm_source`, `utm_medium`, `utm_campaign`).
4. Output a per-platform tracking status grid marking empty telemetry strictly as **unverified** (never healthy or broken), plus prioritized read-only fixes for the owner to apply in GTM or platform UIs.

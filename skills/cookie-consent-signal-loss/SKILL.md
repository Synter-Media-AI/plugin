---
name: cookie-consent-signal-loss
description: "Diagnose Consent Mode v2 gaps, Safari ITP cookie loss, browser vs server CAPI discrepancies, and missing conversion attribution across Google, Meta, GA4, and Shopify. Use when platform conversions fall below store or analytics totals or consent banners drop paid attribution."
---

# Cookie Consent & Signal Loss Audit

Quantify how much paid conversion signal is vanishing to Consent Mode v2 misconfiguration, Safari ITP cookie expiration, ad blockers, or missing server-side CAPI before bids drift off course. Reads only; consent-banner, GTM, and server-side tag changes happen in your tag manager or the full Synter product at https://synterai.com.

## 1. Confirm connected accounts and analytics baseline

Call `list_connected_accounts` and `verify_platform_accounts`. Confirm **Platform**, **Account Name**, and **Account ID**.

No account connected yet? Paste your GA4 conversion count alongside Meta/Google Ads conversion exports or a screenshot of your Consent Mode diagnostics for an instant signal-loss gap estimate (see **csv-screenshot-ad-audit**), or connect via `get_connect_link`.

## 2. Pull pixel health, analytics, and conversion totals

Gather matching 14-to-30-day evidence across ad platforms and ground-truth analytics:

- **Tracking health and recent edits:** `get_pixel_health` and `get_account_changelog`.
- **Analytics and store ground truth:** `ga4_get_properties`, `ga4_get_conversions`, `ga4_get_report` (splitting desktop vs mobile/iOS where returned), `shopify_get_sales_summary` (for e-commerce order totals), and `get_product_analytics` (when PostHog or Mixpanel is connected).
- **Platform-reported conversions and spend:** `get_paid_media_report`, `pull_google_ads_performance`, `pull_meta_ads_performance`, `pull_tiktok_ads_performance`, `pull_linkedin_ads_performance`, `pull_microsoft_ads_performance`, `pull_reddit_ads_performance`, `get_attribution`, and `get_spend_reconciliation`.

## 3. Isolate the root cause of signal loss

Compare ad-platform conversion counts against GA4 and store/product totals to pinpoint where signal breaks:

- **Consent Mode v2 misconfiguration:** Google Ads or GA4 conversions drop sharply on EEA/UK traffic because `ad_storage`, `analytics_storage`, `ad_user_data`, and `ad_personalization` default states or updates are missing or firing out of order.
- **Safari ITP and client-side cookie expiry:** Mobile/iOS conversion rates lag desktop sharply on multi-day consideration cycles because browser cookies expire before purchase without server-side CAPI or Enhanced Conversions.
- **Missing or un-deduplicated CAPI:** Browser-only tags lose 15% to 35% of conversions to blockers; conversely, platform totals roughly double GA4 or Shopify orders when `event_id`, `order_id`, `transaction_id`, or `conversion_id` fails to deduplicate browser and server events (see **pixel-capi-auditor**).
- **Dropped click IDs and UTMs:** Redirects or consent gates strip click parameters (`li_fat_id`, `rdt_cid`, Google and Meta click IDs) or `utm_source` / `utm_medium` / `utm_campaign` before landing.

## 4. Deliver the signal-recovery plan

Output:

1. **Signal-loss scorecard:** Platform, Account ID, Platform Conversions, GA4 or Store Conversions, Variance %, Pixel/CAPI Status (`Verified`, `Unverified`, `Gap Detected`), and Suspected Cause.
2. **Ranked recovery checklist:** Consent Mode v2 parameter verification (`ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`), server-side CAPI + deduplication (`event_id`, `order_id`), Enhanced Conversions with hashed first-party identifiers (see **first-party-data-strategy**), and post-fix validation steps for the owner to apply in GTM or the full Synter product at https://synterai.com.

## Rules

- Label empty `get_pixel_health` output as **unverified**, never as healthy or broken.
- Never claim consent banners, GTM containers, or CAPI endpoints were modified.
- Always state the date window, attribution model, and ground-truth source when quoting variance percentages.

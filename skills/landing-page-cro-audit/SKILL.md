---
name: landing-page-cro-audit
description: "Diagnose landing-page conversion rate leaks by combining GA4, PostHog, Mixpanel, Shopify sales, Search Console, active ad copy, and pixel health. Use when a user asks why paid clicks are not converting, why bounce rate is high, or how to improve landing-page CVR."
---

# Landing Page CRO Audit

Find why paid clicks fail to convert after the ad click by pairing landing-page analytics, product funnel telemetry, brand messaging, and active ad copy. Reads only; page edits, split tests, and tag updates happen in your web stack or the full Synter product at https://synterai.com.

## 1. Confirm accounts and verify conversion tracking

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID**.

No account connected yet? Paste a GA4 landing-page export or page screenshot alongside your ad copy for an instant message-match and CRO diagnosis (see **csv-screenshot-ad-audit**).

Check `get_pixel_health`, `get_account_changelog`, and `ga4_get_conversions` (after selecting the property with `ga4_get_properties`) before diagnosing a conversion drop. A broken thank-you event or stripped `utm_source` parameter looks like a landing-page failure when traffic is actually converting.

## 2. Pull landing-page and funnel telemetry

Gather evidence across every connected analytics, store, and search source over a comparable 14-to-30-day window:

- **GA4 landing-page behavior:** `ga4_get_report` broken down by landing page, device category, and `utm_source` / `utm_medium` / `utm_campaign` to isolate low-converting URLs and mobile vs desktop gaps.
- **Product analytics funnels (when connected):** `get_product_analytics`, plus `posthog_get_projects`, `posthog_get_event_definitions`, and `posthog_get_trends`, or `mixpanel_get_projects`, `mixpanel_get_events`, and `mixpanel_get_segmentation` to locate the exact drop-off step (landing view -> signup start -> form submit -> activation).
- **E-commerce product performance (when connected):** `shopify_get_sales_summary`, `shopify_get_product_sales`, and `shopify_get_inventory_status` to catch broken checkout conversion or out-of-stock landing pages.
- **Organic baseline:** `google_search_console_get_sites` and `google_search_console_get_performance` to compare paid vs organic engagement on the same URLs.

## 3. Audit ad-to-page message match

Pull top-spending paid campaigns (`pull_google_ads_performance`, `pull_meta_ads_performance`, `pull_tiktok_ads_performance`, `pull_linkedin_ads_performance`), active creative copy (`get_ad_readback`), and stored brand positioning (`get_brand_guidelines`). Compare the ad's core promise, pricing or offer claim, and audience framing against the destination landing page supplied by the user.

## 4. Classify the root failure mode

Diagnose each underperforming URL into one primary bottleneck:

- **Message mismatch:** High ad CTR paired with immediate exit or low engagement. The headline above the fold does not echo the ad promise.
- **Mobile or form friction:** Desktop converts near target while mobile lags sharply, or funnel steps drop steeply at form start in PostHog or Mixpanel.
- **Tracking or redirect leak:** Paid clicks arrive in ad dashboards far above GA4 landing sessions, signaling slow load times, redirect loops, or stripped UTM parameters (see **utm-builder**).
- **Proof and CTA friction:** Visitors engage with the page but do not submit, signaling missing social proof, unclear next step, or high-friction ask (for example, long demo form on cold social traffic).

## 5. Deliver a ranked CRO backlog

Rank recommended experiments by **paid spend hitting the page multiplied by realistic conversion-rate lift**:

- **URL, Source Campaigns, Account ID, Period Spend, Observed CVR, and Device Split**
- **Primary Bottleneck and Supporting Evidence** (exact GA4, PostHog, Mixpanel, Shopify, or ad metrics)
- **Specific Test Hypothesis and Success Metric** for the owner to implement and verify after launch.

## Rules

- Verify tracking integrity first; never blame copy for a missing conversion event.
- Cite real URLs, campaign IDs, and observed metrics; mark unmeasured mobile speed or visual elements as unverified unless supplied.
- Never claim landing pages, experiments, or tracking tags were edited by this plugin.

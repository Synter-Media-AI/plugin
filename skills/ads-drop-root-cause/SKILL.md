---
name: ads-drop-root-cause
description: "Run rapid incident triage when ROAS, conversions, leads, or impressions drop suddenly across ad accounts by correlating account changelogs, daily spend, pixel health, guardrails, and structure. Use when a user asks why ad performance suddenly crashed or dropped."
---

# Ads Drop Root-Cause Triage

Pinpoint the exact reason conversions, leads, ROAS, or impressions fell off a cliff in minutes instead of guessing across five dashboards. Reads only; fixes, rollbacks, and budget restorations happen in the ad platform UI or the full Synter product at https://synterai.com.

## 1. Confirm accounts and exact drop window

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID**.

No account connected yet? Paste a daily performance CSV export or screenshot of the drop window for an instant root-cause checklist (see **csv-screenshot-ad-audit**), or connect read-only via `get_connect_link`.

Establish the exact date the drop started and compare the affected window (for example, last 3 to 7 days) against the clean pre-drop baseline (prior 7 to 14 days).

## 2. Run the 5-layer forensic check in order

Do not jump straight to blaming creative or bids. Rule out mechanical faults first:

1. **Layer 1 - Account edits and guardrails:** Call `get_account_changelog`, `list_campaign_guardrails`, `list_autonomous_schedules`, and `list_campaigns` to spot paused campaigns, budget cuts, bid-strategy switches, targeting edits, or tripped spend caps right before the drop.
2. **Layer 2 - Tracking and pixel outage:** Call `get_pixel_health`, `ga4_get_properties`, `ga4_get_conversions`, `ga4_get_report`, and `shopify_get_sales_summary` (when connected). If clicks and GA4 sessions held steady while platform conversions fell to zero, the cause is tracking, not traffic.
3. **Layer 3 - Delivery and auction shock:** Call `get_daily_spend`, `get_paid_media_report`, and channel pulls (`pull_google_ads_performance`, `pull_meta_ads_performance`, `pull_tiktok_ads_performance`, `pull_linkedin_ads_performance`, `pull_microsoft_ads_performance`, `pull_reddit_ads_performance`, `pull_x_ads_performance`). Separate an **impression/spend collapse** (policy disapproval, billing cap, exhausted audience, out-of-stock SKU via `shopify_get_inventory_status`) from a **CPC/CPM spike** (competitor entry or seasonal auction surge).
4. **Layer 4 - Traffic and query quality:** On Search, inspect `audit_account_structure`, `audit_campaign_waste`, `run_gaql_query`, and `microsoft_ads_get_search_terms` for sudden broad-match drift or low-intent query spikes.
5. **Layer 5 - Landing page and funnel friction:** Check `ga4_get_report`, `get_product_analytics` (PostHog/Mixpanel), and `get_ad_readback` for broken landing pages, checkout errors, or creative fatigue (see **landing-page-cro-audit** and **creative-fatigue-detector**).

## 3. Deliver the incident diagnosis

Output:

- **Primary root cause (with confidence level):** Supported directly by observed dates, metrics, and changelog/tracking evidence.
- **Ruled-out causes:** Explicitly confirm which layers checked out clean so the team does not waste time chasing false leads.
- **Before vs After metrics table:** Platform, Account ID, Metric, Pre-Drop Baseline, Drop Window, and Delta %.
- **Prioritized rollback or recovery steps** for the account owner to execute in the ad platform UI or in the full Synter product at https://synterai.com.

## Rules

- Never present a correlation as a proven root cause when changelog or tracking evidence is missing; state what remains unverified.
- Always check `get_account_changelog` and `get_pixel_health` before recommending bid or creative overhauls.
- Keep all triage strictly read-only.

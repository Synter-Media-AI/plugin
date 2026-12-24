---
name: channel-overlap-cannibalization
description: "Detect branded search vs organic cannibalization, Performance Max vs Search overlap, and cross-channel double counting across Google Ads, Meta, Search Console, GA4, and attribution. Use when blended ROAS stays flat while platform dashboards claim rising conversions."
---

# Channel Overlap & Cannibalization Audit

Expose where ad channels steal credit from organic search or from each other so scaling spend actually drives incremental growth instead of recycled conversions. Reads only; negative keywords, brand exclusions, and budget shifts happen in the ad platform UI or the full Synter product at https://synterai.com.

## 1. Confirm connected accounts and scope

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID** across connected ad platforms, Search Console, and GA4.

No account connected yet? Paste platform conversion summaries alongside GA4 channel totals or a Search Console export for an instant double-counting and overlap check (see **csv-screenshot-ad-audit**), or connect via `get_connect_link`.

## 2. Pull overlapping channel, search, and attribution data

Collect aligned 28-to-30-day windows across every connected source:

- **Cross-channel totals vs ground truth:** `get_paid_media_report`, `get_attribution`, `measure_incrementality`, `get_spend_reconciliation`, `ga4_get_properties`, `ga4_get_report`, and `shopify_get_sales_summary` (for e-commerce).
- **Google Ads internal overlap (Search vs PMax vs Shopping):** `pull_google_ads_performance`, `audit_account_structure`, and `run_gaql_query` (following the tool schema to compare Branded Search, Non-Brand Search, and Performance Max campaigns).
- **Organic vs paid search overlap:** `google_search_console_get_sites`, `google_search_console_get_performance`, `pull_microsoft_ads_performance`, and `microsoft_ads_get_search_terms`.
- **Paid social overlap:** `pull_meta_ads_performance`, `pull_tiktok_ads_performance`, `pull_linkedin_ads_performance`, and `list_audiences` (to spot retargeting pools overlapping across channels).

## 3. Diagnose four cannibalization patterns

Quantify every verified overlap:

1. **Cross-platform double counting:** Sum of platform-reported conversions exceeds GA4 or Shopify total conversions by 20% to 100%+. Identify which retargeting or view-through channels are claiming conversions already captured by Search or Direct.
2. **Performance Max eating Branded Search:** PMax reporting high ROAS while Branded Search impressions drop and Non-Brand acquisition stalls. Recommend brand exclusions in PMax and clean campaign separation.
3. **Paid Branded Search vs #1 Organic:** High spend on exact brand terms where Search Console shows top organic rank and low competitor auction pressure (see **search-console-ppc-gap**).
4. **Retargeting saturation across channels:** Meta, Google Display, LinkedIn, and DSPs all bidding on the same small site-visitor pool, inflating frequency without adding net-new buyers.

## 4. Deliver the incrementality and separation plan

Output:

- **Double-counting summary:** Sum of Platform-Reported Conversions vs GA4/Store Ground Truth, Overlap Multiplier, and Channel Credit Breakdown (`get_attribution`).
- **Specific overlap findings** with exact Account IDs, Campaign IDs, and spend exposed to cannibalization.
- **Read-only test and separation steps:** Brand exclusion recommendations, PMax/Search split, retargeting caps, and controlled geo-holdout tests (`measure_incrementality`) for the owner to run in platform UIs or in the full Synter product at https://synterai.com.

## Rules

- Never recommend killing Branded Search blindly without checking competitor bidding or proposing a controlled holdout test.
- Clearly separate observed attribution variance from proven incrementality lift.
- Keep all recommendations read-only.

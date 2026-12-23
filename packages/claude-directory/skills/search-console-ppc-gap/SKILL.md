---
name: search-console-ppc-gap
description: "Analyze paid vs organic search cannibalization and high-intent keyword gaps by combining Google Search Console with Google Ads GAQL and Microsoft Ads keywords and search terms. Use when a user wants to cut redundant paid search spend, find SEO-to-PPC opportunities, or align search strategy."
---

# Search Console & PPC Gap Analysis

Align organic and paid search so you stop overpaying for queries you already win organically and capture high-intent queries where organic sits on page two. Reads only; keyword additions, negatives, and bid changes happen in the ad platform UI or the full Synter product at https://synterai.com.

## 1. Confirm connected Search Console and search ad accounts

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID** for Google Search Console, Google Ads, and Microsoft Ads.

No account connected yet? Paste a Search Console queries CSV alongside a Google or Microsoft Ads search-terms export for an instant four-quadrant overlap audit (see **csv-screenshot-ad-audit**).

List verified Search Console properties with `google_search_console_get_sites` and confirm the canonical domain before querying.

## 2. Pull matching organic and paid search data

Use an aligned 28-day or 90-day date range across both sides:

- **Organic search (Google Search Console):** Call `google_search_console_get_performance` for query-level clicks, impressions, CTR, and average position, plus `google_search_console_get_keyword_opportunities` for high-impression gaps and page-2 queries.
- **Google Ads paid search:** Call `get_paid_media_report`, `pull_google_ads_performance`, `run_gaql_query` (following the tool schema for keyword and search-term spend, clicks, conversions, and impression share), `audit_account_structure`, and `audit_campaign_waste`.
- **Microsoft Ads paid search:** Call `pull_microsoft_ads_performance`, `microsoft_ads_get_keywords`, `microsoft_ads_get_keyword_performance`, and `microsoft_ads_get_search_terms` to compare Bing/Microsoft query efficiency against Google Search Console demand.
- **Demand and conversion context:** Use `research_campaign_opportunity` for supplemental demand sizing and `ga4_get_report` (after `ga4_get_properties`) for organic vs paid conversion quality on shared landing pages.

## 3. Map every query into four quadrants

Classify overlapping and single-channel terms by commercial intent and economics:

1. **Paid Cannibalization Candidates (Organic Rank #1-#2 + High Paid Spend):** Brand or uncontested non-brand queries where organic already owns top position. Check whether competitors bid on the term before recommending a pullback; propose a measured holdout test (`measure_incrementality`) rather than blindly pausing defending brand terms.
2. **Paid Conquest Gaps (Organic Positions 6-20 + High Commercial Intent + Zero Paid Coverage):** Queries showing proven Search Console impressions where organic is buried below the fold. Strong candidates for exact-match paid test campaigns while SEO catches up.
3. **SEO Content Gaps (Converting Paid Queries + Weak or Missing Organic Rank):** High-converting paid search terms with high CPC and no ranking page in Search Console. Hand these directly to content and SEO teams to cut long-term blended CAC.
4. **Shared Waste (High Paid Spend, Zero Conversions, Low Organic Engagement):** Off-intent terms draining paid budget. Pair with **wasted-spend-audit** and **negative-keywords** to recommend exclusions.

## 4. Deliver the unified search action plan

Present:

- **Four-quadrant summary table:** Query, Organic Position, Organic Clicks and Impressions, Paid Spend, Paid Conversions, Paid CPA, Quadrant, and Recommended Action.
- **Estimated spend impact:** Potential paid savings from verified cannibalization tests plus incremental conversion opportunity from paid conquest gaps.
- **Hand-off plan:** Exact keyword lists, holdout tests, and negative-keyword recommendations for the account owner to execute in Google Ads, Microsoft Ads, or the full Synter product at https://synterai.com.

## Rules

- Always match date windows between Search Console and ad platforms before comparing click volumes.
- Never recommend pausing brand search protection without checking competitor auction pressure or recommending a controlled holdout test.
- Cite observed queries, positions, spend, and Account IDs from tool responses; mark unavailable impression-share or competitor data as unverified.

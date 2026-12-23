---
name: wasted-spend
description: "Find zero-conversion spend, irrelevant search-term bleed, and recoverable monthly savings across connected ad accounts."
argument-hint: "[14d | 30d] [optional platform]"
---

Run a read-only wasted-spend audit across connected ad accounts (following the **wasted-spend-audit** skill).

1. Confirm accounts with `list_connected_accounts` and verify tracking is not silently broken first (`get_pixel_health`, `get_account_changelog`, `ga4_get_report`). If no accounts are connected, audit any pasted CSV or screenshot (**csv-screenshot-ad-audit**) or share `get_connect_link`.
2. Pull 14-day or 30-day waste signals via `audit_campaign_waste`, `audit_account_structure`, `run_gaql_query` (Google Ads zero-conversion queries and entities), `microsoft_ads_get_search_terms`, `microsoft_ads_get_keyword_performance`, and connected channel performance tools (`pull_google_ads_performance`, `pull_meta_ads_performance`, `pull_tiktok_ads_performance`, `pull_linkedin_ads_performance`, `pull_microsoft_ads_performance`, `pull_reddit_ads_performance`, `pull_x_ads_performance`, `pull_amazon_ads_performance`).
3. Output total observed wasted spend, monthly savings run rate, a ranked table with exact Account and Campaign IDs, and negative-keyword or pause recommendations for the owner to apply in platform UIs or at https://synterai.com.

---
name: search-terms
description: "Audit Google Ads and Microsoft Ads search terms alongside Search Console to surface negative keywords and query gaps."
argument-hint: "[14d | 30d]"
---

Run a read-only search-term and query-gap audit across Google Ads, Microsoft Ads, and Google Search Console (following **wasted-spend-audit**, **negative-keywords**, and **search-console-ppc-gap**).

1. Confirm connected search accounts with `list_connected_accounts` and Search Console properties with `google_search_console_get_sites`. If no accounts are connected, analyze any pasted search-terms CSV (**csv-screenshot-ad-audit**) or share `get_connect_link`.
2. Pull query performance via `run_gaql_query` (Google Ads search terms and keywords), `microsoft_ads_get_search_terms`, `microsoft_ads_get_keyword_performance`, `microsoft_ads_get_keywords`, `audit_account_structure`, `audit_campaign_waste`, `google_search_console_get_performance`, and `google_search_console_get_keyword_opportunities`.
3. Group findings into: (a) irrelevant zero-conversion terms to negate (exact/phrase level), (b) cross-campaign or organic cannibalization overlaps, and (c) high-intent converting or page-2 conquest opportunities. Hand off exact lists for the owner to apply in platform UIs or at https://synterai.com.

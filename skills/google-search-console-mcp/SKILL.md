---
name: google-search-console-mcp
description: "Analyze Google Search Console sites, organic query performance, and keyword opportunities alongside Google Ads paid search via Synter MCP (read-only)."
---

# Google Search Console (Read-Only MCP)

Combine organic search demand from Google Search Console with paid Google Ads performance to spot high-intent keyword gaps, cannibalization, and SEO opportunities. Read-only surface; campaign edits happen in Google Ads and site updates happen in your CMS or repo.

## Workflow

1. Confirm workspace and connected sites via `list_connected_accounts` and `google_search_console_get_sites`.
2. Pull organic clicks, impressions, CTR, and average position using `google_search_console_get_performance` over a stated date window.
3. Surface high-impression, low-CTR or uncaptured terms using `google_search_console_get_keyword_opportunities`.
4. Compare organic winners against paid coverage via `pull_google_ads_performance` and `run_gaql_query` (when Google Ads is connected).

## Output Checklist

- Exact Search Console site URL and comparison date window.
- High-value SEO opportunities (page 1/2 queries with high impressions and low CTR).
- Paid-vs-organic overlap matrix: defend where competitors bid, test reducing paid spend where organic dominates cleanly, and expand paid onto high-intent gaps.
- Specific content, title/meta, or keyword-test recommendations for review.

---
name: keyword-research
description: "Discover high-intent paid search and app-store keyword opportunities, search-term leakage, and organic-vs-paid gaps across Google, Microsoft, Apple Search Ads, and Search Console via Synter MCP (read-only)."
---

# Keyword Research (Read-Only MCP)

Build disciplined keyword and negative-keyword maps grounded in actual search demand, conversion efficiency, and competitive opportunity. Read-only surface; live keyword additions run in the full Synter product at https://synterai.com/pricing.

## Workflow

1. Confirm workspace and connected search/app accounts with `list_connected_accounts`.
2. Pull organic demand and high-impression gaps using `google_search_console_get_keyword_opportunities`.
3. Query paid search terms and efficiency across Google Ads (`run_gaql_query`), Microsoft Ads (`microsoft_ads_get_keywords`, `microsoft_ads_get_search_terms`), and Apple Search Ads (`apple_ads_get_keywords`).
4. Size incremental category demand with `research_campaign_opportunity`.

## Clustering Framework

- **Brand:** protect cleanly with strict match control and low waste.
- **High-intent commercial:** solution, category, pricing, and competitor-comparison queries with explicit landing-page alignment.
- **Problem / mid-funnel:** educate and retarget only when unit economics support longer payback windows.
- **Negative shields:** flag irrelevant informational, job-seeker, free-only, and off-ICP queries draining spend with zero conversions.

## Output Checklist

- Keyword clusters with intent tier, match-type recommendation, source evidence, and suggested landing page.
- Ranked list of zero-conversion negative keyword candidates with observed wasted spend.
- Handoff notes for the account owner or full Synter product.

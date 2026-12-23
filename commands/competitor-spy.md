---
name: competitor-spy
description: "Inspect live competitor ads, creative hooks, offers, and AI ad-market trends from the public ad library. Works with zero ad accounts connected."
argument-hint: "<competitor-domain-or-brand>"
---

Run a read-only competitor ad teardown (following the **competitor-ad-spy** skill). Works with zero ad accounts connected.

1. Confirm the advertiser's own brand (`get_brand_guidelines` if available) and the target competitor brands or domains.
2. Query `get_public_ad_library` for active competitor creatives, `get_ai_ads_index` for category benchmarks, `research_campaign_opportunity` for channel and keyword gaps, and `audit_llm_crawler_readiness` or `discover_llm_visibility_prompts` when evaluating AI search overlap.
3. Deliver a concise competitive creative matrix (hooks, offers, formats, long-running winners) grounded strictly in returned records, plus 3 to 5 differentiated test angles for the owner to run in platform UIs or at https://synterai.com.

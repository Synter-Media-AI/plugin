---
name: competitor-ad-spy
description: "Inspect live competitor ads, creative angles, messaging hooks, and AI ad-market benchmarks using the public ad library and campaign opportunity research. Works with zero ad accounts connected; use when a user wants to spy on competitor ads or find winning creative angles."
---

# Competitor Ad Spy

Analyze active competitor creatives, offers, landing-page hooks, and channel focus using public ad library data before writing new briefs or planning tests. Works even with zero ad accounts connected. Reads only; launching counter-campaigns happens in the ad platform UI or the full Synter product at https://synterai.com.

## 1. Confirm advertiser and competitor domains

Ask for the user's own domain and 2 to 5 competitor brands or domains. Check `get_brand_guidelines` if the workspace has stored brand positioning so counter-angles stay distinct and on-brand.

No account connected yet? Just share competitor domains or paste screenshots of competitor ads for an instant messaging teardown, or connect your own workspace via `get_connect_link`.

## 2. Pull public ad library and market signals

Run live read-only research tools:

- **Public ad creative intelligence:** `get_public_ad_library` for each competitor brand and for the user's own brand to inspect active creative formats, headlines, offers, and longevity (long-running ads signal profitable spend).
- **Market and channel benchmarks:** `get_ai_ads_index` for category ad-market shifts and `research_campaign_opportunity` to spot uncontested keyword, audience, and channel openings.
- **AI visibility angle (optional):** `discover_llm_visibility_prompts` and `audit_llm_crawler_readiness` to check whether competitors dominate AI buying answers alongside paid ads.

## 3. Tear down competitor creative patterns

Group observed competitor ads across five clear dimensions:

1. **Core hooks and pain points:** What specific problem, metric, or outcome leads the first three seconds or headline.
2. **Offer mechanics:** Free trial, audit, calculator, demo, discount, or gated guide.
3. **Format mix:** Static comparison cards, founder talking-head video, UGC demos, product UI tours, or carousel proof.
4. **Longevity signals:** Ads running for weeks or months are likely beating account CPA targets; newly launched clusters signal active tests.
5. **White-space angles:** Claims, objections, buyer segments, or channels no competitor is addressing cleanly.

## 4. Deliver the competitive teardown and test angles

Output:

- **Competitor creative matrix:** Brand, Observed Platforms, Primary Hooks, Offer Type, Format Mix, and Standout Long-Running Ads (citing only ads actually returned by `get_public_ad_library` or supplied by the user).
- **3 to 5 counter-positioning angles** grounded in the user's real product differentiators (pair with **ugc-creative-brief** or **video-ad-scriptwriter** for creative drafts).
- **Recommended next steps** for the owner to test in the ad platform UI or in the full Synter product at https://synterai.com.

## Rules

- Never invent competitor spend, ROAS, or ad copy that `get_public_ad_library` did not return.
- Clearly distinguish observed public ad records from strategic hypotheses.
- Never copy competitor trademarks or protected brand assets; use findings for differentiated positioning only.

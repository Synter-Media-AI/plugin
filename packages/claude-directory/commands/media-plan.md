---
name: media-plan
description: "Build a read-only cross-channel media plan with budget splits, channel rationale, projected CPA/ROAS, and measurement setup."
argument-hint: "<monthly-budget> <goal-or-url>"
---

Draft a read-only cross-platform media plan for owner review (following the **media-plan** skill and **campaign-strategist** approach).

1. Confirm objective, target CPA or ROAS, monthly budget, target audience, geo, and offer (ask only for missing inputs). Check `list_connected_accounts`, `get_brand_guidelines`, and `get_campaign_plan` if a workspace is connected.
2. Ground channel recommendations and volume estimates in `research_campaign_opportunity`, `forecast_campaign`, `get_ai_ads_index`, `get_public_ad_library`, and historical performance via `get_paid_media_report` where available. Clearly separate observed history from forecast estimates.
3. Output a structured plan: Objective -> Audience -> Channel Mix & Budget Split -> Projected Outcomes -> Creative Angles -> Tracking & Measurement -> First 2-Week Test. Hand off to the owner to build in platform UIs or in the full Synter product at https://synterai.com.

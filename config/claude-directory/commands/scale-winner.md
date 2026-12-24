---
name: scale-winner
description: "Validate winning campaigns, forecast headroom, and stage a paused scaling plan with fresh ad copy in Synter."
argument-hint: "[optional target-cpa or target-roas]"
---

Validate winning campaigns and stage a paused scaling plan inside Synter (following the **scale-winner** skill).

1. Confirm accounts (`list_connected_accounts`) and target CPA or ROAS (plus gross margin if judging ROAS). Never invent targets.
2. Pull 14-to-30-day performance (`get_paid_media_report`, `audit_campaign_waste`, `list_campaigns`, `list_campaign_guardrails`, `get_account_changelog`, `get_pixel_health`, `ga4_get_report`, `shopify_get_sales_summary`, `get_attribution`, `measure_incrementality`) and estimate 15% to 25% step headroom with `forecast_campaign`.
3. Stage the scaling proposal and fresh anti-fatigue copy using `get_brand_guidelines`, `list_creative_assets`, `create_campaign_plan`, `create_ad_copy`, `upsert_plan_entity` (desired state `paused`), and `publish_plan_document`.
4. Return the validated winner table and Campaign IDE link. State clearly that changing live budgets or activating new spend requires human review and sign-in in the Synter web UI or inside each ad platform.

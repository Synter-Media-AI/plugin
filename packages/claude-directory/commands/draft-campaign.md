---
name: draft-campaign
description: "Draft a paused cross-channel campaign plan and ad copy inside Synter for review before launching in the web UI."
argument-hint: "<platform(s)> <goal-or-url> [budget]"
---

Draft a paused campaign plan inside Synter (following the **draft-campaign** skill).

1. Confirm connected accounts (`list_connected_accounts`), brand rules (`get_brand_guidelines`), objective, budget, geo, audience, and landing page URL. Never invent budgets or targets.
2. Gather baselines with `research_campaign_opportunity`, `forecast_campaign`, `get_public_ad_library`, `get_paid_media_report`, `list_audiences`, and `list_creative_assets`.
3. Stage the plan with `create_campaign_plan`, generate copy with `create_ad_copy`, add entities with `upsert_plan_entity` (desired state set to `paused`), and publish the review link via `publish_plan_document`.
4. Share the Campaign IDE review link and confirm plainly that drafting and staging happen in Claude while launching live spend requires human review and sign-in in the Synter web UI. Do not claim any live campaign was launched or changed.

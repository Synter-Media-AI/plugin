---
name: draft-campaign
description: "Draft a cross-channel Google Ads, Meta, LinkedIn, or TikTok campaign plan with ad copy as a paused draft inside Synter for review. Use when a user wants to build or stage a new campaign plan without starting live spend."
---

# Draft Campaign Plan

Build a complete, paused campaign draft across Google Ads, Meta Ads, LinkedIn Ads, TikTok, Reddit, X, or Microsoft Ads inside Synter so the account owner can review every detail before launching. Drafting and staging happen in Claude; launching live spend always requires human review and sign-in in the Synter web UI.

## 1. Confirm accounts, goal, and creative guardrails

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID**. Call `get_brand_guidelines` to capture approved voice, visual constraints, and forbidden phrases.

Confirm the campaign objective, target CPA or target ROAS, total or daily budget, audience, geography, landing page URL, and target launch window. Never invent budgets, targets, or conversion values.

## 2. Research opportunity and reuse existing assets

Ground recommendations in workspace evidence before staging entities:

- Call `research_campaign_opportunity`, `forecast_campaign`, and `get_public_ad_library` to size demand, competitive angles, and volume expectations.
- Pull recent baselines with `get_paid_media_report` when historical data exists. Label forecasts separately from observed history.
- Check `list_audiences` and `list_creative_assets` so the plan reuses verified audiences and approved creative rather than guessing IDs.

## 3. Create the paused draft plan and ad copy

1. Call `create_campaign_plan` with a unique idempotent plan key, clear title, and structured brief JSON containing the confirmed objective, assumptions, and total budget.
2. Call `create_ad_copy` for each target platform using the verified landing page URL, approved tone, keywords, and call to action. Review character limits and brand compliance.
3. Call `upsert_plan_entity` for each campaign, ad group, descriptive ad set, ad, or pixel entity. Keep the desired state set to `paused` for every entity so nothing can start live spend from a draft.
4. Call `publish_plan_document` to generate the Synter Campaign IDE review link and move the plan into review. Re-read with `get_campaign_plan` if you need to confirm the saved version.

## 4. Hand off for review and launch

Return:

- Plan title, plan ID, version, and Synter Campaign IDE review URL.
- Entity summary table showing platform, entity type, desired state (`paused`), budget, audience, and destination URL.
- Draft ad copy grouped by platform.
- Clear next step: review the plan in the Synter web UI (sign in to Synter) to approve and launch live spend.

## Guardrails

- Drafting and staging happen in Claude with every entity set to `paused`.
- Launching live spend, executing a plan live, pausing or enabling live campaigns, changing live budgets, or adding live keywords and negatives are not exposed on this connector. All live mutations happen only after human review and sign-in in the Synter web UI or inside the ad platform UI.
- Never fabricate account IDs, performance history, or creative asset IDs.

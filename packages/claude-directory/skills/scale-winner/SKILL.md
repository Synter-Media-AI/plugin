---
name: scale-winner
description: "Identify statistically validated winning campaigns, forecast incremental headroom, and stage a paused scaling plan with fresh ad copy inside Synter for review. Use when a user wants to scale top-performing campaigns safely."
---

# Scale Winner

Find proven winning campaigns and convert them into a paused scaling plan with headroom forecasts and fresh creative variants. Analysis, forecasting, copy generation, and plan staging happen in Claude; changing live budgets or activating new spend requires human review and sign-in in the Synter web UI or inside each ad platform.

## 1. Confirm accounts, targets, and minimum-data gates

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID**.

Confirm the target CPA or target ROAS (and gross margin if judging ROAS). Never invent a target or margin. Pick a stable 14-day to 30-day evaluation window and note conversion lag.

## 2. Verify winners against attribution and guardrails

- Pull campaign performance with `get_paid_media_report`, `audit_campaign_waste`, `get_daily_spend`, and `list_campaigns`.
- Cross-check truth with `ga4_get_report`, `shopify_get_sales_summary` (when connected), `get_attribution`, `measure_incrementality`, and `get_pixel_health`.
- Check recent edits (`get_account_changelog`) and active guardrails (`list_campaign_guardrails`).
- Run `forecast_campaign` to estimate incremental conversion headroom at 15% to 25% budget steps. Do not recommend doubling budgets overnight.

Only mark a campaign as a scale winner when it clears minimum data gates (at or better than target CPA/ROAS across 14+ days, repeatable conversions, healthy tracking, and no material edit in the last 7 days).

## 3. Stage a paused scaling plan with fresh ad copy

1. Call `get_brand_guidelines` and `list_creative_assets` to ground expansion messaging and reuse verified assets.
2. Call `create_campaign_plan` capturing the validated winner metrics, proposed 15% to 25% scaling steps, and forecast assumptions.
3. Call `create_ad_copy` to generate fresh angle variants that reduce creative fatigue as spend increases.
4. Call `upsert_plan_entity` (desired state set to `paused`) for each proposed scale step or expansion variant, citing real Account IDs and Campaign IDs.
5. Call `publish_plan_document` to generate the Synter Campaign IDE review link.

## 4. Hand off for human review and launch

Return:

- Winner validation table (Account ID, Campaign ID, window spend, conversions, CPA/ROAS vs target, forecast headroom, and guardrail status).
- Proposed 15% to 25% scaling plan and fresh ad copy variants.
- Campaign IDE review link.
- Clear next step: review and apply live budget changes or launch expansion variants after sign-in in the Synter web UI or in the ad platform UI.

## Guardrails

- Claude validates winners, drafts copy, and stages a paused scaling plan in Synter.
- Live budget updates, campaign activation, pauses, keyword additions, and live plan execution are not exposed on this connector. Never claim a live budget was changed or a campaign was scaled live.

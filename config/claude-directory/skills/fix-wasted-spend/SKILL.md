---
name: fix-wasted-spend
description: "Audit zero-conversion spend and search-term bleed, then stage a paused remediation plan and optional refreshed ad copy in Synter for review. Use when a user wants to cut wasted spend and turn findings into an actionable plan."
---

# Fix Wasted Spend

Turn a wasted-spend audit into a structured, paused remediation plan ready for review in Synter. Auditing, drafting replacement copy, and staging the remediation plan happen in Claude; applying live pauses, budget caps, or negative keywords requires human review and sign-in in the Synter web UI or inside each ad platform.

## 1. Confirm accounts and verify measurement first

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID**.

Before labeling zero-conversion spend as waste, inspect `get_pixel_health`, `get_account_changelog`, and `ga4_get_report` (calling `ga4_get_properties` first when GA4 is connected). Flag broken tracking separately so profitable campaigns are not cut by mistake.

## 2. Quantify waste across connected channels

Use a 14-day or 30-day window:

- Cross-channel sweep: `audit_campaign_waste`, `get_account_spend_summary`, `get_daily_spend`, and `list_campaigns`.
- Google Ads detail: `audit_account_structure`, `pull_google_ads_performance`, and `run_gaql_query` for zero-conversion campaigns, ad groups, keywords, and search terms.
- Microsoft Ads detail: `pull_microsoft_ads_performance`, `microsoft_ads_get_search_terms`, `microsoft_ads_get_keyword_performance`, and `microsoft_ads_get_keywords`.
- Paid social and commerce: `pull_meta_ads_performance`, `pull_tiktok_ads_performance`, `pull_linkedin_ads_performance`, `pull_reddit_ads_performance`, `pull_x_ads_performance`, and `pull_amazon_ads_performance` where connected.

## 3. Stage a paused remediation plan in Synter

Ask the user to confirm before staging if scope is ambiguous. Once ready:

1. Call `create_campaign_plan` for the remediation plan with brief JSON documenting total observed waste, projected monthly savings, tracking checks, and exact assumptions.
2. Call `upsert_plan_entity` (desired state set to `paused`) to capture each recommended action (pause candidate, cap recommendation, negative-keyword recommendation, or replacement ad variant) tied to its real Account ID and Campaign ID.
3. For high-CTR, low-conversion ad groups where messaging mismatch drives waste, call `create_ad_copy` (using verified landing page context and `get_brand_guidelines`) to stage stronger replacement copy inside the plan.
4. Call `publish_plan_document` to produce the Synter Campaign IDE review link.

## 4. Hand off the savings plan

Return:

- Total observed wasted spend and monthly savings run rate.
- Ranked findings table with exact Account IDs, Campaign IDs, spend, clicks, conversions, and recommended fix.
- Draft replacement ad copy (if generated) and the Campaign IDE review link.
- Clear next step: review and apply live changes after human sign-in in the Synter web UI or directly inside the ad platform UI.

## Guardrails

- Claude audits waste and stages a paused remediation plan inside Synter.
- Live campaign pauses, enables, budget edits, keyword additions, negative-keyword additions, and live plan execution are not exposed on this connector. Never claim a live campaign was paused or a live negative keyword was added.
- Never recommend cutting spend with unverified conversion tracking without leading with the tracking fix.

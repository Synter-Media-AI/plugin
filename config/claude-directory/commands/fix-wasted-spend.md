---
name: fix-wasted-spend
description: "Audit wasted spend and stage a paused remediation plan with optional refreshed ad copy in Synter for review."
argument-hint: "[14d | 30d] [optional platform]"
---

Audit wasted spend and stage a paused remediation plan inside Synter (following the **fix-wasted-spend** skill).

1. Confirm accounts (`list_connected_accounts`) and check tracking health first (`get_pixel_health`, `get_account_changelog`, `ga4_get_report`).
2. Quantify 14-day or 30-day waste with `audit_campaign_waste`, `audit_account_structure`, `get_account_spend_summary`, `run_gaql_query`, `microsoft_ads_get_search_terms`, `microsoft_ads_get_keyword_performance`, and connected channel performance tools.
3. Stage the recommendations in a paused draft plan using `create_campaign_plan`, `upsert_plan_entity` (desired state `paused`), optional `create_ad_copy` for messaging mismatches, and `publish_plan_document`.
4. Return the ranked waste table, projected monthly savings, and Campaign IDE link. State clearly that applying live pauses, budget caps, or negative keywords requires human review and sign-in in the Synter web UI or in each ad platform UI.

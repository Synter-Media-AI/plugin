---
name: kill-or-scale
description: "Classify active campaigns into Kill, Fix First, Hold, or Scale using statistical minimum-data gates."
argument-hint: "[optional target-cpa or target-roas]"
---

Run a read-only Kill-or-Scale campaign triage (following the **kill-or-scale** skill).

1. Confirm accounts with `list_connected_accounts` and confirm target CPA or target ROAS (plus gross margin for ROAS). Never invent a target or margin. If no accounts are connected, classify any pasted CSV or screenshot (**csv-screenshot-ad-audit**) or share `get_connect_link`.
2. Pull 14-to-30-day campaign performance with `get_paid_media_report`, `audit_campaign_waste`, `list_campaigns`, `list_campaign_guardrails`, `get_account_changelog`, `get_pixel_health`, `ga4_get_report`, `get_attribution`, `measure_incrementality`, and `forecast_campaign`.
3. Enforce minimum-data gates before classifying every campaign as `Kill`, `Fix First`, `Hold`, or `Scale` (in 15% to 25% steps), citing exact Account IDs, Campaign IDs, sample sizes, and suggested budget reallocations for the owner to apply in platform UIs or at https://synterai.com.

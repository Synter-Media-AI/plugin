---
name: launch-campaign
description: "Stage, preflight, publish, and optionally record non-executing approval for a campaign plan ready to launch in Synter web UI."
argument-hint: "<plan-id-or-brief>"
---

Prepare a campaign plan for human-reviewed launch in Synter (following the **launch-campaign** skill).

1. Confirm connected accounts (`list_connected_accounts`), inspect any existing plan (`get_campaign_plan`, `get_plan_execution`), or create and stage a paused draft (`create_campaign_plan`, `create_ad_copy`, `upsert_plan_entity` with desired state `paused`).
2. Verify tracking (`get_pixel_health`), guardrails (`list_campaign_guardrails`), and launch readiness (`run_launch_preflight`). Fix draft blockers before publishing.
3. Call `publish_plan_document` and present the exact plan version, entities, budgets, copy, warnings, and Campaign IDE link.
4. Only after explicit user confirmation of the reviewed plan, call `approve_campaign_plan` with `execute` set to `false`. Remind the user that launching live spend requires human review and sign-in in the Synter web UI.

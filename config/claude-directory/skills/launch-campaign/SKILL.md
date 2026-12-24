---
name: launch-campaign
description: "Stage, preflight, publish, and record approval for a paused campaign plan so it is ready to launch after human review and sign-in in the Synter web UI. Use when a user asks to prepare or launch a campaign from Claude."
---

# Launch Campaign (Stage, Preflight, and Approve for Web Launch)

Prepare a campaign plan end to end in Claude so it is verified, published, and ready for launch in Synter. Drafting, staging, preflight checks, and recording approval (with immediate execution disabled) happen in Claude; launching live spend requires human review and sign-in in the Synter web UI.

## 1. Confirm scope and existing plan state

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID**.

- If a plan already exists, inspect it with `get_campaign_plan` and check prior run state with `get_plan_execution`.
- If starting fresh, confirm objective, target CPA or ROAS, budget, audience, geo, landing page URL, and approved brand rules (`get_brand_guidelines`), then stage the plan with `create_campaign_plan`, `create_ad_copy`, and `upsert_plan_entity` (desired state set to `paused`).

## 2. Run tracking and launch preflight checks

Before publishing or requesting approval:

- Verify conversion tracking with `get_pixel_health` and account safety limits with `list_campaign_guardrails`.
- Run `run_launch_preflight` on the plan to surface missing URLs, tracking gaps, budget errors, or policy warnings. Fix any blocker in the draft with `upsert_plan_entity` and re-run preflight before continuing.

## 3. Publish for human review

Call `publish_plan_document` to move the plan to review and produce the Synter Campaign IDE URL. Present a concise summary to the user:

- Exact plan ID, version, platforms, entities, budgets, and tracking status.
- Draft ad copy and destination URLs.
- Any open preflight warnings or assumptions.
- Direct Campaign IDE link for review and launch.

## 4. Optionally record plan approval (no live execution)

Only after the user explicitly reviews the published summary and asks to record approval:

1. Call `approve_campaign_plan` with the required version, comment capturing the user confirmation, and `execute` set to `false`.
2. Confirm the server never executes plans live from this connector (`execute` set to `true` is blocked).
3. Direct the user to open the Campaign IDE link, sign in to the Synter web UI, and click Launch after final human review.

## Guardrails

- Drafting, staging, preflight, and non-executing approval happen in Claude.
- Launching live spend, pausing or enabling live campaigns, editing live budgets, and adding live keywords or negatives are not exposed on this connector and happen only after human review and sign-in in the Synter web UI.
- Never call `approve_campaign_plan` before the user has reviewed the exact plan version and explicitly confirmed approval.

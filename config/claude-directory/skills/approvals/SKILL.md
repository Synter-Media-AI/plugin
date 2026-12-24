---
name: approvals
description: "List pending safety alerts, campaign plans, and pending actions in Synter, explain every detail, and record explicit human approval or rejection for eligible items. Use when a user asks to review or act on pending approvals."
---

# Review and Record Pending Approvals

Inspect pending items held for review in the authenticated Synter workspace and record explicit human decisions on eligible items only. Reviewing and recording approval decisions (with live campaign execution disabled) happen in Claude; launching live spend always requires human review and sign-in in the Synter web UI.

## 1. Inspect pending items

Call `list_connected_accounts`, `get_pending_approvals`, and `list_campaign_guardrails`.

For any held campaign plan, also call `get_campaign_plan` and `run_launch_preflight` so the user sees the exact plan version, entities, budgets, destination URLs, and preflight status before deciding.

## 2. Summarize clearly before asking for a decision

Present every pending item in a plain table showing:

- Exact item ID / audit ID and item category.
- Platform, Account ID, Campaign or Plan name, and proposed action.
- Budget or risk impact and any preflight warnings.
- Eligibility on this connector:
  - **Eligible:** `safety`, campaign plan, and pending action items.
  - **Excluded:** organic post approvals and audience purchase approvals are excluded on this connector and must be handled in the Synter web UI.

## 3. Record only explicit human decisions

Never approve automatically, batch-approve unseen items, or infer consent from casual replies.

- For a **campaign plan** (`approve_campaign_plan`): wait until the user explicitly reviews the exact plan version and confirms approval. Always call with `execute` set to `false` and include a concise comment recording the decision. This records approval only and never starts live spend.
- For an **eligible pending item** (`update_pending_approval`): only call after the user explicitly chooses approve or reject for that exact item ID. Set the kind explicitly to `safety`, campaign plan, or pending action (using the exact supported schema enum from the live tool definition). Include confirmation text `I approve` only when the user explicitly enters it, or a clear reason when rejecting.

## 4. Hand off live execution to the web UI

After recording a decision, read back the updated state where available and remind the user clearly:

- Live plan launches, campaign pauses/enables, budget edits, and keyword or negative-keyword additions are not exposed on this connector.
- Launching an approved campaign plan happens only after human review and sign-in in the Synter web UI.

## Guardrails

- Never approve organic post or audience purchase items on this connector.
- Never pass `execute` as `true` to `approve_campaign_plan`.
- Never invent an audit ID, plan version, or confirmation phrase.

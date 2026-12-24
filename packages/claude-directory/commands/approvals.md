---
name: approvals
description: "List held safety, campaign plan, and pending action items in Synter and record explicit human approval or rejection decisions."
argument-hint: "[optional plan-id or item-id]"
---

Review and act on eligible pending approvals inside Synter (following the **approvals** skill).

1. Call `list_connected_accounts`, `get_pending_approvals`, and `list_campaign_guardrails`. For held plans, inspect `get_campaign_plan` and `run_launch_preflight`.
2. Show each item's exact ID, category, account, proposed change, risk/budget impact, and preflight status. Clearly mark organic post and audience purchase items as excluded on this connector (handle those in the Synter web UI).
3. Wait for explicit user confirmation on the exact item ID and version before calling `approve_campaign_plan` (always with `execute` set to `false`) or `update_pending_approval` (restricted to safety, campaign plan, and pending action kinds only, requiring explicit `I approve` or rejection).
4. State plainly that launching live spend requires human review and sign-in in the Synter web UI.

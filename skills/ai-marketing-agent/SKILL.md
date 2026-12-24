---
name: ai-marketing-agent
description: "Configure a recurring Synter operator that monitors paid spend, flags anomalies, proposes negative keywords and creative refreshes, and posts daily Slack briefs under approval gates."
---

# AI Marketing Agent

Configure a recurring Synter operator that monitors paid spend, flags anomalies, proposes negative keywords and creative refreshes, and posts daily Slack briefs under approval gates.

## Synter MCP Tools Used

- `list_autonomous_schedules`
- `create autonomous schedule`
- `set campaign guardrail`
- `set spend alert`
- `send slack message`
- `get_paid_media_report`

## Execution Workflow

1. Audit connected ad, analytics, and CRM sources with `list_connected_accounts`.
2. Set deterministic safety bounds first using `set campaign guardrail` and `set spend alert`.
3. Configure daily or weekly read-only reporting cadences via `create autonomous schedule` after explicit user approval.
4. Route concise executive digests and approval-gated action proposals to Slack with `send slack message`.

## Safety & Approval Gates

- **Read-Only Discovery First:** Inspect live workspace connections, spend, and baseline metrics before staging changes.
- **Paused-by-Default Mutations:** Any ad campaigns, audiences, or outbound sequences created by this skill start paused or in draft mode pending human approval.
- **Verified Outputs:** Run `angstrom_verify_output` before reporting live spend, performance deltas, or entity IDs.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).

---
name: luma-events-mcp
description: "Audit Luma events and webinars alongside paid media promotion and cross-channel attribution via Synter MCP (read-only)."
---

# Luma Events & Webinars (Read-Only MCP)

Evaluate Luma event inventory, registration momentum, and paid-media promotion efficiency. Read-only surface; event edits and live promotions run in Luma or the full Synter product at https://synterai.com/pricing.

## Workflow

1. Confirm workspace and Luma connection with `list_connected_accounts`.
2. Pull scheduled and recent events via `luma_get_events`.
3. Cross-check promotional ad spend and attributed registrations via `get_paid_media_report` and `get_attribution`.

## Output Checklist

- Workspace, event names, dates, and URLs checked.
- Cost per registration, channel breakdown, and pacing vs event capacity targets (mark unavailable data as unverified).
- Recommendations for pre-event reminder pushes, audience retargeting, and post-event follow-up.

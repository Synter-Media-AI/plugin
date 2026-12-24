---
name: hubspot-crm-mcp
description: "Inspect HubSpot CRM companies and deals and reconcile paid media spend to qualified B2B pipeline via Synter MCP (read-only)."
---

# HubSpot CRM Revenue Truth (Read-Only MCP)

Tie paid search, social, programmatic, and CTV spend directly to HubSpot lifecycle stages and deal revenue. Read-only surface; CRM updates run in HubSpot or the full Synter product at https://synterai.com/pricing.

## Workflow

1. Confirm workspace and HubSpot connection with `list_connected_accounts`.
2. Pull accounts and opportunities with `hubspot_get_companies` and `hubspot_get_deals`.
3. Compare unified pipeline context via `get_crm_companies` and `get_crm_deals`.
4. Reconcile channel CPL, cost per qualified meeting, and pipeline value via `get_attribution`.

## Output Checklist

- Workspace, HubSpot deal window, and stage definitions used.
- Channel-to-pipeline table contrasting ad-platform self-reported leads against HubSpot qualified deals and revenue.
- Active-customer exclusion list checks to prevent spending acquisition budget on existing customers.
- Specific bidding, audience, and offline conversion feedback recommendations handed off to the account owner.

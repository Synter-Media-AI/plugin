---
name: salesforce-crm-mcp
description: "Inspect Salesforce accounts and opportunities and tie cross-channel ad spend to verified enterprise pipeline via Synter MCP (read-only)."
---

# Salesforce CRM Revenue Truth (Read-Only MCP)

Reconcile paid media investments against Salesforce accounts, opportunities, and closed-won revenue for enterprise B2B growth teams. Read-only surface; Salesforce updates run in Salesforce or the full Synter product at https://synterai.com/pricing.

## Workflow

1. Confirm workspace and Salesforce connection with `list_connected_accounts`.
2. Pull accounts and opportunities via `salesforce_get_companies` and `salesforce_get_deals`.
3. Cross-reference unified CRM summaries using `get_crm_companies` and `get_crm_deals`.
4. Reconcile multi-touch pipeline influence and return on ad spend via `get_attribution`.

## Output Checklist

- Workspace, Salesforce date window, and opportunity stage mapping.
- Ad spend vs created pipeline, qualified pipeline, and closed-won ACV by channel (state exact attribution model).
- Data hygiene notes for missing `utm_source`, `utm_medium`, `utm_campaign`, or account matching gaps.
- Recommended budget shifts and offline conversion upload priorities handed off to the account owner.

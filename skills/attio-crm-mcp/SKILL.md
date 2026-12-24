---
name: attio-crm-mcp
description: "Inspect Attio CRM companies and deals and tie paid media spend to qualified B2B pipeline via Synter MCP (read-only)."
---

# Attio CRM Revenue Truth (Read-Only MCP)

Connect paid advertising spend directly to Attio companies and deal pipeline so optimization favors closed-won revenue instead of vanity clicks. Read-only surface; CRM writes run in Attio or the full Synter product at https://synterai.com/pricing.

## Workflow

1. Confirm workspace and Attio connection with `list_connected_accounts`.
2. Pull account and opportunity records using `attio_get_companies` and `attio_get_deals`.
3. Cross-check unified CRM pipeline views via `get_crm_companies` and `get_crm_deals` when multiple CRMs are connected.
4. Reconcile sourced and influenced pipeline against channel spend with `get_attribution`.

## Output Checklist

- Workspace, Attio record counts inspected, and stated date window.
- Pipeline stage breakdown (created, qualified, closed-won, closed-lost) tied to UTM/attribution fields where populated.
- Cost per qualified account, cost per opportunity, and active-customer exclusion recommendations for paid campaigns.
- Gaps in CRM tracking or attribution fields marked explicitly as unverified.

---
name: enrichment-tables
description: "Audit firmographic coverage, CRM hygiene, and ABM audience trait alignment across connected HubSpot, Salesforce, and Attio company records. Read-only; zero personal email enrichment or contact exports."
---

# CRM & ABM Account Segment Coverage Audit (Read-Only)

Audit company-level firmographic completeness, duplicate risks, deal-stage coverage, and ABM audience trait alignment across connected CRM platforms and ad-platform segments. Read-only diagnostics with zero personal email enrichment or contact exports.

## Synter MCP Tools Used

- `get_crm_companies`
- `get_crm_deals`
- `attio_get_companies`
- `hubspot_get_companies`
- `salesforce_get_companies`
- `list_audiences`
- `synter_signal_trait_search`
- `demandbase_get_performance`
- `angstrom_verify_output`

## Execution Workflow

1. Pull company-level records from connected CRMs (`get_crm_companies`, `attio_get_companies`, `hubspot_get_companies`, or `salesforce_get_companies`) alongside pipeline stages from `get_crm_deals`.
2. Measure field completeness (industry, company size, region, domain, lifecycle stage) and flag missing values explicitly as unavailable rather than inventing defaults.
3. Compare CRM segments against connected ABM audiences via `list_audiences`, valid trait taxonomy via `synter_signal_trait_search`, and account reach via `demandbase_get_performance`.
4. Deliver a prioritized hygiene table listing coverage gaps, recommended suppression segments (for example, existing customers or closed-lost exclusions), and ABM audience alignment fixes.

## Safety & Approval Gates

- **Company-level records only:** Zero personal email lookups, enrichment billing, or individual contact exports.
- **Read-only advisory workflow:** Report data quality gaps and recommended CRM/audience fixes for human review inside the source system.
- **Verified outputs:** Run `angstrom_verify_output` before reporting row counts, coverage percentages, or deal totals.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied by the account owner inside the ad platform UI.

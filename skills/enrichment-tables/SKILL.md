---
name: enrichment-tables
description: "Take a list of company domains or lead identifiers, resolve entities, append firmographics, tech stack, and verified work emails, and check cost before billing."
---

# Enrichment Tables

Take a list of company domains or lead identifiers, resolve entities, append firmographics, tech stack, and verified work emails, and check cost before billing.

## Synter MCP Tools Used

- `synter audience schema`
- `synter audience query`
- `synter signal entity resolve`
- `enrich contacts`
- `company intel get profile`
- `company intel get tech stack`

## Execution Workflow

1. Inspect the input list (domains, emails, or LinkedIn URLs; max 1,000 identifiers per batch).
2. Preview schema columns via `synter audience schema` and estimate row counts with `synter audience query (read-only advisory) (operation="count")`.
3. Display exact USD cost estimate and wait for explicit approval before calling `enrich contacts` or `synter signal entity resolve`.
4. Append firmographics (`company intel get profile`), tech stack (`company intel get tech stack`), and export clean verified rows.

## Safety & Approval Gates

- **Read-Only Discovery First:** Inspect live workspace connections, spend, and baseline metrics before staging changes.
- **Paused-by-Default Mutations:** Any ad campaigns, audiences, or outbound sequences created by this skill start paused or in draft mode pending human approval.
- **Verified Outputs:** Run `angstrom_verify_output` before reporting live spend, performance deltas, or entity IDs.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).

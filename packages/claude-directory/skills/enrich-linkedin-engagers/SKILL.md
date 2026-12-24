---
name: enrich-linkedin-engagers
description: "Turn LinkedIn post engagement and company interactions into ICP-scored, enriched buyer records ready for Prospector outreach or LinkedIn ABM retargeting."
---

# LinkedIn Engagers

Turn LinkedIn post engagement and company interactions into ICP-scored, enriched buyer records ready for Prospector outreach or LinkedIn ABM retargeting.

## Synter MCP Tools Used

- `pull_linkedin_company_engagement`
- `company intel search people`
- `enrich contacts`
- `synter signal entity resolve`
- `stage audience artifact`

## Execution Workflow

1. Pull company engagement signals with `pull_linkedin_company_engagement` or inspect supplied engager lists.
2. Filter profiles against ICP titles and target company criteria using `company intel get profile`.
3. Preview enrichment cost and obtain explicit approval before calling `enrich contacts` or `synter signal entity resolve`.
4. Stage qualified records into a reusable audience artifact (`stage audience artifact`) or Prospector campaign.

## Safety & Approval Gates

- **Read-Only Discovery First:** Inspect live workspace connections, spend, and baseline metrics before staging changes.
- **Paused-by-Default Mutations:** Any ad campaigns, audiences, or outbound sequences created by this skill start paused or in draft mode pending human approval.
- **Verified Outputs:** Run `angstrom_verify_output` before reporting live spend, performance deltas, or entity IDs.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).

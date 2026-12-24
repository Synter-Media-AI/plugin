---
name: post-engagers
description: "Capture buyers engaging on social posts, score ICP fit and company buying signals, and draft personalized context-rich follow-ups."
---

# Post Engagers

Capture buyers engaging on social posts, score ICP fit and company buying signals, and draft personalized context-rich follow-ups.

## Synter MCP Tools Used

- `pull_linkedin_company_engagement`
- `company intel get signals`
- `company intel search people`
- `prospector create campaign`
- `enrich contacts`

## Execution Workflow

1. Identify recent post engagers via `pull_linkedin_company_engagement` or user-provided engager exports.
2. Score each person's company for ICP fit and recent hiring/funding signals (`company intel get signals`).
3. Preview cost and enrich qualified contacts with `enrich contacts` only after confirmation.
4. Draft tailored first-touch messages referencing the exact post topic and signal.

## Safety & Approval Gates

- **Read-Only Discovery First:** Inspect live workspace connections, spend, and baseline metrics before staging changes.
- **Paused-by-Default Mutations:** Any ad campaigns, audiences, or outbound sequences created by this skill start paused or in draft mode pending human approval.
- **Verified Outputs:** Run `angstrom_verify_output` before reporting live spend, performance deltas, or entity IDs.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).

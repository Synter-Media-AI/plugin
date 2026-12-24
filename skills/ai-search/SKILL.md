---
name: ai-search
description: "Measure brand citations across ChatGPT, Perplexity, Gemini, and Claude, audit crawler readiness, discover prompt gaps, and ship schema and citation listicle plays."
---

# AI Search Visibility

Measure brand citations across ChatGPT, Perplexity, Gemini, and Claude, audit crawler readiness, discover prompt gaps, and ship schema and citation listicle plays.

## Synter MCP Tools Used

- `get_llm_visibility_overview`
- `list llm visibility prompts`
- `list_llm_visibility_sightings`
- `list_llm_visibility_opportunities`
- `audit_llm_crawler_readiness`
- `run llm visibility scan`
- `generate jsonld schema markup`

## Execution Workflow

1. Inspect baseline AI answer share with `get_llm_visibility_overview` and `list llm visibility prompts`.
2. Run `audit_llm_crawler_readiness` and `audit_coding_agent_readiness` to verify `robots.txt`, `llms.txt`, and structured markup.
3. Surface unowned buyer prompts via `list_llm_visibility_opportunities` and `find llm citation listicles`.
4. Generate `generate jsonld schema markup` and an execution roadmap via `recommend llm visibility strategy`.

## Safety & Approval Gates

- **Read-Only Discovery First:** Inspect live workspace connections, spend, and baseline metrics before staging changes.
- **Paused-by-Default Mutations:** Any ad campaigns, audiences, or outbound sequences created by this skill start paused or in draft mode pending human approval.
- **Verified Outputs:** Run `angstrom_verify_output` before reporting live spend, performance deltas, or entity IDs.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).

---
name: learn
description: "Capture reusable corrections and guardrails into Synter MCP workspace SOPs via load skill, add skill, and publish skill after explicit user approval. Use when the user invokes /learn or asks to remember a workflow correction."
---

# Learn Skill (`/learn`)

Persist reusable behavioral guardrails, workflow corrections, and verified fixes into Synter MCP workspace SOPs so future agent runs avoid repeating mistakes.

## Workflow

1. **Analyze the Correction or Fix**
   - Review recent user corrections, overrides, failures, or successful workarounds to isolate the generalized root cause rather than a one-off symptom.
   - Strip all PII, email addresses, customer names, account IDs, tokens, and credentials. Use generic placeholders (for example `123456789` or `user@example.com`) if an example is needed.
   - Confirm the lesson is genuinely reusable. If no new durable guardrail or workflow improvement is needed, explain why and exit without proposing changes.

2. **Inspect Existing Synter Skills (`load skill`)**
   - Call `load skill (read-only advisory) ()` with no `skill slug` to list existing workspace SOPs (`source: "workspace"`) and public Synter playbooks (`source: "builtin"`).
   - Built-in Synter playbooks (`source: "builtin"`) are platform-owned read-only defaults; workspace SOPs (`source: "workspace"`) persist team-specific rules via `publish skill` and override Synter defaults when relevant.
   - Prefer updating an existing workspace SOP (`load skill (read-only advisory) (skill slug="...")` first) before creating a new kebab-case slug.

3. **Dry-Run Agent-Shield Scan (`add skill`) & Propose Before Saving**
   - Never mutate live workspace skills silently.
   - Draft the complete `SKILL.md` document with valid YAML frontmatter (`name: <slug>`, `description: "..."`, `visibility: private`).
   - Run `add skill (read-only advisory) (skill slug="<slug>", content="...")` first to verify `agent shield.verdict == "CLEAN"` without saving.
   - Present the classification (update vs. new SOP), rationale, and exact proposed changes to the user for explicit approval.

4. **Publish & Read Back (`publish skill` -> `load skill`)**
   - Only after explicit user approval, call `publish skill (read-only advisory) (skill slug="<slug>", content="...")`.
   - Immediately call `load skill (read-only advisory) (skill slug="<slug>")` to verify the updated skill is saved and readable.

## Safety Guardrails

- **Proposal-first write gate:** Never call `publish skill` without explicit user approval of the proposed content.
- **Zero secrets or PII:** Never store API keys, cookies, raw client lists, or live customer identifiers inside any skill.
- **Agent-Shield required:** Resolve any `add skill` findings before calling `publish skill`.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).

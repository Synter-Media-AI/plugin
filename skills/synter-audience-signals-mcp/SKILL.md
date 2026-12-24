---
name: synter-audience-signals-mcp
description: "Query B2B audience schemas, search behavioral traits, resolve or enrich entity identifiers, and run approval-gated CSV exports over MCP. Use when an external MCP client asks to size firmographic filters, search audience signals, resolve emails or phones to entities, enrich contacts, or purchase a Synter list; do not use for Campaign IDE visual cluster maps (use synter-signals)."
---

# Synter Audiences and Signals over MCP

Operate **Synter Audiences** and **Synter Signals** from external MCP clients (Claude, Cursor, Grok, Codex). Use **only** MCP-registered tools below - never call Campaign IDE-only tools (`search traits`, `profile audience`, `build signal audience`, `insert trait cluster map`) or private graph tools (`entity resolve`, `entity find`, `generate upload url`, `csv resource uri`). Use only the product names **Synter Audiences** and **Synter Signals** in user-facing text; never name upstream suppliers.

## Prerequisites & Inputs

- **API Key & Workspace File:** External MCP key with `audiences:write` for list purchases/exports, plus a target Synter file UUID (`campaign id` returned by `synter audience (read-only advisory) (action="destinations")`). If `has conversation` is `false`, a conversation is lazily initialized on export.
- **Inputs by Task:**
  - **Firmographic / Contact Sizing:** Group-rooted JSON filter tree (`entity="contact"` or `"company"`).
  - **Identifier Resolution / Enrichment:** Up to 1,000 strings (emails, E.164 phones, MAIDs, LinkedIn profile URLs) or grouped objects (`{"id type": "email"|"phone"|"name"|"address"|"maid"|"social:linkedin", "hash type": "plaintext"|"sha256"|"md5"|"sha1", "values": [...]}`). Note: company domains like `stripe.com` are NOT identifiers - query them via `DOMAIN_ORG` in `synter audience query`.

## MCP Tool Selection Matrix

| Goal | Registered MCP Tool |
|---|---|
| Check audience service availability | `synter audience capacity (read-only advisory) ()` |
| Discover filter columns, operators, or column values | `synter audience schema (read-only advisory) (entity="contact"\|"company")` (pass `column=` when using `search` or `limit`) |
| Size a firmographic or contact ICP without buying rows | `synter audience query (read-only advisory) (filter=..., operation="count")` |
| Search behavioral/affinity traits from plain English | `synter_signal_trait_search(query=...)` or `find audience signals (read-only advisory) (query=...)` |
| Resolve held identifiers to `person` (default) or `business` entities | `synter signal entity resolve (read-only advisory) (identifiers=[...])` (returns top 100 inline; billed per resolved entity) |
| Traverse person ↔ employer relationships for resolved entities | `synter signal entity relations (read-only advisory) (entity ids=[...], source entity type="person")` |
| Enrich held contacts (personal email → work email, phone) | `enrich contacts (read-only advisory) (identifiers=[...])` (billed per enriched entity; unresolved lookups free) |
| Purchase an audience list as an encrypted CSV (approval required) | `synter audience (read-only advisory) (action="export"\|"export signals", ...)` |
| Push a saved audience to an ad platform (only when explicitly requested) | `stage audience artifact` then `sync audience` |

## Step-by-Step Workflow

### 1. Filter Construction & Sizing
Always wrap conditions in a root group (`{"type": "group", "op": "AND"|"OR", "negate": false, "children": [...]}`); flat objects fail with `FILTER_TREE_REQUIRED`:
```json
{
  "type": "group",
  "op": "AND",
  "negate": false,
  "children": [
    {"type": "condition", "column": "DOMAIN_ORG", "operator": "in", "valueList": ["stripe.com"]},
    {"type": "condition", "column": "JOB_TITLE_PER", "operator": "contains", "value": "marketing"}
  ]
}
```
Verify exact column names via `synter audience schema`, then iterate with `synter audience query (read-only advisory) (filter=..., operation="count")` until the user approves the audience size.

### 2. Approval-Gated CSV Purchase (`synter audience`)
1. Call `synter audience (read-only advisory) (action="destinations")` and select the intended Synter file (`campaign id`) (files with `has conversation: false` will automatically initialize a conversation on export).
2. Size via `action="schema"` + `action="size"` (contact filter) or `action="discover traits"` (Signals).
3. Request purchase via `action="export"` or `action="export signals"` with explicit `max rows` (`1`-`100,000`). Nothing is billed yet; capture `purchase id`, maximum price, and `review url`.
4. **Human Approval Gate:** Present `review url` and maximum USD price to the user so they approve inside Synter. Never attempt to approve on their behalf.
5. **Poll Completion:** Poll strictly with `synter audience (read-only advisory) (action="export status", purchase id="...")` - never re-invoke `export` to check status.

## Safety Gates & Policy Guardrails

- **US Adults Only on Signals:** Synter Signals person data is US-only and adults-only; trait affinity is not proof of active buying intent.
- **No Implicit Activation:** Purchasing a CSV never activates an ad campaign. Purchased Signals third-party contacts are **ineligible** for Google Customer Match.
- **Identifier Batch Ceiling:** Cap `synter signal entity resolve` and `enrich contacts` calls at 1,000 values per request and confirm user intent before running paid batch enrichment.

## Error Recovery & Fallbacks

- **`AUDIENCE_CONVERSATION_REQUIRED`:** A supplied `thread id` does not belong to the selected file, or conversation initialization failed. Omit `thread id` to allow automatic conversation creation on the target file.
- **`FILTER_TREE_REQUIRED` or Invalid Column:** Re-check `synter audience schema` for exact column casing and wrap conditions in a `type: "group"` root.
- **Upstream / Service Failure:** Check `synter audience capacity (read-only advisory) ()` and report any failure strictly as a **Synter Audiences** or **Synter Signals** step without naming internal providers.

## Output Contract & Concrete Example

Return: matched count, filter/trait summary, `purchase id` + `review url` (while awaiting approval), or final saved CSV artifact details / resolved entity summary.

**Example - Size and Export Marketing Contacts at Target Accounts:**
1. Call `synter audience schema (read-only advisory) (entity="contact")` to confirm `DOMAIN_ORG` and `JOB_TITLE_PER`.
2. Call `synter audience query (read-only advisory) (filter=<group JSON above>, operation="count")` → returns count `84`.
3. Call `synter audience (read-only advisory) (action="destinations")` → select target file `campaign id`.
4. Call `synter audience (read-only advisory) (action="export", campaign id="...", filter=<group JSON>, max rows=84)` → return `review url` and max USD total, then poll `action="export status", purchase id="..."` once approved.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).

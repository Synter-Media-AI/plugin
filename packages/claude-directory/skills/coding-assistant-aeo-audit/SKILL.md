---
name: coding-assistant-aeo-audit
description: "Audit how well AI coding assistants and LLM crawlers discover, parse, and cite a brand's product, docs, pricing, and developer tooling using developer-discovery and visibility tools. Works with a website address alone; use when auditing developer AEO or AI discovery."
---

# Coding Assistant & LLM Crawler AEO Audit

Measure how reliably AI coding assistants (Claude Code, Cursor, Codex, and autonomous developer tools) and AI search crawlers discover, parse, and recommend your product, docs, and APIs. Works with a website address even before connecting ad accounts. Reads only; site, crawler rules, LLM index file, and schema edits happen in your repo.

## 1. Confirm brand and canonical domain

Verify the target brand and canonical domain via `get_workspaces`, `get_brand_guidelines`, or the website address supplied by the user.

No account connected yet? Just provide your website or docs domain to run the live crawler and developer-discovery readiness checks immediately, or connect Search Console via `get_connect_link` for query overlap.

## 2. Run coding assistant and LLM readiness checks

Execute the full read-only AI discovery suite:

- **Coding assistant discoverability:** `audit_coding_agent_readiness`, `get_coding_agent_visibility`, and `measure_coding_agent_discovery` to assess machine-readable docs, MCP and API clarity, structured endpoints, and assistant recommendation share.
- **LLM crawler and citation checks:** `audit_llm_crawler_readiness`, `get_llm_visibility_overview`, `list_llm_visibility_sightings`, `list_llm_visibility_opportunities`, and `discover_llm_visibility_prompts`.
- **Organic search reinforcement (when connected):** `google_search_console_get_sites`, `google_search_console_get_performance`, and `google_search_console_get_keyword_opportunities` to connect high-intent developer queries with documentation pages.

## 3. Separate observed facts from improvement priorities

Organize findings into four crisp checks:

1. **Crawler access and crawler rules policy:** Which AI and search crawlers are allowed vs blocked (`audit_llm_crawler_readiness`), respecting intentional site-owner restrictions before recommending changes.
2. **Machine-readable documentation:** Presence and clarity of the LLM index file, concise quickstarts, pricing transparency, canonical API/MCP schemas, and clean HTML/Markdown text without JS-only walls (`audit_coding_agent_readiness`).
3. **Observed citations and discovery share:** Exact prompts, engines, addresses, and dates where the brand appears or loses to competitors (`get_coding_agent_visibility`, `list_llm_visibility_sightings`, `list_llm_visibility_opportunities`).
4. **High-intent prompt gaps:** Specific buyer and developer prompts (`discover_llm_visibility_prompts`) where documentation or comparison pages are missing.

## 4. Deliver the AEO engineering checklist

Output:

- **Observed readiness table:** Check, Status (`Pass`, `Gap`, `Unverified`), Observed Evidence, and Impact.
- **Top 5 prioritized fixes** (concrete docs, schema, LLM index file, and comparison-page additions) for the owner's engineering or content team to ship and re-measure afterward.

## Rules

- Never invent an AEO score, citation rate, or ranking guarantee not returned by the tools.
- Never claim that adding an LLM index file or allowing crawlers guarantees AI citation; recommend re-running `measure_coding_agent_discovery` after changes ship.
- Keep all recommendations strictly read-only.

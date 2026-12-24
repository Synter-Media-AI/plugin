---
name: brand-agency-os
description: "Run the 4-phase Art. Heart. Math. brand and growth strategy workflow (Strategy 360 Audit, 5+3 Peer Benchmark, 3 Personas, Key Messaging Matrix, R1-R4 Creative Convergence, Production Preflight, and 8-System Marketing) grounded in live Synter MCP telemetry."
---

# Brand Agency OS (Art. Heart. Math.)

Execute a disciplined 4-phase agency workflow that prevents off-brand creative drift and ungrounded campaign launches. This read-only skill synthesizes live workspace data, competitive signals, and brand guidelines into structured strategy and creative briefs. Live execution runs in the full Synter product at https://synterai.com/pricing.

## Phase 01: Strategy (Heart)

1. **Alignment and baseline:** call `get_workspaces`, `list_connected_accounts`, and `get_brand_guidelines` to confirm scope, existing brand tokens, and live data sources.
2. **360 Insights and 8-System audit:** evaluate Authority, Search (SEO and AI), Organic Social, Email/CRM, Web Optimization, Earned Media/Reviews, Paid Media, and Events using `get_paid_media_report`, `get_attribution`, `get_llm_visibility_overview`, `audit_llm_crawler_readiness`, `google_search_console_get_performance`, and `get_pixel_health`.
3. **Peer benchmark (5 direct / 3 indirect):** inspect competitor ad angles and whitespace via `get_public_ad_library` and `research_campaign_opportunity`.
4. **Personas (3 Muses) and Key Messaging Matrix:** define three evidence-backed buyer personas across Attract, Engage, Capture, and Retain stages, plus positioning foundation, brand promise, top three narratives, approved proof library (never fabricate quotes), and negative positioning guardrails.
5. **Gate 1 (Strategy Summit):** lock personas and messaging before generating creative concepts.

## Phase 02: Creative Convergence (Art)

Enforce four gated rounds instead of one-shot ad generation:

- **R1 Creative Intent:** 2 to 3 tonal/material directions aligned to Phase 01.
- **R2 Concept Debut:** up to 3 distinct concepts tested across 3 key assets (homepage hero, evergreen ad trio, deck/social frame); operator selects one direction.
- **R3 Refinement:** expand the chosen direction across full asset specs.
- **R4 Final Lock:** lock brandmark rules, typography, contrast polarity, and verbal/visual guidelines.

## Phase 03: Production Readiness

Verify asset coverage with `list_creative_assets`, check tracking health with `get_pixel_health`, inspect staged plans with `get_campaign_plan`, and run `run_launch_preflight` before Gate 3 (Soft Launch).

## Phase 04: Integrated 8-System Growth (Math)

Map coordinated plays across all 8 marketing systems with clear KPIs, budget ceilings (`list_campaign_guardrails`), and closed-won revenue feedback loops (`get_attribution`, `get_crm_deals`, `shopify_get_sales_summary`).

## Deliverable Format

Produce a concise phase-gated brief linking every claim and recommendation to observed Synter MCP reads, clearly marking missing data sources as unverified.

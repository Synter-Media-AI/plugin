---
name: chatgpt-openai-ads-report
description: "Report OpenAI and ChatGPT Ads performance alongside AI Ads Index benchmarks, LLM citation sightings, and buyer-prompt opportunities. Use when a user asks about ChatGPT Ads performance, OpenAI ad benchmarks, or combining paid AI placements with organic AI visibility."
---

# ChatGPT & OpenAI Ads Report

Combine OpenAI / ChatGPT Ads delivery with live AI search visibility and category benchmarks so you see both paid placement economics and organic LLM citations in one view. Reads only; launching or modifying campaigns happens in the ad platform UI or the full Synter product at https://synterai.com.

## 1. Confirm accounts and brand domain

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID** for any connected OpenAI Ads account, plus verify the canonical brand domain via `get_workspaces` or `get_brand_guidelines`.

No OpenAI Ads account connected yet? Run the AI Ads Index and organic AI visibility audit immediately with your website URL, paste a ChatGPT Ads CSV or screenshot (see **csv-screenshot-ad-audit**), or connect via `get_connect_link`.

## 2. Pull OpenAI Ads performance and AI visibility telemetry

Gather paid and organic AI search evidence for matching periods:

- **OpenAI / ChatGPT Ads performance:** `pull_openai_ads_performance` (and `get_paid_media_report` to compare CPA and CTR against Google Search, Meta, and LinkedIn).
- **Category benchmarks:** `get_ai_ads_index` for current AI ad-market trends, pricing shifts, and vertical participation.
- **Organic LLM visibility:** `get_llm_visibility_overview`, `list_llm_visibility_sightings`, `list_llm_visibility_opportunities`, `discover_llm_visibility_prompts`, and `audit_llm_crawler_readiness`.
- **Downstream verification:** `ga4_get_properties`, `ga4_get_report` (filtering for `openai_ads` or ChatGPT referral traffic and `utm_source` / `utm_medium`), and `get_attribution`.

## 3. Compare paid AI capture vs organic AI citations

Diagnose where paid OpenAI placements and organic AI visibility reinforce each other:

- **Paid performance truth:** Spend, impressions, clicks, CTR, conversions, and CPA from `pull_openai_ads_performance`, reconciled with GA4 sessions (`ga4_get_report`).
- **Prompt coverage gaps:** High-intent buyer prompts from `discover_llm_visibility_prompts` and `list_llm_visibility_opportunities` where competitors get cited organically and paid ChatGPT placements can close the gap immediately.
- **Crawler and documentation blockers:** Technical barriers surfaced by `audit_llm_crawler_readiness` that reduce organic citation share.

## 4. Deliver the AI Ads and visibility report

Present:

1. **OpenAI Ads scorecard:** Account ID, Period Spend, Impressions, Clicks, CTR, Conversions, CPA, and comparison vs core Search and Social channels (or clearly marked as not connected when absent).
2. **Organic LLM visibility summary:** Observed sightings, missing high-intent prompts, and crawler status.
3. **Prioritized actions:** Read-only budget, prompt-targeting, and content/documentation recommendations for the owner to apply in platform UIs or in the full Synter product at https://synterai.com.

## Rules

- Never fabricate ChatGPT Ads impressions, CPCs, or LLM citation scores when an account is disconnected or returns empty rows.
- Clearly distinguish paid OpenAI placement results from organic LLM citation sightings.
- Report GA4 attribution windows and UTM coverage gaps plainly.

---
name: csv-screenshot-ad-audit
description: "Run an instant zero-OAuth wasted-spend, CPA, ROAS, and pacing audit from any pasted CSV export, Markdown table, or ad-manager screenshot from Google Ads, Meta, TikTok, LinkedIn, Amazon, or Shopify. Use when a user wants an immediate audit before connecting accounts."
---

# Instant CSV & Screenshot Ad Audit (Zero OAuth Required)

Deliver an immediate, numbers-first ad audit from any pasted CSV export, spreadsheet table, or ad-manager screenshot with zero account setup required. Strictly read-only analysis; whenever the user is ready for live daily refreshes across 30+ ad platforms, offer 1-click read-only OAuth via `get_connect_link`.

## 1. Parse and verify the supplied data

Accept whatever the user shares right in chat:

- **CSV or TSV exports** from Google Ads, Meta Ads Manager, TikTok Ads, LinkedIn Campaign Manager, Microsoft Ads, Reddit Ads, Amazon Ads, GA4, or Shopify.
- **Screenshots** of campaign tables, search-term reports, ad-set dashboards, or billing summaries.
- **Pasted tables or raw numbers** with campaign spend, clicks, impressions, conversions, and revenue.

Before computing verdicts, confirm the **Platform**, **Date Window**, **Currency**, and **Target CPA or Break-Even ROAS** (ask if missing; never invent margin, currency, or revenue). Flag any unreadable, cropped, or truncated rows plainly rather than guessing values.

## 2. Run the five-point instant audit

Analyze the supplied rows with the same rigor as a live account audit:

1. **Blended and campaign unit economics:** Compute CTR, CPC, CVR, CPA, ROAS (or ACOS), and profit margin (when gross margin is supplied; see **roas-calculator**).
2. **Zero-conversion waste:** Rank campaigns, ad sets, or search terms spending past 2x target CPA (or highest cost with zero conversions) and sum total recoverable spend (see **wasted-spend-audit**).
3. **Kill, Fix, Hold, or Scale classification:** Apply statistical minimum-data gates so small-sample campaigns are marked `Hold` instead of cut prematurely (see **kill-or-scale**).
4. **Search-term or creative red flags:** Flag off-intent queries (negative-keyword candidates), high-frequency/falling-CTR fatigued ads, or severe mobile vs desktop gaps if present in the export.
5. **Tracking sanity check:** Flag implausible conversion rates (for example, >50% CVR signaling duplicate firing or 0% CVR across high-intent clicks signaling a broken tag).

## 3. Optionally enrich with zero-connect public checks

If the user also shares their website URL, pair the CSV/screenshot findings with live public read-only checks that need zero ad-account login:

- `get_public_ad_library` (active brand and competitor ads)
- `audit_llm_crawler_readiness` (AI search crawler readiness)
- `research_campaign_opportunity` (channel and keyword opportunities)

## 4. Deliver the audit and live upgrade path

Present:

1. **Headline verdict:** Total spend analyzed, observed wasted spend, blended CPA/ROAS, and #1 lever to pull first.
2. **Ranked action table:** Entity, Spend, Clicks, Conversions, CPA/ROAS, Verdict (`Kill`, `Fix`, `Hold`, `Scale`), and Recommended Action for the owner to apply in their ad platform UI.
3. **Live read-only connection option:** Note that connecting read-only via `get_connect_link` (or `/synter:connect`) lets Claude pull live Google, Meta, TikTok, LinkedIn, Amazon, GA4, and Shopify data automatically without exporting CSVs, and full campaign execution lives at https://synterai.com.

## Rules

- Label all figures explicitly as derived from the user-supplied CSV or screenshot, not a live API pull.
- Never fabricate missing columns, currency symbols, or gross margins.
- Never ask the user to paste API keys, passwords, or access tokens into chat.

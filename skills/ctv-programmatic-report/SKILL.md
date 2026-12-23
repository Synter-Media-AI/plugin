---
name: ctv-programmatic-report
description: "Build a Connected TV (CTV), programmatic DSP, native, and video performance report across StackAdapt, Demandbase, Taboola, and YouTube paired with assisted-conversion and incrementality evidence. Use when a user asks for a CTV, programmatic, DSP, or upper-funnel video ad report."
---

# CTV & Programmatic Report

Report Connected TV, programmatic display, native, and YouTube campaigns on the metrics that actually reflect upper-funnel delivery and assisted lift rather than misjudging them on last-click CPA. Reads only; pacing and targeting edits happen in each DSP or the full Synter product at https://synterai.com.

## 1. Confirm connected DSP and video accounts

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID**. State clearly which programmatic and video platforms are connected and which are not; offer `get_connect_link` if a required DSP is missing.

## 2. Pull DSP, native, and video delivery

Pull comparable date windows across every connected channel:

- **StackAdapt (CTV and Programmatic):** `stackadapt_get_campaigns` for spend, impressions, and delivery; `stackadapt_get_campaign_structure` for targeting and flighting setup; `stackadapt_get_audiences` for active segments; and `stackadapt_get_company_domain_performance` for B2B account-domain reach.
- **Demandbase (B2B Programmatic and ABM):** `demandbase_get_campaigns` and `demandbase_get_performance` for account-based impressions, engagement, and spend.
- **Taboola (Native and Open Web):** `taboola_get_accounts`, `taboola_get_campaigns`, and `taboola_get_performance` for native reach, CTR, CPC, and conversions.
- **YouTube and Video:** `youtube_get_videos` for video inventory context, combined with `pull_google_ads_performance` and `run_gaql_query` for video campaign spend, views, view rate, and conversions.

## 3. Measure assisted impact and lift

CTV living-room impressions and display views rarely produce direct click-through conversions. Pair DSP delivery with downstream measurement:

- **Assisted paths:** `get_attribution` to see how programmatic and video touches assist search, direct, and paid social conversions.
- **Branded and direct lift:** `ga4_get_properties` and `ga4_get_report` to compare direct, branded search, and landing-page sessions before and during active flights.
- **Incrementality:** `measure_incrementality` where configured to separate incremental lift from baseline demand.
- **Spend accuracy:** `get_spend_reconciliation` to confirm DSP billing alignment.

## 4. Deliver the CTV and programmatic readout

Structure the report around four lenses:

1. **Delivery and efficiency:** Spend, impressions, CPM, video completion or view rate (where returned), and pacing vs flight budget by platform and account ID.
2. **Audience and domain coverage:** Active segments (`stackadapt_get_audiences`), top engaged B2B company domains (`stackadapt_get_company_domain_performance`, `demandbase_get_performance`), and overlap flags.
3. **Downstream influence:** Assisted conversions (`get_attribution`), branded/direct site lift (`ga4_get_report`), and incrementality notes.
4. **Recommended next steps:** Frequency-cap, dayparting, geo-holdout, or creative-refresh recommendations for the owner to apply in the DSP UI or in the full Synter product at https://synterai.com.

## Rules

- Never evaluate CTV solely on last-click ROAS or last-click CPA without explaining view-through and assisted behavior.
- Report unavailable DSP metrics (such as household reach or quartile completion when not returned by the tool) as unverified rather than estimating them.
- Always identify exact Platform, Account Name, Account ID, and Campaign IDs.

---
name: abm-account-engagement
description: "Analyze B2B account-based marketing (ABM) engagement and pipeline influence by combining LinkedIn Ads, Demandbase, StackAdapt domain reach, and CRM companies and deals (HubSpot, Salesforce, Attio). Companies and deals only; zero personal contact exports."
---

# ABM Account Engagement Audit

Connect B2B ad exposure directly to target-account engagement and open CRM pipeline so marketing and sales focus spend on accounts that can actually close. Strictly company-level and deal-level reads only; this plugin never exports personal contacts, sends outreach, or edits CRM records.

## 1. Confirm connected B2B ad and CRM accounts

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID** for connected B2B ad channels and CRMs. Note plainly which platforms are missing and offer `get_connect_link` when needed.

## 2. Pull ABM ad delivery and audience coverage

Read company-level ad exposure across connected B2B platforms:

- **LinkedIn Ads:** `pull_linkedin_ads_performance` for campaign spend, impressions, clicks, leads, and CPL, plus `list_audiences` to verify matched company lists and exclusion lists (see **linkedin-ads-targeting**).
- **Demandbase:** `demandbase_get_campaigns` and `demandbase_get_performance` for ABM campaign impressions and account engagement.
- **StackAdapt:** `stackadapt_get_company_domain_performance` for programmatic impressions and clicks by company domain.
- **Events and firmographic context (when connected):** `luma_get_events` for field or webinar event context and `synter_signal_trait_search` for firmographic targeting trait discovery.

## 3. Join with CRM companies and deals

Pull company and pipeline records (never individual personal contacts) using the connected CRM tools:

- **Unified CRM reads:** `get_crm_companies` and `get_crm_deals`.
- **Provider-specific reads:** `hubspot_get_companies` and `hubspot_get_deals`, `salesforce_get_companies` and `salesforce_get_deals`, or `attio_get_companies` and `attio_get_deals`.
- **Multi-touch context:** `get_attribution` for cross-channel touchpoints linked to pipeline stages.

Match ad-engaged company domains against CRM company records and open or closed-won deals over the agreed window (typically 30 to 90 days to reflect B2B buying cycles).

## 4. Diagnose ABM funnel gaps

Compute and report at the company and deal level:

- **Account coverage:** Percentage of active target or open-deal companies receiving impressions. Flag high-value open deals getting zero ad air cover.
- **ICP leakage:** Ad spend landing on off-ICP domains or existing customers missing from exclusion lists.
- **Pipeline economics:** Ad spend vs influenced open pipeline, cost per engaged target account, and stage velocity where CRM deal dates are returned.

## 5. Deliver the ABM readout

Provide:

1. **ABM funnel summary:** Target Companies -> Ad-Engaged Companies -> Open Deals -> Influenced Pipeline Value.
2. **Coverage gaps and waste:** Under-served high-value deal accounts and off-ICP domains burning budget.
3. **Read-only next steps:** Recommended target-list refreshes, customer exclusion updates, and stage-specific messaging tweaks for the owner to apply in the ad platform UI or in the full Synter product at https://synterai.com.

## Rules

- Restrict all CRM analysis strictly to company and deal records; never attempt bulk personal contact extraction or outbound messaging.
- State B2B attribution windows and matching assumptions (for example, domain-level match vs exact UTM attribution) explicitly.
- Separate observed CRM deal values from unverified or disconnected CRM sources.

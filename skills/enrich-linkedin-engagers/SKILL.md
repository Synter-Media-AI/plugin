---
name: enrich-linkedin-engagers
description: "Analyze company-level LinkedIn ad and post engagement alongside ABM reach and CRM account data to prioritize target B2B accounts for LinkedIn ABM retargeting. Read-only; zero personal contact exports."
---

# LinkedIn Company Engagement & ABM Fit Analysis (Read-Only)

Analyze company-level LinkedIn engagement alongside ABM platform telemetry and CRM account records to prioritize high-fit target accounts for LinkedIn ABM retargeting and content planning. Zero personal contact exports or automated outreach.

## Synter MCP Tools Used

- `pull_linkedin_company_engagement`
- `demandbase_get_performance`
- `stackadapt_get_company_domain_performance`
- `get_crm_companies`
- `get_crm_deals`
- `list_audiences`
- `get_brand_guidelines`
- `angstrom_verify_output`

## Execution Workflow

1. Pull company-level engagement summaries with `pull_linkedin_company_engagement` (and pair with `demandbase_get_performance` or `stackadapt_get_company_domain_performance` when connected).
2. Compare engaged companies against ICP definitions in `get_brand_guidelines`, existing segments in `list_audiences`, and active accounts in `get_crm_companies` and `get_crm_deals`.
3. Segment results strictly at the company level: existing customers, open opportunities, net-new ICP accounts, and out-of-ICP noise.
4. Deliver an advisory retargeting and content blueprint recommending which company segments to include, exclude, or prioritize inside LinkedIn Campaign Manager.

## Safety & Approval Gates

- **Company-level analytics only:** Report aggregate company engagement only; never export or scrape personal LinkedIn profiles or contact emails.
- **Read-only advisory workflow:** All audience updates and campaign launches must be reviewed and applied by the account owner inside LinkedIn Campaign Manager.
- **Verified outputs:** Run `angstrom_verify_output` before reporting engagement counts, pipeline matches, or account tiers.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied by the account owner inside the ad platform UI.

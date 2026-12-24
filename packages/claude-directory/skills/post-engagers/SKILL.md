---
name: post-engagers
description: "Audit company-level engagement on LinkedIn organic and paid posts, match engaged accounts against ICP traits and CRM deals, and recommend relevant ABM content angles. Read-only; zero personal contact scraping or automated messaging."
---

# Social Post Company Engagement Audit (Read-Only)

Audit company-level engagement patterns on LinkedIn posts, cross-reference engaged organizations against ICP traits and CRM pipeline, and recommend relevant content and ABM follow-up themes. Zero personal profile scraping or automated messaging.

## Synter MCP Tools Used

- `pull_linkedin_company_engagement`
- `get_crm_companies`
- `get_crm_deals`
- `synter_signal_trait_search`
- `get_brand_guidelines`
- `angstrom_verify_output`

## Execution Workflow

1. Pull recent company-level post engagement using `pull_linkedin_company_engagement`.
2. Check which engaged organizations match active opportunities or customer records via `get_crm_companies` and `get_crm_deals`.
3. Map recurring topics and firmographic attributes against ICP traits with `synter_signal_trait_search` and brand positioning in `get_brand_guidelines`.
4. Recommend follow-up organic content themes, case studies, and ABM ad creative angles tailored to the engaged account segments.

## Safety & Approval Gates

- **Company-level privacy guard:** Operate on aggregate organization-level engagement data only; never scrape individual profiles or send unsolicited DMs.
- **Read-only discovery first:** Label any missing CRM or engagement data as unavailable instead of estimating zeros.
- **Verified outputs:** Run `angstrom_verify_output` before citing engagement counts, company matches, or pipeline figures.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied by the account owner inside the ad platform UI.

---
name: prospecting
description: "Define B2B Ideal Customer Profiles (ICP), research account fit and public buying triggers, and size target market segments using Synter CRM, audience, and market-opportunity read tools with strict GDPR, CAN-SPAM, and anti-scraping guardrails."
---

# B2B Account Research & ICP Segmentation (Read-Only)

Define, filter, size, and qualify target B2B accounts and Ideal Customer Profiles (ICPs) using Synter CRM records, audience inventories, behavioral traits, and market-opportunity research under strict privacy and anti-scraping compliance.

## Synter MCP Tools Used

### Read & Audit Tools

- `get_brand_guidelines`
- `get_crm_companies`
- `get_crm_deals`
- `list_audiences`
- `synter_signal_trait_search`
- `research_campaign_opportunity`
- `angstrom_verify_output`

### Execution & Staging (Advisory Only in Read-Only Profile)

This read-only `/mcp/directory` profile does not enrich personal contact emails, export contact lists, scrape external sites, or push records to outbound sending tools. Deliver ICP blueprints, trait query plans, and account-level qualification summaries for human review.

## Five-Phase Account Research Framework

### Phase 1 - Define the ICP

Load positioning from `get_brand_guidelines` and won/active patterns from `get_crm_companies` and `get_crm_deals`. Document:

1. **Firmographic fit:** Industry, company size range, revenue band, geography, and business model.
2. **Technographic fit:** Tools, analytics stacks, and platforms aligned with your solution (sourced strictly from public documentation or connected CRM records).
3. **Public buying trigger:** Why now? (funding news, expansion, product launch, public hiring announcements, or stated initiatives).
4. **Stakeholder role profile:** Functional roles and responsibilities that own the problem (role-level only; no personal profiling).
5. **Disqualifiers:** Clear pass/fail criteria for skipping poor-fit accounts.

### Phase 2 - Size Segments & Discover Fit Patterns

1. Inspect existing workspace segments with `list_audiences`.
2. Map valid firmographic, behavioral, and intent traits using `synter_signal_trait_search`.
3. Evaluate channel and market opportunity size using `research_campaign_opportunity`.
4. Keep segments separated by trigger or industry so account-based marketing (ABM) messaging stays specific and measurable.

### Phase 3 - Qualify Candidate Accounts

Score each candidate account against the ICP checklist and attach public evidence (source URL and verification date) for every qualification claim.

**Confidence levels:**
- **High:** Confirmed by at least two independent public sources or the company's own official site.
- **Medium:** One credible public source plus consistent context.
- **Low:** Incomplete or ambiguous evidence; flag uncertainty explicitly.

### Phase 4 - Score & Prioritize Accounts

| Score | Definition |
|-------|------------|
| **Hot** | Strong ICP fit plus verified public buying trigger |
| **Warm** | Strong ICP fit with older or indirect trigger |
| **Cold** | Loose ICP fit or no verified trigger |
| **Skip** | Disqualifier hit (out of ICP, closed business, duplicate, or low confidence) |

Assign an account tier to focus resources responsibly: Tier 1 (top 25-50 bespoke accounts), Tier 2 (20-200 accounts sharing a segment need), and Tier 3 (broad ABM awareness segments).

### Phase 5 - Output the Account Research Summary

Default to a clean markdown table (columns: `score`, `company`, `industry`, `size-band`, `public-trigger`, `why-fit`, `source-urls`, `confidence`, `verified-date`). Keep outputs at the company/account level and include:
- **Top priority accounts:** 3-5 best-fit accounts with a one-sentence rationale each.
- **Search parameters:** ICP summary, geography, segment size, and review date.
- **Open questions:** Data points needing human verification before any campaign or outreach activity.

## Compliance Guardrails (Mandatory)

1. **No bulk scraping:** Never scrape LinkedIn, Google Maps, paywalled sites, or rate-limited APIs. Use only authorized data sources, connected CRM records, and manual public review.
2. **No CAPTCHA, login-wall, or bot-protection bypass:** Never bypass access controls or authentication gates.
3. **Lawful basis & privacy (GDPR / CAN-SPAM / UK PECR / CASL):** Verify lawful basis before contacting any individual. Retain source URL and date lineage for every account record.
4. **No email pattern guessing or unprovenanced data:** Never guess personal emails or use breached, leaked, or illicit contact lists.
5. **No reselling extracted data:** Account research is for the organization's own marketing and planning only.
6. **Never target or infer sensitive traits:** Do not qualify, segment, or personalize on health, financial hardship, political belief, sexuality, religion, or other protected attributes.
7. **Permanent suppression respect:** Always exclude existing customers (when inappropriate), active opt-outs, unsubscribes, and do-not-contact accounts.

## Related Skills

- **cold-email:** For drafting concise, compliant 1:1 B2B business introduction emails for human review.
- **abm-account-engagement:** For analyzing company-level ABM engagement across LinkedIn, Demandbase, StackAdapt, and CRMs.
- **customer-research:** For understanding why current customers buy to sharpen ICP criteria.
- **competitor-profiling:** For researching market rivals using public information.

## Safety & Approval Gates

- **Read-first verification:** Run read and audit tools before proposing account lists or ABM plans.
- **Human review required:** Require explicit operator review before launching ABM campaigns or sending compliant 1:1 outreach.
- **Evidence over assumptions:** Verify cited numbers and account facts with `angstrom_verify_output` and never invent missing fields.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied by the account owner inside the ad platform UI.

---
name: cold-email
description: "Draft and review concise, compliant 1:1 B2B business, partnership, and sales introduction emails grounded in workspace brand guidelines and CRM context, enforcing CAN-SPAM, GDPR, UK PECR, and CASL consent, transparent sender identity, and opt-out rules. Advisory drafts only."
---

# B2B Business Introduction & Sales Email Copy (Advisory Only)

Draft and review tailored, one-to-one B2B business, partnership, and sales introduction emails for human review, grounded in workspace brand guidelines, CRM account context, and market opportunity research.

## Compliance & Anti-Abuse Guardrails (Mandatory)

1. **Advisory 1:1 drafting only:** This skill drafts individual business correspondence for human review and approval. Never generate bulk unsolicited blasts, spintax templates, secondary-domain or inbox-rotation schemes, mailbox warmup plans, or spam-filter evasion copy.
2. **Consent and regional law (CAN-SPAM, GDPR, UK PECR, CASL):** Require prior opt-in consent wherever required by law (including Germany, Italy, Canada CASL where qualifying implied business consent does not apply, and consumer or sole-trader addresses). Where B2B legitimate-interest correspondence is permitted, require documented relevance to the recipient's professional role.
3. **Transparent identity and honest subjects:** Send from the organization's verified business identity using truthful subject lines that clearly reflect the business topic. Never use fake `Re:` or `Fwd:` prefixes, and never disguise commercial outreach as internal colleague mail or try to defeat inbox summaries or spam filters.
4. **Opt-out and postal disclosure:** Include a clear, plain-language single-step opt-out line and the sender's published business postal address (from the company's public privacy policy or terms, never a personal address).
5. **Permanent suppression:** Never draft outreach to opted-out, unsubscribed, bounced, or do-not-contact recipients. Honor every decline or reply immediately across all channels.

## Synter MCP Tools Used

### Read & Audit Tools

- `get_brand_guidelines`
- `get_crm_companies`
- `get_crm_deals`
- `list_audiences`
- `research_campaign_opportunity`
- `angstrom_verify_output`

### Execution & Staging (Advisory Only in Read-Only Profile)

This read-only `/mcp/directory` profile does not enrich personal contacts, push lists, or send email. Return plain-text draft recommendations for human review and manual approval before sending from an authorized business email client.

## Drafting Workflow

1. **Load brand voice and approved proof:** Call `get_brand_guidelines` to confirm tone, positioning, approved customer proof points, and restricted phrases.
2. **Ground business relevance:** Review industry, segment, and active deal patterns using `get_crm_companies`, `get_crm_deals`, `list_audiences`, and `research_campaign_opportunity` so every message reflects a real, documented business need.
3. **Confirm recipient context and legal basis:** Ask the sender to verify (a) who the recipient is and why the message is directly relevant to their role, (b) the lawful basis (opt-in consent or permitted B2B legitimate interest in that jurisdiction), and (c) that the recipient is not on any suppression or do-not-contact list.
4. **Draft a concise 1:1 note (40 to 90 words):**
   - **Subject line:** Short, plain, and honest about the business topic (for example: `"Q1 paid search audit idea for Acme"`).
   - **Relevant context:** One sentence citing a verified public business update or shared context. Never invent compliments or fake prior threads.
   - **Problem and verified proof:** One or two sentences explaining the specific operational problem and one verified result or capability from `get_brand_guidelines` or CRM context.
   - **Single low-friction question:** Close with one clear, easy-to-answer question (for example, asking if a short sample or brief call would be useful).
   - **Identity and opt-out footer:** Verified sender name, company role, published business postal address, and a clear opt-out line.
5. **Follow-up discipline:** Limit optional follow-ups to 1 or 2 polite, spaced notes that add genuine new information. Stop immediately if the recipient declines, asks to opt out, or does not engage.
6. **Verify claims before presenting:** Run `angstrom_verify_output` to confirm every cited metric, proof point, or company detail traces to tool output or user-supplied facts.

## Quality & Tone Checklist

- Written clearly as one professional speaking to another, without filler or hype.
- Truthful subject line and transparent commercial sender identity.
- Zero AI tells (avoid `"I hope this email finds you well"`, `"It's not X, it's Y"`, forced triads, and em dashes).
- Single clear question rather than multiple competing asks.
- Zero fabricated stats, customer names, booking links, or calendar times (use placeholders if the sender has not supplied them).
- Clear opt-out instruction and published business postal address present.
- Confirmed lawful basis and suppression check reminder included for the human sender.

## Related Skills

- **prospecting:** For defining B2B Ideal Customer Profiles (ICP), researching account fit, and sizing segments under GDPR/CAN-SPAM guardrails.
- **emails:** For opt-in lifecycle, onboarding, nurture, and win-back email sequences.
- **copywriting:** For landing pages and product messaging.
- **sales-enablement:** For decks, one-pagers, and call scripts.
- **brand-guidelines:** For loading verified brand tone, proof points, and protected terms.

## Safety & Approval Gates

- **Read-first verification:** Run read and audit tools before drafting messaging claims.
- **Human-approved sends only:** Never automate or trigger sends; deliver advisory drafts for explicit human review, compliance verification, and manual dispatch.
- **Evidence over assumptions:** Never fabricate metrics, conversion counts, or customer quotes when verified data is missing.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied by the account owner inside the ad platform UI.

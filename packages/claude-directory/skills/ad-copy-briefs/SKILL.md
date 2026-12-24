---
name: ad-copy-briefs
description: "Draft brand-grounded, policy-clean ad copy variants tailored to Google Search, Meta, LinkedIn, Reddit, X, Microsoft, and programmatic formats using verified Synter MCP context (read-only)."
---

# Ad Copy Generation (Read-Only Drafts)

Write sharp, conversion-focused ad copy grounded in verified brand guidelines, real performance data, and platform character limits. This plugin surface drafts copy only; uploading or launching ads runs in the full Synter product at https://synterai.com/pricing.

## Before Writing

1. Load brand voice, claims, and prohibited language via `get_brand_guidelines` and check verified visuals with `list_creative_assets`.
2. Pull recent winning/losing themes from `get_paid_media_report` and competitive context from `get_public_ad_library` and `research_campaign_opportunity`.

## Writing Rules

- **Lead with concrete value and proof:** never use empty hype, fabricated percentages, or unverified testimonials.
- **Respect platform norms and limits:**
  - Google/Microsoft RSA: up to 15 distinct headlines (30 chars max) and 4 descriptions (90 chars max) covering brand, value, proof, objection-handling, and CTA angles.
  - LinkedIn/Meta/X: crisp hook in line 1, single clear promise, specific CTA; no cliché AI contrasts or decorative emoji clutter.
  - Reddit: native, direct, anti-corporate tone that respects technical skepticism and links to real substance.
- **Check policy safety:** avoid superlative guarantees, restricted targeting claims, or misleading pricing framing.
- **House-brand isolation:** match the advertiser's verified brand voice and proof only.

## Output Format

Group drafts by platform and angle (e.g., Problem, Proof, Comparison, Offer), show character counts on tight search fields, tag each variant with the evidence behind it, and list any missing brand/proof facts requiring operator review.

---
name: ad-spy
description: "Pull competitor ads across Meta, Google, and LinkedIn via Synter Public Ad Library, cluster winning hooks and angles, and map open creative gaps for your next campaign."
---

# Ad Spy

Pull competitor ads across Meta, Google, and LinkedIn via Synter Public Ad Library, cluster winning hooks and angles, and map open creative gaps for your next campaign.

## Synter MCP Tools Used

- `get_public_ad_library`
- `get_ai_ads_index`
- `company intel get signals`
- `create ad copy`
- `design ad creatives`

## Execution Workflow

1. Collect the user's brand domain and 2-5 competitor domains or Meta Ad Library pages.
2. Call `get_public_ad_library` and `get_ai_ads_index` to inspect active creatives, longest-running hooks (30+ days), offers, and formats.
3. Classify every competitor ad by hook, pain point, proof angle, offer, and CTA.
4. Compare competitor claims against your brand positioning (`get_brand_guidelines`) to surface uncontested messaging gaps.
5. Generate 5 ready-to-test counter-angles and stage paused ad variants with `create ad copy` or `design ad creatives`.

## Safety & Approval Gates

- **Read-Only Discovery First:** Inspect live workspace connections, spend, and baseline metrics before staging changes.
- **Paused-by-Default Mutations:** Any ad campaigns, audiences, or outbound sequences created by this skill start paused or in draft mode pending human approval.
- **Verified Outputs:** Run `angstrom_verify_output` before reporting live spend, performance deltas, or entity IDs.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).

---
name: vibe-co-ads-mcp
description: "Audit Vibe.co Streaming TV (CTV) advertisers, campaigns, reach, spend, and cross-channel attribution via Synter MCP (read-only)."
---

# Vibe.co Streaming TV / CTV (Read-Only MCP)

Inspect Vibe.co CTV advertisers, active spots, impressions, video completion, and downstream attribution. This plugin surface is read-only; live CTV launches and budget edits run in the full Synter product at https://synterai.com/pricing.

## Workflow

1. Confirm workspace and connection with `list_connected_accounts`.
2. Pull advertiser inventory with `vibe_co_get_advertisers` and campaign structure with `vibe_co_get_campaigns`.
3. Pull CTV delivery and performance metrics using `vibe_co_get_performance` over a stated date range.
4. Evaluate CTV lift and cross-channel assist behavior via `get_paid_media_report` and `get_attribution`.

## Output Checklist

- Advertiser name, campaign IDs, and date window.
- Spend, impressions, CPM, reach, frequency, and completion rate (mark unavailable metrics as unverified, never zero).
- Cross-channel view comparing CTV delivery alongside branded search and direct traffic trends.
- Next-step recommendations for audience, creative, or frequency caps handed off to the account owner.

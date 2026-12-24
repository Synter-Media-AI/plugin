---
name: ebay-ads-mcp
description: "Audit eBay Ads campaigns, promoted listings performance, ROAS, and spend efficiency via Synter MCP (read-only)."
---

# eBay Ads (Read-Only MCP)

Review eBay Ads campaign structure and performance alongside cross-channel commerce spend. This plugin surface is read-only; live campaign edits run in the full Synter product at https://synterai.com/pricing.

## Workflow

1. Confirm workspace and connection with `list_connected_accounts`.
2. List active and paused campaigns via `ebay_ads_get_campaigns`.
3. Pull spend, impressions, clicks, attributed sales, and ROAS with `ebay_ads_get_performance` for a stated date window.
4. Cross-check eBay share of spend and revenue against other channels using `get_paid_media_report`.

## Output Checklist

- Account identity, date range, and currency.
- Campaign performance table with spend, revenue, ROAS, and click-through rate.
- Flags for campaigns spending without incremental sales or pacing outside target return.
- Recommended bid, listing, or budget actions for review in the full Synter product.

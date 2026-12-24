---
name: youtube-analytics-mcp
description: "Review YouTube channel video inventory alongside Google Ads video performance and cross-channel spend via Synter MCP (read-only)."
---

# YouTube Analytics & Video Ads (Read-Only MCP)

Audit YouTube video assets and pair creative performance with Google Ads / cross-channel paid media telemetry. Read-only surface; video uploads and campaign edits run in YouTube Studio, Google Ads, or the full Synter product at https://synterai.com/pricing.

## Workflow

1. Confirm workspace and connected accounts with `list_connected_accounts`.
2. List video assets and metadata via `youtube_get_videos`.
3. Pull paid video and search/demand-gen metrics using `pull_google_ads_performance` and `get_paid_media_report`.

## Output Checklist

- Channel/account identity and exact date window.
- Video asset inventory mapped to active campaigns, noting title, duration, and observed performance where available.
- Creative refresh, hook testing, and thumbnail hypotheses grounded in observed data.
- Recommended next actions handed off to the account owner.

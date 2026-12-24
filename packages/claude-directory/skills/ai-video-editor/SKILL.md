---
name: ai-video-editor
description: "Turn long-form recordings, webinars, and founder walkthroughs into captioned, aspect-ratio-ready ad and social clips via Synter video tools."
---

# AI Video Editor

Turn long-form recordings, webinars, and founder walkthroughs into captioned, aspect-ratio-ready ad and social clips via Synter video tools.

## Synter MCP Tools Used

- `create social clip`
- `create remotion video`
- `create creative storyboard`
- `youtube_get_videos`

## Execution Workflow

1. Inspect source footage metadata or transcript highlights (`youtube_get_videos` or user-supplied transcript/timestamps).
2. Select 3-5 high-retention 15-45s hook moments with clear standalone takeaways.
3. Generate captioned clips and cutdowns using `create social clip` and `create remotion video`.
4. Review aspect ratios (9:16 Reels/TikTok/Shorts, 1:1 feed, 16:9 YouTube) before staging ads or organic posts.

## Safety & Approval Gates

- **Read-Only Discovery First:** Inspect live workspace connections, spend, and baseline metrics before staging changes.
- **Paused-by-Default Mutations:** Any ad campaigns, audiences, or outbound sequences created by this skill start paused or in draft mode pending human approval.
- **Verified Outputs:** Run `angstrom_verify_output` before reporting live spend, performance deltas, or entity IDs.
- **1-Second Flash Gate:** Pair every exported clip with a custom thumbnail passing `thumbnail-flash-test` (`0-4` bold words, `168x94px` legibility, clear bottom-right `180x64` and top-left `300x60` safe zones, official logo composite).
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).

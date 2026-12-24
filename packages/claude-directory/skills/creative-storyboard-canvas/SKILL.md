---
name: creative-storyboard-canvas
description: "Stage-1 visual storyboarding on Canvas for ads, video, and pages."
---

# Creative Storyboard Canvas (Stage-1 Gate)

Canonical entry point for Stage-1 pre-production inside **Synter Creative Canvas** (replaces external Pencil / `pen.dev` workflows and markdown-only storyboards).

## Prerequisites & Hard Gates

1. **Verified Workspace Brand Snapshot:** Load the active workspace brand profile (`get_brand_guidelines` / `load brand snapshot`). Enforce strict customer brand isolation: never inject Synter house colors (`#9CFF5A`, `#0B0E12`) or Synter logos into customer workspaces.
2. **Real Visual Evidence First:** Capture real product UI or website screens ((npx hyperframes capture <url> --json) or Playwright) or pull real brand photography from `list_creative_assets`. Synthetic PIL wireframes (`PIL.ImageDraw`, `generate plates.py`) and diffusion-baked UI text are strictly banned.
3. **Optional Structural Benchmarking (Mobbin):** When auditing website, app, or landing-page UX structure, consult Mobbin (`search screens`, `search sections`, `search flows`) strictly as a read-only reference library. Translate patterns into the workspace's own brand system inside Synter Canvas.

## Step-by-Step Execution Loop

1. **Plan Shots (`storyboard-shot-design`):** Define timed shots (`shot id`, `duration sec`, `title`, `headline`, `vo line`, `plate kind`, `layout mode`, `text overlay position`) with explicit visual separation between UI/product frames and typography (dedicated split bands, never centered kinetic text colliding over dense UI).
2. **Publish Visual Storyboard Cards (`create creative storyboard`):** Call `create creative storyboard` MCP tool with real captured `visual preview url` or authored `html scene src doc` frames.
3. **Verify Tier-1 Lint Clean:** Confirm `lint passed == true` and `lint issues == []` (zero house-brand leaks, zero text-over-UI collisions, zero PIL wireframes, zero sterile empty bookends, zero emoji/slop patterns).
4. **Pause for Human Approval on Synter Canvas:** Present the live Synter Canvas URL and rendered shot cards to the user. Wait for explicit Stage-1 approval before invoking `render approved storyboard` or paid media rendering.

## Downstream Routing (After Stage-1 Approval)

- Static ads & carousels -> `canvas-static-ads`
- Motion, launch films, explainers & product promos -> `canvas-motion-hyperframes`
- Hosted landing pages -> `canvas-landing-pages`
- Final Rubric v1 QA & ad platform upload -> `creative-qa-publish`
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).

---
name: brand-guidelines
description: "Load stored workspace brand colors, typography, official logo assets, voice tokens, and house-brand isolation rules via Synter MCP before drafting ads, landing pages, decks, or copy."
---

# Brand Guidelines

Always anchor creatives, copy, landing pages, and decks in the advertiser's verified brand system rather than guessing colors, fonts, or logos. Read-only surface.

## Workflow

1. Confirm the active workspace with `get_workspaces`.
2. Load stored brand tokens and verbal rules via `get_brand_guidelines`.
3. Inspect verified logo and approved media files via `list_creative_assets`.

## Mandatory Guardrails

- **Official logo integrity:** never ask an image generator to invent or redraw an advertiser's logo from text; always reference verified assets from `list_creative_assets`.
- **House-brand isolation:** when working inside a client or agency workspace, use only that client's verified brand palette, typography, and logos. Never mix another brand's tokens into client deliverables.
- **Polarity and contrast:** pair dark marks with light surfaces and light marks with dark surfaces; preserve readable contrast across headlines, body copy, and buttons.
- **Report missing tokens:** if brand guidelines or official logos are missing from the workspace, note the gap clearly and request the verified assets instead of fabricating placeholders.

## Output Checklist

- Workspace name and brand-guidelines source verified.
- Exact color palette, font roles, logo variants, voice rules, and prohibited phrasing.
- Compliance flags on any drafted asset before handoff.

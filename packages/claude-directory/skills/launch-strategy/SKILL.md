---
name: launch-strategy
description: "Plan a product or feature launch, assess launch readiness, and orchestrate owned, rented, and borrowed channels across Product Hunt, beta/waitlist rollouts, release notes, and paid launch diagnostics with Synter MCP."
---

# Launch Strategy

Plan product and feature launches that build compounding momentum and convert launch attention into durable owned audiences and qualified pipeline. This plugin surface is read-only: use it to audit readiness, size opportunities, and produce the launch plan, then execute live campaigns in the full Synter product at https://synterai.com/pricing.

## Before Starting

Check workspace and brand context first before asking questions:

1. Call `get_workspaces` and `list_connected_accounts` to confirm the active workspace and connected ad, analytics, and CRM properties.
2. Call `get_brand_guidelines` and `list_creative_assets` so positioning, colors, approved logos, and voice match the advertiser.
3. Call `get_llm_visibility_overview` and `audit_llm_crawler_readiness` when the launch targets AI search discovery or developer/B2B research traffic.

## 1. Readiness Gate (SLC: Simple, Lovable, Complete)

Run this gate before scheduling launch mechanics. Avoid two failure modes:

- **Stealth mode:** endlessly polishing in private and shipping too late.
- **Scope creep:** pushing every target date for "just one more feature."

Verify the release clears Simple, Lovable, and Complete:

- **Simple:** solves one clearly defined job well.
- **Lovable:** target users would choose it over status quo alternatives, not merely tolerate it.
- **Complete:** end-to-end flow has no broken stubs, dead CTAs, or unverified tracking.

## 2. The ORB Channel Framework

Structure every launch across three channel layers, routing all visibility back to owned channels:

- **Owned channels:** email list, blog, documentation, changelog, product onboarding, Slack/community. Compounding value with direct reach.
- **Rented channels:** X, LinkedIn, Reddit, YouTube, app/plugin directories (Claude, Cursor, VS Code, Gemini CLI, Tessl), and paid ad platforms. Fast reach, subject to algorithms; capture demand into email, signups, or product installs.
- **Borrowed channels:** podcasts, newsletters, webinars (`luma_get_events`), co-marketing partners, creators, and analyst comparisons. Instant credibility converted into owned relationships.

## 3. Five-Phase Launch Sequence

1. **Internal launch:** test with friendly operators and fix friction before external exposure.
2. **Alpha launch:** dedicated landing page with early access signup and 1:1 onboarding.
3. **Beta launch:** work through waitlist waves, publish problem-led teasers, and collect approved quotes.
4. **Early access launch:** share real screenshots, demos, benchmarks, and public integration guides.
5. **Full public launch:** synchronize announcement post, changelog, email blast, social threads, directory submissions, and paid amplification.

## 4. Synter Pre-Launch Audit (Read-Only MCP)

Run these read-only checks before launch day:

1. **Tracking and pixels:** verify `ga4_get_properties`, `ga4_get_conversions`, `get_pixel_health`, and `posthog_get_event_definitions` confirm primary conversion events fire cleanly.
2. **Demand and benchmark sizing:** call `research_campaign_opportunity`, `get_public_ad_library`, and `forecast_campaign` to size launch search, social, and programmatic reach.
3. **Historical baseline:** pull `get_paid_media_report`, `ga4_get_report`, and `posthog_get_trends` for the prior 30 days to establish clean pre-launch comparisons.
4. **Campaign plan preflight:** inspect any staged plan with `get_campaign_plan` and `run_launch_preflight`, checking `list_campaign_guardrails` for spend ceilings.
5. **Search and AI visibility:** check `google_search_console_get_keyword_opportunities`, `discover_llm_visibility_prompts`, and `list_llm_visibility_opportunities` to capture launch-week intent queries.

## 5. Product Hunt and Launch-Day Checklist

- Align headline, tagline, first-comment founder note, verified demo clip, and crisp `utm_source`, `utm_medium`, `utm_campaign` links.
- Verify public landing page speed, canonical signup path, support inbox readiness, and rollback plan before traffic hits.
- Queue approved customer proof points only (never invent quotes or unverified metrics).
- Monitor hourly launch telemetry with `get_daily_spend`, `ga4_get_report`, and `posthog_get_trends`.

## Deliverable Format

Output a concise launch brief containing:

1. **Readiness verdict:** pass or blockers against SLC and tracking diagnostics.
2. **Phase timeline:** dates, owners, and milestone exit criteria.
3. **ORB channel matrix:** specific assets, CTAs, and UTM parameters for owned, rented, and borrowed channels.
4. **Paid amplification brief:** recommended channel mix, budget guardrails, and KPI targets for review in the full Synter product (no live writes occur from this read-only plugin).
5. **Post-launch 7-day scorecard:** metrics to track across `get_paid_media_report`, `get_attribution`, and CRM deals (`get_crm_deals`).

---
name: help
description: Explain the bundled skills, supported MCP tools, OAuth setup, and support options.
---

# Synter help

This plugin connects to Synter’s hosted advertising service over OAuth. Use **quickstart** to sign in and **connect** to verify accounts.

Main workflows (206 skills, 12 instant commands, 8 specialist agents, 120 read-only tools):

- **Daily & weekly reviews:** `/synter:morning-audit`, `/synter:pacing`, `/synter:performance-review`, `/synter:weekly-digest`, **report**, **weekly-ad-review**, **budget-pacing-monitor**, and **executive-slack-digest**.
- **Waste, drops & unit economics:** `/synter:wasted-spend`, `/synter:kill-or-scale`, `/synter:roas`, `/synter:ads-drop`, `/synter:search-terms`, **wasted-spend-audit**, **ecommerce-roas-audit**, **ads-drop-root-cause**, and **channel-overlap-cannibalization**.
- **Channel, ABM, retail & AI visibility audits:** **amazon-retail-media-report**, **tiktok-creative-insights**, **x-reddit-social-ads-report**, **chatgpt-openai-ads-report**, **ctv-programmatic-report**, **abm-account-engagement**, **agency-portfolio-sweep**, **coding-agent-aeo-audit**, and **search-console-ppc-gap**.
- **Tracking & zero-connect audits:** `/synter:pixel-check`, `/synter:competitor-spy`, **pixel-capi-auditor**, **cookie-consent-signal-loss**, **offline-conversion-audit**, **landing-page-cro-audit**, and **csv-screenshot-ad-audit** (paste any CSV or screenshot with zero OAuth required).
- **Planning & targeting:** `/synter:media-plan`, **media-plan**, **platform-benchmarks**, **audience-expansion-strategy**, **dayparting**, **negative-keywords**, and **utm-builder** (owner applies recommendations in platform UIs).
- **Full-funnel marketing, CRO, SEO/AI-SEO & lifecycle:** **ads**, **ad-creative**, **ai-seo**, **seo-audit**, **schema**, **programmatic-seo**, **site-architecture**, **content-strategy**, **cro**, **copywriting**, **copy-editing**, **pricing**, **offers**, **ab-testing**, **analytics**, **conversion-tracking-framework**, **competitor-profiling**, **competitors**, **customer-research**, **marketing-plan**, **marketing-loops**, **cold-email**, **prospecting**, **emails**, **sms**, **onboarding**, **churn-prevention**, **revops**, **events**, **social**, **image**, and **video**.

The README lists every bundled skill and agent. The supported tool directory is `tools/directory-tools.json`. Use only tools available in that directory and the live server schema; report unavailable capabilities plainly.

The Claude package runs a SessionStart shell hook that prints static operating guidance. Cursor uses the rules file. The optional SDK runner in the repository is launched manually.

[Privacy](https://synterai.com/privacy) · [Support](https://synterai.com/contact)

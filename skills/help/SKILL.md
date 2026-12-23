---
name: help
description: Explain the bundled skills, supported MCP tools, OAuth setup, and support options.
---

# Synter help

This plugin connects to Synter’s hosted advertising service over OAuth. Use **quickstart** to sign in and **connect** to verify accounts.

Main workflows:

- **morning-audit**, **report**, and **attribution**: daily briefings, cross-channel performance, and measurement reconciliation.
- **wasted-spend-audit**, **kill-or-scale**, and **ecommerce-roas-audit**: zero-conversion bleed detection, statistical campaign verdicts, and margin checks.
- **ctv-programmatic-report**, **abm-account-engagement**, **landing-page-cro-audit**, and **search-console-ppc-gap**: specialized DSP, B2B ABM, CRO, and Search Console audits.
- **media-plan** and **platform-benchmarks**: build a channel-mix and budget plan for your review; the account owner applies it in the platform.
- **audience-expansion-strategy**: inspect existing audiences and plan targeting.
- **dayparting**, **negative-keywords**, and **utm-builder**: analysis and recommendations the account owner applies in the platform.

The README lists every bundled skill and agent. The supported tool directory is `tools/directory-tools.json`. Use only tools available in that directory and the live server schema; report unavailable capabilities plainly.

The Claude package runs a SessionStart shell hook that prints static operating guidance. Cursor uses the rules file. The optional SDK runner in the repository is launched manually.

[Privacy](https://synterai.com/privacy) · [Support](https://synterai.com/contact)

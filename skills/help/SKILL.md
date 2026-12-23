---
name: help
description: Explain the bundled skills, supported MCP tools, OAuth setup, and support options.
---

# Synter help

This plugin connects to Synter's hosted advertising service over OAuth for live data. No account is needed to start: use **try** to analyze a pasted export or explore the labeled sample account. Use **quickstart** to pick a starting point, and **connect** to sign in and verify accounts for live data.

Main workflows:

- **report** and **attribution**: review performance and reconcile measurement.
- **media-plan** and **platform-benchmarks**: build a channel-mix and budget plan for your review; the account owner applies it in the platform.
- **audience-expansion-strategy**: inspect existing audiences and plan targeting.
- **dayparting**, **negative-keywords**, and **utm-builder**: analysis and recommendations the account owner applies in the platform.

The README lists every bundled skill and agent. The supported tool directory is `tools/directory-tools.json`. Use only tools available in that directory and the live server schema; report unavailable capabilities plainly.

The Claude package runs a SessionStart shell hook that prints static operating guidance. Cursor uses the rules file. The optional SDK runner in the repository is launched manually.

[Privacy](https://synterai.com/privacy) · [Support](https://synterai.com/contact)

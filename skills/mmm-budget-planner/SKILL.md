---
name: mmm-budget-planner
description: "Build cross-channel media mix and budget reallocation scenarios grounded in historical spend, diminishing returns, forecasts, attribution, and incrementality via Synter MCP (read-only)."
---

# Media Mix & Budget Planner (Read-Only MCP)

Allocate paid media budgets across search, social, programmatic, CTV, audio, and retail media using marginal efficiency and diminishing-returns thinking rather than static historical splits. Read-only surface; live budget changes run in the full Synter product at https://synterai.com/pricing.

## Workflow

1. Confirm workspace and connected networks with `list_connected_accounts`.
2. Gather historical spend, pacing, and outcomes via `get_account_spend_summary`, `get_paid_media_report`, and `get_daily_spend` (prefer 60 to 90+ days when available).
3. Ground channel efficiency in reconciled truth with `get_attribution`, `get_spend_reconciliation`, and `measure_incrementality`.
4. Model upside/downside scenarios with `forecast_campaign`.

## Planning Framework

- **Separate funnel roles:** capture (high-intent search/shopping/branded), create (LinkedIn, Meta, Reddit, YouTube, StackAdapt, CTV), and convert (retargeting, lifecycle).
- **Flag saturation:** highlight channels with rising CPM/CPC and flattening conversion curves before proposing additional dollars.
- **Respect guardrails:** cross-check `list_campaign_guardrails` and present Conservative, Base, and Growth budget scenarios with explicit assumptions.

## Output Checklist

- Current spend mix vs recommended target mix (dollars and percentage share).
- Expected conversion/pipeline range and explicit confidence level per channel.
- Staged test plan for shifting budget gradually (handed off to the account owner; no live writes on this read-only surface).

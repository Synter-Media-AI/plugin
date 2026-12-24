---
name: incrementality-testing
description: "Design and evaluate paid media incrementality, holdout, and geo-lift tests to separate true causal lift from platform over-claiming using Synter MCP (read-only)."
---

# Incrementality Testing (Read-Only MCP)

Attribution models estimate; controlled experiments prove causal lift. Use this skill to assess whether paid channels are generating genuinely incremental conversions or simply claiming demand that would have converted organically.

## Workflow

1. Confirm workspace and connected channels with `list_connected_accounts`.
2. Pull baseline spend, volatility, and conversion trends using `get_paid_media_report`, `get_daily_spend`, and `get_spend_reconciliation`.
3. Compare current attributed performance via `get_attribution`.
4. Run supported lift diagnostics with `measure_incrementality` where available for the connected channel and window.

## Test Design Framework

- **Channel candidates:** prioritize branded search, retargeting, high-spend view-through channels, and any platform whose self-reported ROAS diverges sharply from GA4/CRM truth.
- **Experiment design:** choose geo-lift holdouts, PSA/ghost-ad tests, or time-based pause-and-resume cells with clear minimum detectable effect, runtime, and revenue guardrail.
- **Guardrails:** never recommend shutting down a top-revenue core channel blindly without defining a bounded test market and rollback threshold.

## Output Checklist

- Observed discrepancy between attributed vs reconciled conversions and revenue.
- Available `measure_incrementality` readout (marking unsupported tests clearly as unverified).
- Proposed test design: hypothesis, control vs treatment regions/segments, duration, sample size guidance, and decision rule.

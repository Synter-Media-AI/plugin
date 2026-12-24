<p align="center">
  <img src="assets/logo.png" alt="Synter" width="128" height="128" />
</p>

# Synter Ads Plugin (Official Claude Plugin Directory)

**Free, read-only PPC and marketing analytics for Google Ads, Meta Ads, TikTok, LinkedIn, Reddit, Amazon, ChatGPT Ads, GA4, and Shopify across 30+ ad platforms over browser OAuth.**

> **[Install Synter Ads Free in Claude (1-Click Official Directory)](https://claude.ai/plugins/id/8b373075-58a4-4e75-91ab-cc63b6a3cac2%40anthropic-plugin-directory)**
>
> Works across **Claude (web), Claude Desktop, Cowork, Claude Code, Cursor, ChatGPT/Codex, and Grok Build**.
> **120 read-only MCP tools** · **187 paid media skills** · **12 instant commands** · **8 specialist agents** · **MIT Open Source** · **$0 for own-account reads and audits**

Synter connects Google Ads, Meta Ads, LinkedIn Ads, Reddit Ads, Microsoft Ads, TikTok, X, Snapchat, Pinterest, Amazon Ads, StackAdapt, DV360, The Trade Desk, GA4, and 30+ platforms through one read-only OAuth endpoint (`https://mcp.synterai.com/mcp/directory`). This plugin **never** creates, updates, launches, or spends budget. Live campaign writes and execution live in the full Synter product at [synterai.com/pricing](https://synterai.com/pricing).

---

## Quickstart (60 seconds)

### 1. Claude (Web, Desktop, Cowork) - 1-Click Official Directory

Open the official listing and click **Add**:

**https://claude.ai/plugins/id/8b373075-58a4-4e75-91ab-cc63b6a3cac2%40anthropic-plugin-directory**

Start a new conversation and run `/synter:quickstart`. Complete Synter's browser OAuth prompt when Claude asks. Never paste API keys, credentials, or tokens into chat.

### 2. Claude Code CLI

```text
/plugin marketplace add Synter-Media-AI/plugin
/plugin install synter@synter
```

Start a new session and run `/synter:quickstart`.

### 3. Try these first prompts

- `/synter:morning-audit` - 60-second daily cross-channel briefing: pacing, ROAS, anomalies, and pixel health
- `/synter:wasted-spend` - Find zero-conversion spend, search-term leakage, and recoverable monthly savings
- `/synter:pacing` - Month-to-date spend pacing vs budget caps and campaign guardrails
- `/synter:kill-or-scale` - Statistical Kill, Fix, Hold, or Scale decision matrix across active campaigns
- `/synter:roas` - Reconcile Meta, Google, TikTok, and Amazon ROAS against GA4, Shopify sales, and margin
- `/synter:ads-drop` - 5-layer forensic triage when conversions, ROAS, or impressions drop suddenly
- **No ad accounts connected yet?** Paste any CSV export or ad-manager screenshot for an instant audit (`/synter:csv-screenshot-ad-audit`), or drop your website URL for an instant public ad library, campaign opportunity, and AI visibility scan (`get_public_ad_library`, `research_campaign_opportunity`, `audit_llm_crawler_readiness`)

### 4. Cursor

Import `https://github.com/Synter-Media-AI/plugin` through your team's plugin marketplace, or symlink this repository into `~/.cursor/plugins/local/synter` and reload Cursor. Complete the browser OAuth prompt for Synter, then run `/synter:quickstart`.

### 5. ChatGPT, Codex, and Grok Build

- **ChatGPT and Codex:** Uses the portable Agent Plugins manifest (`plugin.json` + `mcp.json`) with remote `streamable-http` OAuth DCR at `https://mcp.synterai.com/mcp/directory` (no lifecycle hooks or local executables). Build reproducible ZIP packages with `bash scripts/build-zip.sh`.
- **Grok Build:** Install steps are also published on the Grok Build Directory listing at https://grok-build.directory/plugins/synter.

| Client | Configuration | Hosted MCP URL |
| --- | --- | --- |
| Claude (Official Directory) | `packages/claude-directory` (`.mcp.json`) | `https://mcp.synterai.com/mcp/directory` |
| Claude Code CLI | `.claude-plugin/plugin.json` + `.mcp.json` | `https://mcp.synterai.com/mcp/directory` |
| Cursor | `.cursor-plugin/plugin.json` + `.cursor-mcp.json` | `https://mcp.synterai.com/mcp/directory` |
| Portable / OpenAI | `plugin.json` + `mcp.json` | `https://mcp.synterai.com/mcp/directory` |

All configurations use remote HTTP MCP with browser OAuth and contain zero static credentials, environment-variable secrets, or auth headers. If sign-in fails, reconnect in your client settings or contact [support](https://synterai.com/contact).

---

## What this plugin runs

The advertising tools run on Synter's hosted read-only MCP endpoint (`https://mcp.synterai.com/mcp/directory`). Local Markdown skills, commands, agents, and rules guide how Claude and Cursor invoke those tools. The checked-in [read-only tool allowlist](tools/readonly-tools.json) and [directory tool catalog](tools/directory-tools.json) enumerate all 120 read-only tools.

- **Official Claude Directory package (`packages/claude-directory`):** Hook-free, static Markdown skills, commands, and agents only, official `.claude-plugin/icon.png` brand mark, zero shell scripts or binaries, `privacyPolicyUrl: https://synterai.com/privacy`.
- **Claude Code CLI package:** Adds one static `SessionStart` hook ([scripts/session-context.sh](scripts/session-context.sh)) that prints account-scope and money-safety rules via `cat` without reading credentials or making network calls.
- **Cursor package:** Declares no hooks and uses [rules/synter-operator.mdc](rules/synter-operator.mdc).
- **Optional local runner:** An optional [Node SDK runner](sdk/README.md) is included in the repository for development and excluded from distribution archives.

### Instant slash commands (12 commands, invoke as `/synter:<command>`)

- [`ads-drop`](commands/ads-drop.md) · [`competitor-spy`](commands/competitor-spy.md) · [`kill-or-scale`](commands/kill-or-scale.md) · [`media-plan`](commands/media-plan.md)
- [`morning-audit`](commands/morning-audit.md) · [`pacing`](commands/pacing.md) · [`performance-review`](commands/performance-review.md) · [`pixel-check`](commands/pixel-check.md)
- [`roas`](commands/roas.md) · [`search-terms`](commands/search-terms.md) · [`wasted-spend`](commands/wasted-spend.md) · [`weekly-digest`](commands/weekly-digest.md)

### Bundled skills (187 skills, invoke as `/synter:<name>`)

- [`abm-account-engagement`](skills/abm-account-engagement/SKILL.md) · [`ad-policy-compliance`](skills/ad-policy-compliance/SKILL.md) · [`ads-drop-root-cause`](skills/ads-drop-root-cause/SKILL.md) · [`agency-portfolio-sweep`](skills/agency-portfolio-sweep/SKILL.md)
- [`amazon-retail-media-report`](skills/amazon-retail-media-report/SKILL.md) · [`anomaly-detector`](skills/anomaly-detector/SKILL.md) · [`attribution`](skills/attribution/SKILL.md) · [`audience-expansion-strategy`](skills/audience-expansion-strategy/SKILL.md)
- [`budget-pacing-monitor`](skills/budget-pacing-monitor/SKILL.md) · [`campaign-structure-auditor`](skills/campaign-structure-auditor/SKILL.md) · [`channel-overlap-cannibalization`](skills/channel-overlap-cannibalization/SKILL.md) · [`chatgpt-openai-ads-report`](skills/chatgpt-openai-ads-report/SKILL.md)
- [`coding-agent-aeo-audit`](skills/coding-agent-aeo-audit/SKILL.md) · [`competitor-ad-spy`](skills/competitor-ad-spy/SKILL.md) · [`competitor-analysis`](skills/competitor-analysis/SKILL.md) · [`connect`](skills/connect/SKILL.md)
- [`conversion-tracking`](skills/conversion-tracking/SKILL.md) · [`cookie-consent-signal-loss`](skills/cookie-consent-signal-loss/SKILL.md) · [`creative-fatigue-detector`](skills/creative-fatigue-detector/SKILL.md) · [`csv-screenshot-ad-audit`](skills/csv-screenshot-ad-audit/SKILL.md)
- [`ctv-programmatic-report`](skills/ctv-programmatic-report/SKILL.md) · [`dayparting`](skills/dayparting/SKILL.md) · [`ecommerce-roas-audit`](skills/ecommerce-roas-audit/SKILL.md) · [`executive-reporting`](skills/executive-reporting/SKILL.md)
- [`executive-slack-digest`](skills/executive-slack-digest/SKILL.md) · [`first-party-data-strategy`](skills/first-party-data-strategy/SKILL.md) · [`geo-integrity-audit`](skills/geo-integrity-audit/SKILL.md) · [`help`](skills/help/SKILL.md)
- [`kill-or-scale`](skills/kill-or-scale/SKILL.md) · [`landing-page-creation`](skills/landing-page-creation/SKILL.md) · [`landing-page-cro-audit`](skills/landing-page-cro-audit/SKILL.md) · [`linkedin-ads-targeting`](skills/linkedin-ads-targeting/SKILL.md)
- [`llm-visibility-audit`](skills/llm-visibility-audit/SKILL.md) · [`media-plan`](skills/media-plan/SKILL.md) · [`morning-audit`](skills/morning-audit/SKILL.md) · [`negative-keywords`](skills/negative-keywords/SKILL.md)
- [`offline-conversion-audit`](skills/offline-conversion-audit/SKILL.md) · [`pixel-capi-auditor`](skills/pixel-capi-auditor/SKILL.md) · [`platform-benchmarks`](skills/platform-benchmarks/SKILL.md) · [`quickstart`](skills/quickstart/SKILL.md)
- [`report`](skills/report/SKILL.md) · [`roas-calculator`](skills/roas-calculator/SKILL.md) · [`search-console-ppc-gap`](skills/search-console-ppc-gap/SKILL.md) · [`tiktok-creative-insights`](skills/tiktok-creative-insights/SKILL.md)
- [`ugc-creative-brief`](skills/ugc-creative-brief/SKILL.md) · [`utm-builder`](skills/utm-builder/SKILL.md) · [`video-ad-scriptwriter`](skills/video-ad-scriptwriter/SKILL.md) · [`wasted-spend-audit`](skills/wasted-spend-audit/SKILL.md)
- [`weekly-ad-review`](skills/weekly-ad-review/SKILL.md) · [`x-reddit-social-ads-report`](skills/x-reddit-social-ads-report/SKILL.md)

### Bundled specialist agents (8 agents)

[`ai-search-publicist`](agents/ai-search-publicist.md) · [`audience-builder`](agents/audience-builder.md) · [`blended-revenue-analyst`](agents/blended-revenue-analyst.md) · [`campaign-strategist`](agents/campaign-strategist.md) · [`performance-analyst`](agents/performance-analyst.md) · [`portfolio-analyst`](agents/portfolio-analyst.md) · [`tracking-sentinel`](agents/tracking-sentinel.md) · [`waste-auditor`](agents/waste-auditor.md)

[Plugin Guide](https://synterai.com/claude-code) · [MCP Docs](https://synterai.com/mcp) · [Privacy policy](https://synterai.com/privacy) · [Support](https://synterai.com/contact)

---

## Campaign safety and scope

This listing is **free and read-only**. Confirm the workspace, account name, and account ID before account reads. Use the advertiser's verified brand and original assets.

Skills and MCP tools here list, pull, audit, forecast, and report. They do not create, pause, enable, approve, or execute campaigns. Live writes, tag publishing, and audience sync require Synter's full product or a manual handoff to the platform UI.

Existing creative assets use `list_creative_assets`. The plugin reports missing capabilities and data rather than inventing tool names or results.

---

## Develop and validate

```bash
python3 scripts/build-packages.py --write-claude-directory
python3 scripts/validate.py
node scripts/validate-manifests.js
node scripts/check-directory-tools.js
node --test scripts/*.test.js
python3 -m unittest discover -s scripts -p 'test_*.py' -v
bash scripts/build-zip.sh
```

The directory check scans every file under `skills/`, `commands/`, `rules/`, and `agents/` so every referenced tool exists in `tools/directory-tools.json`. The build uses an explicit runtime file allowlist, rejects symlinks, verifies exact ZIP entry bytes, and writes SHA-256 sidecars to `dist/package-manifest.json`.

Format references: [Claude manifest reference](https://code.claude.com/docs/en/plugins-reference), [OpenAI package guide](https://developers.openai.com/plugins/build/plugins), and [OpenAI submission guide](https://developers.openai.com/plugins/deploy/submission).

[Terms](https://synterai.com/terms) · [MIT license](LICENSE)

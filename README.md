<p align="center">
  <img src="assets/logo.png" alt="Synter" width="128" height="128" />
</p>

# Synter Ads Plugin: Claude Skills for Advertising and Paid Media

**Free, read-only Claude Skills for advertising, PPC, paid media, and full-funnel marketing across 30+ ad platforms, GA4, Shopify, and CRMs over browser OAuth.**

> **[Install Synter Ads Free in Claude (1-Click Official Directory)](https://claude.ai/plugins/id/8b373075-58a4-4e75-91ab-cc63b6a3cac2%40anthropic-plugin-directory)**
>
> Works across **Claude (web, Desktop, Cowork, Claude Code), Cursor, ChatGPT & Codex, Grok Build, and Tessl**.
> **120 read-only MCP tools** · **206 marketing & paid media skills** · **12 instant commands** · **8 specialist agents** · **MIT Open Source** · **$0 for own-account reads and audits**

Synter connects Google Ads, Meta Ads, LinkedIn Ads, Reddit Ads, Microsoft Ads, TikTok, X, Snapchat, Pinterest, Amazon Ads, Apple Search Ads, eBay Ads, Home Depot Ads, StackAdapt, DV360, SA360, CM360, The Trade Desk, Vibe.co CTV, Spotify, Taboola, Criteo, Instacart, Walmart Connect, Target Roundel, AppLovin, FreeWheel, Demandbase, Impact, OpenAI Ads, GA4, Google Search Console, PostHog, Mixpanel, Shopify, HubSpot, Salesforce, Attio, Luma, YouTube, and 30+ platforms through one read-only OAuth endpoint (`https://mcp.synterai.com/mcp/directory`).

This plugin **never** creates, updates, launches, or spends budget; the account owner applies recommended changes in the ad platform UI.

---

## Quickstart (60 seconds)

### 1. Claude (Web, Desktop, Cowork) - 1-Click Official Directory

Open the official listing and click **Add**:

https://claude.ai/plugins/id/8b373075-58a4-4e75-91ab-cc63b6a3cac2%40anthropic-plugin-directory

Start a new conversation and run `/synter:quickstart`. Complete Synter's browser OAuth prompt when prompted. Never paste API keys, credentials, or tokens into chat.

### 2. Claude Code CLI

```text
/plugin marketplace add Synter-Media-AI/plugin
/plugin install synter@synter
```

### 3. Tessl Registry

```text
tessl install synter/synter
```

Public registry page: https://tessl.io/registry/synter/synter

### 4. Cursor

- 1-click hosted MCP install: [Install in Cursor](https://cursor.com/en/install-mcp?name=synter-ads&config=eyJ1cmwiOiJodHRwczovL21jcC5zeW50ZXJhaS5jb20ifQ==)
- Full plugin bundle: import `https://github.com/Synter-Media-AI/plugin` through your team plugin marketplace, or symlink into `~/.cursor/plugins/local/synter` and reload Cursor.

### 5. Grok Build, ChatGPT & Codex, VS Code, Gemini CLI, and Antigravity

- **Grok Build:** https://grok-build.directory/plugins/synter
- **ChatGPT & Codex:** https://synterai.com/integrations/chatgpt
- **VS Code:** https://marketplace.visualstudio.com/items?itemName=SynterAI.synter-vscode
- **Gemini CLI:** https://geminicli.com/extensions/?name=Synter-Media-AImcp-server
- **Google Antigravity:** `agy plugin install https://github.com/Synter-Media-AI/antigravity-plugin`

| Client | Configuration | Hosted MCP URL |
| --- | --- | --- |
| Claude (Official Directory) | `packages/claude-directory` (`.mcp.json`) | `https://mcp.synterai.com/mcp/directory` |
| Claude Code CLI | `.claude-plugin/plugin.json` + `.mcp.json` | `https://mcp.synterai.com/mcp/directory` |
| Cursor | `.cursor-plugin/plugin.json` + `.cursor-mcp.json` | `https://mcp.synterai.com/mcp/directory` |
| Tessl Registry | `.tessl-plugin/plugin.json` + `.mcp.json` | `https://mcp.synterai.com/mcp/directory` |
| Portable / OpenAI | `plugin.json` + `mcp.json` | `https://mcp.synterai.com/mcp/directory` |

All configurations use remote HTTP MCP with browser OAuth and contain zero static credentials, environment-variable secrets, or auth headers. If sign-in fails, reconnect in your client settings or contact [support](https://synterai.com/contact).

---

## Why Synter Ads Plugin vs Prompt-Only Claude Ads Skills

| Capability | Synter Ads Plugin (Free Read-Only) | Prompt-Only SKILL.md Repos |
| --- | --- | --- |
| Advertising and marketing skills | 206 MIT-licensed skills across paid media, CRO, SEO, attribution, and creative briefs | Markdown checklists and copy prompts only |
| Live ad account reads | 120 free read-only MCP tools over browser OAuth (zero secrets in chat) | None; requires manual CSV or GAQL exports |
| Platform coverage | 30+ ad networks (Google, Meta, LinkedIn, TikTok, Reddit, Microsoft, Amazon, DSPs, CTV) plus GA4, Search Console, Shopify, and CRMs | Export-driven templates for a handful of networks |
| Works without connecting accounts | Yes: paste CSV exports, ad-manager screenshots, or a website URL for public ad library and AI visibility audits | Yes (export-only) |
| Spend safety boundary | Strictly read-only (`https://mcp.synterai.com/mcp/directory`); zero live campaign mutations | Strictly offline; no live API access |

For architecture breakdowns and comparisons against Adspirer, Pipeboard, official Google and Meta MCP servers, and open-source skill repos, see:

- [Synter Agent Skills Registry](https://synterai.com/skills)
- [Best Claude Skills for Advertising in 2026](https://synterai.com/blog/best-claude-skills-for-advertising)
- [Can Claude Skills Run Google and Meta Ads?](https://synterai.com/blog/can-claude-skills-run-google-and-meta-ads)
- [Claude Skills vs Advertising MCP Servers](https://synterai.com/blog/claude-skills-vs-advertising-mcp-servers)
- [Synter vs Adspirer Comparison](https://synterai.com/compare/adspirer)

---

## Try these first prompts

- `/synter:morning-audit` - 60-second daily cross-channel briefing: pacing, ROAS, anomalies, and pixel health
- `/synter:wasted-spend` - Find zero-conversion spend, search-term leakage, and recoverable monthly savings
- `/synter:pacing` - Month-to-date spend pacing vs budget caps and campaign guardrails
- `/synter:kill-or-scale` - Statistical Kill, Fix, Hold, or Scale decision matrix across active campaigns
- `/synter:roas` - Reconcile Meta, Google, TikTok, and Amazon ROAS against GA4, Shopify sales, and margin
- `/synter:ads-drop` - 5-layer forensic triage when conversions, ROAS, or impressions drop suddenly
- **No ad accounts connected yet?** Paste any CSV export or ad-manager screenshot (`/synter:csv-screenshot-ad-audit`), or share your website URL for an instant public ad library, campaign opportunity, and AI visibility check (`get_public_ad_library`, `research_campaign_opportunity`, `audit_llm_crawler_readiness`).

---

## What's included (206 skills · 12 commands · 8 agents · 120 read-only tools)

The advertising tools run on Synter's hosted read-only MCP endpoint (`https://mcp.synterai.com/mcp/directory`). The checked-in [read-only tool allowlist](tools/readonly-tools.json) and [directory tool catalog](tools/directory-tools.json) list all 120 read-only tools.

- **Instant slash commands (12):** [`ads-drop`](commands/ads-drop.md) · [`competitor-spy`](commands/competitor-spy.md) · [`kill-or-scale`](commands/kill-or-scale.md) · [`media-plan`](commands/media-plan.md) · [`morning-audit`](commands/morning-audit.md) · [`pacing`](commands/pacing.md) · [`performance-review`](commands/performance-review.md) · [`pixel-check`](commands/pixel-check.md) · [`roas`](commands/roas.md) · [`search-terms`](commands/search-terms.md) · [`wasted-spend`](commands/wasted-spend.md) · [`weekly-digest`](commands/weekly-digest.md)
- **Specialist agents (8):** [`ai-search-publicist`](agents/ai-search-publicist.md) · [`audience-builder`](agents/audience-builder.md) · [`blended-revenue-analyst`](agents/blended-revenue-analyst.md) · [`campaign-strategist`](agents/campaign-strategist.md) · [`performance-analyst`](agents/performance-analyst.md) · [`portfolio-analyst`](agents/portfolio-analyst.md) · [`tracking-sentinel`](agents/tracking-sentinel.md) · [`waste-auditor`](agents/waste-auditor.md)
- **Dedicated platform & connector skills:** Google Ads, Meta, LinkedIn, Microsoft, Reddit, X, TikTok, Snapchat, Pinterest, Amazon Ads & DSP, Apple Search Ads, eBay Ads, Home Depot Ads, Walmart Connect, Target Roundel, Instacart, Criteo, StackAdapt, DV360, SA360, CM360, The Trade Desk, Vibe.co CTV, FreeWheel, AppLovin, Spotify, Taboola, Demandbase, Impact, OpenAI Ads, GA4, Google Search Console, PostHog, Mixpanel, Shopify, HubSpot, Salesforce, Attio, Luma, YouTube, and organic publishing.
- **Full-funnel marketing skills (53 Synter MCP playbooks):** CRO, copywriting, SEO/AI-SEO, pricing, launches, attribution, conversion tracking, lifecycle emails, cold email, revops, competitor profiling, and more. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for open-source license notices.
- **Brand & strategy frameworks:** [`brand-guidelines`](skills/brand-guidelines/SKILL.md), [`brand-agency-os`](skills/brand-agency-os/SKILL.md), [`preflight-audit`](skills/preflight-audit/SKILL.md), [`incrementality-testing`](skills/incrementality-testing/SKILL.md), [`mmm-budget-planner`](skills/mmm-budget-planner/SKILL.md), [`public-ad-library-intelligence`](skills/public-ad-library-intelligence/SKILL.md), [`keyword-research`](skills/keyword-research/SKILL.md), and [`ad-copy-briefs`](skills/ad-copy-briefs/SKILL.md).

Browse every skill directly under [`skills/`](skills/).

---

## Campaign safety and scope

This listing is **free and read-only**. Confirm the workspace, account name, and account ID before account reads. Use the advertiser's verified brand and original assets; never substitute Synter's branding for another advertiser.

Skills and MCP tools here list, pull, audit, forecast, and report. They do not create, pause, enable, approve, or execute campaigns. Live writes, tag publishing, and audience sync are performed by the account owner in the ad platform UI.

---

## Develop and validate

```bash
python3 scripts/build-packages.py --write-claude-directory
python3 scripts/validate.py
node scripts/validate-manifests.js
node scripts/check-directory-tools.js
node scripts/check-readonly-tools.js
node --test scripts/*.test.js
python3 -m unittest discover -s scripts -p 'test_*.py' -v
tessl plugin lint .
bash scripts/build-zip.sh
```

[Plugin Guide](https://synterai.com/claude-code) · [MCP Docs](https://synterai.com/mcp) · [Privacy](https://synterai.com/privacy) · [Terms](https://synterai.com/terms) · [Support](https://synterai.com/contact) · [MIT License](LICENSE) · [Third-Party Notices](THIRD_PARTY_NOTICES.md)

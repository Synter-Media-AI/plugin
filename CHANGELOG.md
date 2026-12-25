# Changelog

## [2.4.6] - 2026-12-24

### Fixed
- Cleaned `.cursor-plugin/plugin.json` and `.cursor-plugin/marketplace.json` for Cursor Marketplace submission: updated `homepage` from `https://synterai.com/claude-code` to `https://synterai.com`, removed `"Free, "` and Claude/Grok wording from descriptions, and removed `"free"` keyword.
- Removed `"Free"` wording from `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, and `.tessl-plugin/plugin.json` descriptions for consistent listing metadata.
- Bumped all plugin and marketplace manifests (`.claude-plugin`, `.cursor-plugin`, `.tessl-plugin`, `plugin.json`, and `packages/claude-directory`) to `2.4.6` and refreshed archive SHA-256 snapshots.

## [2.4.5] - 2026-12-24

### Fixed
- Rewrote `cold-email` and cleaned `prospecting`, `enrich-linkedin-engagers`, `post-engagers`, `enrichment-tables`, and `tam-map` for strict OpenAI usage-policy compliance: removed bulk-outbound, spintax, secondary-domain warmup, filter-evasion, scraping, and space-mangled write-tool references; enforced CAN-SPAM/GDPR/UK PECR/CASL consent, transparent sender identity, honest subject lines, opt-out disclosure, and read-only company-level ABM analytics.
- Removed pricing wording (`"free"`) from `plugin.json` listing descriptions and `commerce_description` to clear OpenAI's metadata finding.
- Normalized remaining `43+` platform counts to `30+ ad platforms` in `analytics-dashboard` and `thumbnail-studio`.
- Bumped all plugin and marketplace manifests (`.claude-plugin`, `.cursor-plugin`, `.tessl-plugin`, `plugin.json`) to `2.4.5`.

## [2.4.4] - 2026-12-24

### Fixed
- OpenAI existing-app continuity: overridden `mcpServers.synter.url` in `scripts/build-packages.py` to `https://mcp.synterai.com` for `openai` and `openai-new-draft` targets only, matching the live ChatGPT `v1.0.1` submission (`MCP URL must match the existing app`). Root `mcp.json`, `.mcp.json`, and `.cursor-mcp.json` remain on `https://mcp.synterai.com/mcp/directory`.
- Bumped all plugin and marketplace manifests (`.claude-plugin`, `.cursor-plugin`, `.tessl-plugin`, `plugin.json`) to `2.4.4`.

## [2.4.3] - 2026-12-24

### Fixed
- Aligned OpenAI listing metadata with the business-verified `Synter` submission on `platform.openai.com`: changed `category` to `"Business & Operations"`, changed `supportURL` to `https://synterai.com/support`, and updated `scripts/build-packages.py` so `openai-new-draft` preserves `interface.developerName` (`"Synter"`).
- Bumped all plugin and marketplace manifests (`.claude-plugin`, `.cursor-plugin`, `.tessl-plugin`, `plugin.json`) to `2.4.3`.

## [2.4.2] - 2026-12-24

### Fixed
- OpenAI public plugin ZIP compliance: added explicit HTTPS `authorizationUrl`, `tokenUrl`, and `registrationUrl` alongside `client.mode: "dcr"` in generated `mcp.json` (`scripts/build-packages.py`).
- Trimmed `plugin.json` `keywords` from 32 to 25 (OpenAI public submission cap), added `brandColor` / `brandColorDark`, `review.commerce` / `review.commerce_description`, and `publication.release_notes`.
- Enforced `keywords.length <= 25` and non-empty `publication.release_notes` in `scripts/validate-manifests.js`.

## [2.4.1] - 2026-12-24

### Changed
- Resolved all three Claude Directory policy checks (`DP_TAG_BOUNCE`, `UNREAD_ASSET_REFERENCED`, and `AUTO_REFUSED` image-set) across all 206 skills, 12 commands, 8 agents, `config/claude-directory/README.md`, and `README.md`.
- Removed promotional paid-product phrasing and bounce links across bundled skills, commands, agents, and READMEs, and added the plain-language `## Promotion and attribution` disclosure section to `config/claude-directory/README.md`.
- Removed concrete image and font filenames from all markdown docs and skills built into `packages/claude-directory/`, and removed `packages/claude-directory/.claude-plugin/icon.png` so the Claude Directory package preserves the exact live `v1.3.3` image set (`assets/logo.png`, blob `42ca40564c257ecd4a37052a2a56e4c772f0e305`).
- Ported all three permanent directory-policy validator guards into `scripts/build-packages.py`, `scripts/validate.py`, and `scripts/test_build_packages.py`, and bumped all manifests to `2.4.1`.

## [2.4.0] - 2026-12-24

### Changed
- Bound all 53 full-funnel marketing playbooks to verified `/mcp/directory` Synter MCP read-only audit tools (`get_paid_media_report`, `audit_campaign_waste`, `get_llm_visibility_overview`, `google_search_console_get_keyword_opportunities`, `ga4_get_report`, `posthog_get_trends`, `get_public_ad_library`, `synter_signal_trait_search`, `get_crm_deals`, `shopify_get_sales_summary`, and more), replacing generic upstream personas with Synter MCP workflows and safety gates.
- Updated `/synter:help` (`skills/help/SKILL.md`, `config/claude-directory/help.md`) and `CLAUDE_COMMUNITY_SUBMISSION.md` to reflect all 206 skills, 12 instant commands, 8 specialist agents, and 120 read-only tools.
- Bumped all plugin and marketplace manifests (`.claude-plugin`, `.cursor-plugin`, `.tessl-plugin`, `plugin.json`) to `2.4.0`.

## [2.2.0] - 2026-12-24

### Added
- Completed all 53 MIT-licensed marketing skills adapted from `coreyhaines31/marketingskills` for Synter's MCP tools and brand context: added `launch-strategy`, enriched `attribution` and `conversion-tracking`, and added verbatim MIT attribution in `THIRD_PARTY_NOTICES.md`.
- Added 20 public ad-platform, analytics, CRM, and strategy skills so every connector in `tools/directory-tools.json` (120 read-only tools) has dedicated guidance: `apple-ads-mcp`, `ebay-ads-mcp`, `vibe-co-ads-mcp`, `home-depot-ads-mcp`, `google-analytics-mcp`, `google-search-console-mcp`, `shopify-commerce-mcp`, `attio-crm-mcp`, `hubspot-crm-mcp`, `salesforce-crm-mcp`, `luma-events-mcp`, `youtube-analytics-mcp`, `brand-guidelines`, `brand-agency-os`, `preflight-audit`, `incrementality-testing`, `mmm-budget-planner`, `public-ad-library-intelligence`, `keyword-research`, and `ad-copy-briefs`.
- Added `.tessl-plugin/plugin.json` for publishing clean `synter/synter@2.2.0` to the Tessl Registry linked to `https://github.com/Synter-Media-AI/plugin`.

### Removed
- Removed two internal-only ops skills (`agent-log-sentinel`, `lead-qualification-qa-gate`) that should not ship in the public plugin.

### Changed
- Bumped all plugin and marketplace manifests to `2.2.0` (206 skills, 12 commands, 8 agents, 120 read-only tools).
- Rewrote `README.md` as clean public documentation covering Claude, Claude Code, Tessl Registry, Cursor, Grok Build, ChatGPT & Codex, VS Code, Gemini CLI, and Google Antigravity, with zero internal submission notes.
- Normalized remaining stale platform counts (`43+` -> `30+ ad platforms`) and legacy `syntermedia.ai` links (`-> synterai.com`) across bundled skills.
- Regenerated `packages/claude-directory/` and updated `tools/readonly-skills.json` and `config/claude-directory/skills-allowlist.json`.

## [2.0.0] - 2026-12-23

### Added
- Official Synter dark brand icon at `.claude-plugin/icon.png` (and mirrored into `packages/claude-directory/.claude-plugin/icon.png` by `scripts/build-packages.py`) to clear Anthropic's Claude Directory icon location check without adding unsupported manifest keys.
- Expanded the read-only `/mcp/directory` tool allowlist from 80 to 120 live read-only, zero-PII tools (synced with backend PR #17816), unlocking `get_paid_media_report`, `audit_campaign_waste`, `get_daily_spend`, `get_account_spend_summary`, `get_account_changelog`, `get_brand_guidelines`, `list_campaign_guardrails`, `list_autonomous_schedules`, Shopify sales/product/inventory reads, Microsoft Ads keywords/search terms, LinkedIn company engagement, TikTok/X/Amazon/Walmart/Instacart/Target Roundel/Criteo/Home Depot/Pinterest/Snap/Spotify/OpenAI/DV360/CM360/Trade Desk/FreeWheel/Vibe.co performance pulls, and coding-agent AEO readiness tools.
- Twenty-three new read-only paid media skills (27 to 50 skills): `morning-audit`, `wasted-spend-audit`, `kill-or-scale`, `ecommerce-roas-audit`, `ctv-programmatic-report`, `abm-account-engagement`, `landing-page-cro-audit`, `search-console-ppc-gap`, `weekly-ad-review`, `budget-pacing-monitor`, `competitor-ad-spy`, `chatgpt-openai-ads-report`, `tiktok-creative-insights`, `amazon-retail-media-report`, `x-reddit-social-ads-report`, `agency-portfolio-sweep`, `cookie-consent-signal-loss`, `offline-conversion-audit`, `ads-drop-root-cause`, `channel-overlap-cannibalization`, `csv-screenshot-ad-audit`, `coding-agent-aeo-audit`, and `executive-slack-digest`.
- Twelve instant read-only slash commands in `commands/` (mirrored into `packages/claude-directory/commands/`): `morning-audit`, `wasted-spend`, `pacing`, `performance-review`, `kill-or-scale`, `pixel-check`, `competitor-spy`, `media-plan`, `weekly-digest`, `roas`, `search-terms`, and `ads-drop`.
- Five new read-only specialist agents (3 to 8 agents): `waste-auditor`, `tracking-sentinel`, `ai-search-publicist`, `portfolio-analyst`, and `blended-revenue-analyst`.

### Changed
- Bumped all plugin and marketplace manifests to `2.0.0` with high-intent PPC and marketing analytics search descriptions (`Google Ads, Meta Ads, TikTok, LinkedIn, Reddit, Amazon, ChatGPT Ads, GA4, and Shopify`) and expanded discovery keywords while keeping official names (`Synter` / `Synter Ads`) and the strictly read-only `/mcp/directory` OAuth endpoint.
- Updated `tools/directory-tools.json`, `tools/readonly-tools.json`, `tools/readonly-skills.json`, `tools/readonly-commands.json`, `tools/readonly-agents.json`, `config/claude-directory/*`, README files, help/quickstart skills, and package build/validation tests to enforce all 50 skills, 12 commands, 8 agents, 120 read-only tools, and `.claude-plugin/icon.png`.

## [Unreleased]

### Changed
- `mcp.json` (portable and OpenAI build) and `.cursor-mcp.json` now point at the read-only `https://mcp.synterai.com/mcp/directory` profile, matching `.mcp.json`. Validators, README, SECURITY, and the reviewed package hashes are updated to match.
- Removed the remaining write/send skills (`outbound`, `outbound-research`, `outbound-replies`). They were never part of the read-only listings; they are no longer published in this repository.
- Platform-count copy now says "30+ ad platforms" everywhere (manifests, README, community submission, and package mirrors).
- The SDK runner (`sdk/synter-agent.mjs`) is read-only with no way to enable writes: the write override option was removed, and the runner blocks anything that mutates an account or runs local writes or shell.

## [1.3.4] - 2026-12-03

### Changed
- Marketplace, plugin manifest, Cursor listing, README, and community-submission copy now say "43+ ad platforms" (previously "30+"), matching the repository description and synterai.com.
- Copy and version only. Skills, agents, tools, and the read-only `/mcp/directory` profile are unchanged. The Claude Directory display name stays "Synter Ads".

## [1.3.3] - Unreleased

### Changed
- Claude Directory tool list now matches the read-only `/mcp/directory` profile (83 tools). Write tools such as `execute_campaign_plan`, `enable_campaign`, and `action_card` are no longer listed.
- Skills no longer mention write tools that the directory surface does not serve.
- Marketplace and plugin copy now uses the official “30+ ad platforms” claim, and the Claude Directory README, help skill, and root plugin.json no longer describe write, approval, or spend-changing actions.
- `check-directory-tools.js --live` defaults to `https://mcp.synterai.com/mcp/directory` and fails on unexpected tools or tools missing `title` / `readOnlyHint` / `destructiveHint`.
- Removed `optimize_budget` (`@destructive_tool`) from `tools/readonly-tools.json`.

### Fixed
- Moved `outbound`, `outbound-research`, and `outbound-replies` out of the
  shipped `skills/` tree so the Cursor Marketplace listing and Claude directory
  package match the 1.3.0/1.3.1 free read-only submission. Those skills instruct
  write/send tools such as `action_card` and `synter_audience`. Do not merge or
  publish until approved.

## [1.3.2] - 2026-11-13

### Added
- Added consolidated `outbound`, `outbound-research`, and `outbound-replies` skills under Synter.
- Added prospect discovery, contact enrichment, and CRM directory tools.

## [1.3.1] (2026-11-09)

### Changed
- Root `skills/` and `agents/` trimmed to the free read-only allowlist (27 skills, 3 agents). Removed write-flavored skills including `launch-strategy` and `optimize`, and agents `budget-optimizer`, `creative-director`, `media-buyer`.
- README no longer lists write skills or describes the launch/write workflow.
- CI (`scripts/check-readonly-tools.js`) fails if any non-allowlisted skill/agent ships.
- Cursor MCP URL remains `https://mcp.synterai.com` until prod path-PRM for `/mcp/directory` matches staging (see PR notes).

## [1.3.0]

### Fixed
- Claude Directory package is slimmed to free read-only skills/agents, declares `privacyPolicyUrl`, and points the connector at `https://mcp.synterai.com/mcp/directory`. Marketplace source is `packages/claude-directory`. Removed non-text GIF asset that blocked directory scanners.

(2026-11-09)

### Cursor Marketplace (free, read-only)
- Bump to 1.3.0 for a free, read-only Cursor Marketplace listing.
- Canonical MCP URL stays `https://mcp.synterai.com` across `.cursor-mcp.json`, `mcp.json`, `.mcp.json`, and docs.
- Add `tools/readonly-tools.json` (26 read/observe tools) and a Cursor rule that forbids write/launch/spend tools in this listing.
- README states the listing is free and read-only; paid write capabilities point at https://synterai.com/pricing without plan prices.
- Claude directory bundle uses `https://mcp.synterai.com/mcp/directory`; the in-review Claude connector stays on the same hosted Synter MCP service.
- Supersedes open Cursor prep PRs #20, #24, and #28 for listing purposes.

## [1.2.1] - Unreleased

- Add a portable OpenAI package targeting the existing Synter Ads MCP draft,
  with directory metadata, OAuth discovery, and reviewer test cases.
- Preserve the four existing creative, page, visibility, and creator-brief skill
  entry points with scopes limited to available tools and explicit production gaps.
- Use canonical Synter domains in active client manifests and onboarding links.
- Build separate Claude and OpenAI archives from explicit runtime files, verify
  every archived byte, and emit source identity and SHA-256 checksums.
- Keep the Claude session primer out of the public OpenAI archive.


All notable changes to the Synter plugin are documented here. This project follows [semantic versioning](https://semver.org).

## [1.2.0] - 2026-10-02

- Cursor connects to `https://mcp.synterai.com`; Claude connects to the hosted service backing the connector under review. Both use browser OAuth.
- Setup and support documentation now describe the hosted connection, shipped skills, and local hook accurately.
- Removed unsupported workflows and limited instruction tool references to the approved 34-tool directory. Ad-copy writing and existing-asset selection remain supported.
- Added offline directory validation and an optional OAuth-authenticated live MCP comparison.

## [1.1.2] (2026-09-06)

### Fixed
- Aligned post-approval installation guidance with Anthropic's current plugin-directory documentation: approved plugins are surfaced through the automatically available `claude-plugins-official` marketplace.

## [1.1.1] (2026-09-06)

### Fixed
- Replaced the stale rasterized plugin artwork with Synter's canonical transparent 1024×1024 brand mark. Cursor consumes this asset through its supported `logo` manifest field; Claude's current strict plugin manifest has no icon field, so the same asset is prepared for the authenticated Anthropic directory submission rather than adding an unsupported manifest key.

## [1.1.0] (2026-09-06)

### Changed
- Claude and Cowork now authenticate the hosted Synter MCP through secure browser OAuth 2.1 instead of collecting a static API key in plugin configuration. The MCP endpoint publishes protected-resource and authorization-server metadata, supports dynamic client registration and PKCE, and returns a standards-compliant `401` challenge for protected tool calls.
- Installation and troubleshooting guidance now distinguishes direct GitHub marketplace installation from Anthropic directory discovery and tells users never to paste credentials into chat.
- Claude and Cursor package versions remain aligned so release archives and marketplace caches receive the updated skills and documentation.

### Added
- Anthropic community directory submission fields, policy evidence, test prompts, and reviewer checklist.
- Strict Claude plugin validation in pull-request and release CI.

## [1.0.0] (2026-08-27)

### Changed
- Account mutations and spend changes require explicit user approval. Read-only reports and account lookups run without asking.
- Version canonicalized to **1.0.0** across `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json`, and `.cursor-plugin/marketplace.json`, closing the skew between the Claude and Cursor packaging surfaces.

### Added
- **Packaging and release automation**: a zip build produces `dist/synter-plugin-<version>.zip` with the plugin at the archive root, matching Claude Desktop's zip-upload layout. CI validates every PR (manifest JSON, marketplace/plugin name match, skill frontmatter, `.mcp.json`/`mcp.json` interpolation guards) and a release workflow attaches the built zip to the GitHub Release on each `synter--v*` tag push.

## [0.4.1] (2026-08-19)

### Added
- Cursor plugin manifest, marketplace index, and remote MCP configuration.

## [0.4.0] (2026-08-04)

RSA asset floor: the Google Ads API accepts as few as 3 headlines and 2 descriptions, but ads built at that minimum score "Poor" on Google Ad Strength and get throttled in the auction. The plugin now enforces a real floor everywhere ad copy is created or reviewed.

### Changed
- **`ad-copy-briefs`**: RSAs require **11 headlines / 4 descriptions minimum (15/4 recommended)**, every slot filled, the ad group's actual keywords echoed in at least 5 headlines, no filler padding, no truncation (rewrite to the character limit instead).
- **`preflight-audit`**: new blocking "Creative asset completeness" check: per-ad asset counts read from the platform and compared against the floor; Google Ad Strength POOR/AVERAGE must be fixed before launch; the same fill-every-slot rule applies on every platform at its own ceiling.
- **`creative-director`** and **`media-buyer`** agents: carry the floor rule wherever they direct ad creation or launch.

## [0.3.0] (2026-07-25)

Fourteen new skills deepening diagnostics, measurement, and creative coverage, every one grounded exclusively in public Synter MCP tools.

### Added
- **Platform depth**: `meta-ads-diagnostics` (Learning Phase, fatigue, overlap, Advantage+), `google-ads-quality-score`, `google-shopping-optimizer` (feeds, disapprovals, Shopping vs PMax), `performance-max-optimizer` (asset groups, brand cannibalization), `linkedin-ads-targeting` (ABM, lead gen forms).
- **Measurement & data**: `pixel-capi-auditor` (dedup, Event Match Quality), `first-party-data-strategy` (Enhanced Conversions, server-side tagging, Consent Mode v2), `incrementality-testing` (geo holdouts, lift studies), `attribution` companions via `measure_incrementality` and `get_attribution`.
- **Strategy**: `retargeting-sequence-designer` (staged funnels, recency windows, exclusions), `seasonal-budget-planner` (build your own seasonality index from your account data), `audience-expansion-strategy` (lookalike ladders, seed quality, layering), `geo-integrity-audit` (location-criteria and click-geography verification).

## [0.2.0] (2026-07-22)

Broadened skill and agent coverage so the operator can plan, port, and run campaigns across every platform without falling back on internal tools it cannot reach.

### Added
- **`replicate` workflow skill** (`/synter:replicate`): rebuild an existing campaign from one platform onto another (read the source structure, map it to the target, preflight, ship). Fixes the gap where "build my Google campaign on Microsoft" had no guided path.
- **Platform playbooks**: `platform-google`, `platform-microsoft`, `platform-meta`, `platform-linkedin`, `platform-tiktok`, `platform-reddit`, `platform-x`, `platform-amazon`, `platform-openai`. Structure, targeting, and the real cross-platform mapping differences per channel.
- **Operational skills**: `media-plan`, `keyword-research`, `negative-keywords`, `bid-optimization`, `dayparting`, `kill-scale-rules`, `pre-pause-analysis`, `platform-benchmarks`, `conversion-tracking`, `attribution`, `utm-builder`, `competitor-analysis`, `creative-testing`, `ad-copy-briefs`.
- Agents `media-buyer` and `campaign-strategist` now point at the `replicate` workflow and the platform playbooks.

### Changed
- **`preflight-audit`** moved from internal backend scripts to public MCP checks.
- **`mmm-budget-planner`** rewritten around the public `optimize_budget`, `get_attribution`, and `measure_incrementality` tools instead of internal scripts that are not available through the MCP.

### Note on exclusions
The new `kill-scale-rules`, `platform-benchmarks`, and `pre-pause-analysis` skills ship **generic methodology only**. Synter's proprietary numeric thresholds and cost-benchmark tables remain withheld: these skills teach the approach and defer to the account's own data, they do not carry the internal numbers. Internal runbooks and infrastructure-coupled skills are still not shipped.

## [0.1.0] (2026-06-16)

Initial release. The AI Agent Operator for Ads, packaged for Claude Code / Claude Desktop.

### Added
- **Workflow skills** (`/synter:*`): quickstart, connect, audience, launch, optimize, report, help.
- **Craft skills**: 9 generic advertising-methodology skills: ad-policy-compliance, anomaly-detector, campaign-preflight, campaign-structure-auditor, creative-fatigue-detector, executive-reporting, mmm-budget-planner, roas-calculator. Deliberately excluded from the public package: internal-execution runbooks (Doppler/DB-coupled), Synter's proprietary operating playbooks (kill/scale thresholds, cost-benchmark + budget-split logic), and skills referencing internal infrastructure (pixel pipeline, table names, non-public tools).
- **Agents**: campaign-strategist, media-buyer, audience-builder, creative-director, budget-optimizer, performance-analyst.
- **Hook**: SessionStart primer enforcing the money-safety rules and brand voice.
- **Output style**: `synter` agent voice.
- **Context**: bundled brand-voice and safety rules referenced by skills and agents.
- **SDK runner** (`sdk/synter-agent.mjs`): headless [`@anthropic-ai/claude-agent-sdk`](https://www.npmjs.com/package/@anthropic-ai/claude-agent-sdk) harness that loads the plugin and runs the operator unattended. Read-only (spend/mutation auto-denied via `canUseTool`). Verified: SDK loads all 23 skills + 6 agents.

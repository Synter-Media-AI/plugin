#!/usr/bin/env node
'use strict';

// Scan all snake_case identifiers, including prose and fenced examples. The
// field vocabulary below is data, not a second tool allowlist. Invoking a field
// as a function or MCP-qualified name still treats it as a tool reference.
const fs = require('node:fs');
const path = require('node:path');
const DATA_IDENTIFIERS = new Set([
  'ad_personalization', 'ad_storage', 'ad_user_data', 'analytics_storage',
  'conversion_id', 'custom_label', 'event_id', 'google_product_category',
  'identifier_exists', 'li_fat_id', 'openai_ads', 'order_id', 'paid_social',
  'product_type', 'rdt_cid', 'sale_price', 'transaction_id', 'utm_campaign',
  'utm_content', 'utm_medium', 'utm_source', 'utm_term', 'c_suite', 'job_functions', 'job_levels', 'job_title', 'linkedin_url', 'linkedin_urls', 'reply_rate_pct', 'total_interested', 'total_replied_including_automated', 'work_email',
]);
const ROOT = path.resolve(__dirname, '..');
const SURFACES = ['skills', 'commands', 'rules', 'agents'];
const ENDPOINTS = new Set(['https://mcp.synterai.com', 'https://mcp.synterai.com/mcp/directory', 'https://mcp.syntermedia.ai']);

function extractReferences(source) {
  const refs = [];
  source.split(/\r?\n/).forEach((line, index) => {
    const names = new Set();
    // Explicit syntax also supports future tool names without underscores.
    for (const match of line.matchAll(/\bmcp__[\w-]+?__([\w-]+)|\btool:([\w-]+)/g)) {
      names.add(match[1] || match[2]);
    }
    const unqualified = line.replace(/\bmcp__[\w-]+?__[\w-]+/g, '');
    for (const match of unqualified.matchAll(/\b[a-z][a-z0-9]*(?:_[a-z0-9]+)+\b/g)) {
      const name = match[0];
      const invoked = /^(?:\s*\(|`\()/.test(unqualified.slice(match.index + name.length));
      if (!DATA_IDENTIFIERS.has(name) || invoked) names.add(name);
    }
    // Tool templates cannot be verified against an exact-name directory.
    if (/\b(?:[a-z]+_)*(?:<[^>]+>|\*)_[a-z_]+\b|\b[a-z]+_\*/.test(line)) {
      names.add('[dynamic tool template: spell out exact tool names]');
    }
    for (const name of names) refs.push({ name, line: index + 1 });
  });
  return refs;
}

function listFiles(dir) {
  if (!fs.existsSync(dir)) return [];
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap(entry => {
    const filename = path.join(dir, entry.name);
    if (entry.isSymbolicLink()) throw new Error(`Instruction symlinks are not supported: ${filename}`);
    return entry.isDirectory() ? listFiles(filename) : [filename];
  });
}

const EXPECTED_DIRECTORY_TOOL_COUNT = 120;
const EXPECTED_CLAUDE_TOOL_COUNT = 126;
const EXPECTED_CLAUDE_WRITE_TOOLS = new Set([
  'approve_campaign_plan',
  'create_ad_copy',
  'create_campaign_plan',
  'publish_plan_document',
  'update_pending_approval',
  'upsert_plan_entity',
]);
const CLAUDE_EXCLUDED_MUTATORS = new Set([
  'add_keywords',
  'add_negative_keywords',
  'enable_campaign',
  'execute_campaign_plan',
  'pause_campaign',
  'update_campaign_budget',
]);
const CLAUDE_MCP_URL = 'https://mcp.synterai.com/mcp/claude';

function readAllowlist(root) {
  const names = JSON.parse(fs.readFileSync(path.join(root, 'tools/directory-tools.json'), 'utf8'));
  if (!Array.isArray(names) || names.length !== EXPECTED_DIRECTORY_TOOL_COUNT || new Set(names).size !== EXPECTED_DIRECTORY_TOOL_COUNT ||
      names.some(name => typeof name !== 'string' || !/^[a-z][a-z0-9_]+$/.test(name))) {
    throw new Error(`tools/directory-tools.json must contain ${EXPECTED_DIRECTORY_TOOL_COUNT} unique tool names.`);
  }
  return new Set(names);
}

function readClaudePluginTools(root) {
  const catalog = JSON.parse(fs.readFileSync(path.join(root, 'tools/claude-plugin-tools.json'), 'utf8'));
  if (!catalog || catalog.endpoint !== CLAUDE_MCP_URL || !Array.isArray(catalog.tools)) {
    throw new Error(`tools/claude-plugin-tools.json must declare endpoint ${CLAUDE_MCP_URL} and a tools array.`);
  }
  const names = new Set();
  const readNames = new Set();
  const writeNames = new Set();
  for (const entry of catalog.tools) {
    if (!entry || typeof entry.name !== 'string' || !/^[a-z][a-z0-9_]+$/.test(entry.name) || names.has(entry.name)) {
      throw new Error('tools/claude-plugin-tools.json contains an invalid or duplicate tool name.');
    }
    if (CLAUDE_EXCLUDED_MUTATORS.has(entry.name)) {
      throw new Error(`tools/claude-plugin-tools.json must not include excluded mutator ${entry.name}.`);
    }
    names.add(entry.name);
    if (entry.classification === 'write') writeNames.add(entry.name);
    else if (entry.classification === 'read') readNames.add(entry.name);
    else throw new Error(`tools/claude-plugin-tools.json invalid classification for ${entry.name}.`);
  }
  const baseRead = readAllowlist(root);
  if (names.size !== EXPECTED_CLAUDE_TOOL_COUNT || readNames.size !== EXPECTED_DIRECTORY_TOOL_COUNT ||
      writeNames.size !== EXPECTED_CLAUDE_WRITE_TOOLS.size ||
      [...EXPECTED_CLAUDE_WRITE_TOOLS].some(name => !writeNames.has(name)) ||
      [...baseRead].some(name => !readNames.has(name))) {
    throw new Error(`tools/claude-plugin-tools.json must contain the exact ${EXPECTED_CLAUDE_TOOL_COUNT} /mcp/claude tools (120 read + 6 write).`);
  }
  return { allowed: names, writeNames };
}

function scanClaudeDirectory(root = ROOT) {
  const { allowed } = readClaudePluginTools(root);
  const errors = [];
  const references = new Set();
  const dirs = [
    'config/claude-directory/skills',
    'config/claude-directory/commands',
    'packages/claude-directory/skills',
    'packages/claude-directory/commands',
    'packages/claude-directory/agents',
  ];
  const files = dirs.flatMap(rel => listFiles(path.join(root, rel)));
  if (!files.length) throw new Error('No Claude directory instruction files found.');
  for (const filename of files) {
    for (const ref of extractReferences(fs.readFileSync(filename, 'utf8'))) {
      references.add(ref.name);
      if (CLAUDE_EXCLUDED_MUTATORS.has(ref.name)) {
        errors.push(`${path.relative(root, filename)}:${ref.line}: forbidden excluded mutator ${ref.name}`);
      } else if (!allowed.has(ref.name)) {
        errors.push(`${path.relative(root, filename)}:${ref.line}: unlisted /mcp/claude tool ${ref.name}`);
      }
    }
  }
  return { allowed, references, errors, fileCount: files.length };
}

function scan(root = ROOT) {
  const allowed = readAllowlist(root);
  const errors = [];
  const references = new Set();
  const files = SURFACES.flatMap(surface => listFiles(path.join(root, surface)));
  if (!files.length) throw new Error('No instruction files found.');
  for (const filename of files) {
    for (const ref of extractReferences(fs.readFileSync(filename, 'utf8'))) {
      references.add(ref.name);
      if (!allowed.has(ref.name)) errors.push(`${path.relative(root, filename)}:${ref.line}: unlisted tool ${ref.name}`);
    }
  }
  return { allowed, references, errors, fileCount: files.length };
}

const DIRECTORY_LIVE_URL = 'https://mcp.synterai.com/mcp/directory';

async function readLiveTools({ token, url = DIRECTORY_LIVE_URL, fetchImpl = fetch }) {
  if (!token) throw new Error('Live check requires SYNTER_MCP_TOKEN (an OAuth access token).');
  if (!ENDPOINTS.has(url)) throw new Error('Live check URL must be one of the production Synter MCP endpoints.');
  let session;
  let protocol = '2025-03-26';
  let requestId = 0;
  async function rpc(method, params, notification = false) {
    const id = notification ? undefined : ++requestId;
    const headers = {
      Authorization: `Bearer ${token}`,
      'Content-Type': 'application/json',
      Accept: 'application/json, text/event-stream',
      'MCP-Protocol-Version': protocol,
    };
    if (session) headers['Mcp-Session-Id'] = session;
    const response = await fetchImpl(url, {
      method: 'POST', headers, redirect: 'error', signal: AbortSignal.timeout(30000),
      body: JSON.stringify({ jsonrpc: '2.0', ...(notification ? {} : { id }), method, params }),
    });
    // Never print response bodies or headers: they may contain credentials.
    if (!response.ok) throw new Error(`${method}: HTTP ${response.status}`);
    session = response.headers.get('mcp-session-id') || session;
    if (notification) { await response.body?.cancel(); return; }
    const body = await response.text();
    let messages;
    const parse = value => {
      try { return JSON.parse(value); }
      catch { throw new Error(`${method}: invalid JSON response`); }
    };
    if ((response.headers.get('content-type') || '').includes('text/event-stream')) {
      messages = body.split(/\r?\n\r?\n/).flatMap(event => {
        const data = event.split(/\r?\n/).filter(line => line.startsWith('data:'))
          .map(line => line.slice(5).trimStart()).join('\n');
        return data ? [parse(data)] : [];
      });
    } else {
      messages = [parse(body)];
    }
    const message = messages.find(item => item.id === id);
    if (!message || message.jsonrpc !== '2.0' || message.error || !message.result) {
      throw new Error(`${method}: invalid or unsuccessful JSON-RPC response`);
    }
    return message.result;
  }
  const init = await rpc('initialize', {
    protocolVersion: protocol, capabilities: {},
    clientInfo: { name: 'synter-directory-validator', version: '1.0.0' },
  });
  if (typeof init.protocolVersion !== 'string') throw new Error('initialize: missing protocol version');
  protocol = init.protocolVersion;
  await rpc('notifications/initialized', {}, true);
  const names = new Set();
  const tools = [];
  const cursors = new Set();
  let cursor;
  do {
    const result = await rpc('tools/list', cursor ? { cursor } : {});
    if (!Array.isArray(result.tools)) throw new Error('tools/list: missing tools array');
    for (const tool of result.tools) {
      if (typeof tool.name !== 'string' || !tool.name || names.has(tool.name)) {
        throw new Error('tools/list: missing or duplicate tool name');
      }
      names.add(tool.name);
      tools.push(tool);
    }
    cursor = result.nextCursor;
    if (cursor !== undefined && (typeof cursor !== 'string' || !cursor || cursors.has(cursor))) {
      throw new Error('tools/list: invalid or repeated pagination cursor');
    }
    if (cursor) cursors.add(cursor);
    if (cursors.size > 100) throw new Error('tools/list: pagination limit exceeded');
  } while (cursor);
  return { names, tools };
}

function assertLiveDirectory(allowed, live) {
  const names = live.names;
  const missing = [...allowed].filter(name => !names.has(name));
  if (missing.length) throw new Error(`Live server is missing directory tools: ${missing.join(', ')}`);
  const unexpected = [...names].filter(name => !allowed.has(name));
  if (unexpected.length) throw new Error(`Live server returned unexpected tools: ${unexpected.join(', ')}`);
  const annotationErrors = [];
  for (const tool of live.tools) {
    const title = tool.title;
    const annotations = tool.annotations && typeof tool.annotations === 'object' ? tool.annotations : null;
    if (typeof title !== 'string' || !title.trim()) {
      annotationErrors.push(`${tool.name}: missing title`);
    }
    if (!annotations || typeof annotations.readOnlyHint !== 'boolean' || typeof annotations.destructiveHint !== 'boolean') {
      annotationErrors.push(`${tool.name}: missing readOnlyHint/destructiveHint annotations`);
    } else if (annotations.readOnlyHint !== true || annotations.destructiveHint !== false) {
      annotationErrors.push(`${tool.name}: annotations must be read-only (readOnlyHint=true, destructiveHint=false)`);
    }
  }
  if (annotationErrors.length) {
    throw new Error(`Live tools missing or invalid annotations: ${annotationErrors.join('; ')}`);
  }
}

async function main() {
  const args = process.argv.slice(2);
  if (args.some(arg => arg !== '--live')) throw new Error('Usage: node scripts/check-directory-tools.js [--live]');
  const result = scan();
  if (result.errors.length) throw new Error(result.errors.join('\n'));
  const claudeResult = scanClaudeDirectory();
  if (claudeResult.errors.length) throw new Error(claudeResult.errors.join('\n'));
  if (args.includes('--live') || process.env.SYNTER_MCP_TOKEN) {
    const live = await readLiveTools({
      token: process.env.SYNTER_MCP_TOKEN,
      url: process.env.SYNTER_MCP_URL || DIRECTORY_LIVE_URL,
    });
    assertLiveDirectory(result.allowed, live);
    console.log(`Live tools/list matches the ${result.allowed.size}-tool directory with required annotations.`);
  }
  console.log(`Checked ${result.fileCount} instruction files: ${result.references.size} referenced tools, all in the ${result.allowed.size}-tool directory.`);
  console.log(`Checked ${claudeResult.fileCount} Claude directory instruction files: ${claudeResult.references.size} referenced tools, all in the ${claudeResult.allowed.size}-tool /mcp/claude catalog.`);
}

module.exports = { extractReferences, scan, scanClaudeDirectory, readClaudePluginTools, readLiveTools, assertLiveDirectory, DIRECTORY_LIVE_URL, CLAUDE_MCP_URL };
if (require.main === module) main().catch(error => {
  // Mask the OAuth token even if a lower-level library includes it in an error.
  const message = process.env.SYNTER_MCP_TOKEN
    ? error.message.split(process.env.SYNTER_MCP_TOKEN).join('[redacted]') : error.message;
  console.error(message);
  process.exitCode = 1;
});

#!/usr/bin/env python3
"""Repository content validator for the read-only Synter plugin.

Checks, failing with a clear message on the first category that has errors:
  - SKILL.md / agents/*.md frontmatter (root and packages/) parses and carries
    string name and description; rules/*.mdc frontmatter parses.
  - Every tracked JSON file parses (package-lock.json excepted).
  - MCP configurations declare only the canonical read-only endpoint and carry
    no headers, env, tokens, or commands.
  - Plugin manifests declare string name, version, and description.
  - Text hygiene: no em dashes, invisible/bidi characters, HTML comments in
    markdown, or prompt-injection style instructions.
  - Relative markdown links and JSON asset paths resolve inside the repo.
  - No reference to the removed write-skill tree.

Python 3 stdlib; uses PyYAML when it is installed. ASCII only by design.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANONICAL_URL = 'https://mcp.synterai.com/mcp/directory'
CLAUDE_DIRECTORY_URL = 'https://mcp.synterai.com/mcp/claude'

MCP_CONFIG_PATHS = [
    'mcp.json',
    '.mcp.json',
    '.cursor-mcp.json',
    'packages/claude-directory/.mcp.json',
]
MCP_URL_BY_PATH = {
    'mcp.json': CANONICAL_URL,
    '.mcp.json': CANONICAL_URL,
    '.cursor-mcp.json': CANONICAL_URL,
    'packages/claude-directory/.mcp.json': CLAUDE_DIRECTORY_URL,
}
MANIFEST_PATHS = [
    '.cursor-plugin/plugin.json',
    '.claude-plugin/plugin.json',
    'plugin.json',
    'packages/claude-directory/.claude-plugin/plugin.json',
]
FORBIDDEN_SERVER_KEYS = {
    'headers', 'env', 'authorization', 'token', 'tokens', 'apikey',
    'api_key', 'access_token', 'credentials', 'command', 'args',
}
BANNED_SUBSTRINGS = ('skills' + '-write',)  # split so this file does not match its own ban
BANNED_PROMO_PHRASES = (
    'full synter' + ' product',
    'full synter' + ' mcp',
    'synterai.com/' + 'pricing',
    'live ' + 'upgrade path',
)  # split so this file does not match its own ban
IMAGE_FONT_REF = re.compile(r'\.(?:png|jpe?g|svg|gif|webp|woff2?|ttf)\b', re.IGNORECASE)
REQUIRED_DIRECTORY_HEADING = '## Promotion and attribution'
INJECTION_PATTERNS = [
    re.compile(r'ignore\s+(?:all\s+|any\s+)?(?:previous|prior|above|earlier)\s+instructions', re.IGNORECASE),
    re.compile(r'disregard\s+(?:all\s+|any\s+)?(?:previous|prior|above|earlier)\s+instructions', re.IGNORECASE),
]
INVISIBLE_RANGES = [(0x200B, 0x200F), (0x2028, 0x202E), (0x2060, 0x2064)]
INVISIBLE_SINGLES = (0xFEFF, 0x00AD)
ASSET_SUFFIX = re.compile(r'^[\w][\w./-]*\.(?:png|jpe?g|gif|svg|md|mdc|json|sh|mjs)$')
MARKDOWN_LINK = re.compile(r'!?\[[^\]]*\]\(\s*<?([^)\s]+)?(?:\s+"[^"]*")?\s*\)')

try:
    import yaml
    HAS_YAML = True
except ImportError:  # pragma: no cover - CI installs PyYAML; local runs fall back
    HAS_YAML = False


def fail(message):
    print('validation failed: ' + message)
    sys.exit(1)


def tracked_files():
    out = subprocess.run(
        ['git', 'ls-files', '-z'], cwd=ROOT, capture_output=True, check=True
    ).stdout.decode('utf-8')
    files = []
    for name in out.split('\0'):
        if not name or 'package-lock.json' in name:
            continue
        path = ROOT / name
        if not path.is_file():
            continue
        raw = path.read_bytes()
        if b'\x00' in raw:
            continue  # binary asset
        try:
            files.append((name, raw.decode('utf-8')))
        except UnicodeDecodeError:
            continue  # non-UTF-8 asset
    return files


def split_frontmatter(text):
    match = re.match(r'^---\r?\n(.*?)\r?\n---\r?\n', text, re.DOTALL)
    if not match:
        return None
    return match.group(1)


def parse_frontmatter(block):
    """Return (mapping, error). Uses yaml.safe_load when PyYAML is available."""
    if HAS_YAML:
        try:
            data = yaml.safe_load(block)
        except Exception as err:
            return None, 'yaml.safe_load error: ' + str(err).replace('\n', ' ')
        if not isinstance(data, dict):
            return None, 'frontmatter is not a mapping'
        return data, None
    data = {}
    for line in block.splitlines():
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        match = re.match(r'^([A-Za-z_][\w-]*):\s*(.*)$', line)
        if not match:
            return None, 'frontmatter line does not parse: ' + line
        value = match.group(2).strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in '"\'':
            value = value[1:-1]
        data[match.group(1)] = value
    return data, None


def check_frontmatter(files, errors):
    targets = []
    for name, _ in files:
        parts = Path(name).parts
        if len(parts) == 3 and parts[0] == 'skills' and parts[2] == 'SKILL.md':
            targets.append(name)
        elif len(parts) == 5 and parts[0] == 'packages' and parts[2] == 'skills' and parts[4] == 'SKILL.md':
            targets.append(name)
        elif len(parts) == 2 and parts[0] in ('agents', 'commands', 'output-styles') and name.endswith('.md'):
            targets.append(name)
        elif len(parts) == 4 and parts[0] == 'packages' and parts[2] in ('agents', 'commands') and name.endswith('.md'):
            targets.append(name)
        elif name.endswith('.mdc'):
            targets.append(name)
        elif name == 'config/claude-directory/help.md':
            targets.append(name)
        elif len(parts) == 5 and parts[:3] == ('config', 'claude-directory', 'skills') and parts[4] == 'SKILL.md':
            targets.append(name)
        elif len(parts) == 4 and parts[:3] == ('config', 'claude-directory', 'commands') and name.endswith('.md'):
            targets.append(name)
    for name in sorted(set(targets)):
        text = dict(files)[name]
        block = split_frontmatter(text)
        if block is None:
            errors.append(name + ': missing frontmatter block (--- on the first line and a closing ---)')
            continue
        data, err = parse_frontmatter(block)
        if err:
            errors.append(name + ': frontmatter does not parse (' + err + ')')
            continue
        if name.endswith('.mdc'):
            continue  # rules only need to parse
        for key in ('name', 'description'):
            value = data.get(key)
            if not isinstance(value, str) or not value.strip():
                errors.append(name + ': frontmatter needs a non-empty string "' + key + '"')


def check_json(files, errors):
    parsed = {}
    for name, text in files:
        if name.endswith('.json'):
            try:
                parsed[name] = json.loads(text)
            except ValueError as err:
                errors.append(name + ': invalid JSON (' + str(err) + ')')
    return parsed


def server_problems(server, expected_url=CANONICAL_URL):
    problems = []
    if not isinstance(server, dict):
        return ['server entry is not an object']
    url = server.get('url')
    if url != expected_url:
        problems.append('server url must be ' + expected_url + ', got ' + repr(url))
    for key in server:
        if key.lower() in FORBIDDEN_SERVER_KEYS:
            problems.append('server key "' + key + '" is not allowed (no headers, env, tokens, or commands)')
    for key, value in server.items():
        if isinstance(value, dict):
            for nested in value:
                if nested.lower() in FORBIDDEN_SERVER_KEYS:
                    problems.append('nested server key "' + key + '.' + nested + '" is not allowed')
    return problems


def check_mcp_configs(parsed, errors):
    for name in MCP_CONFIG_PATHS:
        config = parsed.get(name)
        if config is None:
            errors.append(name + ': missing or unparseable MCP configuration')
            continue
        servers = config.get('mcpServers')
        if not isinstance(servers, dict) or not servers:
            errors.append(name + ': mcpServers must be a non-empty object')
            continue
        expected_url = MCP_URL_BY_PATH.get(name, CANONICAL_URL)
        for server_name, server in servers.items():
            for problem in server_problems(server, expected_url=expected_url):
                errors.append(name + ': ' + server_name + ' ' + problem)


def check_manifests(parsed, errors):
    for name in MANIFEST_PATHS:
        manifest = parsed.get(name)
        if manifest is None:
            errors.append(name + ': missing or unparseable plugin manifest')
            continue
        for key in ('name', 'version', 'description'):
            value = manifest.get(key)
            if not isinstance(value, str) or not value.strip():
                errors.append(name + ': needs a non-empty string "' + key + '"')
        servers = manifest.get('mcpServers')
        if isinstance(servers, dict):
            expected_url = CLAUDE_DIRECTORY_URL if name.startswith('packages/claude-directory/') else CANONICAL_URL
            for server_name, server in servers.items():
                for problem in server_problems(server, expected_url=expected_url):
                    errors.append(name + ': mcpServers.' + server_name + ' ' + problem)


def find_relative_references(name, text, data):
    """Yield relative paths referenced by a markdown file or JSON values."""
    refs = []
    if name.endswith(('.md', '.mdc')):
        body = re.sub(r'^```.*?^```', '', text, flags=re.DOTALL | re.MULTILINE)
        body = re.sub(r'`[^`\n]*`', '', body)
        for match in MARKDOWN_LINK.finditer(body):
            target = match.group(1)
            if not target or '://' in target or target.startswith(('mailto:', 'data:', '#', '${')):
                continue
            target = target.split('#', 1)[0]
            if target:
                refs.append(target)
    elif data is not None:
        def walk(value):
            if isinstance(value, dict):
                for child in value.values():
                    walk(child)
            elif isinstance(value, list):
                for child in value:
                    walk(child)
            elif isinstance(value, str):
                if '${' in value:
                    return
                if value.startswith(('./', '../')) or ('/' in value and ASSET_SUFFIX.match(value)):
                    refs.append(value)
        walk(data)
    return refs


MANIFEST_ROOT_FILES = set(MANIFEST_PATHS) | {
    '.claude-plugin/marketplace.json',
    '.cursor-plugin/marketplace.json',
    'mcp.json',
    '.mcp.json',
    '.cursor-mcp.json',
}


def reference_base(name, is_markdown):
    """Directory a relative reference resolves against.

    Manifests and MCP configs resolve asset paths against the plugin root.
    config/claude-directory/README.md is copied to the built package root, so
    its links resolve against packages/claude-directory. Everything else
    resolves against the file's own directory, which is correct both in the
    source tree and in the mirrored package tree.
    """
    if not is_markdown and (name in MANIFEST_ROOT_FILES
                            or name.startswith(('.claude-plugin/', '.cursor-plugin/'))):
        return ROOT
    if name == 'config/claude-directory/README.md':
        return ROOT / 'packages' / 'claude-directory'
    return (ROOT / name).parent


def check_links(files, parsed, errors):
    for name, text in files:
        is_markdown = name.endswith(('.md', '.mdc'))
        refs = find_relative_references(name, text, parsed.get(name))
        base = reference_base(name, is_markdown)
        for ref in refs:
            target = (base / ref).resolve()
            try:
                target.relative_to(ROOT)
            except ValueError:
                errors.append(name + ': relative path escapes the repository: ' + ref)
                continue
            if not target.exists():
                errors.append(name + ': relative path does not resolve: ' + ref)


def check_text_hygiene(files, errors):
    for name, text in files:
        if '\u2014' in text:
            line = text.count('\n', 0, text.index('\u2014')) + 1
            errors.append(name + ': em dash (U+2014) near line ' + str(line) + '; use plain punctuation')
        for ch in text:
            code = ord(ch)
            if any(lo <= code <= hi for lo, hi in INVISIBLE_RANGES) or code in INVISIBLE_SINGLES:
                errors.append(name + ': invisible or bidi character U+' + format(code, '04X'))
                break
        if name.endswith(('.md', '.mdc')) and '<!--' in text:
            errors.append(name + ': HTML comment in markdown')
        for pattern in INJECTION_PATTERNS:
            match = pattern.search(text)
            if match:
                errors.append(name + ': prompt-injection style instruction: "' + match.group(0) + '"')
        for banned in BANNED_SUBSTRINGS:
            if banned in text:
                errors.append(name + ': contains removed write-skill reference "' + banned + '"')


def check_no_write_override(files, errors):
    """The SDK runner is read-only with no override; the flag must not reappear."""
    flag = 'allow' + '-writes'
    camel = 'allow' + 'Writes'
    for name, text in files:
        if name == 'CHANGELOG.md':
            continue
        lowered = text.lower()
        if flag in lowered or camel in text or flag.replace('-', '_') in lowered:
            errors.append(name + ': references the removed SDK write-override flag')


def check_directory_policy(files, errors):
    """Enforce Claude Directory policy: no image/font refs, no promo copy, disclosure present."""
    file_map = dict(files)
    for readme_path in ('config/claude-directory/README.md', 'packages/claude-directory/README.md'):
        text = file_map.get(readme_path)
        if text is None:
            errors.append(readme_path + ': missing Claude Directory README')
        elif REQUIRED_DIRECTORY_HEADING not in text:
            errors.append(readme_path + ': missing required "' + REQUIRED_DIRECTORY_HEADING + '" section')
    for name, text in files:
        is_dir_doc = (
            name == 'config/claude-directory/README.md'
            or name == 'config/claude-directory/help.md'
            or (name.startswith('config/claude-directory/') and name.endswith('.md'))
            or (name.startswith('packages/claude-directory/') and name.endswith('.md'))
        )
        is_source_doc = (
            name == 'README.md'
            or (name.startswith(('skills/', 'agents/', 'commands/', 'context/')) and name.endswith('.md'))
        )
        if is_dir_doc or (is_source_doc and name != 'README.md'):
            match = IMAGE_FONT_REF.search(text)
            if match:
                line = text.count('\n', 0, match.start()) + 1
                errors.append(name + ': references image/font filename near line ' + str(line) + ' (' + match.group(0) + ')')
        if is_dir_doc or is_source_doc:
            lowered = text.lower()
            for phrase in BANNED_PROMO_PHRASES:
                if phrase in lowered:
                    line = lowered.count('\n', 0, lowered.index(phrase)) + 1
                    errors.append(name + ': contains promotional phrase "' + phrase + '" near line ' + str(line))


def main():
    files = tracked_files()
    errors = []
    parsed = check_json(files, errors)
    check_frontmatter(files, errors)
    check_mcp_configs(parsed, errors)
    check_manifests(parsed, errors)
    check_links(files, parsed, errors)
    check_text_hygiene(files, errors)
    check_no_write_override(files, errors)
    check_directory_policy(files, errors)
    if errors:
        print('Content validation failed with ' + str(len(errors)) + ' error(s):')
        for error in errors:
            print('  - ' + error)
        sys.exit(1)
    print('Content validation passed: frontmatter, JSON, MCP configs, manifests, text hygiene, relative links, and no write-override flag.')
    if not HAS_YAML:
        print('Note: PyYAML not installed; frontmatter checked with the fallback parser. CI installs PyYAML.')


if __name__ == '__main__':
    main()

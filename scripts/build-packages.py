#!/usr/bin/env python3
"""Build isolated Claude and OpenAI ZIPs from an explicit runtime allowlist."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import stat
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]

# OpenAI's current documented vendor extension; the portable 1.0.0 MCP
# schema does not yet accept server extensions. Keep the base independent.
DIRECTORY_MCP_URL = 'https://mcp.synterai.com/mcp/directory'
CLAUDE_DIRECTORY_MCP_URL = 'https://mcp.synterai.com/mcp/claude'
CLAUDE_DIRECTORY_VERSION = '2.5.0'
CLAUDE_DIRECTORY_DESCRIPTION = (
    'Draft Google Ads, Meta, LinkedIn and TikTok campaigns from Claude and launch them '
    'in Synter after review, plus free ad reports and wasted-spend audits across 30+ ad platforms.'
)
CLAUDE_DIRECTORY_WRITE_TOOLS = frozenset({
    'approve_campaign_plan',
    'create_ad_copy',
    'create_campaign_plan',
    'publish_plan_document',
    'update_pending_approval',
    'upsert_plan_entity',
})
CLAUDE_DIRECTORY_EXCLUDED_MUTATORS = frozenset({
    'add_keywords',
    'add_negative_keywords',
    'enable_campaign',
    'execute_campaign_plan',
    'pause_campaign',
    'update_campaign_budget',
})
DIRECTORY_DISPLAY_NAME = 'Synter Ads'

OPENAI_AUTH = {'type': 'oauth', 'client': {'mode': 'dcr'}}


def validate_openai_mcp(value):
    base = json.loads((ROOT / 'mcp.json').read_text())
    expected = json.loads(json.dumps(base))
    expected['mcpServers']['synter']['extensions'] = {'com.openai': {'auth': OPENAI_AUTH}}
    if value != expected:
        raise ValueError('OpenAI MCP configuration must match the portable base plus credential-free OAuth DCR')


def encoded(value):
    return (json.dumps(value, indent=2, ensure_ascii=False) + '\n').encode()


def collect(root, target):
    manifest = json.loads((root / '.claude-plugin/plugin.json').read_text())
    version = manifest['version']
    if not re.fullmatch(r'\d+\.\d+\.\d+(?:-[a-zA-Z0-9.-]+)?', version):
        raise ValueError('Invalid package version')
    files = {}
    def include(relative):
        source = root / relative
        relative_path = Path(relative)
        if any((root / part).is_symlink() for part in [relative_path, *relative_path.parents]) or not source.is_file():
            raise ValueError('Missing or unsafe package file: ' + relative)
        files[relative] = source.read_bytes()
    base_files = ['LICENSE', 'assets/logo.png', 'context/brand-and-safety.md']
    base_files.append('tools/claude-plugin-tools.json' if target == 'claude-directory' else 'tools/directory-tools.json')
    for relative in base_files:
        include(relative)
    skill_allow = None
    agent_allow = None
    command_allow = None
    if target == 'claude-directory':
        skill_allow = set(json.loads((root / 'config/claude-directory/skills-allowlist.json').read_text()))
        agent_allow = set(json.loads((root / 'config/claude-directory/agents-allowlist.json').read_text()))
        command_allow = set(json.loads((root / 'config/claude-directory/commands-allowlist.json').read_text()))
        if len(skill_allow) < 10 or len(agent_allow) < 1 or len(command_allow) < 1:
            raise ValueError('Claude directory allowlists are too small')
    for relative in ['skills'] + (['agents', 'commands', 'output-styles'] if target in ['claude', 'claude-directory'] else []):
        for source in sorted((root / relative).rglob('*')):
            if source.is_symlink():
                raise ValueError('Symlinks are not allowed in package sources')
            if source.is_file():
                if source.suffix != '.md':
                    raise ValueError('Unreviewed runtime asset: ' + str(source.relative_to(root)))
                rel = source.relative_to(root).as_posix()
                if skill_allow is not None and relative == 'skills':
                    skill_name = Path(rel).parts[1] if len(Path(rel).parts) > 1 else ''
                    if skill_name not in skill_allow:
                        continue
                if agent_allow is not None and relative == 'agents':
                    agent_name = Path(rel).stem
                    if agent_name not in agent_allow:
                        continue
                if command_allow is not None and relative == 'commands':
                    command_name = Path(rel).stem
                    if command_name not in command_allow:
                        continue
                # Directory package stays markdown-only and skips output-styles (binary-adjacent noise).
                if target == 'claude-directory' and relative == 'output-styles':
                    continue
                include(rel)
    if target == 'claude':
        include('.claude-plugin/plugin.json')
        include('.claude-plugin/icon.png')
        include('.mcp.json')
        include('scripts/session-context.sh')
    elif target == 'claude-directory':
        # Overlay Claude-directory-only write workflow skills and commands.
        for overlay_dir, prefix in [('config/claude-directory/skills', 'skills'), ('config/claude-directory/commands', 'commands')]:
            base_overlay = root / overlay_dir
            if base_overlay.exists():
                for source in sorted(base_overlay.rglob('*')):
                    if source.is_symlink():
                        raise ValueError('Symlinks are not allowed in package sources')
                    if source.is_file():
                        if source.suffix != '.md':
                            raise ValueError('Unreviewed runtime asset: ' + str(source.relative_to(root)))
                        rel_inside = source.relative_to(base_overlay).as_posix()
                        dest = f'{prefix}/{rel_inside}'
                        if dest in files:
                            raise ValueError('Claude directory overlay collides with shared file: ' + dest)
                        files[dest] = source.read_bytes()
        manifest.pop('hooks', None)
        # The Claude directory refused "Synter" on 2026-11-09 ("Name matches an
        # existing listing"), so the directory listing alone carries a distinct
        # display name. The plugin name (its Claude Code ID) stays "synter".
        manifest['displayName'] = DIRECTORY_DISPLAY_NAME
        manifest['version'] = CLAUDE_DIRECTORY_VERSION
        manifest['description'] = CLAUDE_DIRECTORY_DESCRIPTION
        # Keep only reviewed identity + privacy for directory scanners.
        privacy = manifest.get('privacyPolicyUrl') or 'https://synterai.com/privacy'
        manifest['privacyPolicyUrl'] = privacy
        files['.claude-plugin/plugin.json'] = encoded(manifest)
        directory_mcp = json.loads((root / '.mcp.json').read_text())
        directory_mcp['mcpServers']['synter']['url'] = CLAUDE_DIRECTORY_MCP_URL
        directory_mcp['mcpServers']['synter']['description'] = (
            'Synter campaign-drafting and analytics MCP profile for Claude Directory '
            '(120 read tools plus 6 approval-gated planning, draft-copy, and approval tools). '
            'Sign in through the browser OAuth prompt; live launches happen in Synter after review. '
            'Never paste credentials into chat.'
        )
        files['.mcp.json'] = encoded(directory_mcp)
        for source, destination in [('README.md', 'README.md'), ('help.md', 'skills/help/SKILL.md')]:
            path = root / 'config/claude-directory' / source
            relative_path = path.relative_to(root)
            if any((root / part).is_symlink() for part in [relative_path, *relative_path.parents]) or not path.is_file():
                raise ValueError('Missing or unsafe directory documentation')
            files[destination] = path.read_bytes()
        validate_claude_directory(files)
    elif target in ['openai', 'openai-new-draft']:
        mcp = json.loads((root / 'mcp.json').read_text())
        mcp['mcpServers']['synter']['extensions'] = {'com.openai': {'auth': OPENAI_AUTH}}
        validate_openai_mcp(mcp)
        files['mcp.json'] = encoded(mcp)
        portable = json.loads((root / 'plugin.json').read_text())
        submission = json.loads((root / 'config/openai-submission.json').read_text())
        if not re.fullmatch(r'app-[a-z0-9]+', submission['packageName']):
            raise ValueError('Expected existing OpenAI package identity')
        if target == 'openai':
            portable['name'] = submission['packageName']
        listing = portable['extensions']['com.openai']['interface']
        if target == 'openai':
            listing['displayName'] = submission['displayName']
        listing['developerName'] = submission['developerName']
        files['plugin.json'] = encoded(portable)
    else:
        raise ValueError('Unknown build target')
    return version, files


def validate_claude_directory(files):
    """Reject local execution capabilities in the directory-specific payload."""
    exact = {'.claude-plugin/plugin.json', '.mcp.json', 'LICENSE', 'README.md',
             'assets/logo.png', 'tools/claude-plugin-tools.json', 'context/brand-and-safety.md'}
    if '.claude-plugin/icon.png' in files:
        raise ValueError('Directory package must preserve live image set (assets/logo.png only, no .claude-plugin/icon.png)')
    if 'assets/logo.png' not in files or not files['assets/logo.png'].startswith(b'\x89PNG\r\n\x1a\n'):
        raise ValueError('Directory package must include a valid PNG at assets/logo.png')
    for name, content in files.items():
        if name not in exact and not re.fullmatch(r'skills/[a-z0-9][a-z0-9_-]*/SKILL\.md|(?:agents|commands|output-styles)/[a-z0-9][a-z0-9_-]*\.md', name):
            raise ValueError('Unapproved directory file: ' + name)
        if content.startswith(b'version https://git-lfs.github.com/spec/'):
            raise ValueError('Git LFS pointers are not package contents')
        if name.endswith('.md'):
            text = content.decode()
            if re.search(r'!`|```(?:bash|sh|shell|python|javascript|js)\b|\b(?:Bash|Shell)\s*\(|(?:^|\n|`)\s*(?:bash|sh|zsh|python\d*|node|npx|curl|wget|chmod)\b|(?:allowed-tools|tools):[^\n]*(?:Bash|Shell|Terminal)', text):
                raise ValueError('Local execution instruction in ' + name)
            if name.startswith(('skills/', 'commands/', 'agents/')):
                for mutator in sorted(CLAUDE_DIRECTORY_EXCLUDED_MUTATORS):
                    if re.search(r'\b' + re.escape(mutator) + r'\b', text):
                        raise ValueError(f'Excluded mutator {mutator} referenced in {name}')
    manifest = json.loads(files['.claude-plugin/plugin.json'])
    if 'hooks' in manifest:
        raise ValueError('Directory manifest must not declare hooks')
    if manifest.get('version') != CLAUDE_DIRECTORY_VERSION:
        raise ValueError(f'Directory manifest version must be {CLAUDE_DIRECTORY_VERSION}')
    if manifest.get('description') != CLAUDE_DIRECTORY_DESCRIPTION:
        raise ValueError('Directory manifest description mismatch')
    if manifest.get('privacyPolicyUrl') != 'https://synterai.com/privacy':
        raise ValueError('Directory manifest must declare Synter privacyPolicyUrl')
    if set(manifest) - {'$schema', 'name', 'displayName', 'description', 'version', 'license',
                        'author', 'homepage', 'repository', 'keywords', 'privacyPolicyUrl'}:
        raise ValueError('Unreviewed directory manifest capability')
    servers = json.loads(files['.mcp.json']).get('mcpServers', {})
    if (set(servers) != {'synter'} or set(servers['synter']) != {'type', 'url', 'description'}
            or servers['synter']['type'] != 'http'
            or servers['synter']['url'] != CLAUDE_DIRECTORY_MCP_URL
            or not isinstance(servers['synter']['description'], str)):
        raise ValueError('Directory supports only the declared remote /mcp/claude HTTPS MCP server')
    catalog = json.loads(files['tools/claude-plugin-tools.json'])
    tools = catalog.get('tools', [])
    tool_names = [t.get('name') for t in tools]
    write_names = {t.get('name') for t in tools if t.get('classification') == 'write'}
    read_names = {t.get('name') for t in tools if t.get('classification') == 'read'}
    if (catalog.get('endpoint') != CLAUDE_DIRECTORY_MCP_URL
            or len(tools) != 126 or len(set(tool_names)) != 126
            or len(read_names) != 120 or write_names != CLAUDE_DIRECTORY_WRITE_TOOLS
            or (set(tool_names) & CLAUDE_DIRECTORY_EXCLUDED_MUTATORS)):
        raise ValueError('tools/claude-plugin-tools.json must contain exact 126 /mcp/claude tools (120 read + 6 write)')
    readme = files['README.md'].decode()
    if len(readme.split()) < 40:
        raise ValueError('Directory README must explain the product')
    if '## What this plugin can change' not in readme:
        raise ValueError('Directory README must include "What this plugin can change" section')
    if '## Promotion and attribution' not in readme:
        raise ValueError('Directory README must include a "## Promotion and attribution" section')
    if re.search(r'\bfree,\s*read-only\b|\bstrictly read-only\b|\bnever changes\b|\bdoes not create,\s*activate', readme, re.I):
        raise ValueError('Directory README must not claim the /mcp/claude package is read-only or never changes anything')
    asset_ref = re.compile(r'\.(?:png|jpe?g|svg|gif|webp|woff2?|ttf)\b', re.IGNORECASE)
    banned_promos = (
        'full synter' + ' product',
        'full synter' + ' mcp',
        'synterai.com/' + 'pricing',
        'live ' + 'upgrade path',
    )
    for name, content in files.items():
        if name.endswith('.md'):
            text = content.decode()
            if asset_ref.search(text):
                raise ValueError('Image or font filename referenced in ' + name)
            lowered = text.lower()
            for banned_promo in banned_promos:
                if banned_promo in lowered:
                    raise ValueError('Promotional phrase found in ' + name)


def sync_claude_directory(root=ROOT, check=True):
    """Materialize or verify the committed source folder without touching other packages."""
    _, files = collect(root, 'claude-directory')
    destination = root / 'packages/claude-directory'
    if destination.is_symlink() or (root / 'packages').is_symlink():
        raise ValueError('Directory destination must be a regular folder')
    existing = {}
    if destination.exists():
        for path in destination.rglob('*'):
            if path.is_symlink():
                raise ValueError('Directory package cannot contain symlinks')
            if path.is_file():
                if path.stat().st_mode & 0o111:
                    raise ValueError('Directory package cannot contain executable files')
                existing[path.relative_to(destination).as_posix()] = path.read_bytes()
    if check:
        if existing != files:
            raise ValueError('Stale directory source; run build-packages.py --write-claude-directory')
    else:
        # Never silently delete unexpected files from a checked-in source folder.
        if set(existing) - set(files):
            raise ValueError('Unexpected files in directory source; inspect before regenerating')
        for name, content in files.items():
            path = destination / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
            path.chmod(0o644)
    return files


def verify_archive(path, expected, target):
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)) or set(names) != set(expected):
            raise ValueError('Archive inventory mismatch')
        for name in names:
            if name.startswith('/') or '..' in Path(name).parts:
                raise ValueError('Unsafe archive path')
            if archive.read(name) != expected[name]:
                raise ValueError('Archive content mismatch: ' + name)
        if target in ['openai', 'openai-new-draft']:
            validate_openai_mcp(json.loads(archive.read('mcp.json')))
            manifest = json.loads(archive.read('plugin.json'))
            extension = manifest['extensions']['com.openai']
            if extension.get('hooks') or extension.get('apps') or any(n.startswith(('.claude-plugin/', 'hooks/', 'scripts/')) for n in names):
                raise ValueError('OpenAI public package must not contain lifecycle hooks')
        if target == 'claude-directory':
            validate_claude_directory({name: archive.read(name) for name in names})
            if any((info.external_attr >> 16) & 0o111 for info in archive.infolist()):
                raise ValueError('Directory archive contains executable files')
        if archive.testzip() is not None:
            raise ValueError('Archive CRC mismatch')


def build(root=ROOT, include_new_draft=False):
    sync_claude_directory(root)
    subprocess.run(['node', str(root / 'scripts/validate-manifests.js')], cwd=root, check=True)
    subprocess.run(['node', str(root / 'scripts/check-directory-tools.js')], cwd=root, check=True)
    output = root / 'dist'
    output.mkdir(exist_ok=True)
    source_sha = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=root, text=True).strip()
    dirty = bool(subprocess.check_output(['git', 'status', '--porcelain'], cwd=root, text=True).strip())
    results = []
    for target in ['claude', 'claude-directory', 'openai'] + (['openai-new-draft'] if include_new_draft else []):
        version, files = collect(root, target)
        filename = f'synter-{target}-plugin-{version}.zip'
        archive_path = output / filename
        with zipfile.ZipFile(archive_path, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
            for name, content in sorted(files.items()):
                info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = ((stat.S_IFREG | (0o755 if name.endswith('.sh') else 0o644)) << 16)
                archive.writestr(info, content)
        verify_archive(archive_path, files, target)
        digest = hashlib.sha256(archive_path.read_bytes()).hexdigest()
        (output / (filename + '.sha256')).write_text(f'{digest}  {filename}\n')
        results.append({'target': target, 'path': str(archive_path), 'version': version, 'sha256': digest,
                        'sourceCommit': source_sha, 'workingTreeModified': dirty, 'files': len(files),
                        'skills': sum(name.endswith('/SKILL.md') for name in files)})
    (output / 'package-manifest.json').write_bytes(encoded(results))
    return results

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--include-new-draft', action='store_true', help='Also prepare a canonical synter OpenAI archive; does not register or upload a plugin')
    parser.add_argument('--write-claude-directory', action='store_true', help='Regenerate the checked-in hook-free directory source folder')
    parser.add_argument('--check-claude-directory', action='store_true', help='Verify the checked-in directory source without rebuilding archives')
    args = parser.parse_args()
    if args.write_claude_directory or args.check_claude_directory:
        files = sync_claude_directory(check=not args.write_claude_directory)
        print(f'Verified directory source: {len(files)} files')
    else:
        print(json.dumps(build(include_new_draft=args.include_new_draft), indent=2))

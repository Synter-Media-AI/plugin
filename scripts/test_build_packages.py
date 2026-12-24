import importlib.util
import copy
import json
from pathlib import Path
import tempfile
import unittest
import zipfile
import hashlib
import shutil
import posixpath
import re

SPEC = importlib.util.spec_from_file_location('build_packages', Path(__file__).with_name('build-packages.py'))
mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)

class PackageTests(unittest.TestCase):
    def test_all_packages_follow_rsa_and_bidding_guidance(self):
        for target in ['claude', 'claude-directory', 'openai', 'openai-new-draft']:
            files = mod.collect(mod.ROOT, target)[1]
            for name in ['agents/media-buyer.md', 'agents/creative-director.md',
                         'skills/ad-copy-generation/SKILL.md', 'skills/campaign-preflight/SKILL.md']:
                if name not in files:
                    continue  # OpenAI packages do not include Claude agents.
                text = files[name].decode()
                self.assertIn('Ad Strength is not a launch gate', text)
                self.assertNotRegex(text, r'11\+ headlines|15/4 recommended|11 headlines and 4 descriptions minimum|gets? throttled')
                self.assertEqual(files[name], (mod.ROOT / name).read_bytes())
            if 'skills/campaign-preflight/SKILL.md' in files:
                preflight = files['skills/campaign-preflight/SKILL.md'].decode()
                self.assertIn('MAXIMIZE_CONVERSIONS', preflight)
                self.assertNotIn('Start on a click or traffic goal', preflight)

    def test_directory_source_is_reproducible_and_has_only_static_runtime(self):
        files = mod.sync_claude_directory()
        self.assertEqual(files, mod.collect(mod.ROOT, 'claude-directory')[1])
        self.assertEqual(sum(name.endswith('/SKILL.md') for name in files), 211)
        self.assertEqual(sum(name.startswith('commands/') for name in files), 17)
        self.assertEqual(sum(name.startswith('agents/') for name in files), 8)
        self.assertNotIn('tools/directory-tools.json', files)
        catalog = json.loads(files['tools/claude-plugin-tools.json'])
        self.assertEqual(catalog['endpoint'], 'https://mcp.synterai.com/mcp/claude')
        self.assertEqual(catalog['counts'], {'total': 126, 'read': 120, 'write': 6})
        self.assertEqual(len(catalog['tools']), 126)
        manifest = json.loads(files['.claude-plugin/plugin.json'])
        self.assertNotIn('hooks', manifest)
        self.assertEqual(manifest['version'], '2.5.0')
        self.assertEqual(manifest['description'], mod.CLAUDE_DIRECTORY_DESCRIPTION)
        self.assertEqual(manifest['privacyPolicyUrl'], 'https://synterai.com/privacy')
        self.assertEqual(json.loads(files['.mcp.json'])['mcpServers']['synter']['url'], 'https://mcp.synterai.com/mcp/claude')
        self.assertEqual(files['assets/logo.png'], (mod.ROOT / 'assets/logo.png').read_bytes())
        self.assertTrue(files['assets/logo.png'].startswith(b'\x89PNG\r\n\x1a\n'))
        self.assertNotIn('.claude-plugin/icon.png', files)
        self.assertNotIn(b'SessionStart shell hook', files['skills/help/SKILL.md'])
        readme = files['README.md'].decode()
        self.assertIn('## What this plugin can change', readme)
        self.assertIn('## Promotion and attribution', readme)
        self.assertNotRegex(readme, r'\bfree,\s*read-only\b|\bstrictly read-only\b|\bnever changes\b')
        for name in ('approvals', 'draft-campaign', 'fix-wasted-spend', 'launch-campaign', 'scale-winner'):
            self.assertIn(f'skills/{name}/SKILL.md', files)
            self.assertIn(f'commands/{name}.md', files)
        for name in files:
            self.assertFalse((mod.ROOT / 'packages/claude-directory' / name).stat().st_mode & 0o111)
        claude_files = mod.collect(mod.ROOT, 'claude')[1]
        self.assertIn('hooks', json.loads(claude_files['.claude-plugin/plugin.json']))
        self.assertEqual(json.loads(claude_files['.claude-plugin/plugin.json'])['version'], '2.4.1')
        self.assertEqual(json.loads(claude_files['.mcp.json'])['mcpServers']['synter']['url'], 'https://mcp.synterai.com/mcp/directory')
        self.assertNotIn('skills/draft-campaign/SKILL.md', claude_files)
        self.assertNotIn('commands/draft-campaign.md', claude_files)

    def test_directory_rejects_local_execution_and_unknown_files(self):
        _, files = mod.collect(mod.ROOT, 'claude-directory')
        for name, value in [('scripts/run.sh', b'echo test'), ('.env', b'fake'),
                            ('.claude-plugin/icon.png', b'\x89PNG\r\n\x1a\n'),
                            ('assets/logo.png', b'not-a-png'),
                            ('skills/help/.hidden.md', b'hidden'),
                            ('skills/help/SKILL.md', b'!`echo test`'),
                            ('skills/help/SKILL.md', b'Run `curl https://example.com`'),
                            ('skills/help/SKILL.md', b'---\nallowed-tools: Bash\n---'),
                            ('skills/help/SKILL.md', b'Call execute_campaign_plan now'),
                            ('commands/draft-campaign.md', b'Call pause_campaign now'),
                            ('skills/help/SKILL.md', b'Uses icon.png badge'),
                            ('skills/help/SKILL.md', b'See the Full Synter Product for more'),
                            ('skills/help/SKILL.md', b'Requires full Synter MCP for writes'),
                            ('skills/help/SKILL.md', b'See https://synterai.com/pricing'),
                            ('README.md', b'This listing is strictly read-only.\n' * 10),
                            ('README.md', files['README.md'] + b'\nSee assets/logo.png\n'),
                            ('README.md', files['README.md'] + b'\nUses font.woff2\n'),
                            ('README.md', files['README.md'].replace(b'## What this plugin can change', b'## Scope')),
                            ('README.md', files['README.md'].replace(b'## Promotion and attribution', b'## Notes'))]:
            with self.subTest(name=name, value=value), self.assertRaises(ValueError):
                mod.validate_claude_directory({**files, name: value})
        without_logo = dict(files)
        without_logo.pop('assets/logo.png')
        with self.assertRaises(ValueError):
            mod.validate_claude_directory(without_logo)
        changed = dict(files)
        manifest = json.loads(files['.claude-plugin/plugin.json'])
        manifest['hooks'] = {}
        changed['.claude-plugin/plugin.json'] = mod.encoded(manifest)
        with self.assertRaises(ValueError):
            mod.validate_claude_directory(changed)
        for server in [{'command': 'node'}, {'type': 'http', 'url': 'https://other.example', 'description': 'test'},
                       {'type': 'http', 'url': 'https://mcp.synterai.com', 'description': 'test', 'headers': {'x-key': 'fake'}}]:
            with self.subTest(server=server), self.assertRaises(ValueError):
                mod.validate_claude_directory({**files, '.mcp.json': mod.encoded({'mcpServers': {'synter': server}})})

    def test_directory_relative_documentation_references_resolve_inside_folder(self):
        _, files = mod.collect(mod.ROOT, 'claude-directory')
        for name, content in files.items():
            if not name.endswith('.md'):
                continue
            text = content.decode()
            refs = re.findall(r'\]\(([^)#]+)(?:#[^)]*)?\)', text)
            refs += re.findall(r'`(\.\./[^`]+)`', text)
            for reference in refs:
                if reference.startswith(('https://', 'http://')):
                    continue
                target = posixpath.normpath(posixpath.join(posixpath.dirname(name), reference))
                self.assertIn(target, files, (name, reference))
            for reference in re.findall(r'\$\{CLAUDE_PLUGIN_ROOT\}/([^`]+)', text):
                self.assertIn(reference, files, (name, reference))

    def test_directory_generated_source_detects_drift_and_symlinks(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ['.claude-plugin', 'config', 'context', 'assets', 'tools', 'skills', 'agents', 'commands', 'output-styles']:
                shutil.copytree(mod.ROOT / name, root / name)
            for name in ['LICENSE', '.mcp.json']:
                shutil.copyfile(mod.ROOT / name, root / name)
            mod.sync_claude_directory(root, check=False)
            mod.sync_claude_directory(root)
            readme = root / 'packages/claude-directory/README.md'
            readme.write_text('Changed')
            with self.assertRaises(ValueError):
                mod.sync_claude_directory(root)
            mod.sync_claude_directory(root, check=False)
            readme.unlink()
            readme.symlink_to(root / 'LICENSE')
            with self.assertRaises(ValueError):
                mod.sync_claude_directory(root)

    def test_archives_match_reviewed_rsa_correction_bytes(self):
        expected = {
            'claude': 'eab9c96a1f32b0c2cd895f9f83a799b4cfe999e4dc3df8bf25f57c90ca82a6c2',
            'claude-directory': 'd767af1e26e81d31984e606e9e7d1479a83bc23276ac89f09c92632cd5b5ea67',
            'openai': '3aa0a716d136945854d781e547b5f97dde1c79b3820b353ce0d4cf66fd8f491c',
            'openai-new-draft': '487c77d841436f75fcd57abb514874efc78f686e11296ed73b8f8ae2e8be23f0',
        }
        # Snapshot after v2.5.0 Claude Directory write-capable upgrade rebased on v2.4.1:
        # claude, openai, and openai-new-draft remain byte-for-byte identical read-only v2.4.1
        # on /mcp/directory (120 read-only tools, 206 skills, 12 commands, 8 agents).
        # claude-directory targets /mcp/claude (126 tools: 120 read + 6 approval-gated write,
        # 211 skills, 17 commands, 8 agents, assets/logo.png only, all 3 directory-policy guards).
        # Update deliberately when reviewed package contents change.
        for target, digest in expected.items():
            _, files = mod.collect(mod.ROOT, target)
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / 'test.zip'
                with zipfile.ZipFile(path, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
                    for name, content in sorted(files.items()):
                        info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
                        info.compress_type = zipfile.ZIP_DEFLATED
                        info.external_attr = ((0o100000 | (0o755 if name.endswith('.sh') else 0o644)) << 16)
                        archive.writestr(info, content)
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest)

    def test_openai_existing_identity_and_no_hooks(self):
        version, files = mod.collect(mod.ROOT, 'openai')
        manifest = json.loads(files['plugin.json'])
        self.assertEqual(manifest['name'], 'app-6a90dc5bbc3c819199b4f1e44028fcbf')
        self.assertEqual(manifest['version'], version)
        self.assertEqual(manifest['extensions']['com.openai']['interface']['developerName'], 'JOEL SAMUEL HORWITZ')
        self.assertFalse(any(name.startswith(('scripts/', '.claude-plugin/', '.git/', 'hooks/')) for name in files))
        self.assertNotIn('.env', files)
        self.assertEqual(files['assets/logo.png'], (mod.ROOT / 'assets/logo.png').read_bytes())
        self.assertEqual(len([n for n in files if n.endswith('/SKILL.md')]), 206)

    def test_claude_identity_and_executable_present(self):
        _, files = mod.collect(mod.ROOT, 'claude')
        self.assertEqual(json.loads(files['.claude-plugin/plugin.json'])['name'], 'synter')
        self.assertEqual(files['.claude-plugin/icon.png'], (mod.ROOT / '.claude-plugin/icon.png').read_bytes())
        self.assertEqual(sum(name.startswith('commands/') for name in files), 12)
        self.assertEqual(sum(name.startswith('agents/') for name in files), 8)
        self.assertIn('scripts/session-context.sh', files)
        self.assertNotIn('plugin.json', files)
        self.assertNotIn('mcp.json', files)

    def test_openai_auth_and_optional_new_draft(self):
        _, files = mod.collect(mod.ROOT, 'openai-new-draft')
        manifest = json.loads(files['plugin.json'])
        self.assertEqual(manifest['name'], 'synter')
        self.assertEqual(manifest['extensions']['com.openai']['interface']['developerName'], 'JOEL SAMUEL HORWITZ')
        mcp = json.loads(files['mcp.json'])
        self.assertEqual(mcp['mcpServers']['synter']['extensions']['com.openai']['auth'], {'type': 'oauth', 'client': {'mode': 'dcr'}})
        mod.validate_openai_mcp(mcp)
        for key, value in [('clientSecret', 'not-a-real-secret'), ('type', 'none'), ('client', {'mode': 'provided', 'clientId': 'wrong'})]:
            changed = copy.deepcopy(mcp)
            changed['mcpServers']['synter']['extensions']['com.openai']['auth'][key] = value
            with self.assertRaises(ValueError):
                mod.validate_openai_mcp(changed)
        self.assertNotIn('extensions', json.loads((mod.ROOT / 'mcp.json').read_text())['mcpServers']['synter'])

    def test_archive_readback_rejects_missing_or_corrupted_content(self):
        for files in ({'plugin.json': b'changed'}, {}):
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / 'test.zip'
                with zipfile.ZipFile(path, 'w') as archive:
                    for name, content in files.items():
                        archive.writestr(name, content)
                with self.assertRaises(ValueError):
                    mod.verify_archive(path, {'plugin.json': b'expected'}, 'claude')

if __name__ == '__main__':
    unittest.main()

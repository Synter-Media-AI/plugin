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
        self.assertEqual(sum(name.endswith('/SKILL.md') for name in files), 206)
        self.assertEqual(sum(name.startswith('commands/') for name in files), 12)
        self.assertEqual(sum(name.startswith('agents/') for name in files), 8)
        self.assertEqual(len(json.loads(files['tools/directory-tools.json'])), 120)
        self.assertNotIn('hooks', json.loads(files['.claude-plugin/plugin.json']))
        self.assertEqual(json.loads(files['.claude-plugin/plugin.json'])['privacyPolicyUrl'], 'https://synterai.com/privacy')
        self.assertEqual(json.loads(files['.mcp.json'])['mcpServers']['synter']['url'], 'https://mcp.synterai.com/mcp/directory')
        self.assertEqual(files['assets/logo.png'], (mod.ROOT / 'assets/logo.png').read_bytes())
        self.assertTrue(files['assets/logo.png'].startswith(b'\x89PNG\r\n\x1a\n'))
        self.assertNotIn('.claude-plugin/icon.png', files)
        self.assertNotIn(b'SessionStart shell hook', files['skills/help/SKILL.md'])
        for name in files:
            self.assertFalse((mod.ROOT / 'packages/claude-directory' / name).stat().st_mode & 0o111)
        self.assertIn('hooks', json.loads(mod.collect(mod.ROOT, 'claude')[1]['.claude-plugin/plugin.json']))

    def test_directory_rejects_local_execution_and_unknown_files(self):
        _, files = mod.collect(mod.ROOT, 'claude-directory')
        for name, value in [('scripts/run.sh', b'echo test'), ('.env', b'fake'),
                            ('.claude-plugin/icon.png', b'\x89PNG\r\n\x1a\n'),
                            ('assets/logo.png', b'not-a-png'),
                            ('skills/help/.hidden.md', b'hidden'),
                            ('skills/help/SKILL.md', b'!`echo test`'),
                            ('skills/help/SKILL.md', b'Run `curl https://example.com`'),
                            ('skills/help/SKILL.md', b'---\nallowed-tools: Bash\n---'),
                            ('skills/help/SKILL.md', b'Uses icon.png badge'),
                            ('skills/help/SKILL.md', b'See the Full Synter Product for more'),
                            ('skills/help/SKILL.md', b'Requires full Synter MCP for writes'),
                            ('skills/help/SKILL.md', b'See https://synterai.com/pricing'),
                            ('README.md', files['README.md'] + b'\nSee assets/logo.png\n'),
                            ('README.md', files['README.md'] + b'\nUses font.woff2\n'),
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
            'claude': '6a65885b39cc8cf864447bfe8e77cd27460b28b0de185501a48a4596da33f84d',
            'claude-directory': '46a828d67697a61c24e38820396222c280ae2c2de3b2d54c41e602ad052efd0a',
            'openai': '3f5961c70d4bcdf13215b9489ad95553cec6e2ee5196a99c9ec8072ef08e0d66',
            'openai-new-draft': '2342664652185e157ac79b52c1a4cff51829e66e3eb2d094a20eab8bd31a2752',
        }
        # Snapshot after v2.4.4 OpenAI existing-app MCP URL override (https://mcp.synterai.com)
        # matching the live ChatGPT v1.0.1 submission. Root mcp.json stays on /mcp/directory.
        # 206 skills, 12 instant commands, 8 specialist agents, live v1.3.3 assets/logo.png
        # only in packages/claude-directory/ (no .claude-plugin/icon.png), no promo copy
        # or image/font filename references in markdown, and Promotion and attribution disclosure.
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
        self.assertEqual(manifest['extensions']['com.openai']['interface']['developerName'], 'Synter')
        self.assertEqual(manifest['extensions']['com.openai']['interface']['category'], 'Business & Operations')
        self.assertEqual(manifest['extensions']['com.openai']['interface']['supportURL'], 'https://synterai.com/support')
        mcp = json.loads(files['mcp.json'])
        self.assertEqual(mcp['mcpServers']['synter']['url'], mod.OPENAI_MCP_URL)
        self.assertEqual(mcp['mcpServers']['synter']['extensions']['com.openai']['auth'], mod.OPENAI_AUTH)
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

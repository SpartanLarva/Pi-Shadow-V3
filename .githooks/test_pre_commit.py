"""Focused synthetic tests for .githooks/pre-commit (REPO-CHECK-001).

Run:  python3 .githooks/test_pre_commit.py     (or: python3 -m pytest -q .githooks/test_pre_commit.py)
Every test builds its own temporary Git repository; the project repository, its history and evidence are never read.
Credential-looking fixtures are assembled at run time from fragments so this file contains no matching literal.
"""
import ast
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HOOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pre-commit')
HOOKS_DIR = os.path.dirname(HOOK)

BODY36 = 'A1b2C3d4E5f6G7h8I9j0K1l2M3n4O5p6Q7r8'            # 36 mixed characters
SECRETS = {
    'SEC001': '-----BEGIN ' + 'RSA PRIVATE ' + 'KEY-----',
    'SEC002': 'gh' + 'p_' + BODY36,
    'SEC003': 'AK' + 'IA' + '7Q2M9ZB4K1LT6WXD',
    'SEC004': 'xo' + 'xb-' + '1234567890-0987654321-' + 'aBcDeFgHiJkLmNoPqRsTuVwX',
    'SEC005': 'api_' + 'key = "' + 'Zk3Q9xT7mB2vL8pR4wN6' + '"',
}
NEGATIVES = [
    'ghp_' + 'x' * 36, 'gh' + 'p_' + 'YOUR_GITHUB_TOKEN_GOES_HERE_0123456',
    'AKIA' + 'IOSFODNN7' + 'EXAMPLE', 'xoxb-' + 'your-slack-bot-token-goes-here',
    '-----BEGIN ' + 'PUBLIC KEY-----', '-----BEGIN ' + 'CERTIFICATE-----',
    'password = "<redacted>"', 'password = "changeme-please-now"', 'api_key = "${API_KEY_FROM_ENV}"',
    'api_key = os.environ["API_KEY"]', 'password = getpass.getpass()', 'client_secret: "xxxxxxxxxxxxxxxxxxxx"',
    'access_token = ""', 'password_hash = "' + 'Zk3Q9xT7mB2vL8pR4wN6' + '"', 'the password must be rotated regularly',
    'access_token: YOUR_ACCESS_TOKEN_HERE', 'api_key = "..."',
]


def clean_env(extra=None):
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    env.update({'GIT_CONFIG_NOSYSTEM': '1', 'GIT_AUTHOR_NAME': 't', 'GIT_AUTHOR_EMAIL': 't@example.invalid',
                'GIT_COMMITTER_NAME': 't', 'GIT_COMMITTER_EMAIL': 't@example.invalid', 'LC_ALL': 'C.UTF-8'})
    env.update(extra or {})
    return env


class Fixture(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(prefix='hooktest-')
        self.addCleanup(shutil.rmtree, self.d, True)
        self.git('init', '-q')
        self.git('config', 'core.hooksPath', HOOKS_DIR)

    def git(self, *a, **kw):
        return subprocess.run(['git'] + list(a), cwd=self.d, env=clean_env(kw.get('env')), capture_output=True, text=True)

    def write(self, rel, text):
        p = os.path.join(self.d, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(text)

    def stage(self, rel, text):
        self.write(rel, text)
        self.assertEqual(self.git('add', '--', rel).returncode, 0)

    def hook(self, env=None, cwd=None, python=None):
        return subprocess.run([python or sys.executable, HOOK], cwd=cwd or self.d, env=clean_env(env),
                              capture_output=True, text=True)

    def out(self, r):
        return r.stdout + r.stderr


class LinkTests(Fixture):
    def test_valid_target_passes_AC02(self):
        self.stage('a.md', 'x\n')
        self.git('commit', '-q', '--no-verify', '-m', 'base')
        self.stage('docs/b.md', '[a](../a.md) and [a2](../a.md#sec "title") and [d](../docs)\n')
        self.assertEqual(self.hook().returncode, 0)

    def test_missing_target_fails_path_only_AC03(self):
        self.stage('docs/b.md', 'intro\n[x](nope/gone.md)\n')
        r = self.hook()
        self.assertEqual(r.returncode, 1)
        self.assertIn('LINK001 docs/b.md:2', r.stderr)
        self.assertNotIn('target=', r.stderr)
        self.assertNotIn('nope/gone.md', r.stderr)
        self.assertNotIn('intro', self.out(r))

    def test_target_deleted_in_same_staged_change_fails_AC03(self):
        self.stage('t.md', 't\n')
        self.stage('src.md', '[t](t.md)\n')
        self.git('commit', '-q', '--no-verify', '-m', 'base')
        self.git('rm', '-q', 't.md')
        self.write('src.md', '[t](t.md) edited\n')
        self.git('add', 'src.md')
        r = self.hook()
        self.assertEqual(r.returncode, 1)
        self.assertIn('LINK001 src.md:1', r.stderr)
        self.assertNotIn('target=', r.stderr)

    def test_target_added_in_same_commit_passes_AC04(self):
        self.stage('new/target.md', 't\n')
        self.stage('new/index.md', '[t](target.md)\n')
        self.assertEqual(self.hook().returncode, 0)

    def test_external_and_special_links_ignored_no_network_AC05(self):
        marker = os.path.join(self.d, '..', os.path.basename(self.d) + '.net')
        site = tempfile.mkdtemp(prefix='nonet-')
        self.addCleanup(shutil.rmtree, site, True)
        with open(os.path.join(site, 'sitecustomize.py'), 'w') as f:
            f.write('import socket\n'
                    'def _b(*a, **k):\n'
                    '    open(%r, "w").write("x"); raise OSError("network blocked")\n'
                    'socket.socket.connect = _b; socket.create_connection = _b; socket.getaddrinfo = _b\n' % marker)
        self.addCleanup(lambda: os.path.exists(marker) and os.remove(marker))
        self.stage('e.md', '[w](https://example.invalid/x.md) [m](mailto:a@example.invalid) [p](//example.invalid/p) '
                           '[f](file:///nowhere) [h](#top) [r](/rooted/path.md)\n[ref]: http://example.invalid/r\n')
        r = self.hook(env={'PYTHONPATH': site})
        self.assertEqual(r.returncode, 0, self.out(r))
        self.assertFalse(os.path.exists(marker))

    def test_code_fences_and_spans_skipped(self):
        self.stage('c.md', '```\n[x](missing1.md)\n```\n`[y](missing2.md)`\n~~~\n[z](missing3.md)\n~~~\n')
        self.assertEqual(self.hook().returncode, 0)

    def test_reference_definition_and_outside_repo(self):
        self.stage('r.md', '[a][1]\n\n[1]: absent.md\n[o](../../outside.md)\n')
        r = self.hook()
        self.assertEqual(r.returncode, 1)
        self.assertIn('LINK001 r.md:3', r.stderr)
        self.assertNotIn('target=', r.stderr)
        self.assertIn('LINK002 r.md:4', r.stderr)

    def test_spaces_and_non_ascii_paths_AC10(self):
        self.stage('док/цел файл.md', 'x\n')
        self.stage('док/писмо номер 1.md', '[a](<цел файл.md>) [b](%D1%86%D0%B5%D0%BB%20%D1%84%D0%B0%D0%B9%D0%BB.md)\n')
        self.assertEqual(self.hook().returncode, 0)
        self.stage('док/писмо номер 1.md', '[a](<липсва файл.md>)\n')
        r = self.hook()
        self.assertEqual(r.returncode, 1)
        self.assertIn('LINK001 док/писмо номер 1.md:1', r.stderr)
        self.assertNotIn('target=', r.stderr)
        self.assertNotIn('липсва файл.md', r.stderr)


class StagedOnlyTests(Fixture):
    def test_unstaged_break_ignored_AC01(self):
        self.stage('t.md', 't\n')
        self.stage('s.md', '[t](t.md)\n')
        self.write('s.md', '[t](gone.md) ' + SECRETS['SEC002'] + '\n')
        self.assertEqual(self.hook().returncode, 0)

    def test_staged_break_fixed_only_in_worktree_still_fails_AC01(self):
        self.stage('s.md', '[t](gone.md)\n')
        self.write('gone.md', 'exists only in worktree\n')
        r = self.hook()
        self.assertEqual(r.returncode, 1)
        self.assertIn('LINK001 s.md:1', r.stderr)

    def test_staged_secret_removed_in_worktree_still_fails_AC01(self):
        self.stage('s.txt', SECRETS['SEC003'] + '\n')
        self.write('s.txt', 'clean\n')
        self.assertEqual(self.hook().returncode, 1)

    def test_commit_dash_a_uses_its_own_index(self):
        self.stage('t.md', 't\n')
        self.git('commit', '-q', '--no-verify', '-m', 'base')
        self.write('t.md', SECRETS['SEC002'] + '\n')
        r = self.git('commit', '-q', '-a', '-m', 'x')
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('SEC002 t.md:1', r.stderr)

    def test_only_added_lines_are_scanned(self):
        self.stage('o.txt', SECRETS['SEC002'] + '\n')
        self.git('commit', '-q', '--no-verify', '-m', 'old')
        self.stage('o.txt', SECRETS['SEC002'] + '\nsecond line\n')
        r = self.hook()
        self.assertEqual(r.returncode, 0, self.out(r))      # pre-existing line is not re-reported


class SecretTests(Fixture):
    def test_each_family_detected_AC06(self):
        for rid, val in SECRETS.items():
            with self.subTest(rule=rid):
                self.stage('f_%s.txt' % rid, 'line one\nprefix %s suffix\n' % val)
                r = self.hook()
                self.assertEqual(r.returncode, 1)
                self.assertIn('%s f_%s.txt:2' % (rid, rid), r.stderr)
                self.git('reset', '-q')
                os.remove(os.path.join(self.d, 'f_%s.txt' % rid))

    def test_other_families_variants(self):
        variants = {'SEC001': '-----BEGIN ' + 'OPENSSH PRIVATE ' + 'KEY-----',
                    'SEC002': 'github_pat_' + 'A1b2C3d4E5f6G7h8I9j0K1' + '_' + 'Zk3Q9xT7mB2vL8pR4wN6' * 2 + 'Zk3Q9xT7mB2vL8pR4wN',
                    'SEC003': 'AS' + 'IA' + '7Q2M9ZB4K1LT6WXD',
                    'SEC005': 'client_' + 'secret: Zk3Q9xT7mB2vL8pR4wN6',
                    'SEC005-json': '"access_' + 'token": "Zk3Q9xT7mB2vL8pR4wN6"'}
        for rid, val in variants.items():
            with self.subTest(rule=rid):
                self.stage('v.txt', val + '\n')
                r = self.hook()
                self.assertEqual(r.returncode, 1, rid)
                self.git('reset', '-q')

    def test_negative_fixtures_pass_AC07(self):
        self.stage('neg.md', '\n'.join(NEGATIVES) + '\n')
        r = self.hook()
        self.assertEqual(r.returncode, 0, self.out(r))
        self.assertEqual(r.stderr, '')

    def test_output_never_contains_value_or_excerpt_AC08(self):
        sentinel = SECRETS['SEC002']
        self.stage('dir with space/ключ.txt', 'context-words-before ' + sentinel + ' context-words-after\n')
        self.stage('k.txt', SECRETS['SEC005'] + '\n')
        self.stage('p.txt', SECRETS['SEC001'] + '\n')
        r = self.git('commit', '-q', '-m', 'blocked')
        self.assertNotEqual(r.returncode, 0)
        text = r.stdout + r.stderr
        self.assertIn('SEC002 dir with space/ключ.txt:1', text)
        for val in list(SECRETS.values()) + [BODY36, 'Zk3Q9xT7mB2vL8pR4wN6', 'context-words-before', 'context-words-after']:
            self.assertNotIn(val, text)
        self.assertEqual(self.git('rev-parse', '-q', '--verify', 'HEAD').returncode, 1)   # nothing committed

    def test_clean_commit_goes_through_real_git(self):
        self.stage('ok.md', 'hello\n')
        r = self.git('commit', '-q', '-m', 'ok')
        self.assertEqual(r.returncode, 0, r.stderr)


class FailClosedTests(Fixture):
    def check_closed(self, r):
        self.assertEqual(r.returncode, 1)
        self.assertIn('ERR001', r.stderr)
        self.assertIn('fail closed', r.stderr)

    def test_not_a_repository_AC09(self):
        plain = tempfile.mkdtemp(prefix='norepo-')
        self.addCleanup(shutil.rmtree, plain, True)
        self.check_closed(self.hook(cwd=plain, env={'GIT_CEILING_DIRECTORIES': os.path.dirname(plain)}))

    def test_corrupt_index_AC09(self):
        self.stage('a.md', 'x\n')
        with open(os.path.join(self.d, '.git', 'index'), 'wb') as f:
            f.write(b'garbage-not-an-index')
        self.check_closed(self.hook())

    def test_git_unavailable_AC09(self):
        self.check_closed(self.hook(env={'PATH': os.path.join(self.d, 'no-such-bin')}))

    def test_invalid_utf8_markdown_AC09(self):
        p = os.path.join(self.d, 'bad.md')
        with open(p, 'wb') as f:
            f.write(b'[a](x.md) \xff\xfe\n')
        self.git('add', 'bad.md')
        r = self.hook()
        self.check_closed(r)
        self.assertNotIn('x.md', r.stderr)

    def test_unmerged_index_AC09(self):
        self.stage('m.txt', 'base\n')
        self.git('commit', '-q', '--no-verify', '-m', 'base')
        branch = self.git('rev-parse', '--abbrev-ref', 'HEAD').stdout.strip()
        self.git('checkout', '-q', '-b', 'side')
        self.stage('m.txt', 'side\n')
        self.git('commit', '-q', '--no-verify', '-m', 'side')
        self.git('checkout', '-q', branch)
        self.stage('m.txt', 'main\n')
        self.git('commit', '-q', '--no-verify', '-m', 'main')
        self.assertNotEqual(self.git('merge', 'side', '--no-edit').returncode, 0)
        self.check_closed(self.hook())


class PropertyTests(Fixture):
    def test_stdlib_only_and_no_network_modules_AC11(self):
        tree = ast.parse(open(HOOK, encoding='utf-8').read())
        mods = set()
        for n in ast.walk(tree):
            if isinstance(n, ast.Import):
                mods |= {a.name.split('.')[0] for a in n.names}
            elif isinstance(n, ast.ImportFrom):
                mods.add((n.module or '').split('.')[0] + ('.parse' if n.module == 'urllib.parse' else ''))
        self.assertTrue(mods <= {'os', 'posixpath', 're', 'subprocess', 'sys', 'urllib.parse'}, mods)
        for banned in ('socket', 'ssl', 'http', 'requests', 'urllib.request'):
            self.assertNotIn(banned, mods)

    def test_deterministic_and_ordered_AC11(self):
        self.stage('z.md', '[a](n1.md)\n[b](n2.md)\n')
        self.stage('a.txt', SECRETS['SEC003'] + '\n')
        first, second = self.hook(), self.hook()
        self.assertEqual(first.stderr, second.stderr)
        self.assertLess(first.stderr.index('a.txt'), first.stderr.index('z.md'))

    def test_hook_is_executable_and_leaves_repo_untouched_AC12(self):
        self.assertTrue(os.access(HOOK, os.X_OK))
        self.stage('t.md', '[g](gone.md)\n')
        before = self.git('status', '--porcelain=v1', '-z').stdout
        idx = open(os.path.join(self.d, '.git', 'index'), 'rb').read()
        self.hook()
        self.assertEqual(before, self.git('status', '--porcelain=v1', '-z').stdout)
        self.assertEqual(idx, open(os.path.join(self.d, '.git', 'index'), 'rb').read())


if __name__ == '__main__':
    unittest.main()

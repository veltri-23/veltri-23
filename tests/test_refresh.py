import os
import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
BOT_EMAIL = 'profile-refresh@veltri-lab.invalid'

# Stands in for scripts/update_profile.py; STUB_MODE picks what it does.
STUB = '''import os, sys
mode = os.environ['STUB_MODE']
if '--validate-changes' in sys.argv:
    sys.exit('stray file' if mode == 'invalid' else 0)
if mode == 'fail':
    sys.exit('search incomplete')
if mode == 'change':
    open('data/profile-stats.json', 'w').write('{"lifetime_commits": 2}\\n')
'''

# Stands in for gh; records each call so the heartbeat can be checked.
FAKE_GH = '#!/bin/sh\necho "$@" >> "$GH_LOG"\n'


def git(cwd, *args):
    return subprocess.run(['git', *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


class RefreshTests(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        self.origin = self.tmp / 'origin.git'
        git(self.tmp, 'init', '-q', '--bare', '-b', 'main', str(self.origin))
        seed = self.tmp / 'seed'
        git(self.tmp, 'clone', '-q', str(self.origin), str(seed))
        (seed / 'refresh').mkdir()
        shutil.copy(ROOT / 'refresh/refresh.sh', seed / 'refresh/refresh.sh')
        (seed / 'scripts').mkdir()
        (seed / 'scripts/update_profile.py').write_text(STUB)
        (seed / 'data').mkdir()
        (seed / 'data/profile-stats.json').write_text('{"lifetime_commits": 1}\n')
        (seed / 'README.md').write_text('profile\n')
        (seed / 'assets').mkdir()
        for name in ('work-log', 'work-log-mobile', 'lifetime', 'lifetime-mobile'):
            (seed / f'assets/{name}.svg').write_text('<svg/>\n')
        git(seed, 'add', '-A')
        git(seed, '-c', 'user.name=Seed', '-c', 'user.email=seed@example.invalid', 'commit', '-q', '-m', 'seed')
        git(seed, 'push', '-q', 'origin', 'HEAD:main')
        self.seed = seed
        self.runner = self.tmp / 'runner'
        git(self.tmp, 'clone', '-q', str(self.origin), str(self.runner))
        git(self.runner, 'config', 'profile-refresh.jobclone', 'true')
        bin_dir = self.tmp / 'bin'
        bin_dir.mkdir()
        (bin_dir / 'gh').write_text(FAKE_GH)
        (bin_dir / 'gh').chmod(0o755)
        self.gh_log = self.tmp / 'gh.log'
        self.env = {**os.environ, 'PATH': f'{bin_dir}:{os.environ["PATH"]}', 'GH_LOG': str(self.gh_log)}

    def run_refresh(self, mode):
        return subprocess.run(['bash', str(self.runner / 'refresh/refresh.sh')], cwd=self.tmp,
                              env={**self.env, 'STUB_MODE': mode}, capture_output=True, text=True)

    def origin_head(self):
        return git(self.tmp, '--git-dir', str(self.origin), 'rev-parse', 'main')

    def heartbeats(self):
        return self.gh_log.read_text().splitlines() if self.gh_log.exists() else []

    def test_changed_stats_are_pushed_under_the_bot_not_the_owner(self):
        before = self.origin_head()
        result = self.run_refresh('change')
        self.assertEqual(result.returncode, 0, result.stderr)
        log = git(self.tmp, '--git-dir', str(self.origin), 'log', '--format=%ae %ce|%s', f'{before}..main')
        self.assertEqual(log, f'{BOT_EMAIL} {BOT_EMAIL}|chore: refresh workshop activity and contribution status')
        changed = git(self.tmp, '--git-dir', str(self.origin), 'diff', '--name-only', before, 'main')
        self.assertEqual(changed, 'data/profile-stats.json')
        self.assertEqual(len(self.heartbeats()), 1)
        # The Stats freshness workflow parses exactly this format.
        self.assertRegex(self.heartbeats()[0],
                         r'^variable set PROFILE_REFRESH_LAST_RUN --body \d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ -R veltri-23/veltri-23$')

    def test_unchanged_stats_push_nothing_but_still_report_a_run(self):
        before = self.origin_head()
        result = self.run_refresh('same')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.origin_head(), before)
        self.assertEqual(len(self.heartbeats()), 1)

    def test_a_failed_refresh_pushes_nothing_and_reports_no_run(self):
        before = self.origin_head()
        result = self.run_refresh('fail')
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.origin_head(), before)
        self.assertEqual(self.heartbeats(), [])

    def test_a_failed_output_check_pushes_nothing_and_reports_no_run(self):
        before = self.origin_head()
        result = self.run_refresh('invalid')
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.origin_head(), before)
        self.assertEqual(self.heartbeats(), [])

    def test_a_rejected_push_fails_and_reports_no_run(self):
        hook = self.origin / 'hooks/pre-receive'
        hook.write_text('#!/bin/sh\nexit 1\n')
        hook.chmod(0o755)
        before = self.origin_head()
        result = self.run_refresh('change')
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.origin_head(), before)
        self.assertEqual(self.heartbeats(), [])

    def test_refuses_to_run_outside_the_job_clone(self):
        git(self.runner, 'config', '--unset', 'profile-refresh.jobclone')
        (self.runner / 'README.md').write_text('unsaved work\n')
        result = self.run_refresh('change')
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual((self.runner / 'README.md').read_text(), 'unsaved work\n')
        self.assertEqual(self.heartbeats(), [])

    def test_leftovers_in_the_job_clone_are_discarded(self):
        (self.runner / 'README.md').write_text('local edit\n')
        (self.runner / 'stray.txt').write_text('x\n')
        git(self.runner, '-c', 'user.name=X', '-c', 'user.email=x@example.invalid', 'commit', '-q', '-am', 'local only')
        result = self.run_refresh('same')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(git(self.runner, 'rev-parse', 'HEAD'), self.origin_head())
        self.assertFalse((self.runner / 'stray.txt').exists())

    def test_new_commits_on_github_are_picked_up_before_refreshing(self):
        (self.seed / 'README.md').write_text('edited on GitHub\n')
        git(self.seed, '-c', 'user.name=Seed', '-c', 'user.email=seed@example.invalid', 'commit', '-q', '-am', 'owner edit')
        git(self.seed, 'push', '-q', 'origin', 'HEAD:main')
        owner_commit = self.origin_head()
        result = self.run_refresh('change')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(git(self.tmp, '--git-dir', str(self.origin), 'rev-parse', 'main~1'), owner_commit)


if __name__ == '__main__':
    unittest.main()

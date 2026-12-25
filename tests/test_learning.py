import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import daily_update as app
from content_validator import catalog, check_links
from progress_tracker import dashboard


class Schedule(unittest.TestCase):
    def test_month(self):
        start = datetime(2026, 1, 1, tzinfo=app.IST)
        total = 0
        for i in range(30):
            used = []
            for hour in [8, 9, 12, 15, 18, 21, 22]:
                when = start + timedelta(days=i, hours=hour)
                if hour == 15 and i % 2:
                    continue
                used.extend(app.due(when, used))
                self.assertFalse(app.due(when, used))
            self.assertEqual(used, [1, 2, 3, 4, 5])
            total += len(used)
        self.assertEqual(total, 150)
        self.assertFalse(app.due(when, [0, 1, 2, 3, 4]))
        self.assertEqual(app.due(when, []), list(range(1, 6)))

    def test_midnight(self):
        before = datetime(2026, 2, 1, 18, 29, 59, tzinfo=timezone.utc)
        after = before + timedelta(seconds=1)
        log = ''.join(f'{int(t.timestamp())}\t{app.EMAIL}\tdocs: lesson\t{i}\n'
                      for i, t in enumerate([before, after], 1))
        with patch.object(app, 'git', return_value=log):
            self.assertEqual(app.history(before.astimezone(app.IST).date()), [1])
            self.assertEqual(app.history(after.astimezone(app.IST).date()), [2])
        self.assertFalse(app.due(after.astimezone(app.IST), []))

    def test_links(self):
        for body in ['[bad](missing.md)', '[bad](README.md#absent)', '[bad](oops', '```']:
            with self.assertRaises(ValueError):
                check_links(Path('README.md'), body)

    def test_crons(self):
        import re
        times = re.findall("cron: '([^']+)'", (ROOT/'.github/workflows/daily-learning.yml').read_text())
        self.assertEqual(times, [f'30 {h} * * *' for h in [3, 6, 9, 12, 15]] + ['0 17 * * *'])


class Sandbox(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(temp.name)
        # All test remotes are local, even on Actions runners.
        env = patch.dict(os.environ, GIT_ALLOW_PROTOCOL='file', GITHUB_STEP_SUMMARY='')
        env.start()
        self.addCleanup(env.stop)
        app.git('init', '--bare', '-q', '-b', 'main', 'remote')
        app.git('init', '-q', '-b', 'main', 'work')
        os.chdir('work')
        for child in ROOT.iterdir():
            if child.is_dir() and (child.name[:2].isdigit() or child.name in ('Resources', 'Templates', 'daily-log')):
                shutil.copytree(child, child.name)
            elif child.suffix == '.md':
                shutil.copy(child, child.name)
        self.queue = Path('Resources/reviewed.psv')
        # Exercise the original reviewed fixtures even after live publication.
        rows = catalog()
        for item in rows:
            item.path.unlink(missing_ok=True)
        for path, body in dashboard(rows).items():
            path.write_text(body)
        self.queue.write_text('\n'.join(self.queue.read_text().splitlines()[:25]) + '\n')
        for path, body in dashboard(catalog()).items():
            path.write_text(body)
        app.git('remote', 'add', 'origin', '../remote')
        self.seed()

    def seed(self):
        app.git('add', '.')
        app.git('-c', 'user.name=Fixture', '-c', 'user.email=fixture@example.invalid', 'commit', '-qm', 'fixture')
        app.git('push', '-q', 'origin', 'main')

    def simulate(self, hour):
        moment = datetime.now(app.IST).replace(hour=hour, minute=30)
        with patch.object(app, 'now', return_value=moment), patch.object(app, 'report') as report:
            app.run()
            return str(report.call_args_list)

    def test_slots_recovery_duplicates(self):
        for i, hour in enumerate([9, 12, 15, 18, 21], 1):
            self.simulate(hour)
            self.assertEqual(len(app.history(app.now().date())), i)
        self.simulate(22)
        self.assertEqual(app.git('rev-list', '--count', 'origin/main'), '6')
        for file, body in dashboard(catalog()).items():
            self.assertEqual(file.read_text(), body)
        self.assertEqual(app.git('status', '--porcelain'), '')

    def test_failed_push_and_lost_ack(self):
        original = app.git
        attempts = []

        def unreliable(*args):
            if args[0] == 'push':
                attempts.append(1)
                if len(attempts) == 2:
                    original(*args)
                if len(attempts) <= 2:
                    raise subprocess.CalledProcessError(1, 'git push')
            return original(*args)

        with patch.object(app, 'git', unreliable), patch('time.sleep'):
            self.simulate(22)
        self.assertEqual(len(attempts), 6)
        self.assertEqual(original('rev-list', '--count', 'origin/main'), '6')

    def test_empty(self):
        self.queue.write_text('')
        self.seed()
        self.assertIn('needs reviewed content', self.simulate(22))
        self.assertEqual(app.git('rev-list', '--count', 'origin/main'), '2')

    def test_near_duplicate(self):
        first = self.queue.read_text().splitlines()[0].split('|')
        first[2:4] = ['other-lesson', 'another distinct title']
        first[5] += ' Another sentence.'
        with self.queue.open('a') as stream:
            print('|'.join(first), file=stream)
        with self.assertRaisesRegex(ValueError, 'Similar documents'):
            catalog()

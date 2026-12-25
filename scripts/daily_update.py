"""Publish only due IST slots. Reconcile from remote history after any Git failure."""
import os
import re
import subprocess
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from content_validator import catalog, check_links
from progress_tracker import dashboard

IST = ZoneInfo('Asia/Kolkata')
BOT = 'github-actions[bot]'
EMAIL = '41898282+github-actions[bot]@users.noreply.github.com'
OWNER = '176829978+makarandjadhav1@users.noreply.github.com'


def now():
    return datetime.now(IST)


def git(*args):
    return subprocess.run(['git', *args], check=True, stdout=subprocess.PIPE, text=True).stdout.strip()


def report(message):
    print(message, flush=True)
    if os.getenv('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a') as summary:
            print('- ' + message, file=summary)


def history(day):
    used = []
    for line in git('log', '--format=%ct%x09%ce%x09%s%x09%(trailers:key=Learning-Slot,valueonly)').splitlines():
        fields = line.split('\t')
        if len(fields) != 4 or datetime.fromtimestamp(int(fields[0]), IST).date() != day:
            continue
        _, email, subject, marker = fields
        if email == EMAIL:
            if re.fullmatch('[1-5]', marker.strip()):
                used.append(int(marker))
            else:
                used.append(0)  # Count legacy automation against the same cap.
    return used


def due(moment, used):
    return [s for s in range(1, 6) if moment.hour >= 6 + 3*s and s not in used][:max(0, 5-len(used))]


def publish(day):
    if git('status', '--porcelain'):
        raise ValueError('Publication requires a clean checkout')
    git('fetch', 'origin', 'refs/heads/main')
    git('switch', '--detach', 'FETCH_HEAD')
    rows = catalog()
    used = history(day)
    report(f'{day} IST · {len(used)} automated commits already on main')
    for slot in due(now(), used):
        if now().date() != day:
            return
        item = next((r for r in rows if r.slot == slot and not r.path.exists()), None)
        if not item:
            report(f'::warning::Slot {slot} needs reviewed content. Skipped.')
            continue
        with item.path.open('x') as lesson:
            lesson.write(item.render(day))
        files = dashboard(rows)
        for path, body in files.items():
            check_links(path, body)
            path.write_text(body)
        git('add', '--', str(item.path), *map(str, files))
        if now().date() != day or now().hour == 23 and now().minute >= 59:
            report('Stopped at IST midnight guard. Uncommitted changes stay on disposable runner.')
            return
        git('-c', f'user.name={BOT}', '-c', f'user.email={EMAIL}', 'commit',
            f'--author=Makarand Jadhav <{OWNER}>', '-m', f'docs: add {item.title}',
            '-m', f'Automated publication by GitHub Actions.\n\nLearning-Slot: {slot}')
        if now().date() != day:
            return
        git('push', 'origin', 'HEAD:refs/heads/main')
        report(f'Slot {slot} published · {item.path} · {git("rev-parse", "--short", "HEAD")}')
    remaining = sum(not r.path.exists() for r in rows)
    report(f'{remaining} lessons waiting')
    for slot in range(1, 6):
        if not any(r.slot == slot and not r.path.exists() for r in rows):
            report(f'::warning::Replenish slot {slot} before its next run.')


def run():
    day = now().date()
    for attempt in range(3):
        try:
            if now().date() == day:
                publish(day)
            return
        except subprocess.CalledProcessError:
            report(f'Git attempt {attempt+1} failed. Check remote access and branch rules.')
            if attempt == 2:
                raise
            time.sleep(5 * 2**attempt)


if __name__ == '__main__':
    if os.getenv('GITHUB_ACTIONS') != 'true' or os.getenv('GITHUB_REF') != 'refs/heads/main':
        raise SystemExit('Run via Daily learning on main')
    run()

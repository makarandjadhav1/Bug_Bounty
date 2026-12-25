"""Derive publication statistics from the reviewed catalog and committed lessons."""
from pathlib import Path

START = '<!-- library:start -->'
END = '<!-- library:end -->'


def dashboard(rows):
    published = [r for r in rows if r.path.is_file()]
    counts = [sum(r.slot == s for r in published) for s in range(1, 6)]
    total = len(published)
    remaining = len(rows) - total
    stats = (f"**{total}** lessons published · **{remaining}** reviewed lessons waiting · "
             f"**{min(counts)} / 365** complete sets")
    readme = Path('README.md').read_text()
    if readme.count(START) != 1 or readme.count(END) != 1:
        raise ValueError("Missing or repeated README markers")
    left, middle = readme.split(START)
    _, right = middle.split(END)
    latest = ''
    if published:
        r = max(published, key=lambda item: item.path.read_text().splitlines()[2])
        latest = f'\n\nLatest publication · [{r.title}]({r.path})'
    index = ['# Publication dashboard', stats, 'A set contains one lesson from each track. Counts describe the library only.']
    for s, label in enumerate(('Foundations', 'Web defense', 'Remediation', 'Practice', 'Field guide'), 1):
        track = [r for r in rows if r.slot == s]
        lines = [f'- [{r.title}]({r.path})' if r in published else f'- Queued · {r.title}' for r in track]
        index.extend([f'## {label} ({counts[s-1]} / {len(track)})', '\n'.join(lines)])
    return {Path('README.md'): f'{left}{START}\n{stats}{latest}\n{END}{right}',
            Path('PROGRESS.md'): '\n\n'.join(index).rstrip() + '\n'}


if __name__ == '__main__':
    from content_validator import catalog
    for target, text in dashboard(catalog()).items():
        target.write_text(text)

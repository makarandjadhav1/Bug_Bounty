"""Validate the catalog, generated Markdown subset and repository links."""
import csv
import re
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urlsplit

from progress_tracker import dashboard

HEADINGS = ('Introduction', 'Technical explanation', 'Real-world relevance', 'Defensive example',
            'Prevention techniques', 'Best practices', 'Common mistakes', 'Interview question', 'Summary')
SOURCES = dict(S='Session_Management', A='Authorization', L='Logging',
               Q='SQL_Injection_Prevention', C='Cross_Site_Request_Forgery_Prevention')


@dataclass(frozen=True)
class Lesson:
    slot: int
    path: Path
    title: str
    source: str
    sections: tuple

    def render(self, day):
        body = ''.join(f'\n## {h}\n\n{s}\n' for h, s in zip(HEADINGS, self.sections))
        ref = SOURCES[self.source]
        return (f'# {self.title}\n\nPublished {day} · Slot {self.slot}\n{body}\n## References\n\n'
                f'- [OWASP {ref.replace("_", " ")} Cheat Sheet]'
                f'(https://cheatsheetseries.owasp.org/cheatsheets/{ref}_Cheat_Sheet.html)\n')


def fingerprint(text):
    words = re.findall(r'\w+', re.sub(r'(?m)^#.*|^Published .*|^- \[OWASP.*', '', text.lower(), flags=re.I))
    return set(zip(words, words[1:], words[2:]))


def check_links(path, body):
    if body.count('```') % 2 or len(re.findall(r'(?m)^# ', body)) > 1:
        raise ValueError(f'Markdown structure in {path}')
    if body.count('](') != len(re.findall(r'\]\([^()\s]+\)', body)):
        raise ValueError(f'Malformed link in {path}')
    for href in re.findall(r'\]\(([^()\s]+)\)', body):
        url = urlsplit(href)
        if url.scheme == 'https' and url.hostname:
            continue
        target = (path.parent / unquote(url.path) if url.path else path).resolve()
        if url.scheme or url.netloc or not target.is_relative_to(Path.cwd()) or not target.exists():
            raise ValueError(f'Broken link in {path}: {href}')
        if url.fragment:
            headings = re.findall(r'(?m)^#+ (.+)$', target.read_text())
            if unquote(url.fragment) not in [re.sub(r'[^\w -]', '', h.lower()).replace(' ', '-') for h in headings]:
                raise ValueError(f'Broken anchor in {path}: {href}')


def catalog():
    rows = []
    seen = {}
    titles = set()
    with open('Resources/reviewed.psv', newline='') as stream:
        for slot, folder, slug, title, source, *parts in csv.reader(stream, delimiter='|'):
            directory, = [Path('Resources')] if folder == '00' else Path('.').glob(f'{int(folder):02d}-*')
            path = directory / (slug + '.md')
            if (int(slot) not in range(1, 6) or source not in SOURCES or not directory.is_dir()
                    or directory.is_symlink() or path.is_symlink() or not re.fullmatch('[a-z0-9-]+', slug)
                    or len(parts) != len(HEADINGS) or len(set(parts)) != len(parts)
                    or '?' not in parts[7] or title.casefold() in titles or path in seen
                    or any(len(p.split()) < 3 or p.strip() != p or '\n' in p or p.count('`') % 2
                           for p in [title, *parts])
                    or re.search(r'(?i)\b(todo|tbd|fixme|placeholder|lorem ipsum)\b', ' '.join(parts))):
                raise ValueError(f'Invalid or duplicate row: {slug}')
            row = Lesson(int(slot), path, title, source, tuple(parts))
            if path.exists():
                lines = path.read_text().splitlines()
                if len(lines) < 3 or not re.fullmatch(rf'Published \d{{4}}-\d\d-\d\d · Slot {slot}', lines[2]):
                    raise ValueError(f'Path collision: {path}')
            check_links(path, row.render('preview'))
            seen[path] = fingerprint(' '.join(parts))
            titles.add(title.casefold())
            rows.append(row)
    for path in Path('.').rglob('*.md'):
        if '.git' in path.parts:
            continue
        body = path.read_text()
        check_links(path, body)
        if path in seen:
            if re.findall(r'(?m)^## (.+)$', body) != [*HEADINGS, 'References']:
                raise ValueError(f'Invalid headings in {path}')
        seen[path] = fingerprint(body)
    prior = {}
    for path, words in seen.items():
        if len(words) < 15:
            continue
        for other, tokens in prior.items():
            if 2 * len(words & tokens) >= .76 * (len(words) + len(tokens)):
                raise ValueError(f'Similar documents: {path}, {other}')
        prior[path] = words
    return rows


if __name__ == '__main__':
    queue = catalog()
    for file, content in dashboard(queue).items():
        if file.read_text() != content:
            raise ValueError(f'Refresh dashboard: {file}')
    print(f'Validated {len(queue)} catalog entries and internal links')

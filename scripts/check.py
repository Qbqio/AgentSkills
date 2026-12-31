"""Check the public catalog locally with Python 3 and Git."""
import json
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(['git', *args], cwd=root, text=True).strip()


def check(condition, message):
    if not condition:
        raise SystemExit(message)


items = json.loads((root / 'registry.json').read_text('utf8'))['projects']
pages = [(root / name).read_text('utf8') for name in ('README.md', 'README.en.md')]
urls = set()
pins = {}
for item in items:
    url = item['url']
    check(url.startswith('https://github.com/') and url not in urls, url)
    urls.add(url)
    for page in pages:
        check('(' + url + ')' in page, 'Missing link: ' + url)
        if 'upstream' in item:
            check(item['upstream'] in page, 'Missing upstream: ' + url)
    if 'path' in item:
        path = item['path']
        sha = item['commit']
        check(path not in pins, 'Duplicate path: ' + path)
        pins[path] = sha
        check(all(url + '/tree/' + sha in page for page in pages), path)
        key = 'submodule.' + path
        for field, value in [('url', url + '.git'), ('path', path)]:
            check(git('config', '-f', '.gitmodules', '--get', key + '.' + field) == value, path)
        check((root / path / '.git').exists(), 'Initialize submodules first: ' + path)
        check(git('-C', path, 'rev-parse', 'HEAD') == sha, 'Checkout mismatch: ' + path)

links = {}
for line in git('ls-files', '--stage').splitlines():
    if line.startswith('160000 '):
        meta, path = line.split('\t', 1)
        links[path] = meta.split()[1]
check(links == pins, 'Staged submodules differ from registry.json')
print(f'OK: {len(items)} projects, {len(pins)} pinned submodules')

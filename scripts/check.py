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
paths = set()
for item in items:
    url = item['url']
    check(url.startswith('https://github.com/') and url not in urls, url)
    urls.add(url)
    for page in pages:
        check('(' + url + ')' in page, 'Missing link: ' + url)
        if 'upstream' in item:
            check(item['upstream'] in page, 'Missing upstream: ' + url)
    path = item['path']
    check(path not in paths and path.split('/')[0] in {'plugins', 'mcp', 'skills'}, path)
    paths.add(path)
    for page in pages:
        check(item['author'] in page, 'Missing credit: ' + path)
        if item['license_url']:
            check(item['license_url'] in page, 'Missing license: ' + path)
    if item['kind'] == 'guide':
        guide = (root / path / 'README.md').read_text('utf8')
        check(all('(' + path + '/)' in page for page in pages), path)
        check(all(value in guide for value in [url, item['entry'], item['author'],
                  item.get('upstream', url), item['license_url'] or '未确认']), path)
        check('commit' not in item, path)
    else:
        check(item['kind'] == 'submodule', path)
        sha = item['commit']
        check(path not in pins, 'Duplicate path: ' + path)
        pins[path] = sha
        prefix = url + '/blob/' + sha + '/'
        for target in [item['entry'], item['license_url']]:
            if target:
                check(target.startswith(prefix), target)
                check((root / path / target[len(prefix):]).is_file(), 'Missing file: ' + target)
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
directories = {p.relative_to(root).as_posix() for category in ('plugins', 'mcp', 'skills')
               for p in (root / category).iterdir() if p.is_dir()}
check(paths == directories, 'Directory mismatch: ' + str(paths ^ directories))
print(f'OK: {len(items)} projects, {len(pins)} pinned submodules, {len(paths) - len(pins)} guides')

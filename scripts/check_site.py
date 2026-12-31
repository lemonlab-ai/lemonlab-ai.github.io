"""Check local links, canonical URLs and the sitemap. Standard library only."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORIGIN = 'https://lemonlab-ai.github.io/'
errors = []


def resolve(page, url):
    url = re.split(r'[?#]', url)[0]
    target = ROOT / url.lstrip('/') if url.startswith('/') else page.parent / url
    return target / 'index.html' if target.is_dir() else target


pages = [p for p in ROOT.rglob('*.html') if '.git' not in p.parts]
for page in pages:
    name = page.relative_to(ROOT).as_posix()
    if name == 'sanpitsu/index.html':  # generated, self-contained build
        continue
    html = page.read_text('utf8')
    for url in re.findall(r'(?:href|src)="([^"]+)"', html):
        if re.match(r'https?:|#', url):
            continue
        if not resolve(page, url).exists():
            errors.append(f'{name}: broken {url}')
    if name != '404.html':
        expected = ORIGIN + name.removesuffix('index.html')
        if f'rel="canonical" href="{expected}"' not in html:
            errors.append(f'{name}: canonical should be {expected}')
        if f'<loc>{expected}</loc>' not in (ROOT / 'sitemap.xml').read_text('utf8'):
            errors.append(f'{name}: missing from sitemap')
if not (ROOT / 'sanpitsu/index.html').exists():
    errors.append('sanpitsu/index.html is missing')
if errors:
    sys.exit('\n'.join(errors))
print(f'OK: {len(pages)} pages')

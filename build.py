"""Build the production homepage without the legacy bundled reader."""
from pathlib import Path
import json
import re
import shutil
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
dist = root/'dist'
dist.mkdir(exist_ok=True)
reader = 'https://sanpitsu.lemonlab.ai/'
html = (root/'index.html').read_text('utf8')
assert html.count('href="sanpitsu/"') == 1
html = html.replace('href="sanpitsu/"', f'href="{reader}"')
html = html.replace('</head>', '<link rel="canonical" href="https://lemonlab.ai/">\n</head>')
html = html.replace('三筆で全巻をひらく', '三筆で三つの写本を見比べる')
html = html.replace('「三筆」は、原図と墨の濃淡、細くした線、硬筆用の試作を見比べる字帖です。',
                    '「三筆」では、文徴明、施世昱、弘一法師（李叔同）の筆跡を一字ずつ見比べられます。')
script = (root/'study.js').read_text('utf8')
positions = json.loads(re.search(r'const positions = (\[.*?\]);', script).group(1))
assert len(set(positions)) == 21
with TemporaryDirectory(dir=dist) as temp:
    web = Path(temp)/'web'
    (web/'ink').mkdir(parents=True)
    for name in ('style.css', 'study.js'):
        shutil.copyfile(root/name, web/name)
    for n in positions:
        for suffix in ('', '-clean'):
            name = f'ink/{n:03}{suffix}.webp'
            data = (root/name).read_bytes()
            assert data[:4] == b'RIFF' and data[8:12] == b'WEBP'
            (web/name).write_bytes(data)
    (web/'index.html').write_text(html, 'utf8')
    (web/'_redirects').write_text(f'/sanpitsu {reader} 301\n/sanpitsu/* {reader} 301\n','utf8')
    if (dist/'web').exists():
        shutil.rmtree(dist/'web')
    web.rename(dist/'web')
print('LemonLab homepage built with 42 images')

"""Восстанавливает сайт с живого хостинга в public/ (исходники были утеряны).
Обходит все страницы, скачивает css/js/картинки/шрифты/pdf и подключает скрипт новых туров."""
import os, re, sys, urllib.request, urllib.parse
BASE = 'https://shetel-travel-kz.web.app'
OUT = 'public'
OWN = {'/countries/china', '/countries/azerbaijan-georgia', '/journeys/china-hongkong', '/journeys/baku-tbilisi', '/assets/shetel-extra.js'}
TAG = '<script src="/assets/shetel-extra.js" defer></script>'
ASSET = re.compile(r'''["'(=,\s](/(?:images|assets|fonts|programs)/[A-Za-z0-9_\-./%]+\.[A-Za-z0-9]+)''')
ROOTF = ['/icon.png', '/favicon.ico', '/robots.txt', '/sitemap.xml', '/manifest.json', '/404.html']

def get(path):
    try:
        req = urllib.request.Request(BASE + path, headers={'User-Agent': 'shetel-mirror'})
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.read(), r.headers.get('Content-Type', '')
    except Exception as e:
        print('skip', path, e); return None, ''

def save(rel, data):
    p = os.path.join(OUT, rel.lstrip('/'))
    os.makedirs(os.path.dirname(p) or '.', exist_ok=True)
    open(p, 'wb').write(data)

pages, seen, assets = ['/'], {'/'}, set(ROOTF)
while pages:
    p = pages.pop(0)
    if p in OWN: continue
    data, ct = get(p)
    if data is None or 'html' not in ct:
        if data is not None: save(p, data)
        continue
    html = data.decode('utf-8')
    for a in ASSET.findall(html): assets.add(a)
    for h in re.findall(r'href="(/[^"#?]*)', html):
        h = h.rstrip('/') or '/'
        if re.search(r'\.[a-z0-9]{2,5}$', h): assets.add(h); continue
        if h not in seen: seen.add(h); pages.append(h)
    if p in ('/', '/countries') and TAG not in html:
        html = html.replace('</body>', TAG + '</body>')
    save('index.html' if p == '/' else p + '.html', html.encode('utf-8'))
    print('page', p)

done = set()
while assets - done:
    a = sorted(assets - done)[0]; done.add(a)
    if a in OWN or os.path.exists(os.path.join(OUT, a.lstrip('/'))) and a.startswith('/images/'): continue
    data, ct = get(a)
    if data is None: continue
    save(a, data); print('asset', a, len(data))
    if a.endswith(('.js', '.css')):
        for b in ASSET.findall(data.decode('utf-8', 'ignore')): assets.add(b)
print('pages:', len(seen), 'assets:', len(done))

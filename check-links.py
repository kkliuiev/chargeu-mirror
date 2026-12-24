#!/usr/bin/env python3
"""Проверка внутренних ссылок статического зеркала chargeu.eu (v2).

Учитывает, что query-строки сохранены как часть имени файла
( index.html_p466.html ), поэтому резолвим ссылку как обычный путь.
"""
import os, re, sys
from html.parser import HTMLParser
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.abspath(__file__))

class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ('href', 'src') and v:
                self.links.append(v)

def resolve(base_dir: str, link: str) -> str | None:
    """Абсолютный путь цели или None."""
    p = link.split('#')[0]
    p = unquote(p)
    if not p:
        return os.path.join(base_dir, 'index.html')
    cand = os.path.normpath(os.path.join(base_dir, p))
    if os.path.exists(cand):
        return cand
    if os.path.isdir(cand) and os.path.exists(os.path.join(cand, 'index.html')):
        return os.path.join(cand, 'index.html')
    if os.path.exists(cand + '.html'):
        return cand + '.html'
    if os.path.exists(cand + '/index.html'):
        return cand + '/index.html'
    return None

broken, checked = [], 0
for dp, dns, fns in os.walk(ROOT):
    dns[:] = [d for d in dns if d != '.git']
    if 'wp-json' in os.path.relpath(dp, ROOT).split(os.sep):
        fns[:] = []; continue
    for f in fns:
        # JS/CSS ресурсы, помеченные wget .html через --adjust-extension — не страницы
        if '_ver_' in f and not f.startswith('index'):
            continue
        if not f.endswith(('.html', '.htm')):
            continue
        full = os.path.join(dp, f)
        try:
            parser = P()
            parser.feed(open(full, encoding='utf-8', errors='ignore').read())
        except OSError:
            continue
        for link in parser.links:
            if link.startswith(('#', 'mailto:', 'javascript:', 'data:', 'tel:')):
                continue
            if re.match(r'^[a-z][a-z0-9+.\-]*:', link, re.I):   # внешний
                continue
            checked += 1
            if resolve(dp, link) is None:
                broken.append((os.path.relpath(full, ROOT), link))

for src, link in broken[:40]:
    print(f"BROKEN: {src} -> {link}")
if len(broken) > 40:
    print(f"... и ещё {len(broken)-40}")
print(f"\nchecked={checked}  broken={len(broken)}")
sys.exit(0 if not broken else 1)

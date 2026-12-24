#!/usr/bin/env python3
"""Проверка внутренних ссылок статического зеркала chargeu.eu."""
import os, re, sys
from html.parser import HTMLParser
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.abspath(__file__))

class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        for k in ("href", "src"):
            if k in d:
                self.links.append(d[k])

def exists(path: str) -> bool:
    p = os.path.join(ROOT, unquote(path))
    if os.path.exists(p):
        return True
    # index.html?query.html -> исходный файл без query
    base = re.sub(r"\.html\?.*", "", p)
    if os.path.exists(base):
        return True
    if os.path.exists(base + ".html"):
        return True
    return False

broken = 0
checked = 0
for dirpath, _, files in os.walk(ROOT):
    for f in files:
        if not f.endswith((".html", ".htm")):
            continue
        full = os.path.join(dirpath, f)
        try:
            with open(full, encoding="utf-8", errors="ignore") as fh:
                parser = LinkParser()
                parser.feed(fh.read())
        except OSError:
            continue
        for link in parser.links:
            if link.startswith(("#", "mailto:", "javascript:", "data:")):
                continue
            if re.match(r"^[a-z]+:", link):  # внешний http(s) и т.п.
                continue
            path = link.split("#")[0].split("?")[0] if "?add-to-cart" in link else link.split("#")[0]
            path = path.lstrip("/")
            if not path:
                continue
            checked += 1
            if not exists(path):
                broken += 1
                print(f"BROKEN: {os.path.relpath(full, ROOT)} -> {link}")

print(f"\nchecked={checked} broken={broken}")
sys.exit(0 if broken == 0 else 1)

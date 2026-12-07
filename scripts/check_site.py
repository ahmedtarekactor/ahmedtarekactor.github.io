#!/usr/bin/env python3
"""Fail the build if a page is missing, malformed, or points at a missing local file."""
import os
import sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ["index.html", "en.html", "404.html"]
SKIP_PREFIXES = ("http://", "https://", "//", "mailto:", "tel:", "#", "data:")


class Collector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.refs = []
        self.has_title = False
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self._in_title = True
        for key in ("href", "src"):
            if a.get(key):
                self.refs.append(a[key])

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
            self.has_title = True


problems = []
for page in PAGES:
    path = os.path.join(ROOT, page)
    if not os.path.isfile(path):
        problems.append(f"missing page: {page}")
        continue
    parser = Collector()
    with open(path, encoding="utf-8") as fh:
        parser.feed(fh.read())
    if not parser.has_title:
        problems.append(f"{page}: no <title>")
    for ref in parser.refs:
        if ref.startswith(SKIP_PREFIXES):
            continue
        target = ref.split("#")[0].split("?")[0].lstrip("/")
        if target and not os.path.exists(os.path.join(ROOT, target)):
            problems.append(f"{page}: broken local reference -> {ref}")

if problems:
    print("\n".join(problems))
    sys.exit(1)
print(f"OK: {len(PAGES)} pages, all local references resolve")

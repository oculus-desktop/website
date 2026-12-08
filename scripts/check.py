#!/usr/bin/env python3
"""Fail on broken internal links/assets, missing img alt, or oversized images in _site/."""
import re
import sys
from pathlib import Path

from PIL import Image

OUT = Path(__file__).resolve().parent.parent / "_site"
errors = []
titles = {}
for f in OUT.rglob("*.html"):
    t = f.read_text()
    rel = str(f.relative_to(OUT))
    h1 = re.findall(r"<h1\b", t)
    if len(h1) != 1 and rel != "404.html":
        errors.append(f"{rel}: expected one <h1>, found {len(h1)}")
    m = re.search(r"<title>(.*?)</title>", t)
    if not m or not m.group(1).strip():
        errors.append(f"{rel}: missing <title>")
    else:
        titles.setdefault(m.group(1), []).append(rel)
    d = re.search(r'<meta name="description" content="([^"]*)"', t)
    if not d or not d.group(1).strip():
        errors.append(f"{rel}: missing meta description")
    elif len(d.group(1)) > 200:
        errors.append(f"{rel}: meta description over 200 characters")
    last = 0
    for lv in re.findall(r"<h([1-6])\b", t):
        lv = int(lv)
        if last and lv > last + 1:
            errors.append(f"{rel}: heading jumps from h{last} to h{lv}")
        last = lv
    ids = set(re.findall(r'\bid="([^"]+)"', t))
    for a in re.findall(r'href="#([^"]+)"', t):
        if a not in ids:
            errors.append(f"{rel}: anchor #{a} has no target")
    for m in re.finditer(r'<img\b[^>]*>', t):
        if ' alt=' not in m.group(0):
            errors.append(f"{f.relative_to(OUT)}: <img> without alt: {m.group(0)[:60]}")
    for m in re.finditer(r'(?:href|src|srcset)="(/[^"#? ]*)', t):
        p = m.group(1)
        d = OUT / p.lstrip("/")
        if not (d.is_file() or (d / "index.html").is_file()):
            errors.append(f"{f.relative_to(OUT)}: broken link {p}")
# Screenshots must have two image pixels for every pixel they are shown at, or they look blurry.
CONTENT_WIDTH = 1040
for f in OUT.rglob("*.html"):
    for tag in re.findall(r"<img\b[^>]*>", f.read_text()):
        width = re.search(r'\swidth="?(\d+)', tag)
        files = re.findall(r'(/assets/shots/[^"\s,]+)', tag)
        if not width or not files:
            continue
        have = max((Image.open(OUT / p.lstrip("/")).width for p in files if (OUT / p.lstrip("/")).is_file()), default=None)
        need = 2 * min(int(width.group(1)), CONTENT_WIDTH)
        if have is not None and have < need:
            errors.append(f"{f.relative_to(OUT)}: {files[0]} is {have}px wide, needs {need}px to be sharp")
for title, pages in titles.items():
    if len(pages) > 1 and "404.html" not in pages:
        errors.append(f"duplicate title {title!r}: {pages}")
for img in OUT.rglob("*"):
    if img.suffix in (".webp", ".png", ".jpg") and img.stat().st_size > 400_000 and "Fedora-Remix" not in img.name:
        errors.append(f"{img.relative_to(OUT)}: over 400 KB")
print("\n".join(errors) or "checks passed")
sys.exit(1 if errors else 0)

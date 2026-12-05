#!/usr/bin/env python3
"""Fail on broken internal links/assets, missing img alt, or oversized images in _site/."""
import re
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "_site"
errors = []
for f in OUT.rglob("*.html"):
    t = f.read_text()
    for m in re.finditer(r'<img\b[^>]*>', t):
        if ' alt=' not in m.group(0):
            errors.append(f"{f.relative_to(OUT)}: <img> without alt: {m.group(0)[:60]}")
    for m in re.finditer(r'(?:href|src|srcset)="(/[^"#? ]*)', t):
        p = m.group(1)
        d = OUT / p.lstrip("/")
        if not (d.is_file() or (d / "index.html").is_file()):
            errors.append(f"{f.relative_to(OUT)}: broken link {p}")
for img in OUT.rglob("*"):
    if img.suffix in (".webp", ".png", ".jpg") and img.stat().st_size > 400_000 and "Fedora-Remix" not in img.name:
        errors.append(f"{img.relative_to(OUT)}: over 400 KB")
print("\n".join(errors) or "checks passed")
sys.exit(1 if errors else 0)

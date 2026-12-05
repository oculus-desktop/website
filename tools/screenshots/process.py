#!/usr/bin/env python3
"""Turn raw VM captures into site assets.

usage: process.py <raw.png> <id> <light|dark> [x y w h]

Crops (optional), writes 2x (as captured) and 1x (half size) WebP into
assets/shots/, with all metadata dropped.
"""
import sys
from pathlib import Path

from PIL import Image

raw, sid, theme, *box = sys.argv[1:]
out = Path(__file__).resolve().parents[2] / "assets" / "shots"
out.mkdir(parents=True, exist_ok=True)
im = Image.open(raw).convert("RGB")
if box:
    x, y, w, h = map(int, box)
    im = im.crop((x, y, x + w, y + h))
for scale, name in ((1, "2x"), (0.5, "1x")):
    r = im if scale == 1 else im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
    p = out / f"{sid}-{theme}-{name}.webp"
    r.save(p, "WEBP", quality=82, method=6)
    print(p, r.size, p.stat().st_size // 1024, "KB")

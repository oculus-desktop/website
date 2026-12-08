#!/usr/bin/env python3
"""Turn raw VM captures into site assets.

usage: process.py [--photo] [--fit=WxH] <raw.png> <id> <light|dark> [x y w h]

Raw captures come from a 3840x2160 display at 200% scaling, so they are true 2x images.
Crops (optional), writes 2x (as captured) and 1x (half size) WebP into assets/shots/, with all
metadata dropped. Interface shots are lossless; use --photo for shots full of photographs. --fit scales the crop to WxH
(only ever down: the home page cards are 928x580).
"""
import sys
from pathlib import Path

from PIL import Image

args = sys.argv[1:]
photo = "--photo" in args
fit = next((tuple(map(int, a[6:].split("x"))) for a in args if a.startswith("--fit=")), None)
raw, sid, theme, *box = [a for a in args if not a.startswith("--")]
out = Path(__file__).resolve().parents[2] / "assets" / "shots"
out.mkdir(parents=True, exist_ok=True)
im = Image.open(raw).convert("RGB")
if box:
    x, y, w, h = map(int, box)
    im = im.crop((x, y, x + w, y + h))
if fit:
    if fit[0] > im.width or fit[1] > im.height:
        raise SystemExit(f"--fit {fit} would enlarge a {im.size} crop")
    im = im.resize(fit, Image.LANCZOS)
for scale, name in ((1, "2x"), (0.5, "1x")):
    r = im if scale == 1 else im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
    p = out / f"{sid}-{theme}-{name}.webp"
    for quality in (None, 92, 85, 78) if not photo else (92, 85, 78, 70):
        r.save(p, "WEBP", method=6, **({"lossless": True} if quality is None else {"quality": quality}))
        if p.stat().st_size <= 400_000:
            break
    print(p, r.size, p.stat().st_size // 1024, "KB")

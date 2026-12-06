#!/usr/bin/env python3
"""Build the Oculus Desktop website into _site/.

Pages live in src/pages/ as .md or .html files with YAML front matter:

    ---
    title: Page title | Oculus Desktop
    description: One sentence.
    layout: page          # page (default for .md), raw (default for .html)
    ---

`foo.md` becomes /foo/, `foo/index.md` becomes /foo/ too, `index.md` is the
home page. Jinja2 runs over every page body, so pages can use {{ data.* }}.
Static files (assets/, CNAME, downloads.json, favicon.svg) are copied as is.
"""
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

import jinja2
import markdown
import yaml

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = ROOT / "_site"
STATIC = ["assets", "CNAME", "downloads.json", "favicon.svg"]
FM = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def load_data():
    d = {p.stem: json.loads(p.read_text()) for p in sorted((SRC / "data").glob("*.json"))}
    h = hashlib.md5()
    for f in ("site.css", "carousel.js"):
        h.update((ROOT / "assets" / f).read_bytes())
    d["v"] = h.hexdigest()[:8]
    return d


def split(text):
    m = FM.match(text)
    if not m:
        return {}, text
    return yaml.safe_load(m.group(1)) or {}, text[m.end():]


def url_for(rel: Path) -> str:
    parts = list(rel.with_suffix("").parts)
    if parts[-1] == "index":
        parts.pop()
    return "/" + "/".join(parts) + ("/" if parts else "")


def main():
    data = load_data()
    env = jinja2.Environment(
        loader=jinja2.FileSystemLoader(SRC / "templates"),
        autoescape=False, keep_trailing_newline=True,
        undefined=jinja2.StrictUndefined,
    )
    md = markdown.Markdown(extensions=["extra", "toc", "sane_lists"])
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()

    for name in STATIC:
        s = ROOT / name
        if s.is_dir():
            shutil.copytree(s, OUT / name)
        elif s.exists():
            shutil.copy2(s, OUT / name)

    count = 0
    for f in sorted((SRC / "pages").rglob("*")):
        if f.suffix not in (".md", ".html"):
            continue
        rel = f.relative_to(SRC / "pages")
        meta, body = split(f.read_text())
        url = url_for(rel)
        page = {"url": url, "title": "", "description": "", "h1": "", "lead": "", "pill": "", "back": False, "section": "", **meta}
        ctx = {"page": page, "nav": data["nav"], "data": data}
        body = env.from_string(body).render(**ctx)
        if f.suffix == ".md":
            md.reset()
            body = md.convert(body)
            layout = meta.get("layout", "page")
        else:
            layout = meta.get("layout", "raw")
        html = env.get_template(f"{layout}.html").render(content=body, **ctx)
        if url == "/404/":
            dest = OUT / "404.html"
        else:
            dest = OUT / url.lstrip("/") / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(html)
        count += 1
    # One page per app, from src/templates/app.html and src/data/apps.json.
    apps = data["apps"]
    for i, app in enumerate(apps):
        url = f"/apps/{app['id']}/"
        page = {"url": url, "title": f"{app['name']} | Oculus Desktop", "description": app["pitch"],
                "h1": "", "lead": "", "pill": "", "back": False, "section": ""}
        ctx = {"page": page, "nav": data["nav"], "data": data, "app": app,
               "prev": apps[i - 1], "next": apps[(i + 1) % len(apps)]}
        dest = OUT / "apps" / app["id"] / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(env.get_template("app.html").render(**ctx))
        count += 1
    print(f"built {count} pages into {OUT}")


if __name__ == "__main__":
    sys.exit(main())

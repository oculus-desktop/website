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
import html as html_lib
import json
import re
import shutil
import sys
from pathlib import Path

import jinja2
import markdown
import yaml

import catalog

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = ROOT / "_site"
STATIC = ["assets", "CNAME", "downloads.json", "favicon.svg"]
TAGS = re.compile(r"<(script|style)\b.*?</\1>|<[^>]+>", re.S)
FM = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def load_data():
    d = {p.stem: json.loads(p.read_text()) for p in sorted((SRC / "data").glob("*.json"))}
    h = hashlib.md5()
    for f in ("site.css", "carousel.js", "catalog.js", "open-in-software.js"):
        h.update((ROOT / "assets" / f).read_bytes())
    d["v"] = h.hexdigest()[:8]
    d["origin"] = "https://oculusdesktop.com"
    d["downloads"] = json.loads((ROOT / "downloads.json").read_text())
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
    entries = []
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
        if url not in ("/404/", "/download/"):
            entries.append((url, page["title"], page["description"], body))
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
        html = env.get_template("app.html").render(**ctx)
        dest.write_text(html)
        count += 1
        entries.append((url, page["title"], page["description"], html.split("<main", 1)[1].split("</main>", 1)[0]))
    # The App Catalog, generated from the Flatpak index.
    listed = catalog.load(OUT)
    names = [a["name"] for a in listed]
    blank = {"h1": "", "lead": "", "pill": "", "back": False, "section": ""}
    page = {**blank, "url": "/apps/catalog/", "title": "App Catalog | Oculus Desktop",
            "description": "Every app in the Oculus Apps source, with what each one can access."}
    html = env.get_template("catalog.html").render(page=page, nav=data["nav"], data=data, apps=listed,
                                                   categories=sorted({a["category"] for a in listed}, key=lambda c: (c == "Other", c)))
    (OUT / "apps" / "catalog").mkdir(parents=True, exist_ok=True)
    (OUT / "apps" / "catalog" / "index.html").write_text(html)
    entries.append((page["url"], page["title"], page["description"], page["description"]))
    extra_urls = []
    for app in listed:
        url = f"/apps/catalog/{app['id']}/"
        name = app["name"] if names.count(app["name"]) == 1 else f"{app['name']} ({app['id']})"
        summary = html_lib.unescape(app["summary"]) or f"{html_lib.unescape(app['name'])} for Oculus Desktop."
        page = {**blank, "url": url, "title": f"{name} in the App Catalog | Oculus Desktop",
                "description": html_lib.escape(summary[:150])}
        dest = OUT / url.lstrip("/") / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(env.get_template("catalog_app.html").render(page=page, nav=data["nav"], data=data, app=app))
        extra_urls.append(url)
    count += 1 + len(listed)

    # sitemap, robots, search index
    origin = data["origin"]
    urls = sorted([u for u, *_ in entries] + extra_urls) + ["/download/"]
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{origin}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {origin}/sitemap.xml\n")
    index = []
    for u, title, desc, body in entries:
        text = re.sub(r"\s+", " ", html_lib.unescape(TAGS.sub(" ", body))).strip()
        index.append({"u": u, "t": title.split(" | ")[0], "d": desc, "x": text[:4000]})
    (OUT / "search-index.json").write_text(json.dumps(index, separators=(",", ":"), ensure_ascii=False))
    print(f"built {count} pages into {OUT}")


if __name__ == "__main__":
    sys.exit(main())

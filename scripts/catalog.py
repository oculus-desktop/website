"""The App Catalog: turn the Oculus Apps Flatpak index into data for the site.

Everything in the index (names, descriptions, icons, screenshot URLs) comes from app authors, so it is untrusted:
text is escaped here (the templates don't autoescape), descriptions keep only a few plain tags, and IDs are checked
before they are used in a path or a link.

Environment:
    CATALOG_INDEX     index URL or file (default: the public Oculus Apps index)
    CATALOG_APPS_YML  apps.yml URL or file, for which apps are preinstalled (default: flatpak-remote main)
    CATALOG_SHOTS     "0" skips downloading screenshots
"""
import base64
import configparser
import hashlib
import html
import io
import json
import os
import re
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
INDEX_URL = "https://flatpakrepo.oculusdesktop.com/index/static"
APPS_URL = "https://raw.githubusercontent.com/oculus-desktop/flatpak-remote/main/apps/apps.yml"
CACHE = ROOT / ".cache" / "catalog-shots"
APP_ID = re.compile(r"^[A-Za-z][A-Za-z0-9_-]*(\.[A-Za-z0-9_-]+)+$")
ALLOWED_TAGS = {"p", "ul", "ol", "li", "em", "code"}
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"
MAX_DOWNLOAD = 12_000_000
MAX_SHOTS = 3
SHOT_WIDTH = 1280  # pixels stored; shown at half that or less, so it stays sharp

CATEGORIES = [
    ("Audio & Video", {"AudioVideo", "Audio", "Video"}),
    ("Developer", {"Development"}),
    ("Education", {"Education"}),
    ("Games", {"Game"}),
    ("Graphics", {"Graphics"}),
    ("Internet", {"Network"}),
    ("Office", {"Office"}),
    ("Science", {"Science"}),
    ("System", {"System"}),
    ("Utilities", {"Utility"}),
]

FOLDERS = {
    "host": "Every file on the computer", "home": "Your whole home folder", "host-etc": "System settings files",
    "host-os": "System files", "xdg-documents": "Documents folder", "xdg-download": "Downloads folder",
    "xdg-music": "Music folder", "xdg-pictures": "Pictures folder", "xdg-videos": "Videos folder",
    "xdg-desktop": "Desktop folder", "xdg-public-share": "Public folder", "xdg-templates": "Templates folder",
}


def fetch(source, limit=60_000_000):
    """Read a local file or an https URL."""
    if not source.startswith("https://"):
        return Path(source).read_bytes()
    request = urllib.request.Request(source, headers={"User-Agent": "oculus-website-build"})
    with urllib.request.urlopen(request, timeout=60) as response:
        if not response.geturl().startswith("https://"):
            raise ValueError("redirected away from https")
        data = response.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"{source}: larger than {limit} bytes")
    return data


def esc(text):
    return html.escape(" ".join((text or "").split()), quote=True)


def child_text(node, tag):
    """The untranslated text of a child element."""
    for child in node.findall(tag):
        if XML_LANG not in child.attrib:
            return "".join(child.itertext()).strip()
    return ""


def clean_description(node):
    """AppStream description to safe HTML: allowed tags without attributes, everything else reduced to its text."""
    def walk(el):
        out = html.escape(el.text or "", quote=True)
        for child in el:
            if XML_LANG not in child.attrib:
                inner = walk(child)
                out += f"<{child.tag}>{inner}</{child.tag}>" if child.tag in ALLOWED_TAGS else inner
            out += html.escape(child.tail or "", quote=True)
        return out

    return "" if node is None else walk(node).strip()


def permissions(metadata):
    """Flatpak metadata to plain-language lines. Returns (lines, escapes_sandbox)."""
    parser = configparser.ConfigParser(interpolation=None, strict=False, delimiters=("=",))
    parser.optionxform = str
    try:
        parser.read_string(metadata or "")
    except configparser.Error:
        return ["Unknown"], False

    def values(key):
        return [v for v in parser.get("Context", key, fallback="").split(";") if v and not v.startswith("!")]

    session = dict(parser.items("Session Bus Policy")) if parser.has_section("Session Bus Policy") else {}
    system = dict(parser.items("System Bus Policy")) if parser.has_section("System Bus Policy") else {}
    escapes = session.get("org.freedesktop.Flatpak") in ("talk", "own")
    lines = []
    if escapes:
        lines.append("Can run any command on your computer (not sandboxed)")
    if "network" in values("shared"):
        lines.append("Network")
    others = False
    for entry in values("filesystems"):
        path, _, mode = entry.partition(":")
        name = FOLDERS.get(path.split("/")[0]) if path.split("/")[0] in FOLDERS and "/" not in path else None
        if name:
            lines.append(name + (" (read only)" if mode == "ro" else ""))
        else:
            others = True
    if others:
        lines.append("Some other folders")
    devices = values("devices")
    if "all" in devices:
        lines.append("All devices, including cameras")
    if "pulseaudio" in values("sockets"):
        lines.append("Sound, including the microphone")
    if "ssh-auth" in values("sockets"):
        lines.append("Your SSH keys, through the agent")
    if "org.freedesktop.GeoClue2" in system:
        lines.append("Your location")
    if session.get("org.freedesktop.secrets") in ("talk", "own"):
        lines.append("Saved passwords")
    return lines or ["Nothing outside its own sandbox"], escapes


def category_of(names):
    for label, members in CATEGORIES:
        if members & set(names):
            return label
    return "Other"


def human_size(count):
    if count >= 1_000_000_000:
        return f"{count / 1e9:.1f} GB"
    if count >= 1_000_000:
        return f"{count / 1e6:.0f} MB"
    return f"{max(1, round(count / 1000))} KB"


def decode_icon(labels):
    for size in ("128", "64"):
        value = labels.get(f"org.freedesktop.appstream.icon-{size}", "")
        prefix = "data:image/png;base64,"
        if value.startswith(prefix):
            try:
                data = base64.b64decode(value[len(prefix):], validate=True)
            except ValueError:
                continue
            if data.startswith(b"\x89PNG\r\n\x1a\n"):
                return data
    return None


def screenshot_urls(component):
    urls = []
    shots = component.findall("screenshots/screenshot")
    shots.sort(key=lambda s: s.get("type") != "default")
    for shot in shots:
        for image in shot.findall("image"):
            url = (image.text or "").strip()
            if image.get("type", "source") == "source" and url.startswith("https://"):
                urls.append((url, esc(child_text(shot, "caption"))))
                break
    return urls[:MAX_SHOTS]


def parse_app(labels, included):
    """One index entry to a catalog record, or None when Software would not list it."""
    ref = labels.get("org.flatpak.ref", "").split("/")
    if len(ref) != 4 or ref[0] != "app" or ref[3] != "stable" or not APP_ID.match(ref[1]):
        return None
    try:
        root = ET.fromstring(labels.get("org.freedesktop.appstream.appdata", "").encode())
    except ET.ParseError:
        return None
    component = root if root.tag == "component" else root.find("component")
    if component is None or component.get("type", "desktop") not in ("desktop", "desktop-application"):
        return None
    app_id = ref[1]
    component_id = child_text(component, "id")
    if not APP_ID.match(component_id):
        component_id = app_id
    name = child_text(component, "name") or app_id
    summary = child_text(component, "summary")
    developer = component.find("developer")
    developer = child_text(developer, "name") if developer is not None else child_text(component, "developer_name")
    license_id = child_text(component, "project_license")
    proprietary = license_id.lower().startswith(("licenseref-proprietary", "proprietary"))
    release = component.find("releases/release")
    homepage = next((u.text.strip() for u in component.findall("url")
                     if u.get("type") == "homepage" and (u.text or "").strip().startswith(("https://", "http://"))), "")
    metadata = labels.get("org.flatpak.metadata", "")
    perms, escapes = permissions(metadata)
    size = int(labels.get("org.flatpak.download-size", "0") or 0)
    extra = re.search(r"^\[Extra Data\][^\[]*?^size=(\d+)", metadata, re.M)
    if extra:
        size += int(extra.group(1))
    return {
        "id": app_id,
        "component_id": component_id,
        "name": esc(name),
        "sort": name.casefold(),
        "summary": esc(summary),
        "description": clean_description(next((d for d in component.findall("description")
                                               if XML_LANG not in d.attrib), None)),
        "developer": esc(developer),
        "license": "Proprietary" if proprietary else esc(license_id),
        "proprietary": proprietary,
        "version": esc(release.get("version", "")) if release is not None else "",
        "homepage": html.escape(homepage, quote=True),
        "category": category_of([c.text for c in component.findall("categories/category")]),
        "size": human_size(size) if size else "",
        "permissions": [html.escape(p) for p in perms],
        "unsandboxed": escapes,
        "included": app_id in included,
        "icon_data": decode_icon(labels),
        "shot_urls": screenshot_urls(component),
        "shots": [],
    }


def parse_index(index, included):
    apps = []
    for result in index["Results"]:
        for image in result.get("Images", [])[:1]:
            app = parse_app(image.get("Labels") or {}, included)
            if app:
                apps.append(app)
    return sorted(apps, key=lambda a: (a["sort"], a["id"]))


def make_shot(url):
    """Download, shrink and re-encode a screenshot, so visitors never contact the author's server."""
    cached = CACHE / (hashlib.sha256(url.encode()).hexdigest()[:24] + ".webp")
    if not cached.exists():
        image = Image.open(io.BytesIO(fetch(url, MAX_DOWNLOAD)))
        if image.width * image.height > 40_000_000:
            raise ValueError("image too large")
        image = image.convert("RGBA")
        if image.width > SHOT_WIDTH:
            image = image.resize((SHOT_WIDTH, round(image.height * SHOT_WIDTH / image.width)), Image.LANCZOS)
        CACHE.mkdir(parents=True, exist_ok=True)
        for quality in (88, 75, 60, 45):
            buffer = io.BytesIO()
            image.save(buffer, "WEBP", quality=quality, method=4)
            if buffer.tell() <= 390_000:
                break
        cached.write_bytes(buffer.getvalue())
    with Image.open(cached) as image:
        return cached, image.width, image.height


def load(out):
    """Fetch the catalog and write its icons and screenshots under `out`. Raises when the index can't be read."""
    index = json.loads(fetch(os.environ.get("CATALOG_INDEX", INDEX_URL)))
    listed = yaml.safe_load(fetch(os.environ.get("CATALOG_APPS_YML", APPS_URL)))["apps"]
    apps = parse_index(index, {a["id"] for a in listed if a.get("default")})
    if not apps:
        raise ValueError("the app index lists no apps")
    folder = out / "assets" / "catalog"
    folder.mkdir(parents=True, exist_ok=True)
    for app in apps:
        data = app.pop("icon_data")
        if data:
            (folder / f"{app['id']}.png").write_bytes(data)
        app["icon"] = f"/assets/catalog/{app['id']}.png" if data else "/assets/logo.svg"

    def shots_for(app):
        if os.environ.get("CATALOG_SHOTS") == "0":
            return
        for number, (url, caption) in enumerate(app["shot_urls"], 1):
            try:
                path, width, height = make_shot(url)
            except Exception as error:  # a dead or odd screenshot link must not stop the site
                print(f"catalog: {app['id']}: skipped a screenshot ({type(error).__name__})")
                continue
            name = f"{app['id']}-{number}.webp"
            (folder / name).write_bytes(path.read_bytes())
            shown = min(640, width // 2) if width >= 800 else width // 2
            app["shots"].append({"src": f"/assets/catalog/{name}", "w": shown,
                                 "h": round(height * shown / width), "alt": caption or f"{app['name']} screenshot"})

    with ThreadPoolExecutor(8) as pool:
        list(pool.map(shots_for, apps))
    return apps

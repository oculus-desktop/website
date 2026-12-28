"""What Oculus Desktop is made of, for /open-source/packages/.

The package lists come from what is published: the OS image's `org.oculus.packages` label (read from the registry,
without downloading the image) and flatpak-remote's lists for the App Platform and SDK. src/data/packages.yaml holds
the hand-written reasons and groups. Every name and version is escaped here (the templates don't autoescape).

Environment:
    PACKAGES_IMAGE_CONFIG    file with the image's config JSON (default: read from ghcr.io)
    PACKAGES_FLATPAK_REMOTE  folder or https URL of flatpak-remote (default: its main branch)
"""
import base64
import gzip
import html
import json
import os
import urllib.request
from pathlib import Path

import yaml

from catalog import fetch

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = "https://ghcr.io"
IMAGE = "oculus-desktop/os-image"
TAG = "27.0"
FLATPAK_REMOTE = "https://raw.githubusercontent.com/oculus-desktop/flatpak-remote/main"
UNDESCRIBED = "Not yet described."
INDEXES = ("application/vnd.oci.image.index.v1+json", "application/vnd.docker.distribution.manifest.list.v2+json")
MANIFESTS = ("application/vnd.oci.image.manifest.v1+json", "application/vnd.docker.distribution.manifest.v2+json")


def registry_json(path, token):
    request = urllib.request.Request(f"{REGISTRY}/v2/{IMAGE}/{path}",
                                     headers={"User-Agent": "oculus-website-build", "Accept": ", ".join(INDEXES + MANIFESTS)})
    # Blobs redirect to a storage host, which must not get the token
    request.add_unredirected_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.loads(response.read(20_000_000))


def image_config():
    source = os.environ.get("PACKAGES_IMAGE_CONFIG")
    if source:
        return json.loads(Path(source).read_bytes())
    token = json.loads(fetch(f"{REGISTRY}/token?service=ghcr.io&scope=repository:{IMAGE}:pull"))["token"]
    manifest = registry_json(f"manifests/{TAG}", token)
    if manifest.get("mediaType") in INDEXES:
        digest = next(m["digest"] for m in manifest["manifests"] if m["platform"]["architecture"] == "amd64")
        manifest = registry_json(f"manifests/{digest}", token)
    return registry_json(f"blobs/{manifest['config']['digest']}", token)


def label_lines(labels, name):
    value = labels.get(name)
    return gzip.decompress(base64.b64decode(value)).decode().splitlines() if value else []


def runtime_file(path):
    base = os.environ.get("PACKAGES_FLATPAK_REMOTE", FLATPAK_REMOTE)
    lines = fetch(f"{base.rstrip('/')}/{path}").decode().splitlines()
    return [line.strip() for line in lines if line.strip() and not line.startswith("#")]


def versions(path):
    return dict(line.split(None, 1) for line in runtime_file(path))


def entry(name, version):
    # An EVR's epoch and dist tag say nothing to a reader
    version = version.split(":", 1)[-1].split("-", 1)[0]
    return {"name": html.escape(name), "version": html.escape(version)}


def classify_os(installed, origins, data, warn):
    """installed: {name: EVR}; origins: {name: vendor} for what isn't Fedora's (empty on older images)."""
    changed_in = {p: c for c in data["changed"] for p in c["packages"]}
    built_in = {p: b for b in data["built"] for p in b["packages"]}
    other_in = {p: o["source"] for o in data["others"] for p in o["packages"]}
    ours, changed, built, others, fedora = [], {}, {}, {}, []
    for name, evr in sorted(installed.items(), key=lambda i: i[0].lower()):
        if name == "gpg-pubkey":
            continue
        if name in other_in:
            others.setdefault(other_in[name], []).append(name)
        elif name.startswith("oculus-"):
            ours.append(name)
        elif name in built_in:
            built.setdefault(built_in[name]["why"], []).append(name)
        elif name in changed_in or ".oculus" in evr:
            item = changed_in.get(name)
            if not item:
                warn(f"{name} is rebuilt by Oculus and has no entry")
            key = item["spec"] if item else name
            changed.setdefault(key, {"why": item["why"] if item else UNDESCRIBED, "spec": item and item["spec"],
                                     "names": [], "version": entry(name, evr)["version"]})["names"].append(name)
        elif origins.get(name, "Fedora Project") != "Fedora Project":
            warn(f"{name} comes from {origins[name]} and has no entry")
            others.setdefault(UNDESCRIBED, []).append(name)
        else:
            fedora.append(entry(name, evr))

    def names(items):
        return ", ".join(html.escape(i) for i in items)

    changed_rows = []
    for key in sorted(changed):
        row = changed[key]
        first = row["names"][0] if not row["spec"] else row["spec"].removeprefix("oculus-")
        rest = [n for n in row["names"] if n != first]
        changed_rows.append({"name": html.escape(first), "also": names(rest), "why": html.escape(row["why"]),
                             "version": row["version"], "spec": html.escape(row["spec"] or "")})

    left = {n.removeprefix("oculus-") for n in ours}
    sections = []
    for section in data["shipped"]:
        groups = []
        for title, members in section["groups"].items():
            present = [m for m in members if m in left]
            left -= set(present)
            if present:
                groups.append({"title": title, "names": names(present)})
        if groups:
            sections.append({"title": section["title"], "note": section.get("note", ""), "groups": groups})
    if left:
        for name in sorted(left):
            warn(f"oculus-{name} is in no group")
        sections.append({"title": UNDESCRIBED, "note": "", "groups": [{"title": "Other", "names": names(sorted(left))}]})

    return {
        "fedora": fedora,
        "changed": changed_rows,
        "shipped": sections,
        "built": [{"names": names(built[b["why"]]), "why": html.escape(b["why"])} for b in data["built"] if b["why"] in built],
        "others": [{"source": html.escape(source), "names": names(items)} for source, items in others.items()],
        "counts": {"total": len(fedora) + sum(map(len, [ours, *built.values(), *others.values()]))
                            + sum(len(r["names"]) for r in changed.values()),
                   "fedora": len(fedora), "changed": sum(len(r["names"]) for r in changed.values()),
                   "shipped": len(ours) + sum(map(len, built.values())), "others": sum(map(len, others.values()))},
    }


def classify_runtime(runtimes, data, warn):
    """runtimes: {"Platform": (versions, names Oculus lists as added from its own repo), "SDK": ...}."""
    def base(name):
        return name.removesuffix("-devel")

    changed_in = {p: c for c in data["changed"] for p in c["packages"]}
    shipped_in = {p: s for s in data["runtime_shipped"] for p in s["packages"]}
    result = {"counts": {}, "fedora": {}}
    changed, shipped = {}, {}
    for label, (installed, listed) in runtimes.items():
        listed = {base(n) for n in listed}
        rebuilt = {changed_in[n]["spec"] for n in listed if n in changed_in}
        fedora, counts = [], {"fedora": 0, "changed": 0, "shipped": 0}
        for name, version in sorted(installed.items(), key=lambda i: i[0].lower()):
            plain = base(name)
            item = changed_in.get(plain)
            if plain in shipped_in or plain.startswith("oculus-"):
                counts["shipped"] += 1
                shipped.setdefault(plain, set()).add(label)
                if plain not in shipped_in:
                    warn(f"{plain} is in the {label} and has no entry")
            elif item and item["spec"] in rebuilt:
                counts["changed"] += 1
                changed.setdefault(item["spec"], {"item": item, "names": set(), "in": set()})
                changed[item["spec"]]["names"].add(plain)
                changed[item["spec"]]["in"].add(label)
            elif plain in listed:
                warn(f"{plain} is added to the {label} by Oculus and has no entry")
                counts["changed"] += 1
                changed.setdefault(plain, {"item": None, "names": {plain}, "in": set()})["in"].add(label)
            else:
                counts["fedora"] += 1
                fedora.append(entry(name, version))
        counts["total"] = len(installed)
        result["counts"][label] = counts
        result["fedora"][label] = fedora

    def names(items):
        return ", ".join(html.escape(i) for i in sorted(items))

    result["changed"] = [{"names": names(row["names"]), "in": ", ".join(sorted(row["in"])),
                          "why": html.escape(row["item"]["why"] if row["item"] else UNDESCRIBED),
                          "spec": html.escape(row["item"]["spec"]) if row["item"] else ""}
                         for _, row in sorted(changed.items())]
    result["shipped"] = []
    described = set()
    for item in data["runtime_shipped"]:
        present = [p for p in item["packages"] if p in shipped]
        described |= set(present)
        if present:
            result["shipped"].append({"names": ", ".join(present), "what": html.escape(item["what"])})
    for name in sorted(set(shipped) - described):
        result["shipped"].append({"names": html.escape(name), "what": UNDESCRIBED})
    return result


def load():
    """Fetch the lists and sort them. Raises when a source can't be read."""
    data = yaml.safe_load((ROOT / "src" / "data" / "packages.yaml").read_text())

    def warn(message):
        print(f"packages: {message} (src/data/packages.yaml)")

    config = image_config()
    labels = config["config"]["Labels"]
    installed = dict(line.split(" ", 1) for line in label_lines(labels, "org.oculus.packages"))
    if not installed:
        raise ValueError("the image has no package list")
    origins = dict(line.split("\t")[:2] for line in label_lines(labels, "org.oculus.package-origins"))
    runtime = classify_runtime(
        {"Platform": (versions("state/platform-versions.txt"), runtime_file("runtime/oculus-platform-packages.txt")),
         "SDK": (versions("state/runtime-versions.txt"), runtime_file("runtime/oculus-sdk-packages.txt"))},
        data, warn)
    # "!name" takes the library without its dependencies
    added = [n.lstrip("!") for n in runtime_file("runtime/oculus-platform-fedora-packages.txt")]
    runtime["added"] = ", ".join(html.escape(n) for n in sorted(added, key=str.lower))
    return {
        "os": classify_os(installed, origins, data, warn),
        "runtime": runtime,
        "version": html.escape(labels.get("org.opencontainers.image.version", "")),
        "date": html.escape(config.get("created", "")[:10]),
    }

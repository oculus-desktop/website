#!/usr/bin/env python3
"""Write assets/platform-libraries.txt: how the Oculus Platform's libraries differ from elementary's.

usage: tools/platform-diff.py [--elementary 9.1] [--oculus 27.0]

Both runtimes must be installed. To keep elementary's out of your own installation, point
FLATPAK_USER_DIR at a throwaway folder and install it there with --user.
Run it on the host, then check the tables of src/pages/developers/apps/platform/index.md against the output.
"""
import argparse
import re
import subprocess
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets" / "platform-libraries.txt"


def files_of(ref):
    location = subprocess.run(["flatpak", "info", "--show-location", ref],
                              check=True, capture_output=True, text=True).stdout.strip()
    return Path(location) / "files"


def libraries(files):
    """(versioned libraries of the library directory, the names of every library below it)"""
    versioned, anywhere = {}, set()
    for libdir in (files / "lib64", files / "lib" / "x86_64-linux-gnu"):
        if not libdir.is_dir():
            continue
        for path in libdir.rglob("lib*.so*"):
            anywhere.add(path.name.split(".so")[0])
            match = re.fullmatch(r"(lib.+?)\.so\.(\d+)", path.name)
            if match and path.parent == libdir:
                versioned.setdefault(match[1], set()).add(int(match[2]))
    return versioned, anywhere


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--elementary", default="9.1")
    parser.add_argument("--oculus", default="27.0")
    args = parser.parse_args()
    theirs, their_names = libraries(files_of(f"io.elementary.Platform//{args.elementary}"))
    ours, our_names = libraries(files_of(f"com.oculusdesktop.Platform//{args.oculus}"))

    missing = sorted(name for name in theirs if name not in our_names)
    added = sorted(name for name in ours if name not in their_names)
    changed = [f"{name}: {', '.join(map(str, sorted(theirs[name])))} -> {', '.join(map(str, sorted(ours[name])))}"
               for name in sorted(theirs.keys() & ours.keys()) if not theirs[name] & ours[name]]

    lines = [f"Libraries: com.oculusdesktop.Platform {args.oculus} compared with io.elementary.Platform {args.elementary}",
             "x86_64. Made by tools/platform-diff.py.", ""]
    for title, items in ((f"Only in elementary ({len(missing)})", missing),
                         (f"Only in Oculus ({len(added)})", added),
                         (f"Different soname version, elementary -> Oculus ({len(changed)})", changed)):
        lines += [title, "-" * len(title), *items, ""]
    OUT.write_text("\n".join(lines))
    print(f"{OUT}: {len(missing)} only elementary, {len(added)} only Oculus, {len(changed)} changed")


if __name__ == "__main__":
    main()

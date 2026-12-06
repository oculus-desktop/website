#!/usr/bin/env python3
"""Type ASCII text into a libvirt guest with `virsh send-key`.

usage: typekeys.py DOMAIN "text"     (add --enter to press Return at the end)
"""
import subprocess
import sys
import time

BASE = {
    " ": "SPACE", ".": "DOT", ",": "COMMA", "/": "SLASH", ";": "SEMICOLON", "'": "APOSTROPHE",
    "-": "MINUS", "=": "EQUAL", "\\": "BACKSLASH", "`": "GRAVE", "[": "LEFTBRACE", "]": "RIGHTBRACE",
}
SHIFT = {
    ":": "SEMICOLON", '"': "APOSTROPHE", "_": "MINUS", "+": "EQUAL", "|": "BACKSLASH", "~": "GRAVE",
    "<": "COMMA", ">": "DOT", "?": "SLASH", "{": "LEFTBRACE", "}": "RIGHTBRACE",
    "!": "1", "@": "2", "#": "3", "$": "4", "%": "5", "^": "6", "&": "7", "*": "8", "(": "9", ")": "0",
}


def keys_for(ch):
    if ch.isdigit():
        return [f"KEY_{ch}"]
    if ch.islower():
        return [f"KEY_{ch.upper()}"]
    if ch.isupper():
        return ["KEY_LEFTSHIFT", f"KEY_{ch}"]
    if ch in BASE:
        return [f"KEY_{BASE[ch]}"]
    if ch in SHIFT:
        return ["KEY_LEFTSHIFT", f"KEY_{SHIFT[ch]}"]
    raise SystemExit(f"unsupported character: {ch!r}")


def main():
    args = [a for a in sys.argv[1:] if a != "--enter"]
    dom, text = args[0], args[1]
    for ch in text:
        subprocess.run(["virsh", "send-key", dom, *keys_for(ch)], check=True, stdout=subprocess.DEVNULL)
        time.sleep(0.06)
    if "--enter" in sys.argv:
        subprocess.run(["virsh", "send-key", dom, "KEY_ENTER"], check=True, stdout=subprocess.DEVNULL)


if __name__ == "__main__":
    main()

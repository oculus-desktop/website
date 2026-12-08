---
title: 'Develop | Oculus Desktop'
description: 'How to contribute code to Oculus Desktop: the repositories, how changes are made, and how to work on the website.'
section: involved
h1: 'Develop'
lead: 'Where the code lives and how to change it.'
---

## The repositories

All under [github.com/oculus-desktop](https://github.com/oculus-desktop):

| Repository | What it is |
|---|---|
| <code>os-image</code> | The system image |
| <code>installer</code> | The installer |
| <code>packages</code> | Package sources |
| <code>flatpak-remote</code> | The Oculus Apps source |
| <code>docs</code> | Documentation and decisions |
| <code>website</code> | This website |
| <code>oculus-code</code> | The Code editor |
| <code>oculus-quill</code> | The Quill word processor |
| <code>oculus-keyring</code> | Saved passwords |
| <code>oculus-tailscale</code> | Tailscale integration |
| <code>oculus-settings-*</code> | One repository for each settings panel |

## How a change is made

1. Fork the repository and make a branch.
2. Write your change, and use [Conventional Commits](https://www.conventionalcommits.org/) for messages.
3. Sign off your commits with <code>git commit -s</code>.
4. Open a pull request and say how you tested it.

## Working on the website

The site is a small static generator. You need Python 3.

```
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/build.py
.venv/bin/python scripts/check.py
python3 -m http.server -d _site 8080
```

Then open <code>http://localhost:8080</code>.

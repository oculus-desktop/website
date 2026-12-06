---
title: 'Releases | Oculus Desktop'
description: 'The latest Oculus Desktop release, with its download files and checksums.'
h1: 'Releases'
lead: 'The newest published release.'
---

## {{ data.downloads.version }}

Released {{ data.downloads.date }}. Download it from the [download page](/download/), which also shows how to verify it.

| File | SHA-256 |
|---|---|
{%- for f in data.downloads.files %}
| [{{ f.name }}]({{ f.url }}) | <code>{{ f.sha256 }}</code> |
{%- endfor %}

System image: <code>{{ data.downloads.image }}</code>

All releases and their notes are on [GitHub](https://github.com/oculus-desktop/installer/releases).

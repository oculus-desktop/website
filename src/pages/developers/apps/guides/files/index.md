---
title: 'Files guide | Oculus Desktop'
description: 'Open, save and drop files from a sandboxed Oculus app, including files on cloud drives.'
section: appdev
h1: 'Files'
lead: 'Open and save files, including cloud drives, from the sandbox.'
back: /developers/apps/guides/
---

Use `Gtk.FileDialog`. The chooser runs outside your app's sandbox and hands back only what the person picked, so you need no file system permission. Read and write with GIO's async calls, which work for local and cloud files and don't freeze the window.

{{ example("files/src/Application.vala", "vala") }}

See also: [Opening, saving and closing](/developers/hig/#opening-saving-and-closing).

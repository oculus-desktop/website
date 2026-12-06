---
title: 'Developers | Oculus Desktop'
description: 'Oculus Desktop for developers: Podman and Toolbox on the system, tools in containers, and a system image you can read and build on.'
h1: 'Oculus for developers'
lead: 'A workstation you can''t easily break, with your tools kept where they belong: in containers.'
---

## What's included

- **Terminal** with tabs and search, on the dock.
- **Podman**, for rootless containers. Version 6.2 in this release.
- **Toolbox**, for a normal development environment inside a container.
- <code>bootc</code>, for looking at and managing the system image.

Git is not installed on the system itself. Use it inside a toolbox or a container, or from your editor.

![Terminal running podman and bootc](/assets/shots/apps-terminal-main-dark-2x.webp){ width=1040 height=716 loading=lazy }

## See what you are running

```
sudo bootc status
```

This shows the booted image and any staged update. It needs administrator rights.

## Keep the system clean

The system root is read-only, so tools you install for a project don't change it. Put toolchains in a toolbox, in a container, or in your home folder, and throw them away when you are done.

## Read it, build it

The system image is published at <code>ghcr.io/oculus-desktop/os-image</code>, and its source, the installer and the website are all on [GitHub](https://github.com/oculus-desktop). See [Open source](/open-source/).

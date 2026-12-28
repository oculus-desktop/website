---
title: 'Open source | Oculus Desktop'
description: 'Oculus Desktop is open source and built in the open on GitHub: the system image, installer, app source and this website.'
h1: 'Open source, built in the open'
lead: 'Everything that makes up Oculus Desktop is developed in public, so you can read it, build it and improve it.'
---

## Where the source lives

All repositories are under [github.com/oculus-desktop](https://github.com/oculus-desktop), including the system image (<code>os-image</code>), the installer, the package sources, the app remote, the documentation and this website. Releases are built in public CI and signed.

## What it's made of

[What's in Oculus Desktop](/open-source/packages/) lists every package: what comes from Fedora, what we change and why, and what we ship ourselves.

## Decisions in writing

Design decisions are recorded in the [documentation repository](https://github.com/oculus-desktop/docs), so you can see why things are the way they are.

## What is not open source

Be aware of these exceptions:

- **NVIDIA's graphics driver**, on computers with NVIDIA hardware, is proprietary.
- **Extra media codecs** are an opt-in download and are not part of the base system.
- **Some optional apps** in Software, such as Claude and Antigravity IDE, are proprietary. The [App Catalog](/apps/catalog/) marks them.

## Join in

See [Get Involved](/get-involved/). To thank the projects we build on, see [Credits](/credits/).

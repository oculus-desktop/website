---
title: 'Build and run an app | Oculus Desktop'
description: 'Project layout, the Flatpak manifest, and how to build, run and debug an Oculus app.'
section: appdev
h1: 'Build and run'
lead: 'Meson builds your code; Flatpak Builder packages it.'
---

## Project layout

```text
hello/
  io.github.yourname.hello.yml    Flatpak manifest
  meson.build
  src/Application.vala
  data/hello.desktop
  data/hello.metainfo.xml
  data/icon.svg
```

Pick a reverse-domain app ID you control, such as `io.github.yourname.hello`. Use it everywhere. [Your first app](../guides/first-app/) has every one of these files.

## The manifest

{{ example("first-app/io.github.yourname.hello.yml", "yaml") }}

## Build, install and run

From the project folder:

```bash
flatpak run org.flatpak.Builder --user --install --force-clean build-dir io.github.yourname.hello.yml
```

```bash
flatpak run io.github.yourname.hello
```

Keep `build-dir/` and `.flatpak-builder/` out of version control.

## Debug

Show debug messages:

```bash
flatpak run --env=G_MESSAGES_DEBUG=all io.github.yourname.hello
```

Open GTK Inspector with your app:

```bash
flatpak run --env=GTK_DEBUG=interactive io.github.yourname.hello
```

Remove your test build:

```bash
flatpak uninstall --user io.github.yourname.hello
```

## Dependencies and permissions

- Add libraries the Platform lacks as extra modules in the manifest, with pinned sources.
- Builds run without network access. List every download in `sources` (for Rust, generate `cargo-sources.json` and add the [`rust-stable` extension](/developers/apps/platform/#sdk-extensions)).
- Ask for as little as possible. Open and save files through the [file chooser](../guides/files/), not `--filesystem=home`.

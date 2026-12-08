---
title: 'Your first app | Oculus Desktop'
description: 'Write, build and run a first Granite 9 app for Oculus Desktop in Vala.'
section: appdev
h1: 'Your first app'
lead: 'A window, a header bar and a welcome screen.'
back: /developers/apps/guides/
---

Create the project layout from [Build and run](/developers/apps/build/), after [setting up](/developers/apps/setup/).

## The code

<p class="filename">src/Application.vala</p>

{{ example("first-app/src/Application.vala", "vala") }}

`Granite.init ()` loads the stylesheet and follows the system's light or dark style.

## The build files

<p class="filename">meson.build</p>

{{ example("first-app/meson.build", "meson") }}

<p class="filename">io.github.yourname.hello.yml</p>

{{ example("first-app/io.github.yourname.hello.yml", "yaml") }}

## What the system shows

<p class="filename">data/hello.desktop</p>

{{ example("first-app/data/hello.desktop", "ini") }}

<p class="filename">data/hello.metainfo.xml</p>

{{ example("first-app/data/hello.metainfo.xml", "xml") }}

<p class="filename">data/icon.svg</p>

{{ example("first-app/data/icon.svg", "xml") }}

Keep the icon: Flatpak Builder fails the build when an app with metadata has none.

## Build and run

```bash
flatpak run org.flatpak.Builder --user --install --force-clean build-dir io.github.yourname.hello.yml
```

```bash
flatpak run io.github.yourname.hello
```

See also: [Name, launcher and icons](/developers/hig/#name-launcher-and-icons).

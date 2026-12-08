---
title: 'Icons and metadata guide | Oculus Desktop'
description: 'The metadata file, desktop file and icon that describe an Oculus app before it is installed.'
section: appdev
h1: 'Icons and metadata'
lead: 'What people see before they install.'
back: /developers/apps/guides/
---

Three files describe your app. Name each after your app ID when you install it, as [your first app](/developers/apps/guides/first-app/) does.

## Metadata

Software shows this file's name, summary, description, screenshots and release notes.

{{ example("first-app/data/hello.metainfo.xml", "xml") }}

Before you [publish](/developers/apps/publish/), add:

- **Screenshots** of your app's window, at public addresses.
- A **content rating**. The empty `oars-1.1` rating above means nothing to warn about; the [OARS generator](https://hughsie.github.io/oars/) writes one for you otherwise.
- A **release** entry for each version.
- Links, such as `<url type="bugtracker">` and `<url type="donation">`.

```xml
<screenshots>
  <screenshot type="default">
    <image>https://example.com/screenshots/main.png</image>
    <caption>The main window</caption>
  </screenshot>
</screenshots>
```

## Desktop file

This puts your app in the Applications menu and the dock.

{{ example("first-app/data/hello.desktop", "ini") }}

## Icon

Install an SVG to `share/icons/hicolor/scalable/apps/`, or PNGs at 64 and 128 pixels. For a sharp result at small sizes, draw each size.

## Check them

```bash
appstreamcli validate data/hello.metainfo.xml
```

```bash
desktop-file-validate data/hello.desktop
```

See also: [Name, launcher and icons](/developers/hig/#name-launcher-and-icons).

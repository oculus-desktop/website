---
title: 'What is in the Oculus SDK | Oculus Desktop'
description: 'The libraries and build tools in com.oculusdesktop.Sdk and com.oculusdesktop.Platform 27.0.'
section: appdev
h1: 'What''s in the SDK'
lead: 'com.oculusdesktop.Sdk and com.oculusdesktop.Platform, version 27.0.'
---

Your app runs on the **Platform** and is built with the **SDK**. Both are based on Fedora's Flatpak runtime, with Oculus's libraries, stylesheet and icons added.

## Libraries

| Library | Version | Use it for |
|---|---|---|
| GTK | 4.24 (and 3.24) | The toolkit |
| Granite | 9.0 (`granite-9`) | **Use this for new apps** |
| Granite | 7.9 (`granite-7`), 6.3 (`granite`) | Existing GTK 4 and GTK 3 apps |
| libadwaita | 1.10 | Adaptive layout widgets |
| libhandy | 1.8 | GTK 3 apps |
| GLib / GIO | 2.90 | Files, settings, D-Bus, notifications |
| libportal | 0.11 | Sandbox-safe system features |

Also: WebKitGTK (6.0 and 4.1), libsoup (3 and 2), GtkSourceView, VTE (GTK 3 only), libshumate (maps), Evolution Data Server, gtkmm 4.

## Build tools

Vala 0.56, Meson, Ninja, CMake, GCC 16, Clang, Rust and Cargo, Blueprint, GJS, Python, Git.

Versions are as of December 2026. The runtime is rebuilt as Fedora and Oculus update, so minor versions move forward within 27.0.

## Not included

Node.js, Go, .NET and the Java Development Kit. Add them with a [Fedora SDK extension](/developers/apps/platform/#sdk-extensions). Freedesktop SDK extensions don't work with this SDK.

See how this SDK [differs from elementary's](/developers/apps/platform/).

## Check for yourself

Open a shell in the SDK and ask it:

```bash
flatpak run --command=bash com.oculusdesktop.Sdk//27.0
```

```bash
pkg-config --modversion granite-9 gtk4
```

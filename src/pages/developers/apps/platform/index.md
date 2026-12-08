---
title: 'Differences from elementary | Oculus Desktop'
description: 'APIs, portals, D-Bus names and desktop behavior that differ between Oculus Desktop and elementary OS.'
section: appdev
h1: 'Differences from elementary'
lead: 'What changes when your app runs on Oculus.'
---

Most apps need no changes. These are compared with elementary's current development code.

## Runtime

- `com.oculusdesktop.Platform` 27.0 replaces `io.elementary.Platform`. It's built on Fedora.
- Granite 6, 7 and 9 are all included. Granite's API is the same as upstream.
- WebKitGTK 4.0 isn't available. Use **WebKitGTK 6.0** (`webkitgtk-6.0`) in GTK 4 apps, or **4.1** (`webkit2gtk-4.1`) in GTK 3 apps. Both use libsoup 3.
- Freedesktop SDK extensions aren't available.
- No paid apps or AppCenter payments.

## Renamed IDs

Oculus's own apps use `com.oculusdesktop.*` instead of `io.elementary.*` for app and desktop IDs and for most of their D-Bus names and object paths. For example, the dock is `com.oculusdesktop.dock` and AppCenter is `com.oculusdesktop.software`.

**Unchanged:** the settings schemas inherited from elementary, the Pantheon Wayland protocols, `io.elementary.Contractor`, some internal `io.elementary.*` and `org.pantheon.*` D-Bus names, and `XDG_CURRENT_DESKTOP=Pantheon`.

## Portals

| Portal | On Oculus |
|---|---|
| GlobalShortcuts | Added. A dialog asks the person to allow your app's shortcuts. Press and release are both reported, so push-to-talk works. Check which keys were actually bound. |
| InputCapture | Added. |
| Print | Oculus's own backend, with the GTK print dialog. |
| Secret | Provided by oo7. |
| File chooser | Also shows network and cloud drives. |

There is no RemoteDesktop portal.

## Wayland

Gala supports `xdg-decoration`. If your toolkit asks for server-side title bars (as many non-GTK toolkits do), Oculus draws them. GTK apps keep their own header bars.

## Tray icons

Oculus shows StatusNotifierItem tray icons and their menus. Hovering shows the item's title; the `ToolTip` property, overlay icons and labels aren't shown. A Flatpak needs `--talk-name=org.kde.StatusNotifierWatcher`. Still prefer notifications and dock badges.

## D-Bus

- The dock has `AddLauncher`, `RemoveLauncher` and `ListLaunchers` on the interface `com.oculusdesktop.dock.items`, at `/com/oculusdesktop/dock` on the bus name `com.oculusdesktop.dock`. Launchers are desktop file IDs, such as `io.github.yourname.hello.desktop`.
- `org.gnome.Shell` accelerators now have `AcceleratorDeactivated`, for grabs that ask for it. Prefer the GlobalShortcuts portal.
- Dock badges and progress work as on elementary.

## Cloud drives

Google Drive and OneDrive appear through GNOME Online Accounts. Use the file chooser or GIO and they work like other files. Google Docs, Sheets and Slides are read-only exports.

## Desktop behavior

- While a game that uses GameMode runs, window animations and blur are off.
- The dock lists each app's recent files, from the system's recent files.
- People can add a minimize button in Settings.

## Plug-ins and system extensions

Panel, Settings and Gala plug-ins are libraries the system loads, not Flatpak apps, so they can't be listed in Oculus Software.

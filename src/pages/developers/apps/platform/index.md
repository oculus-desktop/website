---
title: 'Differences from elementary | Oculus Desktop'
description: 'How Oculus Platform 27.0 differs from elementary Platform 9.1: libraries, extensions, portals, Wayland protocols, D-Bus names and desktop behavior.'
section: appdev
h1: 'Differences from elementary'
lead: 'What changes when your app runs on Oculus.'
---

Most GTK and Granite apps need no changes: build against `com.oculusdesktop.Platform` 27.0 instead of `io.elementary.Platform`. This page lists what is different, compared with **elementary Platform 9.1**.

Check these first:

- **You bundle or ship prebuilt binaries:** OpenSSL, FFmpeg and Python have [new major versions](#new-major-versions).
- **You build Rust or use Clang:** add an [SDK extension](#sdk-extensions).
- **You use a Freedesktop extension:** use a [Fedora SDK extension](#sdk-extensions) instead.
- **You use libgamemode, aspell or nuspell:** they're [not in the runtime](#not-in-oculus).
- **You use Pantheon's own Wayland protocol:** Flatpak apps [don't see it](#hidden-from-flatpak-apps).
- **You call a `io.elementary.*` D-Bus name:** it may be [renamed](#d-bus).

[TOC]

## Runtime

| | elementary 9.1 | Oculus 27.0 |
|---|---|---|
| Platform and SDK | `io.elementary.Platform`, `io.elementary.Sdk` | `com.oculusdesktop.Platform`, `com.oculusdesktop.Sdk` |
| Built on | GNOME 51 runtime | Fedora 45 Flatpak runtime |
| C library | glibc 2.44 | glibc 2.44 |
| Library folder | `/usr/lib/x86_64-linux-gnu` | `/usr/lib64` |
| Python | 3.14 | 3.15 |
| Extensions | Freedesktop's | Fedora's, plus Oculus's own |

Don't write `/usr/lib/x86_64-linux-gnu` into scripts or build files. Ask `pkg-config` where a library is.

To switch, change these three lines of your Flatpak manifest:

```yaml
runtime: com.oculusdesktop.Platform
runtime-version: "27.0"
sdk: com.oculusdesktop.Sdk
```

## Libraries

### Versions

| Library | elementary 9.1 | Oculus 27.0 |
|---|---|---|
| Granite 9 (`granite-9`) | Not included | 9.0.0 |
| Granite 7 (`granite-7`) | 7.8.1 | 7.9.0 |
| Granite 6 (`granite`) | 6.2.0 | 6.3.0 |
| GTK 4 | 4.24.0 | 4.24.2 |
| GTK 3 | 3.24.52 | 3.24.52 |
| libadwaita | 1.10.0 | 1.10.0 |
| GLib | 2.90.0 | 2.90.1 |
| GtkSourceView 5 | 5.21 | 5.22 |
| WebKitGTK (`webkitgtk-6.0`, `webkit2gtk-4.1`) | 2.54.0 | 2.54.3 |
| libsoup 3 | 3.7.3 | 3.8.1 |
| GStreamer | 1.28.6 | 1.28.9 |
| PipeWire | 1.6.8 | 1.6.12 |
| SDL 3 | 3.4.14 | 3.4.20 |
| libportal | 0.11.0 | 0.11.0 |
| wayland-protocols | 1.49 | 1.50 |

Granite's API is the same as upstream. Oculus versions are from December 2026 and move forward within 27.0 as Fedora and Oculus update.

### New major versions

Anything compiled against the elementary runtime that links to these must be rebuilt.

| Library | elementary 9.1 | Oculus 27.0 |
|---|---|---|
| OpenSSL (`libssl`, `libcrypto`) | 3 | 4 |
| FFmpeg `libavcodec`, `libavformat`, `libavdevice` | 62 | 63 |
| FFmpeg `libavutil` | 60 | 61 |
| FFmpeg `libavfilter` | 11 | 12 |
| FFmpeg `libswresample`, `libswscale` | 6, 9 | 7, 10 |
| Python (`libpython`) | 3.14 | 3.15 |

A few lower-level libraries also differ: `libassuan`, `libnsl`, `libtheora`, `libSvtAv1Enc`, `libverto`, `libwget` and Abseil.

### Added in Oculus

| Area | Libraries |
|---|---|
| Toolkits | Granite 9, libhandy 1.8, gtkmm 4, Clutter and Cogl. Qt 6 is present at run time, but the SDK has no Qt headers. |
| Widgets | VTE (GTK 3), libghostty-gtk (a GTK 4 terminal), GtkSourceView 4, libspelling, GtkSpell, libshumate (maps), libmks (virtual machine display), GooCanvas |
| Personal data | Evolution Data Server, folks, libical, GNOME Online Accounts, libgweather, AccountsService |
| Files and software | libgit2, libarchive helpers, AppStream, libpeas 1 and 2, EditorConfig |
| Network | libsoup 2.4, Samba client, LDAP, libssh and libssh2, GUPnP and GSSDP, ZeroMQ, RabbitMQ |
| Media and images | ImageMagick 7, Poppler, DjVuLibre, OpenEXR, LibRaw, FluidSynth, Tesseract (text recognition), eSpeak NG, and many more codecs |
| GStreamer | About 50 more plug-ins, such as AC-3, DTS, MPEG-2, DVD, AAC, SBC, LDAC, SRT and OpenH264 |
| System | libcanberra (sounds), libinput, TPM 2.0 (tss2), ONNX Runtime |

### Not in Oculus

| elementary library | On Oculus |
|---|---|
| `libgamemode`, `libgamemodeauto` | Use the GameMode portal |
| aspell, nuspell | Use Enchant or libspelling. Hunspell is included. |
| `libjq`, `libp11`, WildMIDI, ministream | Bundle it if you need it |
| glslang and SPIRV libraries | Bundle it if you need it |
| AppArmor, BPF and tracing libraries | No replacement. Oculus uses SELinux. |

The GStreamer plug-ins `hlssink3`, `rsrtp`, `spotify`, `wildmidi` and `monoscope` are also missing. JACK is present, through PipeWire, in `/usr/lib64/pipewire-0.3/jack`.

The [full list of libraries that differ](/assets/platform-libraries.txt) has every name.

### SDK tools

Both SDKs have Vala, Meson, Ninja, CMake, GCC, Blueprint, GJS, Python and Git. The Oculus SDK has no Rust, Clang, Node.js or Go; get them from an [SDK extension](#sdk-extensions).

### Look

Both runtimes carry elementary's GTK stylesheets and icons, in Oculus's case its own version of the icons. Oculus adds Granite's theme, Adwaita Sans and Mono, and more fonts, including Noto, Open Sans and Droid Sans.

## Extensions

A Freedesktop extension (`org.freedesktop.Platform.*` or `org.freedesktop.Sdk.Extension.*`) doesn't attach to the Oculus runtime. The one exception is the NVIDIA driver, which is handled for you.

### Added for you

You don't declare these. Flatpak loads them when they're installed.

| Extension | What it gives |
|---|---|
| `org.fedoraproject.Platform.GL`, `.VAAPI.Intel`, `.VAAPI.nvidia` | Graphics drivers and video decoding |
| `org.fedoraproject.Platform.VulkanLayer` | Vulkan layers |
| `org.fedoraproject.Platform.Codecs` | OpenH264. Also H.264, H.265 and HEIF for people who add **Extra Codecs**. |
| `org.fedoraproject.Platform.CL` | OpenCL |
| `org.fedoraproject.Platform.tessdata` | Language data for text recognition |
| `org.fedoraproject.Platform.Locale` | Translations |

### Runtime extensions you can declare

| Extension | What it gives | Installed size |
|---|---|---|
| `com.oculusdesktop.Platform.Jre8`, `.Jre17`, `.Jre21`, `.Jre25` | A Java runtime (Eclipse Temurin), one extension per version | 109 to 200 MB each |
| `com.oculusdesktop.Platform.Jdk8`, `.Jdk17`, `.Jdk21`, `.Jdk25` | The matching Java Development Kit, with everything in the runtime | 204 to 361 MB each |
| `com.oculusdesktop.Platform.Wine` | Wine 11, with Wine Mono, Gecko and Winetricks | 1.1 GB |
| `com.oculusdesktop.Platform.Compat.i386` | 32-bit libraries. Needed for Wine. | 784 MB |

Declare one in your manifest and create its folder. For Java 21:

```yaml
add-extensions:
  com.oculusdesktop.Platform.Jre21:
    directory: jre
    version: "27.0"
    autodownload: true
finish-args:
  - --env=JAVA_HOME=/app/jre
```

```yaml
build-commands:
  - mkdir -p /app/jre
```

Put `build-commands` in one of your modules. Wine works the same way, in `/app/wine`, with its `bin` and `lib64` folders added to `PATH` and `LD_LIBRARY_PATH`. Compat.i386 goes in `/app/lib/i386-linux-gnu`.

For Mono, use the `mono6` SDK extension and copy it into your app with one module. It's 64-bit only, and `mcs` and `libgdiplus` aren't included.

```yaml
sdk-extensions:
  - org.fedoraproject.Sdk.Extension.mono6
```

```yaml
modules:
  - name: mono
    buildsystem: simple
    build-commands:
      - /usr/lib/sdk/mono6/install.sh
```

### SDK extensions

The SDK takes Fedora's SDK extensions. They're only needed to build, and the Oculus remote has them.

| `org.fedoraproject.Sdk.Extension.` | Tool |
|---|---|
| `rust-stable` | Rust, Cargo and cargo-c |
| `llvm19` to `llvm23` | A particular LLVM, Clang and libclang |
| `golang` | Go |
| `node22`, `node24`, `node26` | Node.js |
| `typescript` | TypeScript |
| `dotnet10`, `dotnet11` | .NET |
| `openjdk25` | Java Development Kit |
| `mono6` | Mono |
| `pandoc`, `texlive` | Documents |

`flatpak-builder --install-deps-from=oculus` installs the ones your manifest names. To install one yourself:

```bash
flatpak install oculus org.fedoraproject.Sdk.Extension.rust-stable//f45
```

For Rust:

```yaml
sdk-extensions:
  - org.fedoraproject.Sdk.Extension.rust-stable
build-options:
  append-path: /usr/lib/sdk/rust-stable/bin
```

For Clang:

```yaml
sdk-extensions:
  - org.fedoraproject.Sdk.Extension.llvm22
build-options:
  append-path: /usr/lib/sdk/llvm22/bin
  prepend-ld-library-path: /usr/lib/sdk/llvm22/lib64
  env:
    CC: clang -resource-dir=/usr/lib/sdk/llvm22/lib/clang/22
```

Rust crates that use bindgen need both extensions, all of the lines above, and these two variables under `env`:

```yaml
LIBCLANG_PATH: /usr/lib/sdk/llvm22/lib64
BINDGEN_EXTRA_CLANG_ARGS: -resource-dir=/usr/lib/sdk/llvm22/lib/clang/22
```

## Portals

Portals come from the desktop, not the runtime, so these differences apply to every Flatpak app.

| Portal | elementary | Oculus |
|---|---|---|
| RemoteDesktop | No | **Added.** Control the pointer and keyboard, with the person's permission. |
| Clipboard | No | **Added**, for remote desktop sessions |
| InputCapture | No | **Added.** For sharing a keyboard and mouse with another computer. |
| GlobalShortcuts | No | **Added.** The person approves your shortcuts. Press and release are both reported. Check which keys were bound. |
| Print | GTK | Oculus's own, with the GTK print dialog |
| Secret | GNOME Keyring | oo7 |
| FileChooser | Files | Files, which also shows network and cloud drives |
| ScreenCast | Yes | Yes, and people can choose **Always Allow** |

### Available portals

| `org.freedesktop.portal.` | Version | Provided by |
|---|---|---|
| Access, Account, Background, Screenshot, Wallpaper | 1, 1, 2, 2, 1 | Oculus |
| ScreenCast, RemoteDesktop, Clipboard | 6, 2, 1 | Oculus |
| GlobalShortcuts, InputCapture, Print | 1, 2, 4 | Oculus |
| FileChooser | 4 | Files |
| Settings | 2 | Oculus settings daemon |
| Secret | 1 | oo7 |
| Notification, Inhibit, Email, DynamicLauncher | 1, 3, 4, 1 | GTK backend |
| Camera, Location, OpenURI, Trash, GameMode, Realtime | 1, 1, 5, 1, 4, 1 | Portal service |
| MemoryMonitor, NetworkMonitor, PowerProfileMonitor, ProxyResolver | 1, 3, 1, 1 | Portal service |

Versions are from xdg-desktop-portal 1.22. Use libportal to call them.

## Wayland

Gala and its Mutter libraries on Oculus add protocols, and also limit what a sandboxed app sees.

### Added in Oculus

| Protocol | For | Flatpak apps |
|---|---|---|
| `zwlr_layer_shell_v1` (version 5) | Panels, docks, overlays and wallpapers | Oculus asks the person first |
| `zxdg_decoration_manager_v1` | Title bars drawn by the desktop | Yes |
| `ext_idle_notifier_v1` | Knowing when the person is away | Yes |
| `wp_content_type_manager_v1` | Saying a window shows a photo, video or game | Yes |
| `xdg_toplevel_icon_manager_v1` | Giving a window its own icon | Yes |
| `wp_tearing_control_manager_v1` | Lower latency in full-screen games. Off unless turned on. | Yes |
| `wp_security_context_manager_v1` | Marking sandboxed clients | No |
| `oculus_desktop_shell_v1`, `oculus_surface_extras_v1` | Oculus's panels and dock | No |

GTK apps keep their own header bars. Toolkits that ask for server-side title bars get them from Oculus. The `ext_background_effect_manager_v1` blur is styled to match the desktop.

`io_elementary_pantheon_shell_v1` is still there for programs installed with the system, but its panel and widget requests are removed. Use `zwlr_layer_shell_v1` for those.

### Hidden from Flatpak apps

A Flatpak app sees only an approved list of protocols. These are not on it:

- `io_elementary_pantheon_shell_v1`
- `gtk_shell1`
- `oculus_desktop_shell_v1`
- `wp_drm_lease_device_v1`
- `wp_security_context_manager_v1`

On elementary, Flatpak apps can use the first two. On Oculus, don't depend on them in a sandboxed app.

### Available to Flatpak apps

| Area | Protocols |
|---|---|
| Core | `wl_compositor`, `wl_subcompositor`, `wl_shm`, `wl_output`, `wl_seat`, `wl_data_device_manager`, `wl_fixes` |
| Windows | `xdg_wm_base`, `xdg_wm_dialog_v1`, `xdg_activation_v1`, `xdg_system_bell_v1`, `xdg_toplevel_drag_manager_v1`, `xdg_toplevel_icon_manager_v1`, `xdg_toplevel_tag_manager_v1`, `xdg_session_manager_v1`, `zxdg_output_manager_v1`, `zxdg_decoration_manager_v1`, `zxdg_exporter_v1` and `v2`, `zxdg_importer_v1` and `v2`, `zwlr_layer_shell_v1` (asks first) |
| Graphics | `zwp_linux_dmabuf_v1`, `wp_linux_drm_syncobj_manager_v1`, `wp_presentation`, `wp_viewporter`, `wp_fractional_scale_manager_v1`, `wp_single_pixel_buffer_manager_v1`, `wp_fifo_manager_v1`, `wp_commit_timing_manager_v1`, `wp_color_manager_v1`, `wp_color_representation_manager_v1`, `wp_content_type_manager_v1`, `wp_tearing_control_manager_v1`, `wp_cursor_shape_manager_v1`, `ext_background_effect_manager_v1` |
| Input | `zwp_pointer_constraints_v1`, `zwp_relative_pointer_manager_v1`, `zwp_pointer_gestures_v1`, `zwp_tablet_manager_v2`, `zwp_text_input_manager_v3`, `wp_pointer_warp_v1`, `zwp_primary_selection_device_manager_v1`, `zwp_keyboard_shortcuts_inhibit_manager_v1` |
| Idle | `zwp_idle_inhibit_manager_v1`, `ext_idle_notifier_v1` |

## D-Bus

### For apps

A Flatpak needs the permission in the last column.

| Service | What you can do | Compared with elementary | Permission |
|---|---|---|---|
| `com.oculusdesktop.dock` | `AddLauncher(s)`, `RemoveLauncher(s)`, `ListLaunchers() → as`, on `/com/oculusdesktop/dock`, interface `com.oculusdesktop.dock.items` | Renamed from `io.elementary.dock` | `--talk-name=com.oculusdesktop.dock` |
| `com.oculusdesktop.software` | `GetComponentFromDesktopId(s) → s`, `SearchComponents(s) → as`, `Install(s)`, `Update(s)`, `Uninstall(s)` | Renamed from `io.elementary.appcenter` | `--talk-name=com.oculusdesktop.software` |
| `org.gnome.Shell` | `GrabAccelerator`, `UngrabAccelerator`, `ShowOSD`. Prefer the GlobalShortcuts portal. | Adds the `AcceleratorDeactivated` signal, for grabs that ask for it | `--talk-name=org.gnome.Shell` |
| `org.kde.StatusNotifierWatcher` | Tray icons | New | `--talk-name=org.kde.StatusNotifierWatcher` |
| `io.elementary.Contractor` | Actions on files | Same | `--talk-name=io.elementary.Contractor` |
| `org.freedesktop.Notifications` | Notifications. Most apps should use `GNotification`. | Same | `--talk-name=org.freedesktop.Notifications` |
| `org.freedesktop.FileManager1` | Show files and folders in Files | Same | Use the OpenURI portal from a sandbox |
| `org.freedesktop.secrets` | Saved passwords. Most apps should use libsecret. | Provided by oo7 | Use the Secret portal from a sandbox |

Dock badges and progress work as on elementary.

### Renamed, internal

These belong to the desktop and can change without notice. If your code uses one, this is its new name.

| elementary | Oculus |
|---|---|
| `io.elementary.gala`, `.daemon` | `com.oculusdesktop.gala`, `.daemon` |
| `io.elementary.gala.DesktopIntegration` | `com.oculusdesktop.gala.DesktopIntegration` |
| `io.elementary.gala.BrightnessManager` | `com.oculusdesktop.gala.BrightnessManager` |
| `io.elementary.gala.WindowDragProvider` | `com.oculusdesktop.gala.WindowDragProvider` |
| `io.elementary.wingpanel.session.EndSessionDialog` | `com.oculusdesktop.wingpanel.session.EndSessionDialog` |
| `io.elementary.monitor` | `com.oculusdesktop.monitor` |
| `io.elementary.terminal` | `com.oculusdesktop.terminal` |
| `io.elementary.InstallerDaemon` | `com.oculusdesktop.InstallerDaemon` |
| `org.pantheon.ParentalControls` | Replaced by `com.oculusdesktop.Family1` |
| `io.elementary.settings_daemon.Drivers` | Removed |

Oculus also has services of its own for activity history, family controls, lighting, Tailscale, window tiling and screen sharing. They're internal too.

## Renamed IDs

Oculus's own apps use `com.oculusdesktop.*` instead of `io.elementary.*` for app and desktop file IDs. For example, the dock is `com.oculusdesktop.dock` and Software is `com.oculusdesktop.software`. Update any place where your app names one of them.

**Unchanged:** the settings schemas inherited from elementary, `io.elementary.Contractor` and `XDG_CURRENT_DESKTOP=Pantheon`.

## Tray icons

Oculus shows StatusNotifierItem tray icons and their menus. Hovering shows the item's title; the `ToolTip` property, overlay icons and labels aren't shown. Still prefer notifications and Dock badges.

## Cloud drives

Google Drive and OneDrive appear through GNOME Online Accounts. Use the file chooser or GIO and they work like other files. Google Docs, Sheets and Slides are read-only exports.

## Desktop behavior

- While a game that uses GameMode runs, window animations and blur are off.
- The Dock lists each app's recent files, from the system's recent files.
- People can add a minimize button in Settings.
- Windows can be tiled automatically, so don't depend on your window keeping the size you asked for.

## Store and plug-ins

- There are no paid apps or AppCenter payments.
- WebKitGTK 4.0 isn't in the runtime. Use `webkitgtk-6.0` in GTK 4 apps, or `webkit2gtk-4.1` in GTK 3 apps.
- Panel, Settings and Gala plug-ins are libraries the system loads, not Flatpak apps, so they can't be listed in Oculus Software.

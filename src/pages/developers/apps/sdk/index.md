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

Vala 0.56, Meson, Ninja, CMake, GCC 16, Blueprint, GJS, Python, Git.

Versions are as of December 2026. The runtime is rebuilt as Fedora and Oculus update, so minor versions move forward within 27.0.

## Extensions

The SDK and Platform leave some tools out to stay small. You can add each of these from the Oculus remote: an **SDK extension** to build your app, or a **runtime extension** for your app to use while it runs. Freedesktop extensions don't work with this SDK.

See how this SDK [differs from elementary's](/developers/apps/platform/).

### SDK extensions

These are Fedora's, and they're only needed to build.

| `org.fedoraproject.Sdk.Extension.` | Tool | Installed size |
|---|---|---|
| `rust-stable` | Rust, Cargo and cargo-c | 1.4 GB |
| `llvm20`, `llvm21`, `llvm22` | That version of LLVM, Clang and libclang | 1.0 to 1.1 GB each |
| `llvm19`, `llvm23` | The same, for LLVM 19 and 23 | 3.1 GB, 2.5 GB |
| `golang` | Go | 201 MB |
| `node22`, `node24`, `node26` | Node.js | 79 to 105 MB each |
| `typescript` | TypeScript | 24 MB |
| `dotnet10`, `dotnet11` | .NET | 709 MB, 789 MB |
| `openjdk25` | Java Development Kit | 373 MB |
| `mono6` | Mono | 123 MB |
| `pandoc` | Pandoc, to convert documents | 215 MB |
| `texlive` | TeX Live, to typeset documents | 9.3 GB |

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

### Runtime extensions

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

### yt-dlp and Finance::Quote

| Extension | What it gives | Installed size |
|---|---|---|
| `org.fedoraproject.Platform.YtDlp` | The `yt-dlp` video downloader | 47 MB |
| `org.fedoraproject.Platform.FinanceQuote` | The Finance::Quote Perl module, for stock and currency prices. The Platform has no Perl, so your app must include it. | 59 MB |

These come from Fedora and follow its releases, so `yt-dlp` can be months behind. Their branch is `f45`:

```yaml
add-extensions:
  org.fedoraproject.Platform.YtDlp:
    directory: yt-dlp
    version: f45
    autodownload: true
finish-args:
  - --env=PYTHONPATH=/app/yt-dlp/python3
  - --env=LD_LIBRARY_PATH=/app/yt-dlp/lib64
build-commands:
  - mkdir -p /app/yt-dlp
```

Then run `/app/yt-dlp/bin/yt-dlp`.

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

## Check for yourself

Open a shell in the SDK and ask it:

```bash
flatpak run --command=bash com.oculusdesktop.Sdk//27.0
```

```bash
pkg-config --modversion granite-9 gtk4
```

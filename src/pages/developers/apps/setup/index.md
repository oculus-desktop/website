---
title: 'Set up for app development | Oculus Desktop'
description: 'Install the Oculus SDK and Flatpak Builder, and the tools recommended for writing Oculus apps.'
section: appdev
h1: 'Set up your computer'
lead: 'One command on Oculus; two on other Linux systems.'
---

## What you need

- Oculus Desktop, or another Linux system with Flatpak. The SDK is x86_64 only for now.
- The Oculus SDK and runtime.
- Flatpak Builder.

## On Oculus

This installs the SDK, the runtime and Flatpak Builder, matching your Oculus release:

```bash
oculus-dev sdk
```

If your system doesn't have that command yet, install them yourself from the **Oculus Apps** source, which is already set up:

```bash
flatpak install oculus com.oculusdesktop.Sdk//27.0 com.oculusdesktop.Platform//27.0 org.flatpak.Builder//stable
```

## On another distribution

Add the Oculus Apps source, then install from it:

```bash
flatpak remote-add --if-not-exists oculus https://flatpakrepo.oculusdesktop.com/oculus.flatpakrepo
```

```bash
flatpak install oculus com.oculusdesktop.Sdk//27.0 com.oculusdesktop.Platform//27.0 org.flatpak.Builder//stable
```

The version number (27.0) matches the Oculus release.

The Oculus Apps source is signed. Flatpak 1.17.1 or newer checks the signatures, and Oculus turns that on for you.

## Recommended tools

| Tool | For | On Oculus |
|---|---|---|
| Code | Editing, with a built-in terminal | Included |
| Terminal | Building and running | Included |
| Git and GitHub CLI | Version control, releases, pull requests | Included |
| Flatpak Builder | Building and installing your app | Installed above |
| GTK Inspector | Inspecting widgets and CSS while your app runs | In the SDK |
| `appstreamcli`, `desktop-file-validate` | Checking your app's metadata | In the SDK |

`oculus-dev setup` sets up Git, an SSH key and GitHub sign-in. You don't need to install compilers on your system: they're in the SDK.

Next: [what's in the SDK](../sdk/).

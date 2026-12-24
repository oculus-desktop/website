---
title: 'Features | Oculus Desktop'
description: 'What Oculus Desktop does: one-piece updates with rollback, a calm desktop, sandboxed apps, encrypted home folders and open graphics drivers.'
h1: 'Features'
lead: 'A desktop that stays out of your way, and a system that is hard to break.'
---

## Solid and secure

### Updates that can't break your system

The whole system is one signed image on a read-only root. Updates are downloaded and staged in the background, they take effect when you restart, and the previous version is kept so you can go back. You don't maintain packages one by one, so the system can't drift into a half-updated state. Settings shows the download size, which packages change, and progress.

<picture>
<source srcset="/assets/shots/updates-status-dark-1x.webp 1x, /assets/shots/updates-status-dark-2x.webp 2x" media="(prefers-color-scheme: dark)">
<img src="/assets/shots/updates-status-light-2x.webp" width="831" height="591" loading="lazy" alt="System Settings saying Restart to Apply Update, with a Restart button.">
</picture>

### Your files, protected

Each person's home folder is created as an encrypted systemd-homed volume (LUKS). The installer also encrypts the whole disk unless you choose not to. Saved passwords are locked to your computer's security chip where it has one, and Settings includes a firewall with plain-language rules.

### Sign in with a PIN

Set a short PIN for signing in and unlocking, and keep your password for everything else.

[More about the Linux base](/security/)

## Private

### Apps that respect you

Software is the one place to find, update and remove apps. Most apps run in a Flatpak sandbox and ship from the Oculus Apps source by default; developer tools such as Code can reach your whole system. Each [app page](/apps/) lists exactly what that app can reach, and the [App Catalog](/apps/catalog/) shows everything on offer.

[More about privacy](/privacy/)

## Family safety

### Screen Time & Limits

Daily time, allowed hours, website and app blocks and age ratings, set on the computer or from a parent's own computer. [Marquee](/apps/catalog/com.oculusdesktop.Marquee/) is a video app you can hand to a child.

[More about family safety](/family/)

## Gaming

### Graphics that work

The open-source Mesa drivers, with OpenGL and Vulkan, are installed along with AMD and Intel graphics firmware. NVIDIA's driver is built in for NVIDIA hardware. The kernel includes <code>ntsync</code>, the Windows-style synchronisation support that some games use.

### Games

Steam, Lutris and Nexus Launcher are in Software, and your games appear in the Applications menu.

### Game controllers

Settings shows your [controller](/basics/game-controllers/) live, with its battery level and a rumble test.

### RGB lighting

Set colours and effects from System Settings on supported keyboards and devices.

[More about gaming](/gaming/)

## Developing

### Built for developers

Git, containers, language tools and virtual machines are ready when you are, and your projects stay separate from the system. See [Oculus for developers](/developers/).

## Everyday

### Calm and consistent

A panel with an Applications menu, a dock, Multitasking view and Quick Settings, in a light or dark style. First start takes you through creating an account and a short welcome tour.

<figure class="inset-row">
<img src="/assets/shots/firstrun-account-light-2x.webp" width="849" height="600" loading="lazy" alt="The Create an Account screen shown the first time Oculus Desktop starts.">
</figure>

### Home Screen

If you like it, lay your apps out on the desktop itself, with folders, as on a tablet.

### Remote Desktop

Turn it on to reach your own computer from another one and unlock your session.

### Your files, wherever they are

Add a Google or Microsoft account and Google Drive or OneDrive appears in [Files](/apps/files/) and in apps' open and save windows. See [Cloud drives](/basics/cloud-drives/).

### Your devices, connected

[Tailscale](/basics/tailscale/) is built in and off until you choose it. Send files, share folders or use another of your devices as an exit node, from Settings, Files and the panel. It needs a Tailscale account or your own Headscale server.

## How Oculus compares

See [Why Oculus](/why/) for the comparison with other systems, with sources.

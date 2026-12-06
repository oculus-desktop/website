---
title: 'Features | Oculus Desktop'
description: 'What Oculus Desktop does: one-piece updates with rollback, a calm desktop, sandboxed apps, encrypted home folders and open graphics drivers.'
h1: 'Features'
lead: 'A desktop that stays out of your way, and a system that is hard to break.'
---

## Updates that can't break your system

The whole system is one signed image on a read-only root. Updates are downloaded and staged in the background, they take effect when you restart, and the previous version is kept so you can go back. You don't maintain packages one by one, so the system can't drift into a half-updated state.

![Terminal showing the running image from sudo bootc status](/assets/shots/apps-terminal-main-dark-2x.webp){ width=1040 height=716 loading=lazy }

## Calm and consistent

A panel with an Applications menu, a dock, Multitasking view and Quick Settings, in a light or dark style. First start takes you through creating an account and a short welcome tour.

<figure class="inset-row">
<img src="/assets/shots/firstrun-account-light-2x.webp" width="900" height="640" loading="lazy" alt="The Create an Account screen shown the first time Oculus Desktop starts.">
</figure>

## Apps that respect you

Software is the one place to find, update and remove apps. Apps run in a Flatpak sandbox and ship from the Oculus Apps source by default. Each [app page](/apps/) lists exactly what that app can reach.

## Your files, protected

Each person's home folder is created as an encrypted systemd-homed volume (LUKS). The installer can also encrypt the whole disk.

## Graphics that work

The open-source Mesa drivers, with OpenGL and Vulkan, are installed along with AMD and Intel graphics firmware. NVIDIA's driver is built in for NVIDIA hardware. The kernel includes <code>ntsync</code>, the Windows-style synchronisation support that some games use.

## Built for developers

Podman and Toolbox are included, with Terminal on the dock and your toolchains kept in containers instead of on the system. See [Oculus for developers](/developers/).

## Learn more

[Security](/security/) &middot; [Privacy](/privacy/) &middot; [Open source](/open-source/) &middot; [Apps](/apps/)

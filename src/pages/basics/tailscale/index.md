---
title: 'Tailscale | Oculus Desktop'
description: 'Connect your own computers with Tailscale: turn it on, send files, share folders and use an exit node.'
section: basics
h1: 'Tailscale'
lead: 'A private network between your own devices, off until you want it.'
---

[Tailscale](https://tailscale.com/) is a service from another company that links your devices privately, wherever they are. You need a Tailscale account to use it, or your own [Headscale](https://headscale.net/) server: enter its address on the Tailscale page in Settings. Changing the server signs this computer out.

## Turn it on

Use the Tailscale step in the welcome tour, or open **System Settings**, then **Network**. Sign in using your web browser.

<picture>
<source srcset="/assets/shots/tailscale-settings-dark-1x.webp 1x, /assets/shots/tailscale-settings-dark-2x.webp 2x" media="(prefers-color-scheme: dark)">
<img src="/assets/shots/tailscale-settings-light-2x.webp" width="831" height="450" loading="lazy" alt="The Tailscale page in Network settings, with MagicDNS, exit node and Tailscale SSH controls.">
</picture>

## Send and share

- In **Files**, use **Send to Device** to send a file to another of your devices. Files sent to you arrive in **Downloads**.
- Use **Share Over Tailscale** to share a folder with your devices. Sharing with the public asks you to confirm first.
- Your devices appear in the Files sidebar, where you can browse them.

## Exit nodes

An exit node sends your internet traffic through another of your devices. Pick one from the network menu in the panel or in Settings. It can also be set per network.

## Turn it off

Use the switch in the network menu or Quick Settings, or sign out in Settings.

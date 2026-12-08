---
title: 'Privacy | Oculus Desktop'
description: 'What Oculus Desktop sends over the network, what each app can access, and the one inherited item we are still checking.'
h1: 'Privacy'
lead: 'No account to sign in to, no ads, and a plain list of everything that talks to the network.'
---

## The short version

Using Oculus Desktop does not need an online account. You create a local user on your own computer. Oculus adds no advertising and no tracking of its own, and nothing about your files leaves the computer unless you add an online account or send it yourself.

## What talks to the network

- **System updates:** your computer checks the public image registry, <code>ghcr.io</code>, for new system images. By default it downloads them in the background, except on metered connections, and installs them when you next restart.
- **Apps and codecs:** Software uses the Oculus Apps source, <code>flatpakrepo.oculusdesktop.com</code>.
- **Time:** the clock is set from <code>2.fedora.pool.ntp.org</code>.
- **Feedback:** the Feedback app opens a pre-filled GitHub issue in your browser. You read it before you send it.
- **Cloud drives:** if you add a Google or Microsoft account, your computer talks to that company.
- **Tailscale:** nothing unless you turn it on.
- **Developer tools:** running a tool that isn't installed yet downloads it with mise, and local services download container images.
- **Optional apps:** some, such as Extra Codecs, download from their makers when you install them. Software loads app screenshots from their authors.
- **Location:** the location service is installed. Web and Calendar can ask it where you are, and you can turn that off per app.

## One thing we are still checking

Oculus inherits Fedora's anonymous update counter: <code>rpm-ostree-countme.timer</code> is enabled in this release. We are checking what, if anything, it sends on an image-based system, and we will turn it off if it is not needed. Until then we do not claim that nothing is counted.

## What each app can access

| App | Network | Files |
|---|---|---|
{%- for app in data.apps %}
| [{{ app.name }}](/apps/{{ app.id }}/) | {% if app.perms.network is none %}Servers you connect to{% elif app.perms.network %}Yes{% else %}No{% endif %} | {{ app.perms.files }} |
{%- endfor %}

## This website

This website uses no analytics and sets no cookies.

---
title: 'Dark style and accent guide | Oculus Desktop'
description: 'Follow the system light or dark style and accent color in an Oculus app.'
section: appdev
h1: 'Dark style and accent'
lead: 'Follow the appearance people chose without extra work.'
back: /developers/apps/guides/
---

Standard widgets follow the system after `Granite.init ()`. In your own CSS, use `var(--accent-color)` for the accent, and a `prefers-color-scheme` media query for the rare dark-only rule.

Granite loads a resource called `Application.css` on its own.

<p class="filename">data/Application.css</p>

{{ example("appearance/data/Application.css", "css") }}

<p class="filename">data/appearance.gresource.xml</p>

{{ example("appearance/data/appearance.gresource.xml", "xml") }}

<p class="filename">src/Application.vala</p>

{{ example("appearance/src/Application.vala", "vala") }}

<p class="filename">meson.build</p>

{{ example("appearance/meson.build", "meson") }}

See also: [Appearance](/developers/hig/#appearance).

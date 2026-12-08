---
title: 'Dock and launcher guide | Oculus Desktop'
description: 'Show badges and progress in the Oculus dock and add actions to the launcher.'
section: appdev
h1: 'Dock and launcher'
lead: 'Badges, progress and launcher actions.'
back: /developers/apps/guides/
---

`Granite.Services.Application` sets a count or a progress bar on your dock icon. Actions in your desktop file appear in the dock's menu. With `DBusActivatable=true` and a service file, such an action arrives as the GLib action of the same name.

<p class="filename">data/dock.desktop</p>

{{ example("dock/data/dock.desktop", "ini") }}

<p class="filename">data/dock.service</p>

{{ example("dock/data/dock.service", "ini") }}

<p class="filename">src/Application.vala</p>

{{ example("dock/src/Application.vala", "vala") }}

<p class="filename">meson.build</p>

{{ example("dock/meson.build", "meson") }}

See also: [Feedback](/developers/hig/#feedback).

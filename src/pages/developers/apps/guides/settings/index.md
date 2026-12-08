---
title: 'Settings and state guide | Oculus Desktop'
description: 'Save preferences and window size with GLib.Settings in an Oculus app.'
section: appdev
h1: 'Settings and state'
lead: 'Reopen your app the way the person left it.'
back: /developers/apps/guides/
---

Describe what you save in a schema, named after your app ID. `settings.bind` then keeps a property and a setting the same in both directions, so there is no Save button.

<p class="filename">data/settings.gschema.xml</p>

{{ example("settings/data/settings.gschema.xml", "xml") }}

<p class="filename">src/Application.vala</p>

{{ example("settings/src/Application.vala", "vala") }}

Install the schema as `<your app ID>.gschema.xml`:

<p class="filename">meson.build</p>

{{ example("settings/meson.build", "meson") }}

See also: [Opening, saving and closing](/developers/hig/#opening-saving-and-closing).

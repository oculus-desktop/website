---
title: 'Actions and shortcuts guide | Oculus Desktop'
description: 'Define commands once as GLib actions and use them from buttons, menus and keyboard shortcuts.'
section: appdev
h1: 'Actions and shortcuts'
lead: 'Define each command once; use it from buttons, menus and keys.'
back: /developers/apps/guides/
---

An action is a named command on your app (`app.new`) or window (`win.close`). Give it keys with `set_accels_for_action`, then point buttons and menu items at its name. `Granite.markup_accel_tooltip` adds the shortcut to a tooltip.

{{ example("actions/src/Application.vala", "vala") }}

See also: [Keyboard](/developers/hig/#keyboard) and [Menus](/developers/hig/#menus).

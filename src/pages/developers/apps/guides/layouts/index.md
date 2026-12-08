---
title: 'Layouts guide | Oculus Desktop'
description: 'Arrange widgets with Granite.Box and Gtk.Grid, and add a sidebar to an Oculus app.'
section: appdev
h1: 'Layouts'
lead: 'Arrange widgets with boxes and grids, and add a sidebar.'
back: /developers/apps/guides/
---

- `Granite.Box` is a row or column with standard spacing.
- `Gtk.Grid` lines up labels and fields in a form.
- `Gtk.Paned` splits the window into a sidebar and content. `Granite.ToolBox` puts bars above and below each side, and `Gtk.WindowControls` places the window buttons.

{{ example("layouts/src/Application.vala", "vala") }}

See also: [Windows and layout](/developers/hig/#windows-and-layout) and [Navigation](/developers/hig/#navigation).

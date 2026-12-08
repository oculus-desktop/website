---
title: 'Translations guide | Oculus Desktop'
description: 'Make an Oculus app translatable with gettext and Meson.'
section: appdev
h1: 'Translations'
lead: 'Make every string translatable.'
back: /developers/apps/guides/
---

Wrap text people see in `_()`, and use `ngettext` for counts. Add a comment starting `TRANSLATORS:` where the meaning isn't obvious.

<p class="filename">src/Application.vala</p>

{{ example("translate/src/Application.vala", "vala") }}

<p class="filename">src/Config.vapi</p>

{{ example("translate/src/Config.vapi", "vala") }}

<p class="filename">meson.build</p>

{{ example("translate/meson.build", "meson") }}

<p class="filename">po/meson.build</p>

{{ example("translate/po/meson.build", "meson") }}

`po/POTFILES` lists the files with strings, and `po/LINGUAS` the languages you have. Create the template with `meson compile -C builddir io.github.yourname.translate-pot`, then copy it to `po/<language>.po`.

See also: [Writing](/developers/hig/#writing).

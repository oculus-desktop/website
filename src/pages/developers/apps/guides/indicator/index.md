---
title: 'Panel indicator guide | Oculus Desktop'
description: 'Put an indicator of your app in the Oculus Desktop panel, running inside your Flatpak.'
section: appdev
h1: 'Panel indicators'
lead: 'An icon and menu in the panel, run by your own app.'
back: /developers/apps/guides/
---

A panel indicator is a small library that provides an icon and a popover. Yours runs inside your app's sandbox, and the panel makes room for it among its own. People can't tell it from the built-in ones: hovering, keyboard shortcuts and themes work the same.

## The indicator

Subclass `Wingpanel.Indicator` and export `get_indicator`.

<p class="filename">src/Indicator.vala</p>

{{ example("indicator/src/Indicator.vala", "vala") }}

Your `meson.build` starts with your project's own line, then builds the module and the command that runs it:

~~~meson
project('io.github.yourname.indicator', 'vala', 'c')
~~~

<p class="filename">meson.build</p>

{{ example("indicator/meson.build", "meson") }}

## Running it

`com.oculusdesktop.wingpanel --indicator=` loads that one module and shows it. The indicator is in the panel for as long as the process runs.

<p class="filename">data/indicator.sh.in</p>

{{ example("indicator/data/indicator.sh.in", "sh") }}

To have it back after signing in, ask the Background portal to start that command, as the button in the example does.

## Asking for it

The person has to allow your app to add an indicator. Declare it in a policy file, which installs as `/app/share/oculus-service/policy.ini`:

<p class="filename">data/policy.ini</p>

{{ example("indicator/data/policy.ini", "ini") }}

<p class="filename">io.github.yourname.indicator.yml</p>

{{ example("indicator/io.github.yourname.indicator.yml", "yaml") }}

Software asks before it installs the app, and the person can turn the indicator off on the app's page. The policy is signed when the app is published, so it works for [apps submitted to Oculus](/developers/apps/publish/), not for bundles or other remotes. See [Services](/developers/apps/guides/services/) for how that review works.

The permission is wider than the icon: an allowed app can draw over other apps, and read the keyboard while it does.

## Trying it before it is published

On your own computer, allow your build by hand. Tell the panel to accept it:

~~~bash
gsettings set io.elementary.desktop.wingpanel developer-indicators "['io.github.yourname.indicator']"
~~~

Then let its sandbox draw there, in `~/.config/oculus-desktop/wayland-grants/io.github.yourname.indicator.desktop`:

~~~ini
[Desktop Entry]
Type=Application
Name=io.github.yourname.indicator
NoDisplay=true
X-KDE-Wayland-Interfaces=zwlr_layer_shell_v1;oculus_panel_attach_v1;
~~~

Start the app again after writing the file. Undo both when you're done.

## What differs from a built-in indicator

- It can't grab keyboard shortcuts or show the on-screen display through Wingpanel. Use the GlobalShortcuts portal.
- It doesn't appear on the login screen.
- It needs the `com.oculusdesktop.Platform` runtime.

---
title: 'App development guides | Oculus Desktop'
description: 'Short guides to common tasks in Oculus apps, with examples that build against the 27.0 SDK.'
section: appdev
h1: 'Guides'
lead: 'Common tasks, with examples that build against the 27.0 SDK.'
---

Based on the topics in [elementary's developer documentation](https://docs.elementary.io/develop), rewritten for Granite 9.

| Guide | What it covers |
|---|---|
| [Your first app](first-app/) | A window, a header bar and a welcome screen |
| [Layouts](layouts/) | Arrange widgets with boxes and grids, and add a sidebar |
| [Actions and shortcuts](actions/) | Define each command once; use it from buttons, menus and keys |
| [Settings and state](settings/) | Reopen your app the way the person left it |
| [Dark style and accent](appearance/) | Follow the system's appearance without extra work |
| [Files](files/) | Open and save files, including cloud drives, from the sandbox |
| [Feedback](feedback/) | Toasts, notifications and dialogs |
| [Dock and launcher](dock/) | Badges, progress and launcher actions |
| [Panel indicators](indicator/) | An icon and menu in the panel |
| [Translations](translate/) | Make every string translatable |
| [Icons and metadata](metadata/) | What people see before they install |
| [Oculus Desktop accounts](accounts/) | Get a token for the person's account through Online Accounts |
| [Agent tasks](agent-tasks/) | Give the person's AI agent a job to do in the background |
| [Services](services/) | Run part of your app outside the sandbox, with approval. |

Start with your first app. For each later guide, put its code in the same project and use your own app ID in place of the example's.

## If you know elementary's guides

- `Granite.Settings.prefers_color_scheme` is gone; use `Granite.StyleManager`.
- Many `Granite.STYLE_CLASS_*` constants have replacements in `Granite.CssClass`.
- Use `Gtk.FileDialog` and `Gtk.UriLauncher`.

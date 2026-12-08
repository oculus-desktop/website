---
title: 'Feedback guide | Oculus Desktop'
description: 'Use toasts, notifications and dialogs to tell people what happened in an Oculus app.'
section: appdev
h1: 'Feedback'
lead: 'Toasts, notifications and dialogs.'
back: /developers/apps/guides/
---

- A **toast** (`Granite.Toast`) confirms something while your window is in use.
- A **notification** (`GLib.Notification`) is for events while people are elsewhere. It needs your desktop file to be installed under your app ID.
- A **dialog** (`Granite.MessageDialog`) is for decisions that can't wait or be undone.

{{ example("feedback/src/Application.vala", "vala") }}

`Granite.MessageDialog` still uses GTK response types, which GTK marks as deprecated, so the compiler warns about them.

See also: [Feedback](/developers/hig/#feedback) and [Dialogs](/developers/hig/#dialogs).

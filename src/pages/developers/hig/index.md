---
title: 'Human Interface Guidelines | Oculus Desktop'
description: 'How apps on Oculus Desktop should look and behave: layout, navigation, controls, feedback, keyboard, writing and icons.'
section: appdev
h1: 'Human Interface Guidelines'
lead: 'How apps on Oculus should look and behave, in one read.'
---

These guidelines combine the [elementary HIG](https://docs.elementary.io/hig) with the parts of the [GNOME HIG](https://developer.gnome.org/hig/) that cover what elementary doesn't. Where the two differ, Oculus follows elementary. You don't need to read either one first.

<p class="web-only"><a href="/developers/hig.md">Plain Markdown version for AI tools</a></p>

[TOC]

## Principles

- Design for people. Every choice, down to a label, is design. Test it against the goal.
- Do one thing well. Keep the main function obvious. Every feature has a cost.
- Show the common things; reveal the rest as needed.
- Do the work for people: good defaults, few steps, and ask the system for what it already knows.
- Prevent mistakes and make them easy to undo. Don't interrupt without reason.
- Work with other apps through portals and launcher actions instead of duplicating them.

## Opening, saving and closing

- First launch needs no setup if possible. If it must, use a welcome screen in the main window, not a wizard.
- Open quickly, without a splash screen. Show content and finish setup behind it.
- Restore the view, document, position and window size.
- Save automatically. Preferences apply immediately.
- Prefer Undo to "Are you sure?". Show the result at once and delay the real action. Confirm only what can't be undone.
- Closing closes; never minimize instead. Finish background work, then quit.
- Recurring work belongs in a background service, not an open window.

## Windows and layout

- Prefer views in one window over extra windows. Primary windows are resizable and sized to their content.
- Fit a 1024×600 screen. If your app makes sense on small screens, work down to 360×294. Resize smoothly, and limit content width on large screens.
- Spacing: 12px from window edges and between labels and widgets; 6px between buttons.
- Header bars: most used first, menus at the end. Leave room to drag the window.
- Window titles name the content, not the app, version or vendor, with a spaced em dash between parts. Always set one.
- Preference windows aren't modal. Don't stack secondary windows.
- Popovers are for brief tasks, at most about a third of the window. Escape closes them.
- Side panes go on the left if they change the main view and on the right if they describe it. F9 toggles them.

## Navigation

- 2–5 equal views: linked buttons, centered, with short nouns. More, or changing locations: a sidebar.
- Sidebars: on the left (right in right-to-left languages), important items first, no nested expanders.
- Drilling down: a back button at the start of the header bar, named for the previous view ("All Settings"). Avoid more than one level.
- Document tabs can be reordered and closed, with New Tab at the start. Their menu ends with "Close".

## Lists and selection

- Rows use `Granite.ListItem`, with one or two pieces of information. Actions go in a bottom bar (`Granite.ToolBox`).
- Use a grid for things recognized by sight, with a list view as an alternative.
- Order by usefulness. Sortable columns show the sort direction.
- Offer a selection mode only when there are three or more actions on many items: show the count, Cancel and an action bar.
- Anything reorderable by dragging also needs Move Up and Move Down.

## Controls

- Buttons use Title Case and name an action or place ("Remove Account"), never "OK". One suggested or destructive button per view.
- Icon-only buttons need a tooltip, with the shortcut.
- Switches turn a thing on or off; label with a noun ("Multitouch", not "Enable Multitouch").
- Checkboxes pick several items. Word them positively. Clicking the label toggles them.
- Radio buttons pick one with all options visible. Use a dropdown for long lists, never for fewer than three choices.
- Linked buttons have short text or 16px symbolic icons, never mixed or colored.
- Sliders are for approximate values with live feedback; spin buttons for exact ones.
- Text fields are sized to their content. Passwords use `Gtk.PasswordEntry`. Confirm valid input rather than scolding while someone types.
- Disable what can't be used yet; hide what doesn't apply.

## Menus

- 3–12 items, grouped, without nested submenus. Opposite actions can share an item (Play/Pause).
- The main menu sits at the end of the header bar, with the tooltip "Main menu". It has no Quit or Close items.
- Context menus repeat actions that are also available elsewhere. Don't hide the only Delete there.

## Search

- Put search at the end of the header bar. Show results as you type, ignoring case.
- Name what is searched in the placeholder ("Search Contacts"). Say "No results" when there are none.
- Search the whole app, and allow near matches.
- Find within content uses Ctrl+F and a bar under the header.

## Feedback

- Empty views use a welcome screen (`Granite.Placeholder`) that says what's missing and offers actions.
- Toasts confirm an action and offer at most one follow-up, such as Undo, while your window is focused.
- Notifications are for events while people are elsewhere. Their titles use sentence case with no final period. Use at most three buttons. Withdraw stale ones, and never make them the only place information appears. Don't add your own on/off switch; link to System Settings.
- Info bars show a lasting state (information, question, warning, error).
- Waiting more than about 3 seconds: a spinner. More than 30 seconds: a progress bar with what's done ("13 of 19 photos"), inline rather than in its own window.
- Badges count new things that need attention, not totals.

## Dialogs

- Use them rarely, attached to their window, never as a surprise.
- Give a short summary, then an explanation in full sentences.
- Button order: help at the start; alternatives, Cancel, then the main action at the end.
- The suggested button is focused and Enter activates it. Destructive buttons are red and not focused. Escape cancels.

## Keyboard

- Everything works from the keyboard, with a logical Tab order.
- Prefer Ctrl+letter. Add Shift to reverse or extend. Super belongs to the system; don't use Alt for new shortcuts.

| Action | Keys |
|---|---|
| New / Open / Save | Ctrl+N / Ctrl+O / Ctrl+S |
| Save As | Shift+Ctrl+S |
| Print | Ctrl+P |
| Close / Quit | Ctrl+W / Ctrl+Q |
| Undo / Redo | Ctrl+Z / Shift+Ctrl+Z |
| Cut / Copy / Paste | Ctrl+X / Ctrl+C / Ctrl+V |
| Select All | Ctrl+A |
| Find / Next / Previous | Ctrl+F / Ctrl+G / Shift+Ctrl+G |
| Replace | Ctrl+H |
| Zoom in / out / reset | Ctrl++ / Ctrl+− / Ctrl+0 |
| Reload | Ctrl+R |
| Back / Forward | Alt+Left / Alt+Right |
| New tab | Ctrl+T |
| Next / previous tab | Ctrl+PageDown / Ctrl+PageUp |
| Bold / Italic / Underline | Ctrl+B / Ctrl+I / Ctrl+U |
| Preferences | Ctrl+, |
| Shortcut list | Ctrl+? |
| Help | F1 |
| Main menu | F10 |
| Context menu | Shift+F10 |

## Pointer, touch and drag and drop

- Make targets large. Don't require double-clicks, chords, hover or the middle button.
- Primary click opens or selects; secondary click shows a context menu.
- Escape cancels a drag. Three-finger and larger gestures belong to the system.
- Don't name the device in text ("move the mouse").

## Accessibility

- Give every control a short accessible name.
- Never rely on color alone. Don't flash or blink.
- Test with high contrast, large text, keyboard only, a screen reader and the on-screen keyboard.

## Appearance

- Follow the system's light or dark style and accent color. A per-app choice offers Light, Dark and System.
- Use the system font and standard styles (`Granite.HeaderLabel`, `Granite.CssClass`). Avoid italics, all caps and fixed sizes.
- Keep custom CSS to a minimum.

## Writing

- Be brief and plain; lead with what matters. Errors say what happened and how to fix it.
- Title Case for titles, buttons and menus; sentence case for labels, descriptions, tooltips and notifications.
- Single-sentence tooltips have no period; dialog explanations do; questions end with "?".
- End a command with "…" when it needs more input, opens a window or dialog, or asks for confirmation (for example "Open…" and "Preferences…").
- Use real characters: … for an ellipsis, “ ” and ’ for quotes, × for dimensions, – for ranges and — for breaks.
- Menu items are actions or places, not status messages.
- Translate everything, avoid idioms and Latin abbreviations, support right-to-left, and never ship cut-off text.

## Name, launcher and icons

- Choose a short name (under 15 characters) that isn't a description, acronym or someone else's trademark.
- In the desktop file, the fields should read as a sentence: "**Name** is a **GenericName** that helps you **Comment**." GenericName is Title Case without "app"; Comment starts with a verb, with no period. Add Categories and Keywords.
- App, file, device and folder icons are full color. Buttons, lists, text fields and indicators use symbolic icons, as does anything on a changing or see-through background. Reuse system icons for common actions.

### Drawing icons

- Give each icon a distinct silhouette; don't default to a rounded square. Avoid thin shapes, and tilt any perspective backward.
- Draw each size separately instead of scaling one drawing, aligned to the pixel grid.
- Use vivid color for app icons and muted tones for system icons. Colors carry meaning: red for danger, orange for warning, green for go. elementary's [brand palette](https://elementary.io/brand#color) works well on Oculus.

Guide lines for square icons, in pixels from the top. Tall and short strokes may pass them, and round shapes overshoot slightly.

| Canvas | x-height line | Baseline | Mean line |
|---|---|---|---|
| 16×16 | 1 | 14 | 8 |
| 24×24 | 2 | 20 | 12 |
| 32×32 | 2 | 26 | 16 |
| 48×48 | 3 | 40 | 24 |
| 64×64 | 4 | 56 | 32 |
| 128×128 | 9 | 104 | 64 |

- **Outline:** 1px at every size, semi-transparent, 30% darker than the main color. On a near-white shape, draw it inside the shape.
- **Edge highlight:** a faint 1px inner stroke, brighter at the top and bottom than at the sides. Add gloss only to glossy materials.
- **Drop shadow:** under the icon, a rectangle with a three-stop linear gradient running across the bottom margin, transparent at both ends, with a matching radial gradient at each short end, all at 60% opacity.
- **Raised pictogram:** a solid black copy 1px lower at 15% opacity, plus a copy of that with a 1px black stroke at 7%.

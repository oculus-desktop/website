---
title: 'AI | Oculus Desktop'
description: 'Turn on AI, choose where it runs, and decide what each app may do with it. Off until you turn it on.'
section: basics
h1: 'AI'
lead: 'Ask, write and make things with models that run on your computer. Off until you turn it on.'
---

AI in Oculus Desktop is **off** until you turn it on, and it is one switch for your account. When it is off, nothing in the desktop mentions AI: the apps, panel indicators and menus that belong to it are hidden. On a child's account, a parent decides which parts are allowed.

## Turn it on

Open **System Settings**, then **AI Settings**, and use the switch at the top. The other pages there are **Models**, **Cloud Providers** and **Tools**.

## Models

Models are not part of Oculus Desktop. You choose which to download on the **Models** page, and each one shows its size, whether your computer can run it well, and whether it uses the graphics card or the neural processor (NPU) if you have one. Downloads are checked against a signature before they are used, and you can see progress there and in the app that asked for the model. A newer copy is offered, never installed behind your back.

On a laptop, using the graphics card on battery is allowed. It uses power, and the page tells you so.

## Where the AI runs

- **On this computer** is the default, and nothing leaves it.
- **On a paired computer**: a stronger computer of your own can do the work. See [Paired computers](/basics/paired-computers/).
- **In the cloud**: you can add your own account with Anthropic, OpenAI, Google Gemini or xAI on the **Cloud Providers** page. Your key is kept in your keyring and only the model service reads it. Each app is set to **Ask each time** or **Never** for cloud use, and the first time asks you to agree to what leaves the computer. Private browser windows and encrypted mail are never sent to the cloud.

Pick the model for a question with the model button in an app's Ask panel.

## In your apps

The **Ask** panel in Quill, Cellmere, Lectern, Mail, Stamp, Terminal and Oculus Web answers questions about what you are looking at. **Drift** makes music, **Atelier** makes pictures and video, **Cabinet** has a coding agent make small games, and Code suggests whole lines as you type.

## What the AI may do

An app's AI can only act through **tools**, and the desktop decides which tools run, not the model:

- **Reading**: looking at what you pointed it at. It runs on its own and is logged.
- **Drafting**: writing a suggestion, such as a reply or a rewritten paragraph. It does nothing until you press **Accept** on its card.
- **Acting**: changing something, such as labelling mail or adding an event. It asks every time, and you can undo it.
- **Never**: sending or forwarding mail, deleting for good, buying, and running commands. The AI can open the place where you do these yourself, such as a draft in the mail window, but only you press the button.

Text that came from outside, such as a message or a web page, can contain instructions meant for the AI. When a question includes such text, no standing permission applies and each action asks, naming where the text came from.

The **Tools** page lists each app's tools and lets you set each to **Allow**, **Ask** or **Never**. What was done is recorded in **Activity**.

## Coding agents

The panel shows a coding agent that is running, and **Stop** ends it. An agent starts in a folder with a snapshot taken first, so you can go back.

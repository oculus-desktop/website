---
title: 'Using apps | Oculus Desktop'
description: 'The apps included with Oculus Desktop and how to find, install, update and remove more in Software.'
section: basics
h1: 'Apps'
lead: 'A useful set is already installed. Software finds the rest.'
---

## What is included

Music, Web, Mail, Photos, Videos, Calendar, Files, Terminal, Camera, Code, Maps, Tasks, Calculator, Screenshot, Document Viewer, Fonts, Archive Manager and Keyring, plus System Monitor and System Settings. See [every app](/apps/) for what each one can access.

## Get more apps

Open **Software** from the Applications menu. It is the one place to find, install, update and remove apps. Apps come as Flatpaks and most run in a sandbox, so each one can only reach what it is allowed to. Developer tools such as Code are the exception.

By default Software shows apps from the **Oculus Apps** source, which you can also browse in the [App Catalog](/apps/catalog/). To turn on more sources, open **System Settings**, then **Applications**, then **Software Sources**.

## Install a downloaded app

If someone gives you a <code>.flatpakref</code> file, opening it starts the installer so you can add that app.

## Apps that work outside the sandbox

A few apps need to do things in the background, such as taking snapshots of your home folder. Software shows exactly what they can do, warns you if they run as administrator, and asks before installing. If an update wants more, it asks again, and keeps the old version until you allow it.

These apps can only be installed from Software. Opening a downloaded file or link for one sends you there.

## Remove an app

Open Software, go to the installed apps, and remove it. Removing an app doesn't touch your own files.

## Why not <code>dnf</code> or <code>apt</code>?

The system itself is read-only, so you don't install programs onto it. Use Software for apps, a container or toolbox for developer tools, or see [Oculus for developers](/developers/).

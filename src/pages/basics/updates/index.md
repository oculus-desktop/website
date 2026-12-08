---
title: 'Updates | Oculus Desktop'
description: 'How updates work on Oculus Desktop: the whole system updates in one piece, you choose when to restart, and you can roll back.'
section: basics
h1: 'Updates'
lead: 'The whole system updates in one piece, and you stay in control of when.'
---

## How it works

Oculus Desktop is one signed system image. When a new one is ready, your computer downloads it in the background and prepares it. Nothing changes until you restart, and your computer never restarts by itself.

## When an update is ready

You'll see a notification that an update is ready, with a **Restart Now** button. You can also open **System Settings**, then **System**, and use **Restart to Apply Update** when you are ready.

## What's in an update

**System Settings**, then **System**, shows how big the download is, which packages change, and progress while it downloads. It also lists the packages you have installed.

## Going back

If something isn't right after an update, the previous system is kept. In **System Settings**, then **System**, you can roll back to it. Your files and apps are not affected.

## What stays the same

Your files, your apps and your settings live outside the system image, so an update or a rollback doesn't replace them.

## Checking what you are running

If you are comfortable with a terminal, this shows the running image and any staged update:

```
sudo bootc status
```

## Apps update separately

Apps are updated through Software, not with the system.

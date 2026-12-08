---
title: 'Troubleshooting | Oculus Desktop'
description: 'Fixes for common Oculus Desktop problems: installing, updates, apps, video and graphics.'
section: help
h1: 'Troubleshooting'
lead: 'Find your symptom, then try the steps in order.'
---

## Installing and booting {: #install }

**The computer doesn't start from the USB drive.**

1. Open the boot menu when the computer starts (often <kbd>F12</kbd>, <kbd>F10</kbd> or <kbd>Esc</kbd>) and choose the USB drive.
2. Write the installer to the drive again, and verify the download using the checksum on the [download page](/download/).
3. Check that the computer starts in UEFI mode.

**The installer says it can't download.** The installer needs an internet connection. Connect to a network and try again.

**The installer says there is not enough space.** Oculus Desktop needs a disk of at least 42 GB.

## Updates {: #updates }

**An update seems stuck.** Look at the state of the system:

```
sudo bootc status
```

Restarting applies a staged update. If the new system isn't right, roll back from System Settings, then System.

## Apps {: #apps }

**An app won't start.** Try starting it from a terminal with <code>flatpak run</code> and the app's ID, and read the message it prints. Check that the app has the permissions it needs.

**An app can't open my files.** Apps are sandboxed. See the app's [page](/apps/) for what it can reach, and use the app's Open button so you can pick a file.

## Video and sound {: #media }

**A video won't play.** Ogg Theora and MP3 play out of the box. Video that uses DRM isn't built in. For more formats, add the Extra Codecs package in Software.

## Graphics {: #graphics }

**NVIDIA machines** include NVIDIA's driver. If your computer uses Secure Boot, the installer guides you through enrolling a key for it.

## Connections and devices {: #devices }

**A cloud drive doesn't appear.** Check the account in System Settings, then Online Accounts, and that you are online. Remove it and add it again if it asks you to sign in repeatedly.

**Tailscale won't connect.** Check that it is switched on and signed in under System Settings, then Network, which also lists problems it has noticed.

**A game controller isn't detected.** Try a cable first. For Bluetooth, remove it in Settings and pair it again.

## Developer tools {: #developers }

**A command isn't found, or a developer feature misbehaves.** Run <code>oculus-dev doctor</code>. It says what is wrong and how to fix it.

## Still stuck?

Ask in [GitHub Discussions](https://github.com/oculus-desktop/os-image/discussions), or see [Report a bug](/help/report-a-bug/).

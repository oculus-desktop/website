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

## Still stuck?

Ask in [GitHub Discussions](https://github.com/oculus-desktop/os-image/discussions), or see [Report a bug](/help/report-a-bug/).

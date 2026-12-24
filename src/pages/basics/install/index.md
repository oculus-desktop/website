---
title: 'Install | Oculus Desktop'
description: 'How to install Oculus Desktop: write the installer to a USB drive, start your computer from it, and follow the installer.'
section: basics
h1: 'Install Oculus Desktop'
lead: 'You need a computer, a USB drive and about half an hour.'
---

## Before you start

- A computer that starts with **UEFI** (most computers made in the last decade).
- A disk of at least **42 GB** to install on.
- A **USB drive** of 4 GB or more. Everything on it will be erased.
- An **internet connection**. The installer downloads the system while it installs.
- Back up anything important. Installing can erase the disk you choose.

## 1. Get the installer

Download the installer from the [download page](/download/). The page also shows how to verify the file with its signed checksum.

## 2. Write it to a USB drive

The easiest way is **Fedora Media Writer**, available for Windows, macOS and Linux from [fedoraproject.org](https://fedoraproject.org/workstation/download). Choose to use your own image, pick the Oculus installer file you downloaded, select your USB drive and write it.

Other tools that write disk images also work, such as balenaEtcher, Rufus (in DD mode) and the <code>dd</code> command. Check the drive name carefully before using <code>dd</code>.

## 3. Start from the USB drive

Restart the computer and open its boot menu (the key depends on the maker, often <kbd>F12</kbd>, <kbd>F10</kbd> or <kbd>Esc</kbd>). Choose the USB drive.

## 4. Follow the installer

The installer asks you to choose a language and a disk. It then offers to **encrypt the drive**, and suggests that you do. On a computer with a security chip (TPM) and Secure Boot, the chip unlocks the drive at startup, so there is no extra password: write down the recovery key the installer shows you. Otherwise you choose an encryption password.

<figure class="inset-row">
<img src="/assets/shots/installer-encrypt-light-2x.webp" width="849" height="600" loading="lazy" alt="The installer's drive encryption step on a computer without a security chip, with an encryption password and a Don't Encrypt button.">
</figure>

When it finishes, restart and remove the USB drive.

## 5. First start

The first time Oculus Desktop starts it asks you to create your account. There is no default account and no password to look up. Carry on to [First steps](/basics/first-steps/).

## If something goes wrong

See [installation troubleshooting](/help/troubleshooting/#install) and [Recovery](/help/recovery/).

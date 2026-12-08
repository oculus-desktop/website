---
title: 'Passwords | Oculus Desktop'
description: 'Where Oculus Desktop keeps saved passwords, how the Keyring app works, and what can lose them.'
section: basics
h1: 'Passwords'
lead: 'Saved once, locked to your computer.'
---

## Where they are kept

When an app offers to remember a password, it goes into your **keyring**, which opens when you sign in.

On computers with a security chip (a TPM), the keyring is encrypted with a random key that only that chip can unlock. Without one, your login password protects it.

## The Keyring app

Open **Keyring** to search your saved passwords, copy one, or delete it.

<picture>
<source srcset="/assets/shots/keyring-dark-1x.webp 1x, /assets/shots/keyring-dark-2x.webp 2x" media="(prefers-color-scheme: dark)">
<img src="/assets/shots/keyring-light-2x.webp" width="800" height="561" loading="lazy" alt="Keyring listing saved passwords, noting that it opens with this computer’s security chip.">
</picture>

## What can lose them

<div class="callout">On a computer with a TPM, you lose your saved passwords if you clear the TPM, reinstall, or move your home folder to another computer. Keep important passwords somewhere you can get them back.</div>

## What it doesn't protect against

The keyring keeps your passwords safe if someone takes your disk. It doesn't protect them from programs you run, or from an administrator of the computer.

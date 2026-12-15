---
title: 'Security | Oculus Desktop'
description: 'How Oculus Desktop is protected: a read-only signed system image, SELinux, sandboxed apps, encrypted home folders, and signed releases.'
h1: 'Security'
lead: 'Security that works without you having to think about it, and a plain list of what we have not done yet.'
---

## A read-only, verified system

The root of the system is mounted read-only (composefs). Programs can't quietly modify it, and it only changes when a new signed image is installed.

## Signed releases

The system image and installer checksums are signed with Sigstore (cosign). The [download page](/download/) shows how to check them yourself.

## Mandatory access control

SELinux is enforcing on the installed system.

## Apps in a sandbox

Apps come as Flatpaks and run in a sandbox, so each one only reaches what it was granted. Every [app page](/apps/) lists what that is: for example Music can read your Music folder and has no network access, and Photos has no network access at all.

Some developer tools are not sandboxed: Code, and the optional Antigravity IDE and Claude, run commands on your computer as you. The [App Catalog](/apps/catalog/) says so for each.

## Encrypted by default

Home folders are created as LUKS-encrypted systemd-homed volumes, and the installer offers full-disk encryption. There is no default account or password: you create your own the first time you start. If encryption isn't possible, setup tells you and asks first.

## Saved passwords

On computers with a TPM security chip, your keyring is encrypted with a random key sealed to that machine. Otherwise your login password protects it. The Keyring app shows what is saved. See [Passwords](/basics/passwords/).

## Firewall

Settings lets you choose how much to trust each network, write rules in plain language, set rules that expire, or block everything incoming.

## Keys for developers

An SSH agent remembers key passphrases in your keyring, signed Git commits are one setup command away, and hardware security keys are supported.

## Updates and rollback

Updates are staged, installed as a whole and never forced. The previous system image stays available.

## What we haven't done, or can't promise

- The default firewall setting allows incoming connections on ports 1025 and above. Choose a stricter setting for a network you don't trust.
- The keyring doesn't protect passwords from programs you run, or from an administrator of the computer.
- For local development, each computer makes its own certificate authority and trusts it system-wide. Administrators of that computer can read its private key.
- We have not yet confirmed Secure Boot on real hardware for this release. The signed Fedora boot loader packages are included, and NVIDIA's kernel modules are meant to be signed with a key you enroll.
- Screen Time limits for children are not a security boundary. Someone with administrator rights, or who can start the computer from other media, can get around them, and a child who knows the terminal can get around website blocking. We have tested them in virtual machines, not widely on real hardware, and nobody independent has reviewed them.
- Web video that uses DRM is not built in.

## Report a vulnerability

Please open a private security advisory at [github.com/oculus-desktop](https://github.com/oculus-desktop). A dedicated security policy is on the way.

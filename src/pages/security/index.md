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

## Encrypted by default

Home folders are created as LUKS-encrypted systemd-homed volumes, and the installer offers full-disk encryption. There is no default account or password: you create your own the first time you start.

## Updates and rollback

Updates are staged, installed as a whole and never forced. The previous system image stays available.

## What we haven't done, or can't promise

- If encrypted storage isn't possible when your account is created, setup can fall back to an unencrypted home. We are working on making that visible.
- We have not yet confirmed Secure Boot on real hardware for this release. The signed Fedora boot loader packages are included, and NVIDIA's kernel modules are meant to be signed with a key you enroll.
- Screen Time limits for children are included, but we have not yet confirmed that they are enforced, so we don't promise them.
- Web video that uses DRM is not built in.

## Report a vulnerability

Please open a private security advisory at [github.com/oculus-desktop](https://github.com/oculus-desktop). A dedicated security policy is on the way.

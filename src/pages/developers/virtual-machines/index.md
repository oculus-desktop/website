---
title: 'Virtual machines | Oculus Desktop'
description: 'Create and run QEMU/KVM virtual machines on Oculus Desktop with oculus-vm.'
section: developers
h1: 'Virtual machines'
lead: 'One command to make a machine, one to run it.'
---

## Create and run

```
oculus-vm create test --iso install.iso --disk 40G --mem 4G
oculus-vm run test
oculus-vm list
oculus-vm delete test
```

Machines start with UEFI and a software TPM 2.0. Add <code>--secureboot</code> for Secure Boot, and <code>--share FOLDER</code> to share a folder with the guest.

## ARM64

<code>--arch aarch64</code> runs ARM64 machines by emulation. They are slow, and have no TPM or folder sharing. ARM64 containers run the same way.

## What it isn't

<code>oculus-vm</code> is a command-line tool. There is no graphical virtual machine manager yet.

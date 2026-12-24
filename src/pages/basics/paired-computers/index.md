---
title: 'Paired computers | Oculus Desktop'
description: 'Link two of your own computers so one can use the other: its AI models, an SSH login and its desktop.'
section: basics
h1: 'Paired computers'
lead: 'Link your own computers over your Tailscale network, with nothing to type but a number.'
---

Pairing links your account on one computer to your account on another, so they can use each other. It needs [Tailscale](/basics/tailscale/) on both computers, signed in as the same Tailscale user.

## Pair two computers

1. On the first computer open **System Settings**, then **Paired Computers**, and choose **Pair a Computer**. Your other Oculus computers on the same Tailscale account are listed.
2. The other computer asks you to approve, and shows a six-digit number. Check that it matches the one on the first computer.
3. Enter your password on both computers when asked.

## What a pairing gives you

- **AI from a stronger computer.** The models on the other computer appear in the model list as "On" that computer. This is off until you turn it on, for each direction. Remote use stays on your Tailscale network, and the app tells you when a request leaves the computer.
- **A login without a password.** The other computer is added to your SSH settings, with its host key checked from the start. If your account there already uses sudo without a password, sudo works over the same login. Pairing never changes that setting.
- **Open Desktop.** Show the other computer's desktop on this one without another sign-in. If you are signed in there, you see that session and a notice on it says it is in use. Otherwise you get a separate desktop. Switch **Allow Open Desktop from this computer** off to refuse it.

Child accounts cannot be paired unless a parent approves.

## Unpair

Choose **Unpair** on the computer's page. It removes the keys and settings on this computer at once, even if the other one is off, and the other one drops its side the next time it connects.

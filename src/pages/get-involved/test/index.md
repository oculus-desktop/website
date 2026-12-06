---
title: 'Test builds | Oculus Desktop'
description: 'How to try upcoming Oculus Desktop builds in a virtual machine and report what you find.'
section: involved
h1: 'Test builds'
lead: 'Try new builds before they reach everyone.'
---

The system image is rebuilt regularly and published to the container registry as <code>ghcr.io/oculus-desktop/os-image</code>. The <code>latest</code> tag is rebuilt nightly, and there are dated tags too.

## Try one safely

Run it in a virtual machine so your own computer isn't affected. To move a running system to a different tag:

```
sudo bootc switch ghcr.io/oculus-desktop/os-image:latest
```

Restart to use it. Roll back from System Settings if it misbehaves.

## What to check

Sign in, open the apps, play a video, take a screenshot, and run <code>sudo bootc status</code>. Report what breaks using [Report a bug](/help/report-a-bug/).

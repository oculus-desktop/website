---
title: 'Known limits | Oculus Desktop'
description: 'What Oculus Desktop does not do yet, what we have not tested, and where its protections stop.'
section: help
h1: 'Known limits'
lead: 'What we have not done, have not tested, or cannot promise.'
---

## Security {: #security }

- The default firewall setting allows incoming connections on ports 1025 and above. Choose a stricter setting for a network you don't trust.
- The keyring doesn't protect passwords from programs you run, or from an administrator of the computer.
- On a computer with a TPM, you lose saved passwords if you clear the TPM, reinstall, or move your home folder to another computer.
- For local development, each computer makes its own certificate authority and trusts it system-wide. Administrators of that computer can read its private key.
- We have not yet confirmed Secure Boot on real hardware. The signed Fedora boot loader packages are included, and NVIDIA's kernel modules are meant to be signed with a key you enroll.
- Web video that uses DRM is not built in.
- There is no backup app yet.

## Privacy {: #privacy }

- Software you install, websites you visit and accounts you add have their own privacy practices.
- Some developer tools, such as Code, and the optional Antigravity IDE and Claude, are not sandboxed. They run commands on your computer as you.

## Family safety {: #family }

- Screen Time limits are not a security boundary. Someone with administrator rights, or who can start the computer from other media, can get around them. Give a child a standard account.
- A child who knows the terminal can get around website blocking.
- Website blocking doesn't cover browsers installed from outside Oculus.
- Games inside Steam, Lutris or Nexus Launcher aren't limited one by one.
- We have tested these features mainly in virtual machines, not widely on real hardware, and nobody independent has reviewed them.
- Managing another computer needs both on the same Tailscale or Headscale network, and the child's computer must be on to change its limits.

## Gaming {: #gaming }

- Not every game runs. Games with kernel-level anti-cheat often do not work on Linux, and do not work in Nexus Launcher.
- We have not yet verified every part of Steam on real hardware, including 32-bit games, controllers and in-game overlays.
- Nexus Launcher is unofficial and is not a Microsoft or Xbox product. We have not tested signing in or playing games with it.
- We have verified RGB lighting on very few devices.
- We have not tried VR with a headset yet, including SteamVR controllers and trackers.

## Developing {: #developing }

- <code>oculus-vm</code> is a command-line tool. There is no graphical virtual machine manager yet.
- ARM64 virtual machines and containers are emulated and slow.
- Podman is not Docker Engine, so a few features differ.

## Report a problem

See [Report a bug](/help/report-a-bug/). For a security issue, open a private security advisory at [github.com/oculus-desktop](https://github.com/oculus-desktop).

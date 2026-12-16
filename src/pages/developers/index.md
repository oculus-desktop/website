---
title: 'Developers | Oculus Desktop'
description: 'Build apps for Oculus Desktop with its SDK, or build anything else on it: Git, containers, language tools and virtual machines.'
section: developers
h1: 'Oculus for developers'
lead: 'Build anything on Oculus, or build apps for it.'
---

<picture>
<source srcset="/assets/shots/home-developers-dark-1x.webp 1x, /assets/shots/home-developers-dark-2x.webp 2x" media="(prefers-color-scheme: dark)">
<img src="/assets/shots/home-developers-light-2x.webp" width="464" height="290" loading="lazy" alt="Code with a project open and its built-in terminal.">
</picture>

## Build on Oculus

Your tools, ready on day one, without touching the system.

### What's included

- **Git** and the **GitHub CLI**.
- **Code**, an editor with completion, error checking and a built-in terminal.
- **Terminal**.
- **Podman** for rootless containers, which also answers to <code>docker</code>.
- **Toolbox**, for a normal development environment inside a container.
- **mise**, which installs and switches language versions.
- **Virtual machines** with QEMU and KVM.

**Many common developer tools install themselves the first time you use them.** Type <code>node</code>, <code>go</code> or <code>cargo</code> in Terminal and Oculus fetches it with [mise](https://mise.jdx.dev/), using the version your project asks for. This needs an internet connection, and works in a terminal, not from scripts or other apps.

Outside a project that names a version, the newest release is installed and becomes your default. Change it any time, for example <code>mise use -g node@22</code>.

<details class="toollist">
<summary>Every command that installs on first use</summary>
<table>
<thead><tr><th scope="col">Tool</th><th scope="col">Commands</th></tr></thead>
<tbody>
{%- for t in data.devtools %}
<tr><th scope="row">{{ t.tool }}</th><td>{% for c in t.commands %}<code>{{ c }}</code>{% if not loop.last %}, {% endif %}{% endfor %}</td></tr>
{%- endfor %}
</tbody>
</table>
<p><code>python</code> and <code>python3</code> are already included.</p>
</details>

### Get set up

```
oculus-dev setup
```

This sets your Git name and email, makes an SSH key, signs you in to GitHub and turns on signed commits. To check that everything is working:

```
oculus-dev doctor
```

### Keep the system clean

The system root is read-only, so what you install for a project doesn't change it. Tools live in your home folder or in containers, and you can throw them away when you are done.

### Read it, build it

The system image is published at <code>ghcr.io/oculus-desktop/os-image</code>, and its source, the installer and this website are all on [GitHub](https://github.com/oculus-desktop). See [Open source](/open-source/).

### Go further

- [Tools and languages](/developers/tools/)
- [Containers and local services](/developers/containers/)
- [Virtual machines](/developers/virtual-machines/)

## Build for Oculus

Native apps are written with GTK and Granite, packaged as Flatpaks, and listed in Oculus Software.

- [Building apps for Oculus Desktop](/developers/apps/)
- [Human Interface Guidelines](/developers/hig/)
- [Get your app listed](/developers/apps/publish/)

Optional apps include Claude and the Antigravity IDE. They are not sandboxed: they run commands on your computer as you.

[See what these tools don't cover](/help/limitations/#developing)

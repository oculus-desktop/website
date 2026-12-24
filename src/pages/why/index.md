---
title: 'Why Oculus | Oculus Desktop'
description: 'Why choose Oculus Desktop, whether you are coming from Windows or from another Linux, with a sourced comparison.'
h1: 'Why Oculus'
lead: 'A computer that stays working, keeps to itself, and is ready for the whole household.'
---

Read [our charter](/charter/) for why Oculus Desktop exists and what we hold ourselves to.

## Coming from Windows

- **No online account, ads or upsells.** You make a local user and start using your computer.
- **Updates wait for you.** Nothing restarts by itself, and you can roll back.
- **Keep a good PC in use.** There is no TPM requirement and no list of approved processors.
- **Family safety without a Microsoft account.** Manage your child's computer from your own.
- **Your desktop from elsewhere.** Turn on Remote Desktop and unlock your own session from another computer.

## Coming from another Linux

- **One system, updated as a whole.** No half-upgraded state, and the previous version is kept.
- **NVIDIA built in,** with Steam and Lutris in Software.
- **Ready for developers.** Many tools install on first use, <code>docker</code> commands work, and local databases and HTTPS are a command away.
- **Sign in with a PIN,** with saved passwords locked to your computer's security chip.

## How Oculus compares

Checked against each project's own documentation on {{ data.compare.reviewed }}. Every answer links to the project's own documentation or source code. For elementary OS we looked at its build configuration on GitHub, and an unreleased 9.0 branch there uses a different design than the current stable release. KDE Plasma and GNOME are desktops that run on many different distributions, so we describe the desktop's own apps and say n/a where the answer belongs to the distribution that ships it.

<div class="cmp-wrap" role="region" aria-label="Comparison table" tabindex="0">
<table class="cmp">
<thead><tr><th scope="col">Capability</th><th scope="col" class="us">Oculus</th>
{%- for p in data.compare.peers %}<th scope="col">{{ p.name }}</th>{% endfor %}</tr></thead>
<tbody>
{%- for r in data.compare.rows %}
<tr><th scope="row">{{ r.label }}</th><td class="us"><span class="badge yes">{{ r.oculus.v }}</span></td>
{%- for c in r.cells %}<td><span class="badge {{ c.cls }}">{{ c.v }}</span></td>{% endfor %}</tr>
{%- endfor %}
</tbody>
</table>
</div>

### Notes and sources

Versions checked:
{%- for p in data.compare.peers %} {{ p.name }}, {{ p.version }}{% if not loop.last %};{% endif %}{% endfor %}.

<div class="cmp-notes">
{%- for r in data.compare.rows %}
<details><summary>{{ r.label }}</summary>
<dl>
<dt class="ours">Oculus</dt><dd>{{ r.oculus.note }}</dd>
{%- for c in r.cells %}
<dt>{{ c.peer }}</dt><dd>{{ c.note }}{% for s in c.sources %} <a href="{{ s }}" rel="noopener">[{{ loop.index }}]</a>{% endfor %}</dd>
{%- endfor %}
</dl>
</details>
{%- endfor %}
</div>

Spot a mistake? [Tell us](https://github.com/oculus-desktop/website/issues) and we will correct it.

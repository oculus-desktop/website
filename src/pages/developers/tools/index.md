---
title: 'Developer tools and languages | Oculus Desktop'
description: 'Git, command-line tools, language versions with mise, and the Code editor on Oculus Desktop.'
section: developers
h1: 'Tools and languages'
lead: 'What is already there, and how the rest arrives.'
---

## Git

Git, Git LFS and the GitHub CLI (<code>gh</code>) are part of the system, with <code>delta</code> and <code>difftastic</code> for readable differences. Passwords and tokens are saved in your keyring. Azure Repos (<code>dev.azure.com</code>) signs you in with Microsoft's Git Credential Manager the first time you use an organization; to pick which account it uses, run <code>oculus-dev azure &lt;organization&gt; &lt;account&gt;</code>.

## Command-line tools

<code>rg</code> (ripgrep), <code>fd</code>, <code>bat</code>, <code>eza</code>, <code>fzf</code>, <code>zoxide</code>, <code>tmux</code>, <code>direnv</code>, <code>yq</code>, <code>btop</code>, <code>just</code> and the Android <code>adb</code> tools.

## Languages

[mise](https://mise.jdx.dev/) installs languages into your home folder. Running a missing command fetches the latest version, or the one your project asks for. See [the full list of commands](/developers/).

To pin a version for a project:

```
mise use node@22
```

To turn automatic installing off, set <code>OCULUS_NO_MISE_FALLBACK=1</code>.

## Code

Code uses your language's own language server for completion, errors, go to definition, rename, code actions and formatting. **Run Task** offers the build and test commands for projects such as .NET, Maven, Gradle, Cargo, Go, npm, make, just and dev containers. Its terminal and Git are your computer's own, so Code is [not sandboxed](/apps/code/).

## Keys and signing

An SSH agent remembers key passphrases in your keyring. <code>oculus-dev setup</code> turns on signed commits. Support for hardware security keys and smart cards is included.

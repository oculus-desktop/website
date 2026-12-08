# Claim audit

Every claim published on the site that needs checking against a running system is listed here with what proved it.
Image under test: release `2026.12.07-3967`, the QCOW2 booted in QEMU with a software TPM
(`screenshots/vm.py`), plus one run of the release ISO. Checks marked 2026-12-05 are from release
`2026.12.05-1949` and were not repeated.

## Checked

| Claim | Check | Result | Date |
|---|---|---|---|
| Default apps, including Code, Maps, Document Viewer, Fonts, Archive Manager | `flatpak list --app` against `/usr/share/oculus/preinstall.list` | The 16 preinstalled Flatpaks match | 2026-12-07 |
| Dock contents | First boot | Files, Web, Mail, Tasks, Calendar, Music, Videos, Photos, Software. No Terminal. | 2026-12-07 |
| Developer commands on the host | `command -v` | git, git-lfs, gh, delta, difft, rg, fd, bat, eza, fzf, zoxide, tmux, direnv, yq, btop, just, adb, docker, podman, toolbox, mise, oculus-dev, oculus-vm, python, python3, ssh-keygen, ykman. Not present: cosign, pip, node, go, cargo, dotnet. | 2026-12-07 |
| Tools install on first use | `node --version` in a fresh account | Installs and runs **once**. In the next shell the mise shim fails with "No version is set" until `mise use -g node` (see Known problems). The site says to do that. | 2026-12-07 |
| Developer setup is sound | `oculus-dev doctor` in Terminal | All checks pass; only the unset Git identity, expected before `oculus-dev setup` | 2026-12-07 |
| Saved passwords sealed to the TPM | Keyring window; helper uses `systemd-creds --with-key=host+tpm2` | "Opens with this computer's security chip" | 2026-12-07 |
| Home is encrypted, SELinux enforcing, root read-only | `homectl inspect`, `getenforce`, `findmnt /` | LUKS home, Enforcing, read-only composefs | 2026-12-07 |
| Firewall defaults | `firewall-cmd --list-all` | Running; `FedoraWorkstation` zone, ssh, samba-client, dhcpv6-client, ports 1025-65535 open | 2026-12-07 |
| Tailscale is off until chosen | `systemctl is-enabled tailscaled`; welcome tour | Disabled and inactive; the tour has an opt-in "Use Tailscale" step | 2026-12-07 |
| Local certificate authority | `ls -l /var/lib/oculus/mkcert` | Key is `root:wheel 0640` | 2026-12-07 |
| Updates download on their own and wait for a restart | Update units; welcome tour; staged an image and opened Settings | `bootc upgrade` stages in the background, skipped on metered networks; Settings says "Restart to Apply Update" | 2026-12-07 |
| Release verification commands on /download/ | Ran both in the VM against the release ISO | `OK` and `Verified OK`. Current cosign warns that `--signature` and `--certificate` are deprecated. | 2026-12-07 |
| Software shows what an app can access | Opened apps in Software | Warnings (for example Home Folder Access) appear for **not yet installed** apps only. The site says "before you install". | 2026-12-07 |
| "Open in Software" opens the app's page | Clicked the catalog button in Web (Software closed) and Chromium (Software running) | Right page both times, after the browser's own confirmation. **Firefox not tested**: its first run requires accepting Mozilla's terms. | 2026-12-07 |
| Button only on desktop Linux | Ran the page's script with Linux, Windows, macOS and Android user agents | Shown for Linux only | 2026-12-07 |
| Catalog matches the app source | `flatpak remote-ls oculus --app` against the built pages | Same 154 apps | 2026-12-07 |
| Software link handling (oculus-appcenter `fix/appstream-links`, **not released**) | Patched build in the VM with Flathub added | Chooses Oculus Apps for an app in both; an unknown ID ends in search | 2026-12-07 |
| Installer asks about encryption; downloads the system | Ran the release ISO on an empty disk | "Enable Drive Encryption" step, "downloaded while it installs" | 2026-12-07 |
| Quill installs from Software and opens documents | Installed it, opened a Markdown document | Headings, table and list render. DOCX round trips were not tested. | 2026-12-07 |
| Code edits a project and has a terminal | Opened a project | Works; the terminal starts with job-control warnings (see Known problems) | 2026-12-07 |
| Maps shows places | Searched "lisbon" | Map loads; result names show as "Unknown" (see Known problems) | 2026-12-07 |
| Keyboard shortcuts | Default settings queried in the VM; Super+S, Print pressed | Match the page. Super alone, Alt+F2 and Super+T do **not** work and are no longer listed. Most others were checked in settings only. | 2026-12-07 |
| Compare table, all Oculus source is public | `gh repo list oculus-desktop` | 74 repositories, all public | 2026-12-07 |
| Telemetry units | `systemctl list-unit-files` | `rpm-ostree-countme.timer` enabled. Can't say "nothing is counted". | 2026-12-07 |
| Secure Boot state | VM firmware has no Secure Boot | **Not confirmed** | 2026-12-05 |
| Graphics stack; no hardware video decode claim | `rpm -q` | Mesa and firmware present, `mesa-va-drivers` not installed | 2026-12-05 |
| Camera live feed | VM GPU has no GL | **Not confirmed**, no screenshot | 2026-12-05 |
| Compare table, peers | web research | `src/data/compare.json` holds verdicts and sources. Re-review each release. | 2026-12-05 |

## Screenshots made with fake accounts

The cloud drives and Tailscale devices in the screenshots are fake (`screenshots/fixtures/`): Online Accounts
entries with no credentials, and a local Headscale server. They show the interface and are **not** evidence
that signing in, browsing a drive or sharing works with the real services.

## Not checked

Real Google, Microsoft and Tailscale sign-in; game controllers; Secure Boot; hardware security keys;
rollback from Settings and from the boot menu; `oculus-vm`; local services with `oculus-dev up`; Screen Time.

## Known problems found while checking (2026-12-07)

1. Pressing Super (or Alt+F2) does not open the Applications menu: Gala runs `io.elementary.wingpanel`, which no
   longer exists (`oculus-gala/data/gala.gschema.xml`).
2. Super+T does not open Terminal: the override sets a `media-keys` key that GNOME 51 removed
   (`oculus-default-settings`).
3. Auto-installed tools work only once outside a project: `mise activate` puts the shims on `PATH`, so the
   command-not-found handler no longer runs (`os-image/rootfs/etc/profile.d/oculus-mise.sh`).
4. Code's terminal prints "cannot set terminal process group" and has no job control.
5. Maps search results show "Unknown, Unknown, Unknown".
6. In the welcome tour, cancelling the password prompt for a software source reports a network error.
7. Web was reported "not responding" while its "Open in External App?" prompt was open (seen on the first try,
   not the second; the VM renders in software).

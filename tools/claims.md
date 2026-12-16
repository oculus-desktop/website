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
| Update counter (privacy page) | `systemctl list-unit-files`; fix in `os-image` tried in a test container; its CI build and publish run | `rpm-ostree-countme.timer` enabled. The fix (`os-image` 054e652) is in the published image, built 2026-12-16; installed computers get it with their next update. The counter has **not** been run on an updated computer. | 2026-12-15 |
| Marketing refresh: screenshots and pages (family, gaming, privacy, security) | Release `2026.12.15` QCOW2 in QEMU with a software TPM; installed Steam, Lutris, Nexus Launcher and Marquee from Software's source | The pages shown exist as pictured: Screen Time (tabs, weekend hours, web categories), Other Computers, firewall, History, Location, app permissions, Game Controllers (virtual pad, live presses), Lighting (virtual devices), Marquee approved-only mode, Home Screen. Games category lists the three launchers. | 2026-12-15 |
| `oculus-dev up` starts a service | `oculus-dev up redis` in the VM | Container runs as `oculus-redis.service`. Postgres, mail, storage, proxy and routes **not** tried. | 2026-12-15 |
| PIN sign-in | Checked on the published image when released (emulated TPM) | Login, lock screen, cold boot. No real TPM. Not repeated. | 2026-12-13 |
| Remote Desktop unlocks your own session | VM with FreeRDP before release | Connect, unlock, disconnect. Real clients and a tailnet **not** tried. Not repeated. | 2026-12-13 |
| Managing a child's computer: changes, requests, viewing the screen, weekend hours | Two and three VMs on a local Headscale, mostly on builds before release | Passed. **Not** repeated on the released image; no real hardware or Tailscale. | 2026-12-14 |
| Blocked page in Web offers to ask | Family release tests; filtering fix checked on real hardware | Not repeated on 2026.12.15. | 2026-12-14 |
| Marquee has no comments or web links | Source (`oculus-marquee`) | As designed | 2026-12-15 |
| Steam and Lutris use the faster graphics chip; performance profile and Do Not Disturb while gaming | `PrefersNonDefaultGPU` in the installed Steam and Lutris desktop files; source of `oculus-panel-power` (GameModeManager) and `oculus-settings-daemon` (GameQuiet) | In the release. Behaviour with a real game on real hardware **not** seen. | 2026-12-15 |
| Kernel features on the Gaming page | Running installed system, kernel `7.3.8-300.fc45`: build config, `/dev/ntsync` with the module loaded, `vm.max_map_count`; `os-image` ships `modules-load.d/ntsync.conf` | `CONFIG_NTSYNC=m`, loaded at boot; `CONFIG_HZ=1000`; map count 1048576; `xpad`, `hid-playstation`, `hid-nintendo`, `hid-steam`. Steam and Lutris have `devices=all`. No game was run and nothing was benchmarked. | 2026-12-15 |
| Secure Boot state | VM firmware has no Secure Boot | **Not confirmed** | 2026-12-05 |
| Graphics stack; no hardware video decode claim | `rpm -q` | Mesa and firmware present, `mesa-va-drivers` not installed | 2026-12-05 |
| Camera live feed | VM GPU has no GL | **Not confirmed**, no screenshot | 2026-12-05 |
| Compare table, peers | web research | `src/data/compare.json` holds verdicts and sources. Re-review each release. | 2026-12-05 |

## Screenshots made with fake accounts

The cloud drives and Tailscale devices in the screenshots are fake (`screenshots/fixtures/`): Online Accounts
entries with no credentials, and a local Headscale server. They show the interface and are **not** evidence
that signing in, browsing a drive or sharing works with the real services.

## Platform differences page (2026-12-16)

`/developers/apps/platform/`, compared on the maintainer's computer, not in the release VM above.

| Claim | Check | Result | Date |
|---|---|---|---|
| Library, tool and version differences | `io.elementary.Platform`/`Sdk` 9.1 installed beside Oculus 27.0; files and `pkg-config` compared (`tools/platform-diff.py`) | Matches | 2026-12-16 |
| Portal list and versions | `busctl --user introspect` of `org.freedesktop.portal.Desktop`; `pantheon-portals.conf`; elementary/portals base commit | Matches. The portals themselves were not exercised. | 2026-12-16 |
| Wayland protocols, and what a Flatpak sees | Registry listed on the host and inside `com.oculusdesktop.Sdk` | The five listed globals are hidden. The layer-shell question was not seen with a real app. | 2026-12-16 |
| D-Bus names | Live introspection; fork sources diffed against `packages/upstream-bases.tsv` | Matches. Methods were not called. | 2026-12-16 |
| Fedora SDK extensions work | `golang//f45`: ran `go` in the SDK and through `flatpak build-init --sdk-extension` | Works. Other extensions and `flatpak-builder` not tried. | 2026-12-16 |
| Java, Mono, Wine declarations | Read from `flatpak-remote` extension READMEs | Not run | 2026-12-16 |

## Not checked

Real Google, Microsoft and Tailscale sign-in; game controllers; Secure Boot; hardware security keys;
rollback from Settings and from the boot menu; `oculus-vm`; local services other than Redis; game launchers starting a game.

## Problems found while checking, and where they stand

Fixed in release `2026.12.08-2324` and checked on it (2026-12-08): Super opens the Applications menu and Super+T opens
Terminal; Code's terminal has a terminal name and job control; no startup ordering loop between the SSH agent and
`oculus-session-env`; the new signature bundle verifies with cosign 3. Maps titles search results with the place's name
(checked on the published Flatpak). Super+Print no longer raises a "running in the
background" notice for Screenshot (checked on release `2026.12.08-8546`).

Fixed, checked only before release: tools installed on first use stay available (they become the global default);
Alt+F2; update status refreshes when a deployment changes; the welcome tour no longer blames the
network for a cancelled password prompt.

Open: Web was once reported "not responding" while its "Open in External App?" prompt was open (not reproduced).

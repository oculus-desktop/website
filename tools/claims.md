# Claim audit

Every claim published on the site that needs checking against a running image is listed here with the
command or screen that proved it. Image under test: release `2026.12.05-1949`, QCOW2 booted in libvirt.

| Claim | Check | Result | Date |
|---|---|---|---|
| SELinux is enforcing | `getenforce` | `Enforcing` | 2026-12-05 |
| Git is on the host image | `command -v git` | **Not found.** Do not claim git on the host; the Code app handles repositories itself, and git is available in a toolbox container. | 2026-12-05 |
| Podman and Toolbox are on the host | `command -v podman toolbox` | `/usr/bin/podman`, `/usr/bin/toolbox` | 2026-12-05 |
| Root is read-only | `df -h /` | `composefs`, 100% used | 2026-12-05 |
| Default software source | `flatpak remotes` | `oculus  system,oci,no-gpg-verify` is the only remote | 2026-12-05 |
| `bootc status` works as a normal user | Run `bootc status` | **No:** "This command must be executed as the root user". Docs must say `sudo bootc status`. | 2026-12-05 |
| Account is created at first boot, no default login | First-boot setup shown in `firstrun-account` | Create an Account screen appears before any login | 2026-12-05 |
| Ogg Theora video plays without extra codecs | Play `Big_Buck_Bunny.ogv` in Videos | Plays, no extra codecs installed | 2026-12-05 |
| Code app is a default app | Applications menu pages 1–2, search "code", `flatpak list --app`, `/usr/share/oculus/preinstall.list` | **Not installed.** Preinstalled set is Calculator, Calendar, Camera, Mail, Music, Photos, Screenshot, Tasks, Videos, Web (Epiphany 51.3); Files, Terminal, Monitor, Software, Settings are in the image. Remote has no `io.elementary.code`. Maps, Papers, Font Viewer, File Roller are not installed either. | 2026-12-05 |
| Camera shows a live feed in the VM | Loaded `vivid` test driver, PipeWire lists `vivid (V4L2)`, Camera has `devices=all` | **Viewfinder stays black.** Log: `MESA: error: ZINK: failed to choose pdev`, `egl: failed to create dri2 screen`. VM GPU has no GL; not a statement about real hardware. No Camera screenshot. | 2026-12-05 |
| Web loads real pages | Opened wikipedia.org and gutenberg.org tabs in Web | Pages render (user-mode NIC has internet) | 2026-12-05 |
| Calendar imports `.ics` | Open `alex.ics` from Files | "Select a Calendar to Import Into" dialog, events appear in month and agenda | 2026-12-05 |
| Guest sudo password | n/a | The `alex` account password is the demo one, not the lock-screen word. | 2026-12-05 |
| Secure Boot state | `mokutil --sb-state` | VM firmware doesn't support Secure Boot, so **not confirmed**. `shim-x64 16.1-7` and `grub2-efi-x64 2.12-83` are installed. | 2026-12-05 |
| Graphics stack | `rpm -q` | `mesa-dri-drivers`, `mesa-vulkan-drivers` 26.2.8, `amd-gpu-firmware`, `intel-gpu-firmware`, `linux-firmware` present. **`mesa-va-drivers` is NOT installed**, so no hardware video decode claim. | 2026-12-05 |
| Home is encrypted | `homectl inspect alex` | `Storage: luks (strong encryption)` | 2026-12-05 |
| Telemetry units | `systemctl list-unit-files` | `rpm-ostree-countme.timer` **enabled**; abrt and libreport not installed. Can't say "nothing is counted". | 2026-12-05 |
| Time source | `/etc/chrony.conf` | `pool 2.fedora.pool.ntp.org` | 2026-12-05 |
| ntsync | `lsmod` | module loaded | 2026-12-05 |
| firewalld running | `firewall-cmd --state` | D-Bus timeout, **not confirmed**; package installed | 2026-12-05 |
| Boot-menu rollback | `/boot/loader/entries` | only `ostree-1.conf` (one deployment), **not confirmed** | 2026-12-05 |
| `powerprofilesctl` | run | command not found, no power-profile claim | 2026-12-05 |
| Compare table, Oculus column | repo review + VM | Read-only root, local-user setup, sandbox permissions and public source were checked on the VM or in the repo. **Settings rollback and staged-update behaviour come from repo code and were not exercised in the VM**; image signing is checked at download, not at every boot. Re-test before release. | 2026-12-05 |
| Compare table, peers | web research | `src/data/compare.json` holds the verdict, note and fetched source URLs for every peer cell. "Not confirmed" = no source found. Re-review each release. | 2026-12-05 |
| Keyboard shortcuts on /basics/shortcuts/ | repo defaults | From the system's default settings in the repo. **Not exercised on the VM** (the guest lock screen stopped responding). Re-check each before release. | 2026-12-05 |
| Update / rollback wording on /basics/updates/ and /help/recovery/ | repo strings | "Restart Now", "Restart to Apply Update" and the roll back option in Settings, System come from repo code, **not exercised on the VM**. | 2026-12-05 |
| Troubleshooting steps | writing | `flatpak run`, `sudo bootc status`, `sudo bootc switch ...` are real commands; the NVIDIA key-enrollment wording is from the repo, not tested. | 2026-12-05 |
| Screen Time | n/a | Pages say enforcement is unconfirmed. | 2026-12-05 |

Still to check before the matching claims go live: `mokutil --sb-state`, `rpm -q shim-x64 grub2-efi-x64`,
`rpm -q mesa-dri-drivers mesa-vulkan-drivers mesa-va-drivers`, `homectl inspect alex`, telemetry units and
hosts, boot-menu rollback, a Screen Time child-account test, and one real run of each default app.

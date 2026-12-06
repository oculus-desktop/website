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

Still to check before the matching claims go live: `mokutil --sb-state`, `rpm -q shim-x64 grub2-efi-x64`,
`rpm -q mesa-dri-drivers mesa-vulkan-drivers mesa-va-drivers`, `homectl inspect alex`, telemetry units and
hosts, boot-menu rollback, a Screen Time child-account test, and one real run of each default app.

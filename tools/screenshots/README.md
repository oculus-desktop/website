# Screenshot pipeline

Screenshots come from a throwaway QEMU VM running the latest published release disk image, with a 3840x2160
display at 200% scaling, so every capture is a true 2x image. Persona: Alex Rivera (`alex`, host `oculus`).
The VM has no window and never touches the host desktop.

1. Put the release disk image at `~/vms/website/oculus.qcow2`, then `vm.py start`.
2. `vm.py ssh sh < fixtures/hidpi.sh`, reboot the guest, and create the account from `fixtures/persona.env`.
3. Load sample content as needed: `fixtures/sample-files.sh`, `calendar.py`, `keyring.sh`, `newsletter.md`,
   `online-accounts.conf` and `tailnet.sh` (fake cloud drives and a fake Tailscale network).
4. Capture with `vm.py shot`, then `process.py` crops and writes 1x/2x WebP into `assets/shots/`.
5. Switch light and dark with the Dark Mode button in Quick Settings, not with `gsettings`.

For the installer: `ISO=<release.iso> VMDIR=~/vms/installer SSH_PORT=2299 UNIT=oculus-installer-vm vm.py start`.

`shots.yml` lists the shots and where they are used. Raw captures and VM disks stay in `~/vms`, outside the repo.
Never put the fake-account fixtures into an image or a release.

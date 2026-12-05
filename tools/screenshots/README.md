# Screenshot pipeline

Screenshots come from a libvirt VM (`oculus`, 1920x1080, user-mode network) running the
latest published release disk image. Persona: Alex Rivera (`alex`, host `oculus`).

- `vm.sh` drives the guest: `shot`, `key`, `type`, `move`/`click` (QEMU input API).
- `process.py` crops and writes 1x/2x WebP, with metadata dropped, into `assets/shots/`.
- `shots.yml` is the list of shots, their alt text and the pages that use them.

Raw captures stay outside the repo (`~/vms/shots-raw`). VM disks live in `~/vms`, never `/tmp`.

#!/usr/bin/env python3
"""Run and drive the screenshot VM with plain QEMU. It has no window: it never touches the host desktop.

    vm.py start                 boot a throwaway overlay of $VMDIR/oculus.qcow2 (the release disk image)
    vm.py stop                  power off
    vm.py reset                 delete the overlay, so the next start is a fresh install
    vm.py ssh [command...]      root shell in the guest
    vm.py shot NAME             capture the display to $VMDIR/shots-raw/NAME.png
    vm.py click|move X Y        pointer, in screen pixels
    vm.py key combo [combo...]  QEMU key names joined by "+", e.g. meta_l+t ret tab
    vm.py type "text"           type ASCII text

ISO=<installer.iso> with its own VMDIR, SSH_PORT and UNIT boots the installer onto an empty disk instead.

The display is 3840x2160. Set the guest to 200% scaling so captures are true 2x images.
"""
import base64
import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path

VMDIR = Path(os.environ.get("VMDIR", Path.home() / "vms" / "website"))
WIDTH, HEIGHT = 3840, 2160
SSH_PORT = os.environ.get("SSH_PORT", "2298")
UNIT = os.environ.get("UNIT", "oculus-shots-vm")
ISO = os.environ.get("ISO")
FIRMWARE = "/usr/share/edk2/ovmf"
SHIFTED = {"_": "minus", ":": "semicolon", "|": "backslash", '"': "apostrophe", "*": "8", "$": "4", "~": "grave_accent",
           ">": "dot", "&": "7", "(": "9", ")": "0", "<": "comma", "{": "bracket_left", "}": "bracket_right",
           "@": "2", "#": "3", "%": "5", "+": "equal", "?": "slash", "!": "1", "^": "6"}
PLAIN = {" ": "spc", "/": "slash", "-": "minus", ".": "dot", "=": "equal", "'": "apostrophe", "\n": "ret",
         ";": "semicolon", "[": "bracket_left", "]": "bracket_right", "\\": "backslash", ",": "comma",
         "`": "grave_accent", "\t": "tab"}


def qmp(command, **arguments):
    with socket.socket(socket.AF_UNIX) as sock:
        sock.connect(str(VMDIR / "qmp.sock"))
        stream = sock.makefile("rw")
        stream.readline()
        for execute, args in (("qmp_capabilities", {}), (command, arguments)):
            stream.write(json.dumps({"execute": execute, "arguments": args}) + "\n")
            stream.flush()
            while True:
                reply = json.loads(stream.readline())
                if "error" in reply:
                    raise SystemExit(f"qmp {execute}: {reply['error']['desc']}")
                if "return" in reply:
                    break
        return reply["return"]


def press(*keys):
    qmp("send-key", keys=[{"type": "qcode", "data": k} for k in keys])
    time.sleep(0.06)


def type_text(text):
    for char in text:
        if char in PLAIN:
            press(PLAIN[char])
        elif char in SHIFTED:
            press("shift", SHIFTED[char])
        elif char.isupper():
            press("shift", char.lower())
        else:
            press(char)


def move(x, y):
    events = [{"type": "abs", "data": {"axis": axis, "value": value * 32767 // (size - 1)}}
              for axis, value, size in (("x", x, WIDTH), ("y", y, HEIGHT))]
    qmp("input-send-event", events=events)


def click(x, y):
    move(x, y)
    time.sleep(0.6)
    for down in (True, False):
        qmp("input-send-event", events=[{"type": "btn", "data": {"down": down, "button": "left"}}])
        time.sleep(0.1)


def start():
    VMDIR.mkdir(parents=True, exist_ok=True)
    disk, variables, key, tpm = VMDIR / "disk.qcow2", VMDIR / "vars.qcow2", VMDIR / "key", VMDIR / "tpm"
    if not disk.exists():
        base = [] if ISO else ["-F", "qcow2", "-b", str(VMDIR / "oculus.qcow2")]
        subprocess.run(["qemu-img", "create", "-q", "-f", "qcow2", *base, str(disk), "80G"], check=True)
        variables.write_bytes(Path(FIRMWARE, "OVMF_VARS_4M.qcow2").read_bytes())
    if not key.exists():
        subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(key)], check=True)
    tpm.mkdir(exist_ok=True)
    subprocess.run(["swtpm", "socket", "--tpm2", "--tpmstate", f"dir={tpm}", "--ctrl", f"type=unixio,path={tpm}/sock",
                    "--terminate", "--daemon"], check=True)
    public = base64.b64encode((VMDIR / "key.pub").read_bytes()).decode()
    # systemd credentials passed over SMBIOS give root an SSH key and start sshd, without changing the image
    credentials = [
        f"io.systemd.credential.binary:ssh.authorized_keys.root={public}",
        "io.systemd.credential:systemd.extra-unit.shots-sshd.service=[Service]\nExecStart=/usr/bin/systemctl start sshd.service",
        "io.systemd.credential:systemd.unit-dropin.multi-user.target=[Unit]\nWants=shots-sshd.service",
    ]
    command = ["qemu-system-x86_64", "-enable-kvm", "-cpu", "host", "-smp", "8", "-m", "8G", "-machine", "q35",
               "-drive", f"if=pflash,format=qcow2,readonly=on,file={FIRMWARE}/OVMF_CODE_4M.qcow2",
               "-drive", f"if=pflash,format=qcow2,file={variables}",
               "-drive", f"file={disk},if=virtio,discard=unmap",
               "-chardev", f"socket,id=tpm,path={tpm}/sock", "-tpmdev", "emulator,id=tpm0,chardev=tpm",
               "-device", "tpm-tis,tpmdev=tpm0",
               "-netdev", f"user,id=n0,hostfwd=tcp:127.0.0.1:{SSH_PORT}-:22", "-device", "virtio-net-pci,netdev=n0",
               "-device", "qemu-xhci", "-device", "usb-tablet",
               "-device", f"virtio-vga,xres={WIDTH},yres={HEIGHT},max_outputs=1",
               "-display", "none", "-serial", f"file:{VMDIR}/serial.log", "-qmp", f"unix:{VMDIR}/qmp.sock,server,nowait"]
    if ISO:
        command += ["-cdrom", ISO, "-boot", "d"]
        # The installer has no shell to run fixtures/hidpi.sh in, so scale it before its session starts
        xml = (Path(__file__).parent / "fixtures" / "hidpi.sh").read_text().split("<<'XML'\n")[1].split("XML\n")[0]
        write = f"echo {base64.b64encode(xml.encode()).decode()} | base64 -d > /etc/xdg/monitors.xml"
        credentials.append(f'io.systemd.credential:systemd.unit-dropin.greetd.service=[Service]\nExecStartPre=/bin/sh -c "{write}"')
    for credential in credentials:
        command += ["-smbios", "type=11,value=" + credential.replace(",", ",,")]
    # Its own unit, so the VM outlives the shell that started it
    subprocess.run(["systemd-run", "--user", "--quiet", "--collect", f"--unit={UNIT}", *command], check=True)


def main(argv):
    action, args = (argv[0] if argv else ""), argv[1:]
    if action == "start":
        start()
    elif action == "stop":
        qmp("quit")
    elif action == "reset":
        for name in ("disk.qcow2", "vars.qcow2"):
            (VMDIR / name).unlink(missing_ok=True)
    elif action == "ssh":
        os.execvp("ssh", ["ssh", "-i", str(VMDIR / "key"), "-p", SSH_PORT, "-o", "StrictHostKeyChecking=no",
                          "-o", "UserKnownHostsFile=/dev/null", "-o", "LogLevel=ERROR", "root@127.0.0.1", *args])
    elif action == "shot":
        raw = VMDIR / "shots-raw"
        raw.mkdir(exist_ok=True)
        qmp("screendump", filename=str(raw / f"{args[0]}.png"), format="png")
        print(raw / f"{args[0]}.png")
    elif action in ("click", "move"):
        (click if action == "click" else move)(int(args[0]), int(args[1]))
    elif action == "key":
        for combo in args:
            press(*combo.split("+"))
            time.sleep(0.2)
    elif action == "type":
        type_text(args[0].replace("\\n", "\n"))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])

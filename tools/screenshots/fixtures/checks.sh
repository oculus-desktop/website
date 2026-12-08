#!/bin/bash
# In the VM, as root: gather the facts behind tools/claims.md.
as_alex() { u=$(id -u alex); runuser -u alex -- env HOME=$(getent passwd alex | cut -d: -f6) XDG_RUNTIME_DIR=/run/user/$u DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/$u/bus "$@"; }
echo "## flatpaks"; flatpak list --app --columns=application | tr '\n' ' '; echo
echo "## preinstall"; grep -v '^#' /usr/share/oculus/preinstall.list | tr '\n' ' '; echo
echo "## commands"; for c in git git-lfs gh delta difft rg fd bat eza fzf zoxide tmux direnv yq btop just adb docker podman toolbox mise oculus-dev oculus-vm cosign python python3 pip node go cargo dotnet ssh-keygen fido2-token ykman; do command -v $c >/dev/null && printf '%s ' $c || printf '!%s ' $c; done; echo
echo "## home"; homectl inspect alex 2>/dev/null | grep -E 'Storage|Member|Disk Size'
echo "## firewall"; firewall-cmd --state; firewall-cmd --get-default-zone; firewall-cmd --list-all | grep -E 'services|ports'
echo "## tailscale"; systemctl is-enabled tailscaled; systemctl is-active tailscaled
echo "## ssh agent / selinux / root"; getenforce; findmnt -no FSTYPE,OPTIONS / | cut -c1-80
echo "## swap"; swapon --show=NAME,SIZE --noheadings
echo "## update units"; systemctl list-timers --all --no-legend | grep -i 'bootc\|ostree\|oculus\|countme' ; systemctl list-unit-files --no-legend | grep -i 'bootc\|oculus' 
echo "## mkcert"; ls -l /var/lib/oculus/mkcert 2>/dev/null
echo "## doctor"; as_alex bash -lc 'oculus-dev doctor' 2>&1
echo "## keyring"; ls -la /var/home/alex/.local/share/keyrings 2>/dev/null; journalctl -b --no-pager | grep -i 'keyring\|oo7' | grep -i 'tpm\|seal\|unlock' | tail -5
echo "## mise fallback"; as_alex bash -ic 'cd; node --version' 2>&1 | tail -4
echo "## shortcuts"; as_alex bash -c 'for s in org.gnome.desktop.wm.keybindings io.elementary.desktop.wm.keybindings org.gnome.mutter.keybindings com.oculusdesktop.desktop.wm.keybindings org.pantheon.desktop.gala.keybindings com.oculusdesktop.desktop.gala.keybindings com.oculusdesktop.settings-daemon.media-keys com.oculusdesktop.dock.keybindings io.elementary.dock.keybindings; do gsettings list-recursively $s 2>/dev/null | grep "<"; done' | grep -i 'super\|print\|alt>tab'

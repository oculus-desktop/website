#!/usr/bin/env bash
# Helpers for driving the screenshot VM with libvirt (keyboard only).
#   vm.sh shot <name>        capture the display to $RAW/<name>.png
#   vm.sh key KEY [KEY...]   send keys (Linux key names, e.g. KEY_TAB KEY_ENTER)
#   vm.sh type "text"        type ASCII text
#   vm.sh super N            Super+N (launch dock item N)
#   vm.sh move|click X Y      pointer in 1920x1080 pixel coordinates
set -euo pipefail
DOM=${DOM:-oculus}
RAW=${RAW:-$HOME/vms/shots-raw}
PY=${PY:-$(cd "$(dirname "$0")/../.." && pwd)/.venv/bin/python}
mkdir -p "$RAW"
case "${1:-}" in
  shot) virsh screenshot "$DOM" "$RAW/$2.ppm" >/dev/null
        "$PY" -c "import sys;from PIL import Image;Image.open(sys.argv[1]).save(sys.argv[2])" "$RAW/$2.ppm" "$RAW/$2.png"
        rm -f "$RAW/$2.ppm"; echo "$RAW/$2.png" ;;
  key)  shift; for k in "$@"; do virsh send-key "$DOM" "$k" >/dev/null; sleep 0.15; done ;;
  type) shift; exec python3 "$(dirname "$0")/typekeys.py" "$DOM" "$@" ;;
  move|click) cmd=$1; x=$2; y=$3
        ax=$(( x * 32767 / 1919 )); ay=$(( y * 32767 / 1079 ))
        q(){ virsh qemu-monitor-command "$DOM" "$1" >/dev/null; }
        q "{\"execute\":\"input-send-event\",\"arguments\":{\"events\":[{\"type\":\"abs\",\"data\":{\"axis\":\"x\",\"value\":$ax}},{\"type\":\"abs\",\"data\":{\"axis\":\"y\",\"value\":$ay}}]}}"
        if [ "$cmd" = click ]; then sleep 0.7
          q '{"execute":"input-send-event","arguments":{"events":[{"type":"btn","data":{"down":true,"button":"left"}}]}}'; sleep 0.1
          q '{"execute":"input-send-event","arguments":{"events":[{"type":"btn","data":{"down":false,"button":"left"}}]}}'; fi ;;
  super) shift; virsh send-key "$DOM" KEY_LEFTMETA "KEY_$1" >/dev/null ;;
  *) sed -n '2,9p' "$0"; exit 2 ;;
esac

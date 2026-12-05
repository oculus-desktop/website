#!/usr/bin/env bash
# Helpers for driving the screenshot VM with libvirt (keyboard only).
#   vm.sh shot <name>        capture the display to $RAW/<name>.png
#   vm.sh key KEY [KEY...]   send keys (Linux key names, e.g. KEY_TAB KEY_ENTER)
#   vm.sh type "text"        type ASCII text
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
  type) shift; s="$*"
        for ((i=0;i<${#s};i++)); do c="${s:$i:1}"; sh=""
          case "$c" in
            [a-z]) k="KEY_${c^^}";; [A-Z]) k="KEY_${c}"; sh=1;;
            [0-9]) k="KEY_$c";; " ") k=KEY_SPACE;; ".") k=KEY_DOT;; "-") k=KEY_MINUS;; "@") k=KEY_2; sh=1;;
            *) echo "unsupported char: $c" >&2; exit 1;;
          esac
          if [ -n "$sh" ]; then virsh send-key "$DOM" KEY_LEFTSHIFT "$k" >/dev/null; else virsh send-key "$DOM" "$k" >/dev/null; fi
          sleep 0.1; done ;;
  move|click) cmd=$1; x=$2; y=$3
        ax=$(( x * 32767 / 1919 )); ay=$(( y * 32767 / 1079 ))
        q(){ virsh qemu-monitor-command "$DOM" "$1" >/dev/null; }
        q "{\"execute\":\"input-send-event\",\"arguments\":{\"events\":[{\"type\":\"abs\",\"data\":{\"axis\":\"x\",\"value\":$ax}},{\"type\":\"abs\",\"data\":{\"axis\":\"y\",\"value\":$ay}}]}}"
        if [ "$cmd" = click ]; then sleep 0.2
          q '{"execute":"input-send-event","arguments":{"events":[{"type":"btn","data":{"down":true,"button":"left"}}]}}'; sleep 0.1
          q '{"execute":"input-send-event","arguments":{"events":[{"type":"btn","data":{"down":false,"button":"left"}}]}}'; fi ;;
  *) sed -n '2,8p' "$0"; exit 2 ;;
esac

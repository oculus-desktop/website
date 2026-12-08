#!/bin/sh
# A fake tailnet for the screenshot VM only: a local Headscale server, this computer, and three made-up
# devices run as extra userspace tailscaled processes. Run as root in the VM. Proves nothing about real sign-in.
set -eu
dir=/var/tmp/tailnet
mkdir -p $dir/headscale && cd $dir
cat > headscale/config.yaml <<'C'
server_url: http://127.0.0.1:8080
listen_addr: 127.0.0.1:8080
metrics_listen_addr: 127.0.0.1:9090
grpc_listen_addr: 127.0.0.1:50443
noise:
  private_key_path: /var/lib/headscale/noise_private.key
prefixes:
  v4: 100.64.0.0/10
  v6: fd7a:115c:a1e0::/48
derp:
  server:
    enabled: false
  urls:
    - https://controlplane.tailscale.com/derpmap/default
database:
  type: sqlite
  sqlite:
    path: /var/lib/headscale/db.sqlite
dns:
  magic_dns: true
  base_domain: riverside.example.com
  nameservers:
    global:
      - 9.9.9.9
unix_socket: /var/run/headscale/headscale.sock
C
podman rm -f headscale >/dev/null 2>&1 || true
podman run -d --name headscale --net=host -v $dir/headscale:/etc/headscale:Z --tmpfs /var/run/headscale \
    -v headscale-data:/var/lib/headscale docker.io/headscale/headscale:latest serve >/dev/null
sleep 6
hs() { podman exec headscale headscale "$@"; }
hs users create alex >/dev/null
id=$(hs users list -o json | python3 -c 'import sys,json; print(json.load(sys.stdin)[0]["id"])')
key=$(hs preauthkeys create --user "$id" --reusable --expiration 24h | tail -1)
systemctl enable --now tailscaled
tailscale up --login-server=http://127.0.0.1:8080 --authkey="$key" --hostname=alex-laptop --operator=alex
for name in studio-desktop media-server pocket-phone; do
    systemd-run --quiet --unit=fake-$name tailscaled --tun=userspace-networking --socket=$dir/$name.sock \
        --statedir=$dir/$name --port=0
    sleep 3
    tailscale --socket=$dir/$name.sock up --login-server=http://127.0.0.1:8080 --authkey="$key" --hostname=$name
done
tailscale status

#!/usr/bin/with-contenv bashio

set -e

mkdir -p /data

# TinyTuya writes its configuration files to the current working directory.
# Keep the shell in /data so wizard output survives app restarts/rebuilds.
cd /data

# Ingress connects to nginx on 8099. nginx only accepts the Home Assistant
# Supervisor ingress proxy and forwards the terminal websocket to ttyd.
nginx -g 'daemon off;' &
NGINX_PID=$!

# Give nginx a moment to bind before starting the terminal.
sleep 1

# ttyd provides the interactive browser terminal used to run the wizard.
# Bind only to localhost because nginx is the only intended HTTP entry point.
# Authentication is supplied by Home Assistant Ingress.
ttyd \
  --interface 127.0.0.1 \
  --port 7681 \
  --writable \
  --cwd /data \
  /bin/bash -c 'cat /etc/tinytuya-motd; exec /bin/bash' &
TTYD_PID=$!

cleanup() {
  kill "${TTYD_PID}" 2>/dev/null || true
  kill "${NGINX_PID}" 2>/dev/null || true
}
trap cleanup EXIT INT TERM

wait "${TTYD_PID}"

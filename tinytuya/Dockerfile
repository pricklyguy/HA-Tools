FROM ghcr.io/home-assistant/base:latest

ARG BUILD_VERSION
ARG BUILD_ARCH

LABEL \
  io.hass.version="${BUILD_VERSION}" \
  io.hass.type="app" \
  io.hass.arch="${BUILD_ARCH}"

RUN \
  apk add --no-cache \
    bash \
    ca-certificates \
    nginx \
    python3 \
    py3-pip \
    ttyd \
  && python3 -m pip install --no-cache-dir --break-system-packages tinytuya==1.21.2 \
  && ln -sf /usr/bin/python3 /usr/bin/python

COPY run.sh /run.sh
COPY menu.py /opt/tinytuya/menu.py
RUN printf 'TinyTuya Utility %s\nArchitecture: %s\nBuilt at: %s\n' "$BUILD_VERSION" "$BUILD_ARCH" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" > /etc/tinytuya-build \
  && printf 'Menu source checksum: ' >> /etc/tinytuya-build \
  && sha256sum /opt/tinytuya/menu.py >> /etc/tinytuya-build
COPY nginx.conf /etc/nginx/http.d/default.conf
RUN printf 'Mode: %s\nGit metadata: not supplied by Supervisor build\n' "$(case "$BUILD_VERSION" in *-dev*) echo DEV;; *) echo Release;; esac)" >> /etc/tinytuya-build \
  && sha256sum /run.sh /etc/nginx/http.d/default.conf >> /etc/tinytuya-build

RUN chmod +x /run.sh \
  && mkdir -p /data

CMD ["/run.sh"]

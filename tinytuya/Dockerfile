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
COPY motd.txt /etc/tinytuya-motd
COPY nginx.conf /etc/nginx/http.d/default.conf

RUN chmod +x /run.sh \
  && mkdir -p /data

CMD ["/run.sh"]

# SearXNG from its official image, with a small entrypoint that points SearXNG
# at its Home Assistant Ingress URL. Based on DDanii's SearXNG app
# (https://github.com/DDanii/HA-Add-ons-by-DDanii/tree/master/searxng,
# Apache-2.0); see NOTICE.md.
#
# Pinned tag: searxng/searxng:2026.12.25-06c57d66c
# Digest (manifest list, read from Docker Hub 2026-12-25):
#   sha256:ebb29dbd750961f44a12c465d132daee7ede630b7bd0de535c4f6a76cac1d544
# scripts/sync_upstream.py moves this pin to the tag "latest" points to.
FROM searxng/searxng:2026.12.25-06c57d66c@sha256:ebb29dbd750961f44a12c465d132daee7ede630b7bd0de535c4f6a76cac1d544

ARG BUILD_ARCH
ARG BUILD_VERSION

COPY rootfs/ /

RUN chmod a+x /run.sh /custom.sh

ENTRYPOINT ["/run.sh"]

LABEL \
    io.hass.arch="${BUILD_ARCH}" \
    io.hass.type="app" \
    io.hass.version="${BUILD_VERSION}"

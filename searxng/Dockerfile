# SearXNG from its official image, with a small entrypoint that points SearXNG
# at its Home Assistant Ingress URL. Based on DDanii's SearXNG app
# (https://github.com/DDanii/HA-Add-ons-by-DDanii/tree/master/searxng,
# Apache-2.0); see NOTICE.md.
#
# Pinned tag: searxng/searxng:2026.12.20-7338ddb46
# Digest (manifest list, read from Docker Hub 2026-12-21):
#   sha256:2b47da01dfc34514f5ccd2f1e20e0577393ab357647e1aeeef3154b8b34275e7
# scripts/sync_upstream.py moves this pin to the tag "latest" points to.
FROM searxng/searxng:2026.12.20-7338ddb46@sha256:2b47da01dfc34514f5ccd2f1e20e0577393ab357647e1aeeef3154b8b34275e7

ARG BUILD_ARCH
ARG BUILD_VERSION

COPY rootfs/ /

RUN chmod a+x /run.sh /custom.sh

ENTRYPOINT ["/run.sh"]

LABEL \
    io.hass.arch="${BUILD_ARCH}" \
    io.hass.type="app" \
    io.hass.version="${BUILD_VERSION}"

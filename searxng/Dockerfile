# SearXNG from its official image, with a small entrypoint that points SearXNG
# at its Home Assistant Ingress URL. Based on DDanii's SearXNG app
# (https://github.com/DDanii/HA-Add-ons-by-DDanii/tree/master/searxng,
# Apache-2.0); see NOTICE.md.
#
# Pinned tag: searxng/searxng:2026.12.26-34c191342
# Digest (manifest list, read from Docker Hub 2026-12-26):
#   sha256:65fbc80818551d6709ec3e231a4c33fa10fa51102be750fae1cffa0f5d29103b
# scripts/sync_upstream.py moves this pin to the tag "latest" points to.
FROM searxng/searxng:2026.12.26-34c191342@sha256:65fbc80818551d6709ec3e231a4c33fa10fa51102be750fae1cffa0f5d29103b

ARG BUILD_ARCH
ARG BUILD_VERSION

COPY rootfs/ /

RUN chmod a+x /run.sh /custom.sh

ENTRYPOINT ["/run.sh"]

LABEL \
    io.hass.arch="${BUILD_ARCH}" \
    io.hass.type="app" \
    io.hass.version="${BUILD_VERSION}"

# SearXNG from its official image, with a small entrypoint that points SearXNG
# at its Home Assistant Ingress URL. Based on DDanii's SearXNG app
# (https://github.com/DDanii/HA-Add-ons-by-DDanii/tree/master/searxng,
# Apache-2.0); see NOTICE.md.
#
# Pinned tag: searxng/searxng:2026.12.23-83df62b08
# Digest (manifest list, read from Docker Hub 2026-12-23):
#   sha256:12a3ae4fb007c08a874606c05d9ba6d1a54e071c7dd1774c7929b3a4e53c8464
# scripts/sync_upstream.py moves this pin to the tag "latest" points to.
FROM searxng/searxng:2026.12.23-83df62b08@sha256:12a3ae4fb007c08a874606c05d9ba6d1a54e071c7dd1774c7929b3a4e53c8464

ARG BUILD_ARCH
ARG BUILD_VERSION

COPY rootfs/ /

RUN chmod a+x /run.sh /custom.sh

ENTRYPOINT ["/run.sh"]

LABEL \
    io.hass.arch="${BUILD_ARCH}" \
    io.hass.type="app" \
    io.hass.version="${BUILD_VERSION}"

# SearXNG from its official image, with a small entrypoint that points SearXNG
# at its Home Assistant Ingress URL. Based on DDanii's SearXNG app
# (https://github.com/DDanii/HA-Add-ons-by-DDanii/tree/master/searxng,
# Apache-2.0); see NOTICE.md.
#
# Pinned tag: searxng/searxng:2026.12.18-d370bd309
# Digest (manifest list, read from Docker Hub 2026-12-19):
#   sha256:bade17a7edf206091d44fa6230705e3710a99c72c8a050bfa6d9e9c3abbb14a5
# scripts/sync_upstream.py moves this pin to the tag "latest" points to.
FROM searxng/searxng:2026.12.18-d370bd309@sha256:bade17a7edf206091d44fa6230705e3710a99c72c8a050bfa6d9e9c3abbb14a5

ARG BUILD_ARCH
ARG BUILD_VERSION

COPY rootfs/ /

RUN chmod a+x /run.sh /custom.sh

ENTRYPOINT ["/run.sh"]

LABEL \
    io.hass.arch="${BUILD_ARCH}" \
    io.hass.type="app" \
    io.hass.version="${BUILD_VERSION}"

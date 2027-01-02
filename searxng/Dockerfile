# SearXNG from its official image, with a small entrypoint that points SearXNG
# at its Home Assistant Ingress URL. Based on DDanii's SearXNG app
# (https://github.com/DDanii/HA-Add-ons-by-DDanii/tree/master/searxng,
# Apache-2.0); see NOTICE.md.
#
# Pinned tag: searxng/searxng:2027.1.2-010a6fd67
# Digest (manifest list, read from Docker Hub 2027-01-02):
#   sha256:aea004fd5a798763c4549a0f454413a2b0e651e742365d4183d9dea1dcc3266e
# scripts/sync_upstream.py moves this pin to the tag "latest" points to.
FROM searxng/searxng:2027.1.2-010a6fd67@sha256:aea004fd5a798763c4549a0f454413a2b0e651e742365d4183d9dea1dcc3266e

ARG BUILD_ARCH
ARG BUILD_VERSION

COPY rootfs/ /

RUN chmod a+x /run.sh /custom.sh

ENTRYPOINT ["/run.sh"]

LABEL \
    io.hass.arch="${BUILD_ARCH}" \
    io.hass.type="app" \
    io.hass.version="${BUILD_VERSION}"

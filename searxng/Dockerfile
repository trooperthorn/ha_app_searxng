# SearXNG from its official image, with a small entrypoint that points SearXNG
# at its Home Assistant Ingress URL. Based on DDanii's SearXNG app
# (https://github.com/DDanii/HA-Add-ons-by-DDanii/tree/master/searxng,
# Apache-2.0); see NOTICE.md.
#
# Pinned tag: searxng/searxng:2027.1.1-b1f98f4d7
# Digest (manifest list, read from Docker Hub 2027-01-01):
#   sha256:f065316dd4d29d6312b4b2770e9e24b1bcd5aeea84df5137115eb8be927f7481
# scripts/sync_upstream.py moves this pin to the tag "latest" points to.
FROM searxng/searxng:2027.1.1-b1f98f4d7@sha256:f065316dd4d29d6312b4b2770e9e24b1bcd5aeea84df5137115eb8be927f7481

ARG BUILD_ARCH
ARG BUILD_VERSION

COPY rootfs/ /

RUN chmod a+x /run.sh /custom.sh

ENTRYPOINT ["/run.sh"]

LABEL \
    io.hass.arch="${BUILD_ARCH}" \
    io.hass.type="app" \
    io.hass.version="${BUILD_VERSION}"

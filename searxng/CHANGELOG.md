# Changelog

## Unreleased

- SearXNG 2026.12.26-34c191342 -> 2027.1.1-b1f98f4d7

## 2026.12.26.1

- SearXNG 2026.12.25-06c57d66c -> 2026.12.26-34c191342

## 2026.12.25.1

- SearXNG 2026.12.23-83df62b08 -> 2026.12.25-06c57d66c

## 2026.12.23.1

- SearXNG 2026.12.22-3d7dbb6a3 -> 2026.12.23-83df62b08

## 2026.12.22.1

- SearXNG 2026.12.20-7338ddb46 -> 2026.12.22-3d7dbb6a3

## 2026.12.21.2

- New `contact_url` option. Set it to a contact address or URL to load the Wikipedia, Wikidata and OpenStreetMap engines, which SearXNG does not load without one.

## 2026.12.21.1

- SearXNG 2026.12.18-f1f69fe65 -> 2026.12.20-7338ddb46
- SearXNG 2026.12.12-24d2ed53d -> 2026.12.18-f1f69fe65

## 2026.12.12.1

- First release of this fork of DDanii's SearXNG app, which its author deprecated on 2026-11-15.
- SearXNG searxng/searxng:2026.12.12-24d2ed53d, pinned by digest and kept current by a daily sync.
- Host port 8080 is no longer mapped by default; the app is reached through Ingress.
- Container label io.hass.type is "app".

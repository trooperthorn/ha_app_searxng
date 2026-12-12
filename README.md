# SearXNG for Home Assistant

A Home Assistant app for [SearXNG](https://github.com/searxng/searxng), forked from DDanii's
app (deprecated by its author on 2026-11-15) and kept current with the official
`searxng/searxng` image.

Install it from the TrooperThorn app repository,
https://github.com/trooperthorn/trooperthorn-HA-Marketplace, together with the other
TrooperThorn apps. See [searxng/DOCS.md](searxng/DOCS.md) for configuration.

## How it stays current

- `scripts/sync_upstream.py` pins the dated `searxng/searxng` tag that `latest` points to,
  by digest. `.github/workflows/sync-upstream.yml` runs it daily and opens an auto-merging PR.
- Merging to `main` runs the tests and validation. `prepare-release.yml` then opens a CalVer
  release PR, and merging that publishes the GitHub Release the hub syncs from.
- See [docs/operations.md](docs/operations.md).

Licensed under Apache-2.0; see [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md).

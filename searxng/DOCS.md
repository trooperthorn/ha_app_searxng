# SearXNG

[SearXNG](https://docs.searxng.org/) is a free metasearch engine that aggregates results from
many search services without tracking or profiling its users.

## Configuration

SearXNG reads `settings.yml` from this app's config folder, `addon_configs/<id>_searxng/`
(for example `addon_configs/dbe02451_searxng/` when installed from trooperthorn-HA-Marketplace).
SearXNG writes a default one on first start.

| Option | Default | Meaning |
| --- | --- | --- |
| `set_base_url_for_ingress` | `true` | Sets `SEARXNG_BASE_URL` to this app's Ingress URL so SearXNG works in the sidebar. Overrides `base_url` in `settings.yml`. |
| `contact_url` | empty | Sets `SEARXNG_CONTACT_URL` to a contact address or URL, such as `mailto:you@example.com`. When set, overrides `general: contact_url:` in `settings.yml`. |

The web interface is on port 8080 inside the container. The host port is off by default;
map it in the Network tab for direct LAN access, and set `set_base_url_for_ingress` to `false`
if you use SearXNG mainly through that port.

SearXNG's default `settings.yml` leaves `general: contact_url:` unset, and the Wikipedia,
Wikidata and OpenStreetMap engines refuse to load without it (the log says so on start). Set the
`contact_url` option, or that line in `settings.yml`, to any contact address or URL to turn them on.

To use a Valkey or Redis app for SearXNG's limiter, set `valkey: url:` in `settings.yml` to that
app's hostname, for example `valkey://<id>-valkey:6379/0`.

## Customization

After the first start, the config folder holds `custom.sh`. It runs on every start, before
SearXNG; add your own commands above its last line.

## Moving from DDanii's SearXNG app

Copy `settings.yml` (and `custom.sh`, if you changed it) from `addon_configs/57fef649_searxng/`
to this app's config folder before you start it.

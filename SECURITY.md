# Security Policy

## Reporting a vulnerability

Do not open a public issue containing exploit details, credentials, private addresses, or
logs. Use GitHub's private vulnerability-reporting feature for this repository. If it is
unavailable, open a minimal issue asking the maintainer to establish a private channel.

## Supported version

Only the latest published release and the default branch receive fixes. Vulnerabilities in
SearXNG itself belong upstream at https://github.com/searxng/searxng.

## Security boundaries

- The web interface is served through Home Assistant Ingress; the host port is off by default.
- The app uses the Supervisor API only to read its own Ingress URL (`/addons/self/info`).
- `settings.yml`, including SearXNG's `secret_key`, lives in the app's config folder.

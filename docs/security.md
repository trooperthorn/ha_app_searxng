# Security checks

`security.yml` runs on every pull request, on every push to `main`, and weekly.

## Image scan

The workflow builds the app image and scans it with a pinned Grype. The gate fails on High
or Critical findings that have a fix (`only-fixed: true`): a finding with no fix anywhere
cannot be acted on, while a fixed one means the image is behind.

## Exceptions

The app image is the upstream `searxng/searxng` image plus a small entrypoint, and that
image deletes its package manager, so a fix in an upstream package reaches the app only
when upstream publishes a new image. When a fix exists but no upstream image carries it
yet, the finding goes in `.grype.yaml` at the repository root:

- one entry per CVE and package, never a blanket or package-wide ignore;
- a `reason` that says why no fixed image exists and gives a revisit date;
- on or after the revisit date, check whether the image the upstream sync pinned carries
  the fix: if it does, delete the entry; if not, move the date forward.

Current exceptions:

| CVE | Package | Why | Revisit |
| --- | --- | --- | --- |
| CVE-2026-115557 | python 3.14.8 | Fixed in Python 3.14.10, which Void Linux ships since 2026-11-28. The `searxng/base` image that supplies Python last built on 2026-11-27; its 2026-12-04 and 2026-12-11 builds failed on Codeberg. | 2026-12-26 |

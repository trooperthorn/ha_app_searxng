# Operations

## Release automation

`sync-upstream.yml` and `prepare-release.yml` push branches and open PRs with a GitHub App
token. They need, on this repository:

- the Actions variable `RELEASE_AUTOMATION_CLIENT_ID`;
- the Actions secret `RELEASE_AUTOMATION_PRIVATE_KEY` (set by the owner with `gh secret set`;
  never committed).

Without them, both workflows stop with an error naming these two settings.

## Upstream sync

SearXNG tags every upstream commit (`YYYY.M.D-<commit>`) and moves `latest` to the newest.
The sync pins the dated tag `latest` points to, by digest, at most once a day. Run it
by hand with `python scripts/sync_upstream.py` (or `--check` to report only).

## CI gate thresholds

Lint and security gates block only on genuine errors: hadolint at `error`, ShellCheck at
`error`, and the Grype image scan only on High or Critical findings that have a fix.

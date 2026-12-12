#!/usr/bin/env python3
"""Track the upstream `searxng/searxng` image this app is built from.

SearXNG publishes a dated tag (YYYY.M.D-<commit>) for every upstream commit,
often several a day, and moves `latest` to the newest one. Following every
tag would mean several app releases a day, so this script pins the dated tag
that `latest` points to (matched by manifest-list digest) at the moment it
runs; the daily schedule in sync-upstream.yml limits it to one update a day.

Rewrites the `FROM searxng/searxng:<tag>@<digest>` pin and its header
comment in `searxng/Dockerfile` and adds a line under `## Unreleased` in
`searxng/CHANGELOG.md`. The app version in `searxng/config.yaml` is not
touched; the release automation bumps it once this change is merged.

Prints "changed=true" or "changed=false" (also into GITHUB_OUTPUT when set).

Usage:
    python scripts/sync_upstream.py            # apply
    python scripts/sync_upstream.py --check    # report only, no writes
"""

from __future__ import annotations

import argparse
import json
import os
import re
import urllib.request
from datetime import UTC, date, datetime
from pathlib import Path

HUB_API = "https://hub.docker.com/v2"
IMAGE = "searxng/searxng"
APP_DIR = "searxng"

DATED_TAG = re.compile(r"^[0-9]{4}\.[0-9]{1,2}\.[0-9]{1,2}-[0-9a-f]{7,40}$")
DIGEST = re.compile(r"^sha256:[0-9a-f]{64}$")
TAG_RE = r"[0-9]{4}\.[0-9]{1,2}\.[0-9]{1,2}-[0-9a-f]{7,40}"
PIN = re.compile(
    r"^FROM " + re.escape(IMAGE) + r":(?P<tag>" + TAG_RE + r")@(?P<digest>sha256:[0-9a-f]{64})$",
    re.MULTILINE,
)
TAG_COMMENT = re.compile(r"^# Pinned tag: " + re.escape(IMAGE) + r":" + TAG_RE + r"$", re.MULTILINE)
DIGEST_HEADER = re.compile(
    r"^# Digest \(manifest list, read from Docker Hub [0-9]{4}-[0-9]{2}-[0-9]{2}\):$", re.MULTILINE
)
DIGEST_LINE = re.compile(r"^#   sha256:[0-9a-f]{64}$", re.MULTILINE)


def fetch(url: str) -> dict:
    request = urllib.request.Request(url, headers={"User-Agent": "ha_app_searxng sync"})
    # fixed https host only
    with urllib.request.urlopen(request, timeout=60) as response:  # noqa: S310
        return json.loads(response.read().decode("utf-8"))


def latest_dated_tag() -> tuple[str, str]:
    """Return (tag, digest) of the dated tag that `latest` currently points to."""
    latest = fetch(f"{HUB_API}/repositories/{IMAGE}/tags/latest")
    digest = latest.get("digest", "")
    if not DIGEST.match(digest):
        raise RuntimeError(f"{IMAGE}:latest returned no usable digest ({digest!r})")
    page = fetch(f"{HUB_API}/repositories/{IMAGE}/tags?page_size=100&ordering=last_updated")
    for entry in page.get("results", []):
        if DATED_TAG.match(entry.get("name", "")) and entry.get("digest") == digest:
            return entry["name"], digest
    raise RuntimeError(f"no dated tag among the 100 newest shares {IMAGE}:latest's digest {digest}")


def read_pin(dockerfile: str) -> tuple[str, str]:
    match = PIN.search(dockerfile)
    if match is None:
        raise RuntimeError(f"Dockerfile has no recognizable FROM {IMAGE}:<tag>@sha256:... pin")
    return match["tag"], match["digest"]


def _sub_one(pattern: re.Pattern, replacement: str, text: str, label: str) -> str:
    text, count = pattern.subn(replacement, text)
    if count != 1:
        raise RuntimeError(f"Dockerfile has {count} {label}, expected one")
    return text


def set_pin(dockerfile: str, tag: str, digest: str, today: date) -> str:
    dockerfile = _sub_one(PIN, f"FROM {IMAGE}:{tag}@{digest}", dockerfile, "FROM pins")
    dockerfile = _sub_one(TAG_COMMENT, f"# Pinned tag: {IMAGE}:{tag}", dockerfile, "'Pinned tag' comments")
    dockerfile = _sub_one(
        DIGEST_HEADER, f"# Digest (manifest list, read from Docker Hub {today:%Y-%m-%d}):", dockerfile, "digest headers"
    )
    return _sub_one(DIGEST_LINE, f"#   {digest}", dockerfile, "digest comment lines")


def prepend_unreleased(text: str, lines: list[str]) -> str:
    """Add the lines under the '## Unreleased' heading, creating it if absent."""
    entry = "".join(f"- {line}\n" for line in lines)
    heading = "## Unreleased\n"
    idx = text.find(heading)
    if idx == -1:
        head, sep, rest = text.partition("\n\n")
        return head + sep + heading + "\n" + entry + "\n" + rest
    insert_at = idx + len(heading)
    if text.startswith("\n", insert_at):
        insert_at += 1
    return text[:insert_at] + entry + text[insert_at:]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="report without writing")
    parser.add_argument("--repository", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    app = args.repository / APP_DIR
    dockerfile_path = app / "Dockerfile"
    dockerfile = dockerfile_path.read_text(encoding="utf-8")

    current_tag, current_digest = read_pin(dockerfile)
    new_tag, new_digest = latest_dated_tag()

    changes: list[str] = []
    if new_tag != current_tag:
        changes.append(f"SearXNG {current_tag} -> {new_tag}")
    elif new_digest != current_digest:
        changes.append(f"{IMAGE}:{new_tag} re-published: digest {current_digest} -> {new_digest}")

    changed = bool(changes)
    if changed and not args.check:
        today = datetime.now(UTC).date()
        dockerfile_path.write_text(set_pin(dockerfile, new_tag, new_digest, today), encoding="utf-8", newline="\n")
        changelog = app / "CHANGELOG.md"
        changelog.write_text(
            prepend_unreleased(changelog.read_text(encoding="utf-8"), changes), encoding="utf-8", newline="\n"
        )

    for line in changes:
        print(f"change: {line}")
    flag = "true" if changed else "false"
    print(f"changed={flag}")
    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as fh:
            fh.write(f"changed={flag}\n")
            fh.write("summary<<SUMMARY_END\n" + "\n".join(changes) + "\nSUMMARY_END\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

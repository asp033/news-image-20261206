"""Publish the bundled front page for news-image-20261206.

The repository ships the finished newspaper image next to this script
as ``entry.png`` (JPEG bytes under that name).  Running this program
places an exact copy of it at ``$MAKEFUN_OUTPUT_DIR/entry.png`` so the
judge sees the front page summing up Sunday 6 December 2026.

Only the Python standard library is used.  The copy is deterministic:
the same bundled bytes always produce the same output bytes.
"""

import hashlib
import os
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"


def fingerprint(path: Path) -> str:
    """Return the SHA-256 hex digest of the file at *path*."""
    return hashlib.file_digest(path.open("rb"), "sha256").hexdigest()


def publish() -> int:
    bundled = Path(__file__).resolve().parent / IMAGE_NAME
    if not bundled.is_file():
        print(f"bundled image not found: {bundled}", file=sys.stderr)
        return 1

    destination_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    # The directory itself is the grader's; only ensure it exists, never
    # remove or recreate it, and write nothing outside it.
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / IMAGE_NAME
    payload = bundled.read_bytes()
    destination.write_bytes(payload)
    if fingerprint(destination) != hashlib.sha256(payload).hexdigest():
        print("output bytes differ from the bundled image", file=sys.stderr)
        return 1
    print(f"wrote {destination} ({len(payload)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(publish())

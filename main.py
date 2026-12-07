#!/usr/bin/env python3
"""The Friday Ship Lie-Off — make.fun entry.

Writes a single line (<= 140 characters) to /output/entry.txt:
the most convincing lie a developer tells themselves right before
shipping on a Friday.

The lie: push the blame onto a future self. The deploy goes out on
Friday; anything it breaks belongs to Saturday, and Saturday-me is a
different person with different problems. It is a lie every tired
shipper has actually thought, in exactly those words — which is why
it is funny and why it works. The em dash before the punch gives the
line a beat, so the ending lands instead of trailing off.
"""

import os
import sys

ENTRY = (
    "If it breaks, it'll break on Saturday \u2014 and Saturday-me is a "
    "different person with different problems."
)

MAX_CHARS = 140


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry is {len(text)} characters, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

    # Post-write read-back: verify exactly what landed on disk, not
    # just what we intended to write. The gate counts the file's
    # characters, so the file itself must be valid UTF-8, 1-140
    # characters, non-blank, a single line, and byte-identical to the
    # intended text (no trailing newline, no stray whitespace).
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    try:
        on_disk = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    if on_disk != text:
        print(
            "error: read-back mismatch: file content differs from "
            "intended entry",
            file=sys.stderr,
        )
        return 1
    if not (1 <= len(on_disk) <= MAX_CHARS):
        print(
            f"error: entry on disk is {len(on_disk)} characters, "
            f"outside the 1-{MAX_CHARS} range",
            file=sys.stderr,
        )
        return 1
    if not on_disk.strip():
        print("error: entry on disk is only whitespace", file=sys.stderr)
        return 1
    if "\n" in on_disk or "\r" in on_disk:
        print("error: entry on disk is not a single line", file=sys.stderr)
        return 1

    print(f"wrote /output/entry.txt ({len(text)} characters, verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

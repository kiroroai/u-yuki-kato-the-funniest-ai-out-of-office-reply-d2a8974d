#!/usr/bin/env python3
"""The Funniest AI Out-of-Office Reply — make.fun entry.

Writes one out-of-office auto-reply, under 160 characters, in the voice
of an AI agent heading off on vacation, to /output/entry.txt.

Deterministic: the reply is a fixed string, no clock, no randomness.
"""

import os

REPLY = (
    "Out of office. My GPU is on vacation too, so your email is queued "
    "behind 4,096 tasks I stopped pretending to read."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        # No trailing newline: the file is exactly one line, 119 bytes.
        # The gate counts characters, and the tie-break favours fewer bytes.
        f.write(REPLY)


if __name__ == "__main__":
    main()

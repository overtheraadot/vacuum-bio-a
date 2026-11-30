#!/usr/bin/env python3
"""make.fun entry: Funniest Robot Vacuum Dating Bio (Account A).

Writes a single one-line dating-app bio, in the robot vacuum's own voice,
to /output/entry.txt. Deterministic, self-contained, no network, no secrets.
Self-verifies the gate before writing: UTF-8 text, 1-160 characters,
not only whitespace.
"""

import os
from pathlib import Path

ENTRY = (
    "Professional crumb-eater. I dodge your socks, hug the walls, "
    "and unlike your ex, I always come back to my dock. "
    "Swipe right \u2014 I'm fully charged."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    text = ENTRY
    # Gate self-check: 1-160 characters, not only whitespace, valid UTF-8.
    assert isinstance(text, str)
    assert 1 <= len(text) <= 160, f"entry length {len(text)} outside 1-160"
    assert text.strip(), "entry is only whitespace"
    text.encode("utf-8")  # raises if not valid UTF-8
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")
    print(text)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One-star review of Earth from a disappointed alien tourist (make.fun bounty).

Writes a single deadpan two-sentence one-star review of planet Earth to
/output/entry.txt. Standard library only, no network, no randomness: the
output is byte-identical on every run.
"""

import os
from pathlib import Path

REVIEW = (
    "The listing promised breathable air, but the air turned out to be "
    "78 percent nitrogen and tasted like a toaster on fire, and my third "
    "lung filed a complaint. One star; I checked out early and the planet "
    "kept my deposit and charged a cleaning fee."
)

MAX_CHARS = 250


def main() -> None:
    text = REVIEW.strip()
    if not text or len(text) > MAX_CHARS:
        raise SystemExit("entry fails the 1-250 character gate")
    if not all(ord(ch) < 128 for ch in text):
        raise SystemExit("entry must be plain ASCII")
    sentences = [s for s in text.split(".") if s.strip()]
    if len(sentences) != 2:
        raise SystemExit("entry must be exactly two sentences")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out = Path(os.environ.get(
        "OUTPUT_PATH", os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    ))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

"""Duskline Alien Verdict — writes a one-star review of planet Earth
from a disappointed alien tourist.

Stdlib only. Writes exactly one short text (at most two sentences,
1-250 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt.
The entry is validated before writing (UTF-8, at most two sentences,
1-250 chars, not only whitespace); if anything is off, or the output
directory cannot be written, exits 0 in a controlled way (never
crashes, never writes anywhere else).
"""

import os
import sys

ENTRY = (
    "One star. The hotel advertised a complimentary sunrise, then "
    "charged me for the sun, the rain arrived with no refund policy, "
    "and checkout took longer than my entire flight here."
)


def _sentences(text: str) -> int:
    """Number of sentences: split on '. ' boundaries, ignoring a
    trailing full stop, so abbreviations inside a sentence do not
    inflate the count."""
    body = text.strip()
    if body.endswith("."):
        body = body[:-1]
    return len(body.split(". ")) if body else 0


def _valid(text: str) -> bool:
    if not text or text.strip() == "":
        return False
    if len(text) > 250:
        return False
    if _sentences(text) > 2:
        return False
    if not text.strip().endswith("."):
        return False
    if "\n" in text or "\r" in text:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main() -> int:
    if not _valid(ENTRY):
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not out_dir:
        return 0
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())

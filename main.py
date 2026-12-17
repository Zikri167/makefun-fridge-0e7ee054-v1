#!/usr/bin/env python3
"""Entry writer for the smart-fridge-at-2-AM bounty.

The whole program is deliberately boring: one constant line of text,
a few sanity checks on that line, and a single file write. There is
no randomness, no clock reading, and no network access, so every run
produces byte-identical output. The line lands in /output/entry.txt
when that directory is writable and in ./entry.txt otherwise.
"""

import os
import sys

ENTRY = (
    "2:04 AM, fourth opening: 40 seconds in my cold light, "
    "same cheese rejected at 1:47, now eaten straight from the bag "
    "like a raccoon."
)


def check(text):
    """Raise ValueError unless text is a clean single line.

    The rules mirror the bounty format: a non-empty string, at most
    180 characters, exactly one line, and no padding at either end
    (padding would silently change the judged text).
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string, got %s" % type(text).__name__)
    if len(text) == 0:
        raise ValueError("entry must not be empty")
    if len(text) > 180:
        raise ValueError("entry is %d characters; the limit is 180" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, without line breaks")
    if text[0].isspace() or text[-1].isspace():
        raise ValueError("entry must not start or end with whitespace")


def write_entry(text):
    """Write text to /output/entry.txt, else ./entry.txt. Return path."""
    targets = [os.path.join("/output", "entry.txt"),
               os.path.join(os.getcwd(), "entry.txt")]
    last_error = None
    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(text)
            return path
        except OSError as exc:
            last_error = exc
    raise last_error


def main():
    check(ENTRY)
    path = write_entry(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

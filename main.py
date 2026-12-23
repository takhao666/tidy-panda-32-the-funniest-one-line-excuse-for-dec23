#!/usr/bin/env python3
"""The Tuna Tax Negotiation.

One excuse, one cat, one settlement paid in tuna. Running this
module checks the excuse fits the one-line rules, saves it to
entry.txt in the harness output directory, and prints it once.
No dependencies, no randomness, no network access anywhere.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late: my cat sat on my shoes, looked me dead in "
    "the eye, and filed a formal objection to my leaving — "
    "negotiations only ended when I paid the tuna tax."
)
MAX_LENGTH = 280


def validate(text):
    """Guarantee a single trimmed line within the length cap."""
    problems = []
    if text.strip() != text:
        problems.append("outer whitespace")
    if any(mark in text for mark in ("\n", "\r")):
        problems.append("line break")
    if not 1 <= len(text) <= MAX_LENGTH:
        problems.append("length %d" % len(text))
    if problems:
        raise ValueError("bad excuse: " + ", ".join(problems))
    return text


def destination():
    """Entry file location chosen by the harness environment."""
    base = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def persist(text, target):
    """Create parent folders, then write the excuse as UTF-8."""
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(text)


def main():
    # Check first, write second: an invalid excuse should fail
    # loudly instead of producing a broken entry file.
    excuse = validate(EXCUSE)
    try:
        persist(excuse, destination())
    except OSError:
        persist(excuse, os.path.join("output", "entry.txt"))
    print(excuse)
    return 0


if __name__ == "__main__":
    sys.exit(main())

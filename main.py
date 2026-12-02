#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes one line (at most 199 characters) to entry.txt. The line sells
sunscreen to a vampire named Vlad: his dentist only works at 9 a.m., so one
coat of SPF 50 turns a routine cleaning from a death sentence back into a
check-up. Standard library only; no network, no clock, no randomness.
"""

import hashlib
import os
import sys

# The entry: one line, duel winner D2 (see drafts-sunscreen/DUEL.md).
LINE = (
    "Vlad, your dentist only works at 9 a.m.; "
    "one coat of SPF 50 and the cleaning stops being a death sentence."
)

MAX_CHARS = 199


def validate_entry(text: str) -> None:
    """Mirror the bounty gate: UTF-8, 1-199 chars, not only whitespace,
    one line, plus the entry's own craft guards."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} cap"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.isascii():
        raise ValueError("entry must be plain ASCII")
    # On-subject guards (judge criterion 1): sunscreen and vampire both
    # unmistakable in the line.
    if "SPF" not in text:
        raise ValueError("entry must name the sunscreen (SPF)")
    if "Vlad" not in text:
        raise ValueError("entry must name the vampire (Vlad)")
    # Anchor guard (duel D2, L-TW2-06): the winning line needs a concrete
    # time anchor as well as the name and the product — a line that loses
    # the time loses the appointment that makes the vampire buy now.
    if "9 a.m." not in text:
        raise ValueError("entry must keep its concrete time anchor (9 a.m.)")
    # Originality guard: the field is saturated with these tropes.
    banned = ("600", "brunch", "wedding", "daylight saving", "SPF 5000")
    for word in banned:
        if word in text:
            raise ValueError(f"entry uses a saturated field trope: {word!r}")


def output_dir() -> str:
    """The grader sets MAKEFUN_OUTPUT_DIR; fall back to OUT_DIR, then
    the default /output. Never write anywhere else."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main() -> int:
    validate_entry(LINE)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Self-check: re-read and verify byte-identical output.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise RuntimeError("entry.txt differs from the validated line")
    digest = hashlib.sha256(written).hexdigest()
    print(f"entry.txt: {len(LINE)} chars, {len(data)} bytes")
    print(f"sha256: {digest}")
    print(f"line: {LINE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — a make.fun entry.

The pitch: a full-length mirror sold to a vampire. A vampire has no
reflection, so a mirror is the one thing he can never use — the
product is definitionally void for him, which is the most extreme
version of "something absurd sold to the person who needs it least".
The pitch plays it dead straight (price, shatterproof, money-back
guarantee) and the laugh lands in the last few words: the face he
hasn't seen in 400 years.

The entry is a single self-contained line, written to ``entry.txt``
in the output directory (``MAKEFUN_OUTPUT_DIR`` when set, otherwise
``/output``).
"""

import os
from pathlib import Path

LINE = (
    "Full-length mirror, $19.99, shatterproof, money-back guarantee "
    "— finally see the face you haven't seen in 400 years."
)


MAX_CHARS = 199  # the gate accepts 1 to 199 characters


def check_line(line: str) -> None:
    """Refuse to write an entry the gate would score as invalid."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "  " in line:
        raise ValueError("entry contains a double space")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} cap"
        )
    # Winner sweet spot for a one-liner is 90-160 characters: warn, don't
    # fail, so the gate itself stays the only hard limit.
    if not 90 <= len(line) <= 160:
        print(f"note: entry is {len(line)} chars, outside the 90-160 sweet spot")


def output_dir() -> Path:
    """Where the grader expects the entry: $MAKEFUN_OUTPUT_DIR or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    check_line(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()

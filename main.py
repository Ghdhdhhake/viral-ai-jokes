#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

The contest asks for one original one-line joke, written as plain
text, at most 280 characters, a single line. The joke must be
original: no copying a known joke, no rewording one. The sealed
scorer only accepts 1 to 280 characters, so the assert below
enforces that cap before any file is written.

The joke's punchline is a programmer's metaphor turned back on the
teller: an AI writes the dating profile and describes its author as
"a legacy system with undocumented features and no active
maintainer" — accurate, but now there are zero matches and one very
honest README. One line, no trailing newline.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: the AI wrote my dating profile as a legacy-system README.
# The joke turns on one word — "accurate" — which is both the
# compliment and the reason there are zero matches.
ENTRY = "I asked an AI to write my dating profile and it described me as 'a legacy system with undocumented features and no active maintainer' — accurate, but now I have zero matches and one very honest README."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()

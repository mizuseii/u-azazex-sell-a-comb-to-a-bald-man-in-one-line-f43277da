#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun bounty entry.

Writes the one-line pitch to /output/entry.txt. Deterministic: no
network, no randomness, no environment input. The gate allows 1 to 199
characters, so the guard below enforces 199, not 200.
"""

from pathlib import Path

# The pair: a hand mirror sold to a vampire — he has no reflection,
# so the pitch stays dead straight until the last word.
LINE = "This hand mirror is $15, solid brass, fog-free for life — the only mirror guaranteed to show you exactly what everyone else sees: nothing."

if __name__ == "__main__":
    if not 1 <= len(LINE) <= 199:
        raise ValueError("entry must be 1-199 characters")
    if LINE != LINE.strip():
        raise ValueError("entry must have no leading/trailing whitespace")
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")

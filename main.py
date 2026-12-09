#!/usr/bin/env python3
"""Madam Moiselle inspired-by perfume recipe emitter.

Writes a single short DIY recipe to /output/entry.txt (or a path given
as the first argument). The text is fixed, so repeated runs produce
byte-identical output. A built-in gate check refuses to emit text
outside the 1-280 character window.
"""

import sys
from pathlib import Path

# Recipe notes follow the public scent profile:
# top: orange, mandarin, bergamot, orange blossom
# heart: Turkish rose, jasmine, ylang ylang, mimosa
# base: patchouli, white musk, vanilla, vetiver, tonka, opoponax
ENTRY = (
    "Madam Moiselle 10ml: 7ml alcohol, drops: top bergamot6 orange4 "
    "mandarin4 orange-blossom3; heart Turkish-rose5 jasmine4 ylang-ylang2 "
    "mimosa2; base patchouli3 white-musk3 vanilla2 vetiver1 tonka1 "
    "opoponax1. Macerate 14d dark, shake daily: citrus-rose powder. "
    "Patch-test; flammable."
)


def gate_check(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not text.strip():
        raise SystemExit("gate failed: entry is only white space")
    count = len(text)
    if not 1 <= count <= 280:
        raise SystemExit(f"gate failed: {count} characters, need 1-280")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main(argv: list[str]) -> int:
    out = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    gate_check(ENTRY)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

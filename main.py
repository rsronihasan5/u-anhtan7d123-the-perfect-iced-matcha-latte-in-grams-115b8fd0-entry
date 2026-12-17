#!/usr/bin/env python3
"""Write the iced matcha latte recipe to /output/entry.txt.

Deterministic, standard library only. An optional first argument may name
an output file or directory for local verification; the grader passes no
argument, so the default is /output/entry.txt.

The recipe uses the full character budget on purpose: exact grams for
matcha, water, milk, honey and ice, the 75°C water temperature, the
sift-and-W-whisk technique, the milk-then-matcha layering order, and one
temperature tip. It is validated against the 1-500 character gate before
anything is written.
"""

import sys
from pathlib import Path

ENTRY = """Perfect Iced Matcha Latte — 1 glass
4g ceremonial matcha, 60g water at 75°C, 150g cold whole milk, 10g honey, 120g ice.
Sift matcha into a bowl, add water, whisk fast in a W motion 20–30 seconds until glossy and frothy with no clumps. Stir in honey until dissolved.
Fill a glass with ice, pour in milk, then slowly pour matcha over the back of a spoon so it layers green over white. Stir before drinking.
Tip: never use boiling water. At 75°C matcha stays sweet and vivid; hotter makes it bitter."""


def output_path() -> Path:
    if len(sys.argv) > 1:
        target = Path(sys.argv[1])
        if target.suffix == ".txt":
            return target
        return target / "entry.txt"
    return Path("/output/entry.txt")


def main() -> int:
    if not 1 <= len(ENTRY) <= 500:
        raise ValueError(f"entry must be 1-500 characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("entry must not be only white space")
    for required in ("ceremonial matcha", "water", "milk", "honey", "whisk", "layers", "75°C"):
        if required not in ENTRY:
            raise ValueError(f"entry is missing: {required}")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

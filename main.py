#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes a single repeatable concentrate recipe (178 characters) to
/output/entry.txt, or to $OUTPUT_PATH when that variable is set.
Standard library only; no network or third-party packages.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

DEFAULT_OUTPUT = "/output/entry.txt"
MAX_CHARACTERS = 180

# Ratio first (1:8 concentrate, served 1:1), then grind, steep and the
# anti-bitterness secret, in the order a home brewer actually works.
RECIPE_PARTS = (
    "100g coarse sea-salt-grind coffee + 800g filtered water (1:8) in jar;",
    "stir, cover, steep 16h room temp, paper-filter, chill.",
    "Dilute 1:1 with water.",
    "Secret: never squeeze grounds.",
)


def build_recipe() -> str:
    """Join the recipe parts and guard the competition character cap."""
    recipe = " ".join(RECIPE_PARTS)
    if not 1 <= len(recipe) <= MAX_CHARACTERS:
        raise ValueError(f"recipe is {len(recipe)} characters, cap is {MAX_CHARACTERS}")
    return recipe


def resolve_output_path() -> Path:
    """Use OUTPUT_PATH for local tests, otherwise the judged location."""
    return Path(os.environ.get("OUTPUT_PATH") or DEFAULT_OUTPUT)


def write_entry(path: Path, text: str) -> None:
    """Create the parent directory if needed, then write text + newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
        handle.write("\n")


def main(argv: list[str] | None = None) -> int:
    del argv  # The entry takes no command-line arguments.
    write_entry(resolve_output_path(), build_recipe())
    return 0


if __name__ == "__main__":
    sys.exit(main())

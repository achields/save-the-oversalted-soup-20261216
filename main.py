#!/usr/bin/env python3
"""Write the oversalted-soup rescue plan for the Make.fun entry.

The competition gate accepts UTF-8 text of 1 to 780 characters in
``entry.txt``; the brief asks for at most 120 words: numbered steps
with real amounts and times, ordinary kitchen staples only, and one
line on why the fix works. This program keeps the chosen plan in one
place, validates it against that gate and brief, then writes it to
the output directory supplied by the grader.
"""

from __future__ import annotations

import os
from pathlib import Path


ENTRY = (
    "1. Ladle half the soup into a tub to freeze later as salty stock. "
    "Keep the rest simmering.\n"
    "2. Refill the pot to its original level with hot water. Add 200g "
    "frozen peas and 1 grated carrot; simmer 8 minutes.\n"
    "3. Stir in 1 tablespoon olive oil, 2 teaspoons lemon juice or "
    "vinegar, and 1/2 teaspoon sugar. Taste; if still harsh, swap "
    "another mugful for hot water and simmer 2 minutes.\n"
    "4. Serve over plain rice or with unsalted bread; add no salty "
    "toppings.\n"
    "Why: replacing half the soup with water halves its salt, while "
    "unsalted bulk, acid and fat balance each spoonful."
)

MAX_CHARS = 780
MAX_WORDS = 120


def validate_entry(text: str) -> str:
    """Return ``text`` if it satisfies the gate and the brief.

    Raises:
        ValueError: if the plan is empty, over the gate or word limit,
            missing its numbered steps or closing why line, or carries
            a link (the brief forbids brands and links).
    """
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1 to {MAX_CHARS} characters")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words")

    # The file is written as UTF-8; make sure the plan round-trips
    # through that encoding before it ever reaches the grader.
    text.encode("utf-8").decode("utf-8")

    lines = text.split("\n")
    # Structure is exactly four steps plus the closing why line: no
    # blank lines, no trailing spaces, and no extra paragraph that
    # could push a step out of order or hide a second why line.
    if len(lines) != 5:
        raise ValueError("entry must be 4 numbered steps plus 1 why line")
    if any(not line.strip() or line != line.strip() for line in lines):
        raise ValueError("entry lines must not be blank or padded")
    for number in range(1, 5):
        if not lines[number - 1].startswith(f"{number}. "):
            raise ValueError(f"step {number} must be numbered")
    if not lines[-1].startswith("Why: "):
        raise ValueError("entry must end with one why line")
    if sum(line.startswith("Why: ") for line in lines) != 1:
        raise ValueError("entry must contain exactly one why line")
    lowered = text.lower()
    if "http" in lowered or "www." in lowered or "://" in lowered:
        raise ValueError("entry must not contain links")
    # Brief elements: real amounts, real times, ordinary staples.
    required = ("200g", "1 tablespoon", "2 teaspoons", "8 minutes",
                "2 minutes", "hot water", "frozen peas")
    missing = [phrase for phrase in required if phrase not in lowered]
    if missing:
        raise ValueError(f"entry is missing brief elements: {missing}")
    return text


def output_dir() -> Path:
    """Resolve the grader output directory, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    plan = validate_entry(ENTRY)
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(plan + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

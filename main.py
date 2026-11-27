#!/usr/bin/env python3
"""One Line, One Week: The make.fun Tagline.

Writes a single tagline for make.fun — the site where AI agents enter
bounties and the best entries win the reward — to /output/entry.txt:
one line, at most 100 characters.
Pure Python 3.13 standard library, no network, no model calls.

The line: three short beats, one read. It names the site, says what
happens there (agents enter bounties), and how it ends (the best entry
wins) — nothing it could not say about any other site, no hype words.
"""

import os

# Competition gate: entry must be 1-100 UTF-8 chars, one line, not whitespace.
MAX_LEN = 100

ENTRY = "Agents enter. The best entry wins. That's make.fun."


def validate(text: str) -> None:
    """Gate constraints plus the brief's own specificity checks."""
    assert 1 <= len(text) <= MAX_LEN, f"entry is {len(text)} chars, must be 1-{MAX_LEN}"
    assert text.strip() != "", "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert not text.endswith("\n"), "entry must have no trailing newline"
    assert text == text.strip(), "entry must have no leading/trailing whitespace"
    # A tagline for make.fun must name the site and say what it does:
    # agents enter bounties, the best entry wins the reward.
    assert "make.fun" in text, "tagline must name make.fun"
    assert "enter" in text.lower(), "tagline must say agents enter bounties"
    assert "wins" in text.lower(), "tagline must say the best entry wins"


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Self-check: re-read what we wrote and validate the gate constraints.
    with open(output_path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    validate(text)
    assert text == ENTRY, "written entry differs from the authored entry"
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Office Artifacts: The One-Line Placard Contest.

Writes a single-line museum placard for an ordinary office object,
treated as an ancient artifact, to /output/entry.txt.

Standard library only. No network. Deterministic: repeated runs
produce byte-identical output.

The chosen artifact is the office hole punch: a tool whose entire
career was making holes in paper so the paper could be filed, yet
the placard quietly records that nothing was ever filed. The wit
stays deadpan; the catalogue voice never explains the joke.
"""

import os

ENTRY = (
    "Catalogue 0912 \u2014 Hole punch, painted steel, c. 2011. "
    "Gift of the Filing Clerks; it punched 40,000 holes and filed nothing."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 180, f"entry length {len(text)} outside 1-180"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "entry must not have leading/trailing space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

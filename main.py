"""Your Pillow Texts You at Midnight.

Writes one short funny line -- the 12 a.m. text from the thing you
sleep on -- to /output/entry.txt. Deterministic, stdlib only, no network.

The text is validated against a mirror of the sealed gate scorer before
it is written: UTF-8 text of 1 to 140 characters, not only white space,
and ending with a period, so only a valid entry ever reaches the judge.
"""

import os

TEXT = "You flipped me to the cool side at 11:58. Two minutes later you flipped me back. Make up your mind."


def _validate(text: str) -> None:
    """Mirror of the sealed gate: 1-140 chars, non-blank, ends with '.'."""
    encoded = text.encode("utf-8")  # raises if not valid UTF-8 text
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if len(encoded) == 0:
        raise ValueError("entry must not be empty")


def main() -> None:
    _validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

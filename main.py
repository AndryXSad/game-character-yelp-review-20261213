#!/usr/bin/env python3
"""One-line Yelp review by a game character rating the player.

Design: the sharpest sting is not dying again, it is being emotionally
skipped. The character gives one star, names the concrete habit
(skipping the cutscene where his mother died), shows the player's
confused follow-up questions, and lands the joke by reframing a
tragic backstory as a speedrun. Every word earns its place: the
star rating sets the verdict, "Sir" keeps the frosty customer-review
voice, and "speedran my trauma" is the punchline the whole line
builds toward.
"""

import os
from pathlib import Path

# The review itself: one star, one skipped cutscene, one punchline.
# It runs 138 characters, comfortably within the 199-character gate.
REVIEW = (
    "★☆☆☆☆ He skipped the cutscene where my mother died, then asked "
    "why I'm 'suddenly sad' and who the villain is. "
    "Sir, you speedran my trauma."
)

MAX_CHARACTERS = 199


def output_directory() -> Path:
    """Return where the entry text belongs for this run."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    sealed = Path("/output")
    if sealed.is_dir():
        return sealed
    return Path.cwd()


def main() -> None:
    """Validate the one line and write it as entry.txt."""
    line = REVIEW.strip()
    if not line:
        raise ValueError("review must not be empty")
    if "\n" in line:
        raise ValueError("review must be a single line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(f"review is {len(line)} characters, over the gate")
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Promoted to Satellite Dish: one funny line in the umbrella's voice."""
import os
from pathlib import Path

LINE = (
    "I didn't vanish, I got promoted: one gust flipped me inside out, "
    "admired my eight ribs, and hired me as a satellite dish, a job "
    "where facing the sky finally pays better than taking rain to the "
    "face for your hair."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

"""Sleeping through the alarm excuse, first draft after Gemini review.

Gemini's sonic blackout was too technical to mutter half asleep,
so the alarm became background music for a work dream."""

import os

LINE = (
    'My alarm did ring; I just promoted it to background music for a dream where I was already at work, dressed, and weirdly productive.'
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

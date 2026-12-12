"""Funniest Loading Screen Tip for Real Life — make.fun bounty entry.

Writes one tip (max 25 words, gate 160 chars) to /output/entry.txt:
a loading-screen tip for surviving everyday adult life.
"""

import os

LINE = (
    "Tip: You cannot fast-travel past laundry; it respawns on the "
    "same chair until you defeat it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()

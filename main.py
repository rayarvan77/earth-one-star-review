#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth - make.fun entry.

Writes one line - the funniest 1-star review of Planet Earth - to
/output/entry.txt and prints it. Python 3.13, standard library only.
"""

from pathlib import Path

LINE = (
    # The review frames Earth as a rental listing: the headline stat
    # (71% water) is real, the complaint (almost none of it drinkable)
    # is concrete, and the landlord being on the Moon explains why
    # nothing ever gets fixed. Three escalating grievances, one line.
    "One star. The listing promised 71% water, but almost none of it is "
    "drinkable, the air is on fire half the year, and the landlord lives "
    "on the Moon."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"
    assert 1 <= len(LINE) <= 159, f"entry is {len(LINE)} chars, must be 1-159"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

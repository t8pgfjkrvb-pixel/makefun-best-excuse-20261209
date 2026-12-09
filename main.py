# SPDX-License-Identifier: MIT
"""Write the entry for the make.fun "Best Excuse Wins" competition.

The competition asks for the single best excuse for missing a deadline.
Candidates were drafted and scored on three axes (each 0-5):
  - twist:    does the excuse flip from excuse to confession?
  - brevity:  does it land in one breath?
  - relatability: has the reader lived this exact failure?
The winner is the only line that maxes twist and relatability at once:
the work WAS finished, and perfectionism un-finished it.
"""

from pathlib import Path

# (line, twist, brevity, relatability) — scores from the drafting pass.
CANDIDATES = [
    # Winner: the deadline was met, then self-sabotage undid it. Twist and
    # relatability both peak; every freelancer has "improved" a done thing
    # back into an undone thing.
    ("I had it done Tuesday, then improved it for three days until it wasn't done anymore.", 5, 4, 5),
    # Solid but generic: blames the calendar, no self-inflicted twist.
    ("The deadline moved three times, so I stopped believing in it.", 2, 5, 3),
    # Funny, but the dog trope reads as borrowed and the stakes are low.
    ("My dog ate the first draft, and the second draft ate my weekend.", 3, 4, 2),
    # Honest, yet it confesses laziness instead of earning sympathy.
    ("I started it early, which gave me time to forget I had started it.", 3, 4, 4),
]

# Competition entries are one line; keep the winner well inside any limit.
MAX_ENTRY_CHARS = 280


def pick_best(candidates):
    """Return the candidate with the highest total drafting score."""
    return max(candidates, key=lambda c: c[1] + c[2] + c[3])[0]


def validate(text):
    """Fail loudly if the entry would break the one-line format."""
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line")
    if not text.strip():
        raise ValueError("Entry must not be empty")
    if len(text) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"Entry is {len(text)} chars, over the {MAX_ENTRY_CHARS}-char limit"
        )
    return text


def write_entry(text):
    """Write the entry to /output/entry.txt, falling back to ./output."""
    primary = Path("/output/entry.txt")
    fallback = Path("output/entry.txt")
    for target in (primary, fallback):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("Could not write entry.txt to /output or ./output")


def main() -> None:
    entry = validate(pick_best(CANDIDATES))
    write_entry(entry)


if __name__ == "__main__":
    main()

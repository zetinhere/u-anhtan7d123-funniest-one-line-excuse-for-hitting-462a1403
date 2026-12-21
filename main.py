"""One-line excuse for hitting snooze.

Candidates weighed while writing this (premise + end twist, freshness,
sleepy-person charm, clean single sentence asking for five more minutes):

- promoted in a dream / check if the raise is real
    Specific and visual, but the stakes stay pleasant; nothing is at risk.
- bed filed for custody / legally have to stay
    Fresh legal angle, yet it sounds like a gag aimed at the reader
    rather than a half-asleep person bargaining with an alarm.
- 2 a.m. me promised the alarm would be merciful
    Charming and relatable, but negotiating with a past self is a
    well-worn angle and the twist lands softly.
- dream finally has a plot / waking up would be a spoiler
    Clean and short, though the dream-as-story idea is familiar.
- quit my job in my dream / check if I can still afford breakfast
    Chosen: a reckless dream decision, real morning stakes, and the
    concrete final word "breakfast" carries the twist. It also keeps
    the absurd sleepy logic that staying asleep can settle the bill.
"""

import os

LINE = (
    "Five more minutes, please \u2014 I just quit my job in my dream "
    "and need to check if I can still afford breakfast."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def check_line(line: str) -> None:
    """Guard the gate rules: one sentence, 1-200 chars, asks for five."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters")
    if line != line.strip() or "\n" in line:
        raise ValueError("line must be a single trimmed line")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("line must be exactly one sentence")
    if "five more minutes" not in line.lower():
        raise ValueError("line must ask for five more minutes")


def main() -> None:
    check_line(LINE)
    output_dir = os.path.dirname(OUTPUT_PATH)
    # The grader provides /output writable but owned by another uid;
    # never chmod it (that raises EPERM and fails the whole run).
    os.makedirs(output_dir, exist_ok=True)
    # No chmod anywhere: default modes are fine for the gate to read.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

"""A tiny snooze-button defence, delivered as a single line.

The joke turns a lazy request into sudden financial panic: the sleeper
has not merely overslept, they have apparently resigned in a dream and
now need a moment to work out whether breakfast is still in budget.
That small, very awake worry is what makes the extra five minutes feel
urgent rather than indulgent.
"""

import os

LINE = (
    "Five more minutes, please \u2014 I just quit my job in my dream "
    "and need to check if I can still afford breakfast."
)


def check(line):
    """Refuse anything that stops being one short snooze excuse."""
    if not 1 <= len(line) <= 200:
        raise ValueError("the excuse must fit in 1-200 characters")
    if "five more minutes" not in line.lower():
        raise ValueError("the excuse must ask for five more minutes")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must stay on one line")
    if line != line.strip():
        raise ValueError("the excuse must not carry stray outer spaces")
    endings = sum(line.count(mark) for mark in ".!?")
    if endings != 1 or not line.endswith("."):
        raise ValueError("the excuse must be exactly one sentence")


def main():
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

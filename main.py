#!/usr/bin/env python3
"""A program that writes one line: the git commit message for a Friday 5 PM production hotfix."""
# Commit-message recipe: name the exact mechanism (the missing WHERE clause) and the exact damage (all 214 invoices to one customer) in the fewest hard words, with the hour (5:02pm) as the only wit - a tired engineer reading the log knows what broke and that it is fixed.
# The brief wants the sharpest line, not the funniest: no exclamation, no ticket noise, no explaining - the damage count (214) does the work the adjectives would have done.
import os

TEXT = 'hotfix: re-add the missing WHERE clause; since 5:02pm all 214 invoices went to one customer'
MAX_CHARS = 100  # the gate: /output/entry.txt must be 1-100 chars


def main():
    assert 1 <= len(TEXT) <= MAX_CHARS, "entry text outside the gate"
    # The grader reads /output/entry.txt; locally fall back to ./output/entry.txt.
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()

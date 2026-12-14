#!/usr/bin/env python3
"""The honest excuse, delivered as a tiny program.

One sentence, no decoration. The excuse works because every clause is
checkable and mundane: a draft really was sent at noon, Legal really
did answer at 4:58, and the entire review really was a single word.
There is no villain and no embellishment - just the long silence after
reading that one comment, which is exactly where the afternoon went.
This script simply guards the sentence's length and writes it where
the grader expects to find it.
"""

import os
import sys

# The excuse itself. The em dash and the quoted one-word verdict are
# load-bearing; do not "improve" the punctuation.
ENTRY = """I sent the draft to Legal at noon; they returned it at 4:58 with one comment — "no" — and I have been staring at it since."""

# This bounty caps the excuse at 280 characters.
LIMIT = 280

# Where the sandbox grader looks for the result.
TARGET_DIR = "/output"
TARGET_FILE = "entry.txt"


def measure(text):
    """Character and word counts for the length self-check."""
    return len(text), len(text.split())


def within_limit(text, limit=LIMIT):
    """True when the excuse fits the bounty's character ceiling."""
    chars, _words = measure(text)
    return chars <= limit


def looks_like_the_excuse(text):
    """Spot-check the beats: noon, 4:58, the verdict, the staring."""
    beats = ("at noon", "4:58", '"no"', "staring at it since")
    return all(beat in text for beat in beats)


def spare_characters(text, limit=LIMIT):
    """How much room is left before the excuse would break the cap."""
    return limit - len(text)


def deliver(text):
    """Write the excuse to /output/entry.txt with mode 0644.

    If /output is not writable (a plain local run, say), fall back to
    ./entry.txt in the current directory instead of failing outright.
    """
    candidates = []
    try:
        os.makedirs(TARGET_DIR, exist_ok=True)
        candidates.append(os.path.join(TARGET_DIR, TARGET_FILE))
    except OSError:
        pass
    candidates.append(os.path.join(os.getcwd(), TARGET_FILE))
    for path in candidates:
        try:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            os.chmod(path, 0o644)
            return path
        except OSError:
            continue
    return None


def main():
    """Check the sentence, write it out, echo it, exit cleanly."""
    if not within_limit(ENTRY):
        chars, _ = measure(ENTRY)
        print(f"excuse runs long: {chars} chars, limit {LIMIT}", file=sys.stderr)
        return 1
    if not looks_like_the_excuse(ENTRY):
        print("a beat of the excuse is missing", file=sys.stderr)
        return 1
    path = deliver(ENTRY)
    print(ENTRY)
    chars, words = measure(ENTRY)
    print(f"[{chars} chars, {words} words, delivered to {path}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())

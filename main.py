#!/usr/bin/env python3
"""One-Star Review, Written by the Cat — make.fun bounty entry.

Writes a single one-star review, in the voice of a house cat, of its
owner's work-from-home setup to entry.txt. Deterministic: the same
constant text on every run, no randomness, no network, stdlib only.

Gate: /output/entry.txt must be UTF-8 text of 1 to 130 characters.
Target: roughly 20 words, a clear feline grievance, concrete
home-office detail, and a punchline that lands.

Drafted lines (pass 1):
  1. "One star. My human works from home, so my keyboard is his
     office and my lap is his chair - yet dinner is somehow late."
     -> the "dinner is somehow late" irony is good, but "my keyboard
     is his office" states the joke instead of acting it, and the
     middle sags into explanation.
  2. "One star. He works from home, stole my keyboard, holds meetings
     on my lap, and still feeds me late. Zero stars if I could."
     -> strong closer ("Zero stars if I could" is the review-trope
     punchline), but "holds meetings" is wordy and "still" is filler.
  3. "One star. He works from home, stole my keyboard, takes calls
     on my lap, and feeds me late. Zero stars if I could."  <-- picked
     -> "takes calls on my lap" is concrete (video calls) and vivid,
     the three grievances stack (keyboard, lap, dinner), and the
     closer escalates one star to zero. 113 characters, 23 words.

Pass 2 revision: dropped the "and" before "feeds me late", so the
three grievances land as a bare triple list (keyboard, lap, dinner)
with no filler word between them — tighter rhythm, one word closer
to the roughly-20-word target. Final: 109 characters, 22 words.
"""

import os

ENTRY = (
    "One star. He works from home, stole my keyboard, takes calls "
    "on my lap, feeds me late. Zero stars if I could."
)


def output_path() -> str:
    """Prefer the grader's output dir, then the legacy var, then /output.

    If /output is not writable (e.g. a local run without root), fall back
    to entry.txt next to this script so the entry still lands somewhere
    the runner can find it instead of failing on a permission error.
    """
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    if base:
        return os.path.join(base, "entry.txt")
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-test")
        with open(probe, "w", encoding="utf-8") as f:
            f.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main() -> None:
    # Gate self-check: the scorer requires 1-130 characters, not blank.
    if not 1 <= len(ENTRY) <= 130 or not ENTRY.strip():
        raise SystemExit("ENTRY fails the 1-130 character gate")
    if ENTRY.count("\n"):
        raise SystemExit("ENTRY must be exactly one line")
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back verification: the file on disk must be exactly the line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("entry.txt verification failed: bytes on disk differ")


if __name__ == "__main__":
    main()

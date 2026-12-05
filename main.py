#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Prints one line: an alarm clock's resignation letter to the owner who
keeps hitting snooze. Also writes the same line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), the output
file the program/v1 harness reads.

Stdlib only, deterministic, no network. The line is at most 199
characters, works as a real resignation (grievance + last day /
handover note) in the clock's own voice, and the humour comes from how
seriously the clock takes its job.

The line (v2, revised — see CANDIDATES.md): the picked line, revised
once: the 6:47 alarm time was added as the named concrete detail the
winner shape calls for ("4,112 snoozes pressed at 6:47"), anchoring
the grievance to the exact moment the owner ignores every morning.
Effective immediately, I resign: 4,112 snoozes pressed at 6:47, zero
mornings honoured, one cracked face from the wall you threw me at —
consider this my two weeks' notice, served nine years late.
"""

import os

ENTRY = (
    "Effective immediately, I resign: 4,112 snoozes pressed at 6:47, "
    "zero mornings honoured, one cracked face from the wall you threw "
    "me at \u2014 consider this my two weeks' notice, served nine "
    "years late."
)


def main() -> None:
    print(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

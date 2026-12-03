#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — one dry changelog line.

Writes the chosen patch note to /output/entry.txt (or ./entry.txt
when run locally without a harness output directory).

Selection (3 candidates, judged against the published brief, most
important criterion first):
  1. "[Added] Birds now begin singing at 4:00 a.m. This was not
     requested and cannot be disabled." — dry and short, but the
     annoyance is mild and the joke is one-note.
  2. "[Known Issue] The Moon still causes tides on a schedule nobody
     on the team can change; workaround: build your beach house
     uphill." — specific, but the workaround gag leans stand-up and
     tides are not really a bug.
  3. "[Regression] Daylight saving time reintroduced in v2.0; clocks
     now move twice a year. No one on the team remembers approving
     this." — WINNER. It is exactly the brief's "regression nobody
     asked for": daylight saving is a real, shared, mildly annoying
     change; "reintroduced" commits to the changelog fiction; the
     closing line keeps a straight engineer's face; and every word
     is spent on the turn, not on setup.
"""

import os

ENTRY = (
    "[Regression] Daylight saving time reintroduced in v2.0; "
    "clocks now move twice a year. "
    "No one on the team remembers approving this."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"chars: {len(ENTRY)}")


if __name__ == "__main__":
    main()

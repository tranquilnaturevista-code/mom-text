#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner - entry program.

Writes one text message to /output/entry.txt for the house judge.
The gate is UTF-8 text of 1-120 characters, not only whitespace.

The line is built the way a real first mom text reads: all caps, a
missing apostrophe ("ITS MOM"), and a reply meant for one kid that
hit the whole church group instead. The laugh escalates in two
beats - 43 people accepted a dinner invitation, so now she needs
chairs, and then the true mom agenda lands last: bring that girl.
"""

import os
import sys

ENTRY = (
    "HI HONEY ITS MOM. I TEXTED 'DINNER AT 6' TO THE WHOLE CHURCH. "
    "43 PEOPLE SAID YES. BRING CHAIRS. AND THAT GIRL."
)


def main():
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 120:
        print("entry fails the 1-120 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    with open(path, "rb") as handle:
        if handle.read() != ENTRY.encode("utf-8"):
            print("entry on disk differs from ENTRY", file=sys.stderr)
            return 1
    print("Wrote entry.txt: %d characters" % len(ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main())

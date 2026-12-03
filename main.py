#!/usr/bin/env python3
"""The Microwave's Best Excuse.

Writes the excuse text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Output contract (kit RULES.txt, gate): UTF-8 text, 1-280 characters,
not only whitespace. The judge weighs, in order: (1) it reads as an
excuse the microwave gives when it has stopped heating food but keeps
spinning, landing as a one-liner; (2) funny on the first read — a
surprising twist, a straight face, one specific detail beats a generic
complaint; (3) a single line, no second sentence, hashtag or stage
direction; (4) the appliance's own voice; (5) light and kitchen
friendly. Tie-breaks favour the smaller text, then the earlier receipt,
so the line is kept as short as the joke allows.
"""

import hashlib
import os
import sys

# The excuse, written for this bounty. One sentence, first person,
# deadpan: the heater called in sick (why the food is cold) and the
# spinning is reframed as pretending to look busy (why the plate kept
# turning). The three-minute detail grounds it in one full cycle.
# "Soup" is the food because a bowl of soup is the cold-centre case
# every kitchen knows, and "look busy" is the twist: the microwave is
# not broken, it is slacking off on purpose and admitting it.
ENTRY = "The heater called in sick, so I spun your soup for three minutes just to look busy."


def main() -> int:
    # Gate self-checks: the sealed scorer refuses anything outside 1-280
    # characters, so refuse to write a bad file rather than hand one in.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # Judge brief: exactly one sentence, no second sentence, hashtag or
    # stage direction; first-person appliance voice throughout. Kept at
    # 83 characters on purpose: the ranking tie-break prefers the smaller
    # text, so no word stays unless it earns its place against the brief.
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    assert "#" not in ENTRY and "[" not in ENTRY, "no hashtag or stage direction"
    assert ENTRY.startswith("The heater"), "opens on the excuse itself"
    assert "spun" in ENTRY and "look busy" in ENTRY, "spinning must be explained"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    data = ENTRY.encode("utf-8")
    print(f"wrote {path}: {len(ENTRY)} chars, {len(data)} bytes, "
          f"md5 {hashlib.md5(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

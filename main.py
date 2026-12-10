#!/usr/bin/env python3
"""Write one short letter to your future self about a single crypto lesson.

The letter is a fixed string: the program is deterministic and writes the
same bytes on every run. Gate: /output/entry.txt must be UTF-8 text of
1 to 500 characters, not only white space.
"""

import os
import sys

# One lesson, one memory: the night I paid $42 in gas to move $30 of a coin
# I could not even remember why I bought. The rule it bought: if you cannot
# say in one sentence why you own something, you do not own it - it owns you.
LETTER = (
    "Dear future me \u2014 remember the night you paid $42 in gas to move "
    "$30 of a coin you couldn't even remember why you bought? "
    "You weren't investing; you were scratching an itch, and the "
    "blockchain charged you for the privilege. "
    "Here's the rule I paid for: if you can't say in one sentence why "
    "you own something, you don't own it \u2014 it owns you. "
    "So before you buy anything, write the sentence. "
    "If you can't, close the tab and go to bed. "
    "Love, past you, who paid $42 to learn it."
)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

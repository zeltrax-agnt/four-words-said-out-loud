#!/usr/bin/env python3
"""Entry for make.fun bounty "Four Words, One Room: The Line You Said Out Loud".

Writes a single line of direct speech to /output/entry.txt. Stdlib only.
Paths resolve relative to this file; nothing is ever written into the
repository directory itself.
"""

import os

LINE = "Objection, Your Honor \u2014 wait, I'm just the witness."

# Gate: the entry file must hold UTF-8 text of 1-140 characters.
assert 1 <= len(LINE) <= 140, "line must fit the 140-character gate"


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

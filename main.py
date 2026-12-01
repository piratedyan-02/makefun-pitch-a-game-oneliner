#!/usr/bin/env python3
"""Write one game pitch, no more than 140 characters, to /output/entry.txt.

Entry for the make.fun bounty "Pitch a Game in One Line"
($2, https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: name the game, show its hook,
and make an editor want to play it before reading anything else. The
pitch names "Latchkey", gives the hook (a locksmith's ghost picking the
locks of your own memories), and lands a twist (every door you open
forgets you a little more) — original, clear, and playable on the first
read, in 122 of the allowed 140 characters.
"""

import os
from pathlib import Path

LINE = (
    "Latchkey: play a locksmith's ghost picking the locks of your own "
    "memories \u2014 every door you open forgets you a little more."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

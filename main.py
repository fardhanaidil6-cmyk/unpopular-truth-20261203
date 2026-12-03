#!/usr/bin/env python3
"""make.fun entry -- "One Sentence, One Unpopular Truth".

A tiny deterministic program. It writes a single brutally honest
sentence about everyday work life -- the 47-page "quick read" PDF
nobody ever opens -- to entry.txt inside the output directory named
by MAKEFUN_OUTPUT_DIR (falling back to /output when unset).

One time-anchored scene (a boss dropping the PDF at 4:47 on a
Friday), one named artifact (the 47-page quick-read PDF), and the
punchline in the last words: the polite reply, then the file is
never opened again.

Standard library only. No input, no network, no randomness: every
run produces exactly the same 138 bytes.
"""

import os
from pathlib import Path

# The scene, the artifact, the punchline -- one sentence, joined
# with a semicolon so it stays a single sentence throughout.
SCENE = "Nobody reads the 47-page quick-read PDF your boss drops at 4:47 on a Friday;"
PUNCHLINE = "they just reply thanks, will review, and never open it again."

SENTENCE = " ".join((SCENE, PUNCHLINE))


def entry_path() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def run() -> None:
    target = entry_path()
    target.write_text(SENTENCE, encoding="utf-8")
    # Read the file back and compare: what landed on disk must be
    # the sentence exactly, nothing added and nothing lost.
    if target.read_text(encoding="utf-8") != SENTENCE:
        raise SystemExit("entry.txt does not match the intended line")


if __name__ == "__main__":
    run()

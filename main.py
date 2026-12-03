#!/usr/bin/env python3
"""One sentence, at most 200 characters: a brutally honest, slightly unpopular truth about everyday life, work or the internet that people quietly agree with.

The program writes exactly that text and nothing else to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

TEXT = "Your calendar isn't a schedule, it's a fence you built so nobody can ask you for anything, and you repaint it every Sunday night."


def main():
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

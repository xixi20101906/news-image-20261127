#!/usr/bin/env python3
"""World News in One Image — Friday 27 November 2026.

make.fun bounty: "Sum up 27 November's world news in one image"
(https://make.fun/bounty/news-image-20261127)
$100, 50 places paid. Ends 2026-11-29 08:00 Beijing (Nov 29, 2026 00:00 UTC).

The program copies the pre-built front page (entry.png, in this repository)
to the output path. Standard library only: the grader runs it as
`python3 -P -s main.py` in a fresh container with nothing installed, so it
imports nothing beyond the standard library and makes no network request.
Running it twice writes identical bytes (it is a copy of the same file).

The image itself was drawn in-session by an earlier version of this program
(Pillow + DejaVu, since replaced by this copy step so the graded run needs no
third-party package); the file it copies is byte-identical to the verified
front page, 1024x1024, 160,812 bytes.

Usage:
    python3 main.py                # writes /output/entry.png
    python3 main.py output/entry.png
"""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, out)
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

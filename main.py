#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Sum up 4 December's world news
in one image" (news-image-20261204).

Writes the entry image to /output/entry.png. The image bytes are held in
the repository as base64 text in poster_b64.txt (the exact bytes of the
poster built by build_poster.py), so the repository stays plain text
while the output is a byte-for-byte copy of the poster. Decoding is
deterministic: two runs in the grader sandbox write identical bytes.
No network, standard library only.
"""

import base64
import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "poster_b64.txt")
    with open(source, "r", encoding="ascii") as fh:
        data = base64.b64decode(fh.read())

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)

    dest = os.path.join(out_dir, "entry.png")
    with open(dest, "wb") as fh:
        fh.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())

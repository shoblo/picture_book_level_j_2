"""Helpers for the "Picture books 10th" sites (RAZ level I).
Same helpers as pb2.py (part, eyes, stars, hills, grab, ...); pictures are saved into the 10th site
of the part being built: /home/claude/site10/books/<book>/ (part 1) or /home/claude/site10b/books/<book>/ (part 2).
Set PB10_PART=2 in the environment to save into part 2."""
import os
from pb2 import *          # noqa: F401,F403  (part, eyes, stars, hills, grab, K, S, svg, ...)
SITE10 = "/home/claude/site10b/books" if os.environ.get("PB10_PART") == "2" else "/home/claude/site10/books"

def save(book, pages):
    out = f"{SITE10}/{book}"
    os.makedirs(out, exist_ok=True)
    for n, s in pages.items():
        open(f"{out}/{n}.svg", "w").write(s)
    print(book, len(pages), "pictures")

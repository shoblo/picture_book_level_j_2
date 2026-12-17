"""Helpers for the "Picture books 11th" sites (RAZ level J, two parts).
Same helpers as pb2.py (part, eyes, stars, hills, grab, ...); pictures are saved into the 11th site
of the part being built: /home/claude/site11/books/<book>/ (part 1) or /home/claude/site11b/books/<book>/ (part 2).
Set PB11_PART=2 in the environment to save into part 2."""
import os
from pb2 import *          # noqa: F401,F403  (part, eyes, stars, hills, grab, K, S, svg, ...)
SITE11 = "/home/claude/site11b/books" if os.environ.get("PB11_PART") == "2" else "/home/claude/site11/books"

def save(book, pages):
    out = f"{SITE11}/{book}"
    os.makedirs(out, exist_ok=True)
    for n, s in pages.items():
        open(f"{out}/{n}.svg", "w").write(s)
    print(book, len(pages), "pictures")

"""Helpers for the "Picture books 9th" site (RAZ level H, first half).
Same helpers as pb2.py (part, eyes, stars, hills, grab, ...) but pictures are saved
into the new site (/home/claude/site9/books/<book>/)."""
import os
from pb2 import *          # noqa: F401,F403  (part, eyes, stars, hills, grab, K, S, svg, ...)
SITE9 = "/home/claude/site9/books"

def save(book, pages):
    out = f"{SITE9}/{book}"
    os.makedirs(out, exist_ok=True)
    for n, s in pages.items():
        open(f"{out}/{n}.svg", "w").write(s)
    print(book, len(pages), "pictures")

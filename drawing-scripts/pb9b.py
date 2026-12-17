"""Helpers for the "Picture books 9th part 2" site (RAZ level H, second half).
Same helpers as pb2.py (part, eyes, stars, hills, grab, ...) but pictures are saved
into the part-2 site (/home/claude/site9b/books/<book>/)."""
import os
from pb2 import *          # noqa: F401,F403  (part, eyes, stars, hills, grab, K, S, svg, ...)
SITE9B = "/home/claude/site9b/books"

def save(book, pages):
    out = f"{SITE9B}/{book}"
    os.makedirs(out, exist_ok=True)
    for n, s in pages.items():
        open(f"{out}/{n}.svg", "w").write(s)
    print(book, len(pages), "pictures")

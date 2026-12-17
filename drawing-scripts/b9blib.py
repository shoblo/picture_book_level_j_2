"""Shared helpers for "Picture books 9th part 2": everything from b9lib (the part-1 library, imported, not
copied or edited), with pictures saved into the part-2 site instead.  borrow9 (from b9lib) still borrows
helpers from earlier scripts without changing them."""
from b9lib import *                          # noqa: F401,F403  (person, ROSTER, borrow9, think, badge, ...)
from pb9b import save, SITE9B                # pictures go to the part-2 site (not part 1)

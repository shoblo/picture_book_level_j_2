"""Shared drawings for "Picture books 8th" (RAZ level G).

Builds on b7lib (and through it b6lib, b5lib ...: kids roster, grown-ups, rooms, yards, streets, animals,
biped, shoes ...) and saves into the 8th site (pb8.save).  b7lib and the older helpers are imported, never edited.
borrow8() copies drawing functions out of older book scripts (which are not run) with the whole b7lib
toolbox as their globals.  Moving parts use the classes index.html animates: blink, wag, flap, flapR, spin,
bob, twinkle, talk, tilt, drift (pivot with --o via part(cls, body, "x% y%"))."""
import ast, os, math, random
import b7lib as _B7
from b7lib import *                       # noqa: F401,F403
from b7lib import borrow, borrow6, borrow7, O, O4, FONT, ROSTER, SKINS, KD, BIPEDS
from pb8 import save, SITE8                # pictures go to the 8th site (not site 7)

HERE = os.path.dirname(os.path.abspath(__file__))

def borrow8(fn, names, **extra):
    """return {name: function} copied from an older script (which is not run), with that script's simple
    top-level constants; the functions see every b7lib name (O, O4, A, biped, shoe, ...) plus extra"""
    g = dict(vars(_B7)); g.update(extra)
    path = os.path.join(HERE, fn)
    tree = ast.parse(open(path).read())
    for node in tree.body:
        if isinstance(node, ast.Assign):
            try: exec(compile(ast.Module([node], []), path, "exec"), g)
            except Exception: pass
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and (node.name in names or node.name.startswith("_")):
            exec(compile(ast.Module([node], []), path, "exec"), g)
    return {n: g[n] for n in names}

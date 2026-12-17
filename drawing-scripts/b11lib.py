"""Shared helpers for "Picture books 11th" (RAZ level J): everything from b10lib (imported, never copied or
edited: the monster friends mon(), MON, goggles, trunks, cast, handbell, ... and through it b9lib, b8lib ...),
with pictures saved into the 11th site (pb11.save).
borrow11() copies drawing functions out of older book scripts (which are not run), like borrow10, and the
borrowed functions see every b10lib name too - plus anything given as extra."""
import ast, os
import b10lib as _B10
from b10lib import *                         # noqa: F401,F403  (mon, MON, person, ROSTER, think, badge, borrow10, ...)
from pb11 import save, SITE11                # pictures go to the 11th site (not 10th)

HERE = os.path.dirname(os.path.abspath(__file__))

def borrow11(fn, names, **extra):
    """return {name: function} copied from an older script (which is not run), with that script's simple
    top-level constants and its _helpers; the functions see every b10lib name plus extra"""
    g = dict(vars(_B10)); g.update(extra)
    path = os.path.join(HERE, fn)
    tree = ast.parse(open(path).read())
    for node in tree.body:
        if isinstance(node, ast.Assign):
            try: exec(compile(ast.Module([node], []), path, "exec"), g)
            except Exception: pass
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and (node.name in names or node.name.startswith("_")):
            exec(compile(ast.Module([node], []), path, "exec"), g)
    missing = [n for n in names if n not in g]
    assert not missing, f"borrow11: {missing} not found in {fn}"
    return {n: g[n] for n in names}


def borrow11file(fn, names, **extra):
    """like borrow11, but copies every function of the older script, so the named ones find all the helpers they call
    (for scripts whose drawings call plain-named helpers such as eye() or post())"""
    path = os.path.join(HERE, fn)
    allf = [n.name for n in ast.parse(open(path).read()).body if isinstance(n, ast.FunctionDef)]
    g = borrow11(fn, allf, **extra)
    missing = [n for n in names if n not in g]
    assert not missing, f"borrow11file: {missing} not found in {fn}"
    return {n: g[n] for n in names}


# Monster faces.  biped() (b6lib) draws eyes and a mouth only for the expressions in MON_FACES; any other word
# gave a monster with no face at all.  So mon() here checks the word, and the two words the 11th scripts use for
# monsters map to biped faces: "talk" = eyes and an open, moving mouth (biped "chew"), "excited" = big smile ("happy").
MON_FACES = ("happy", "chew", "mean", "upset", "surprised", "look", "proud", "sleepy")
MON_SAYS = {"talk": "chew", "excited": "happy"}


def mon(who, x, y, s=.5, hands=DOWN, expr="happy", **k):
    face = MON_SAYS.get(expr, expr)
    assert face in MON_FACES, f"mon(): no monster face called {expr!r}"
    return _B10.mon(who, x, y, s, hands, face, **k)

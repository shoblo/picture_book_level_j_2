"""Shared drawings for "Picture books 9th" (RAZ level H, first half).

Builds on b8lib (and through it b7lib, b6lib, b5lib ...: kids roster, grown-ups, rooms, yards, streets, animals,
biped, shoes ...) and saves into the 9th site (pb9.save).  b8lib and the older helpers are imported, never edited.
borrow9() copies drawing functions out of older book scripts (which are not run) with the whole b8lib
toolbox as their globals.  Moving parts use the classes index.html animates: blink, wag, flap, flapR, spin,
bob, twinkle, talk, tilt, drift (pivot with --o via part(cls, body, "x% y%"))."""
import ast, os, math, random
import b8lib as _B8
from b8lib import *                       # noqa: F401,F403
from b8lib import borrow, borrow6, borrow7, borrow8, O, O4, FONT, ROSTER, SKINS, KD, BIPEDS
from pb9 import save, SITE9                # pictures go to the 9th site (not site 8)

HERE = os.path.dirname(os.path.abspath(__file__))

def borrow9(fn, names, **extra):
    """return {name: function} copied from an older script (which is not run), with that script's simple
    top-level constants; the functions see every b8lib name (O, O4, A, biped, shoe, ...) plus extra"""
    g = dict(vars(_B8)); g.update(extra)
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

# ---------------- roster people for this site (new outfits, not the books' looks) ----------------
ROSTER.update({
    "anna": (KD.P(style="braids", hair="#7a3e1c", bow="#3fbf7f", shirt="#2fb5c9"), SKINS["light"], dict(shirt="#2fb5c9", pants="#ffb627", shoes="#7c4dff")),
    "annamom": (KD.P(style="long", hair="#5a2f1b", shirt="#ff9f1c", neck="collar"), SKINS["light"], dict(shirt="#ff9f1c", pants="#3d4b5c", shoes="#5a3a24")),
    "pablo": (KD.P(style="messy", hair="#3b2414", shirt="#ffb627"), SKINS["tan"], dict(shirt="#ffb627", pants="#3f6fb5", shoes="#ef4b3c")),
    "nico": (KD.P(style="short", hair="#2b2118", shirt="#3fbf7f", neck="collar"), SKINS["tan"], dict(shirt="#3fbf7f", pants="#6b7a8f", shoes="#2b2b2b")),
    "mama": (KD.P(style="bun", hair="#3b2414", shirt="#ff5fa2"), SKINS["tan"], dict(shirt="#ff5fa2", pants="#3f6fb5", shoes="#7c4dff")),
    "papa": (KD.P(style="short", hair="#2b2118", shirt="#2f9be1", beard=True), SKINS["tan"], dict(shirt="#2f9be1", pants="#3d4b5c", shoes="#5a3a24")),
    "lola": (KD.P(style="braids", hair="#2b2118", bow="#ff5fa2", shirt="#ffd23f"), SKINS["dark"], dict(shirt="#ffd23f", pants="#3f6fb5", shoes="#ef4b3c")),
    "lolamom": (KD.P(style="bun", hair="#2b2118", shirt="#3fbf7f"), SKINS["dark"], dict(shirt="#3fbf7f", pants="#8a5626", shoes="#2b2b2b")),
    "finn": (KD.P(style="short", hair="#c0601e", shirt="#2f9be1"), SKINS["light"], dict(shirt="#2f9be1", pants="#3d4b5c", shoes="#ffd23f")),
})

def badge(x, y, n, c="#ffd23f", r=40):
    """a round number badge for the counting pages"""
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {O}/>'
            f'<text x="{x}" y="{y + r * .38:.0f}" text-anchor="middle" {FONT} font-size="{r * 1.15:.0f}" fill="{K}">{n}</text>')

def think(x, y, w, h, inner, head):
    """a thought cloud whose dot tail points at the thinker's head (head = (x, y) of the head top); never the 0,0 default"""
    assert head and head != (0, 0), "think(): give the thinker's head position"
    return thought(x, y, w, h, inner, head)

ROSTER.update({
    # Carlos's First Thanksgiving: Carlos = roster sam, Selena = roster mia, Mama = roster mom (as on the 6th and 8th sites)
    "abuela": (KD.P(style="bun", hair="#9a9a9a", shirt="#7c4dff", neck="collar"), SKINS["tan"], dict(shirt="#7c4dff", pants="#3d4b5c", shoes="#5a3a24")),
    "mateo": (KD.P(style="short", hair="#2b2118", shirt="#3fbf7f"), SKINS["tan"], dict(shirt="#3fbf7f", pants="#3f6fb5", shoes="#ffffff")),
    "otero": (KD.P(style="bald", hair="#c9c9c9", shirt="#2f6fd0", beard=True), SKINS["tan"], dict(shirt="#2f6fd0", pants="#6b5a8a", shoes="#3d2a1a")),
    "aliso": (KD.P(style="long", hair="#2b2118", shirt="#2e8b57"), SKINS["light"], dict(shirt="#2e8b57", pants="#6b4a3a", shoes="#5a3a24")),
    "nolan": (KD.P(style="long", hair="#e8b04a", shirt="#c0392b"), SKINS["light"], dict(shirt="#c0392b", pants="#3d4b5c", shoes="#2b2b2b")),
    # Friends Around the World (new outfits, not the book's)
    "changyong": (KD.P(style="short", hair="#1e1a16", shirt="#2f9be1"), SKINS["light"], dict(shirt="#2f9be1", pants="#3d4b5c", shoes="#ffd23f")),
    "jessica": (KD.P(style="long", hair="#2b2118", bow="#ffd23f", shirt="#ff8a1f"), SKINS["tan"], dict(shirt="#ff8a1f", pants="#3f6fb5", shoes="#ef4b3c")),
    "natasha": (KD.P(style="braids", hair="#e8c15a", bow="#7c4dff", shirt="#3fbf7f"), SKINS["light"], dict(shirt="#3fbf7f", pants="#ffffff", shoes="#7c4dff")),
    "manka": (KD.P(style="short", hair="#1e1a16", shirt="#7c4dff"), SKINS["dark"], dict(shirt="#7c4dff", pants="#ff8a1f", shoes="#5a3a24")),
    "kipanik": (KD.P(style="short", hair="#1e1a16", shirt="#ef4b3c"), SKINS["tan"], dict(shirt="#ef4b3c", pants="#5a3a24", shoes="#3d2a1a")),
})

"""Shared helpers for "Picture books 10th" (RAZ level I): everything from b9lib (imported, never copied or
edited), with pictures saved into the 10th site (pb10.save).
borrow10() copies drawing functions out of older book scripts (which are not run), like borrow9, but the
borrowed functions see every b9lib name too (think, badge, the 9th-site roster, ...) - plus anything given as extra."""
import ast, os
import b9lib as _B9
from b9lib import *                          # noqa: F401,F403  (person, ROSTER, borrow9, think, badge, ...)
from pb10 import save, SITE10                # pictures go to the 10th site (not 9th)

HERE = os.path.dirname(os.path.abspath(__file__))

def borrow10(fn, names, **extra):
    """return {name: function} copied from an older script (which is not run), with that script's simple
    top-level constants and its _helpers; the functions see every b9lib name plus extra"""
    g = dict(vars(_B9)); g.update(extra)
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
    assert not missing, f"borrow10: {missing} not found in {fn}"
    return {n: g[n] for n in names}

# ---------------- the monster friends (Bonk, Lurk, Jupe, Snag, Uzzle) ----------------
# MON and mon() come unchanged from make9b_wheels.py (b6lib bipeds: feet 0,0; head centre (0,-280), radius 70;
# eyes at (+-26,-292); hands down (+-80,-100), out (+-150,-210), up (+-100,-360), in front (+-34,-160)).
_W = borrow10("make9b_wheels.py", ["mon", "MON", "helmet"], MON=borrow10("make6_snag.py", ["MON"])["MON"])
MON, mon, mhelmet = _W["MON"], _W["mon"], _W["helmet"]
DOWN, OUT, UP, FRONT = ((-80, -100), (80, -100)), ((-150, -210), (150, -210)), ((-100, -360), (100, -360)), ((-34, -160), (34, -160))

def goggles(c="#2f9be1"):
    """swim goggles over a monster's eyes (head coordinates, like mon(helmet=...))"""
    return (f'<path d="M-70 -14 H70" stroke="{c}" stroke-width="8"/>'
            + "".join(f'<circle cx="{sx * 26}" cy="-12" r="21" fill="#cfeaff" fill-opacity=".55" stroke="{c}" stroke-width="8"/>' for sx in (-1, 1)))

def trunks(c="#2f9be1", c2="#ffd23f", dots=True):
    """swim trunks or a swimsuit bottom on a monster's lower body (body coordinates, like mon(over=...))"""
    d = "".join(f'<circle cx="{dx}" cy="{dy}" r="7" fill="{c2}"/>' for dx, dy in ((-44, -66), (0, -46), (40, -70), (-14, -84), (56, -40))) if dots else ""
    return f'<path d="M-81 -104 Q0 -90 81 -104 Q78 -46 46 -26 Q0 -12 -46 -26 Q-78 -46 -81 -104 Z" fill="{c}" {O}/>{d}'

def swimtop(c="#ffd23f", heart="#ef4b3c"):
    """a girl monster's swimsuit (body coordinates)"""
    hs = "".join(f'<path d="M{hx} {hy} c-6 -8 -16 0 -8 8 l8 8 l8 -8 c8 -8 -2 -16 -8 -8 Z" fill="{heart}"/>' for hx, hy in ((-34, -170), (20, -150), (-20, -110), (36, -100), (0, -60)))
    return (f'<path d="M-60 -200 L-40 -228 L-20 -200 Q0 -190 20 -200 L40 -228 L60 -200 Q84 -120 70 -60 Q0 -10 -70 -60 Q-84 -120 -60 -200 Z" fill="{c}" {O}/>{hs}')

def cast(side=1):
    """a white leg cast on one foot (body coordinates); side 1 = the monster's left foot on the picture's right"""
    x = 40 * side
    return (f'<rect x="{x - 40}" y="-60" width="80" height="62" rx="24" fill="#ffffff" {O}/>'
            f'<path d="M{x - 30} -44 H{x + 30} M{x - 32} -26 H{x + 32}" stroke="#c9ced6" stroke-width="4"/>')

def handbell(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-7" y="-70" width="14" height="36" rx="6" fill="#a0683a" {O4}/>'
            f'<path d="M-30 0 Q-32 -38 0 -40 Q32 -38 30 0 Z" fill="#ffd23f" {O}/><rect x="-36" y="-6" width="72" height="12" rx="6" fill="#f2b52a" {O4}/><circle cx="0" cy="12" r="8" fill="#c9a24a" {O4}/></g>')

def ringlines(x, y, s=1):
    """little ring lines next to a bell (twinkle)"""
    return part("twinkle", f'<path transform="translate({x} {y}) scale({s})" d="M-50 -20 l-18 -12 M-54 6 h-22 M50 -20 l18 -12 M54 6 h22" stroke="{K}" stroke-width="6" stroke-linecap="round"/>')

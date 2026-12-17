"""Families — new pictures for Picture books 10th part 1 (a photo book: every picture is a new drawing).
The family is a made-up roster family (our own looks, not the photos'): "me", mother and father, both sets of
grandparents, great-grandparents, aunts, uncles, cousins, a sister and her husband with a baby nephew and niece,
a stepfather and stepmother, stepbrothers, stepsisters, half brothers and half sisters.  Family-tree pages put
each person's head and shoulders in a framed portrait with a label, joined by dotted lines like the book's charts.
New: portrait frames, dotted family-tree lines, a photo wall, a big family-tree chart on a tree.
Moving parts: eyes blink, hearts bob, the tree's leaves drift.  No sun in this book."""
from b10lib import *

L, T, D, B = SKINS["light"], SKINS["tan"], SKINS["dark"], SKINS["brown"]
def _p(style, hair, shirt, skin, extra=None):
    extra = dict(extra or {})
    if style == "braids": extra.setdefault("bow", "#ff5fa2")
    return (KD.P(style=style, hair=hair, shirt=shirt, **extra), skin, dict(shirt=shirt, pants="#3d4b5c", shoes="#2b2b2b"))
FAM = {
    "me": _p("short", "#8a4a1c", "#3fae49", L), "fa": _p("short", "#2b2118", "#7cc7ff", L), "mo": _p("long", "#3b2414", "#ef6f9c", L),
    "pgf": _p("bald", "#d9d9d9", "#c9a27a", L, dict(moustache=True)), "pgm": _p("bun", "#d9d9d9", "#2f6fd0", L),
    "mgf": _p("short", "#bfbfbf", "#5a6a7a", L), "mgm": _p("bun", "#b9b9b9", "#9a86c8", L),
    "gg1": _p("bald", "#eeeeee", "#8a7a6a", L), "gg2": _p("bun", "#eeeeee", "#b07a9a", L), "gg3": _p("bald", "#eeeeee", "#6a7a6a", L), "gg4": _p("bun", "#eeeeee", "#c9a0a0", L),
    "unc": _p("short", "#2b2118", "#ffc14a", B), "aun": _p("long", "#2b2118", "#3fbf7f", T), "aun2": _p("long", "#e8c070", "#7cc7ff", L), "unc2": _p("short", "#3b2414", "#ff8a6b", L),
    "cz1": _p("short", "#3b2414", "#ffd23f", B), "cz2": _p("braids", "#2b2118", "#ff5fa2", B), "sis": _p("long", "#5a2f1b", "#7c4dff", L), "bil": _p("short", "#c09060", "#2f9be1", L),
    "nep": _p("bald", "#e8c070", "#7cc7ff", L), "nie": _p("bald", "#e8c070", "#ffb3cf", L),
    "sfa": _p("short", "#5a3a1c", "#9aa3ad", T), "smo": _p("long", "#f2d060", "#ffb3cf", L),
    "sb": _p("short", "#2b2118", "#ef4b3c", T), "ss1": _p("long", "#2b2118", "#ffd23f", T), "ss2": _p("braids", "#2b2118", "#3fbf7f", T),
    "hb": _p("short", "#e8c070", "#2f9be1", L), "hs": _p("braids", "#3b2414", "#ff8fb1", T), "bro": _p("short", "#e8c070", "#7cc7ff", L),
}
ROSTER.update(FAM)
BG = "#fff6e8"

def portrait(who, x, y, label="", w=110, hi=False):
    """a framed head-and-shoulders portrait centred at (x, y) with a label under it; hi = a gold frame"""
    cid = f"pt{who}{x}{y}"
    fr = "#ffb627" if hi else "#ffffff"
    lab = (f'<rect x="{x - w / 2 - 14}" y="{y + w / 2 + 6}" width="{w + 28}" height="26" rx="8" fill="#ffffff" {O4}/>' + text(x, y + w / 2 + 25, label, 16)) if label else ""
    return (f'<rect x="{x - w / 2 - 8}" y="{y - w / 2 - 8}" width="{w + 16}" height="{w + 16}" rx="10" fill="{fr}" {O}/>'
            f'<clipPath id="{cid}"><rect x="{x - w / 2}" y="{y - w / 2}" width="{w}" height="{w}" rx="4"/></clipPath>'
            f'<g clip-path="url(#{cid})"><rect x="{x - w / 2}" y="{y - w / 2}" width="{w}" height="{w}" fill="#dff3ff"/>{bust(who, x, y - w * .02, w / 320, "happy")}</g>' + lab)

def dots(*pts):
    return "".join(f'<path d="M{a[0]} {a[1]} L{b[0]} {b[1]}" stroke="{K}" stroke-width="5" stroke-dasharray="4 9" stroke-linecap="round"/>' for a, b in zip(pts, pts[1:]))

def page(*parts_):
    return svg(BG, f'<rect width="600" height="600" fill="{BG}"/>' + "".join(parts_))

def couple(a, b, x, y, la="", lb="", gap=150, w=110, hia=False, hib=False):
    """two portraits side by side joined by a dotted line; returns (svg, (mid x, y))"""
    return dots((x - gap / 2, y), (x + gap / 2, y)) + portrait(a, x - gap / 2, y, la, w, hia) + portrait(b, x + gap / 2, y, lb, w, hib), (x, y)

def down(top, bottoms, y_mid):
    """dotted lines from a couple's midpoint down to children at bottoms [(x, y_top)]"""
    tx, ty = top
    g = dots((tx, ty), (tx, y_mid))
    xs = [b[0] for b in bottoms]
    if len(xs) > 1 or xs[0] != tx: g += dots((min(xs + [tx]), y_mid), (max(xs + [tx]), y_mid))
    return g + "".join(dots((bx, y_mid), (bx, by)) for bx, by in bottoms)

P = {}
# cover: a crowd of relatives around "me"
crowd = [("pgf", 120, 160), ("pgm", 250, 120), ("mgf", 380, 130), ("mgm", 500, 170), ("fa", 90, 330), ("unc", 520, 330), ("aun", 200, 280), ("mo", 410, 290), ("sis", 130, 470), ("cz1", 480, 480)]
P["cover"] = page("".join(bust(w, x, y, .42, "happy") for w, x, y in crowd) + bust("me", 300, 430, .62, "excited"))

# p3 Your family members are your relatives: grandparents, parents, brothers, sisters, aunts, uncles, and cousins.
P["p3"] = page("".join(bust(w, x, y, .38, "happy") for w, x, y in crowd[:4]) + "".join(bust(w, x, y, .44, "smile") for w, x, y in crowd[4:8]) + bust("me", 300, 440, .6, "happy") + heart(300, 70, .7))

def grandtree(hi_gf=False, hi_gm=False):
    a, ma = couple("pgf", "pgm", 150, 110, "grandfather", "grandmother", 150, 100, hi_gf, hi_gm)
    b, mb = couple("mgf", "mgm", 450, 110, "grandfather", "grandmother", 150, 100, hi_gf, hi_gm)
    c, mc = couple("fa", "mo", 300, 310, "father", "mother", 300, 100)
    return (a + b + down(ma, [(150, 250)], 210) + down(mb, [(450, 250)], 210) + c + down(mc, [(300, 450)], 400) + portrait("me", 300, 500, "me", 100))

# p4 The parents of your mother and father are your grandparents ... paternal grandfather ... maternal grandfather.
P["p4"] = page(grandtree(hi_gf=True))
# p5 You have two grandmothers ... paternal grandmother ... maternal grandmother.
P["p5"] = page(grandtree(hi_gm=True))

# p6 Sometimes people's grandparents die before they get to know them.
P["p6"] = page(f'<rect y="440" width="600" height="170" fill="#d9a066" {O}/>' + portrait("gg1", 140, 130, "", 120) + portrait("gg2", 300, 110, "", 120) + portrait("gg3", 460, 130, "", 120)
    + person("me", 300, 610, .6, "smile"))

# p7 Many people do not get to know their great-grandparents: the parents of your grandparents.
gg = "".join(portrait(w, x, 80, "", 80) for w, x in (("gg1", 75), ("gg2", 225), ("gg3", 375), ("gg4", 525)))
P["p7"] = page(gg + dots((75, 80), (225, 80)) + dots((375, 80), (525, 80)) + text(300, 160, "great-grandparents", 22)
    + down((150, 80), [(150, 250)], 200) + down((450, 80), [(450, 250)], 200)
    + couple("pgf", "pgm", 300, 300, "", "", 300, 90)[0] + text(300, 250, "grandparents", 22) + down((300, 300), [(300, 470)], 420) + portrait("fa", 300, 520, "father", 90))

def sibtree(hi):
    """grandparents over father-and-mother and the uncle-and-aunt couple"""
    a, ma = couple("mgf", "mgm", 300, 90, "grandfather", "grandmother", 200, 100)
    b, mb = couple("fa", "mo", 160, 330, "father", "mother", 140, 100)
    c, mc = couple("unc", "aun", 440, 330, "uncle", "aunt", 140, 100, hi, hi)
    return a + down(ma, [(230, 270), (370, 270)], 200) + b + c + down(mb, [(160, 470)], 430) + portrait("me", 160, 520, "me", 80)

# p8 If your mother or father have brothers, they are your uncles. If your uncle is married, his wife is your aunt.
P["p8"] = page(sibtree(True))
# p9 If your mother or father have sisters, they are your aunts. If your aunt is married, her husband is your uncle.
a9, m9 = couple("aun2", "unc2", 300, 220, "aunt", "uncle", 220, 130, True, True)
P["p9"] = page(a9 + text(300, 100, "mother's sister and her husband", 22) + portrait("mo", 140, 470, "mother", 100) + portrait("me", 300, 480, "me", 90) + dots((190, 470), (250, 470)))

# p10 If your aunts and uncles have children, these children are your cousins. If an older brother or sister has children, you are an aunt or uncle.
a10, m10 = couple("unc", "aun", 300, 100, "uncle", "aunt", 200, 100)
P["p10"] = page(a10 + down(m10, [(180, 270), (420, 270)], 210) + portrait("cz1", 180, 330, "cousin", 100, True) + portrait("cz2", 420, 330, "cousin", 100, True) + portrait("me", 300, 510, "me", 90))

# p11 Your brother's or sister's children who are boys are your nephews; girls are your nieces.
a11, m11 = couple("sis", "bil", 300, 110, "sister", "brother-in-law", 220, 110)
P["p11"] = page(a11 + down(m11, [(170, 300), (430, 300)], 240) + portrait("nep", 170, 370, "nephew", 110, True) + portrait("nie", 430, 370, "niece", 110, True))

# p12 Sometimes parents get married more than once: stepfather, stepmother.
a12, m12 = couple("mo", "sfa", 220, 140, "mother", "stepfather", 200, 100, False, True)
b12, n12 = couple("fa", "smo", 440, 380, "father", "stepmother", 200, 100, False, True)
P["p12"] = page(a12 + b12 + portrait("me", 120, 450, "me", 100) + dots((120, 390), (120, 140)))

# p13 If your stepmother or stepfather have children from a previous marriage: stepbrothers or stepsisters.
P["p13"] = page(portrait("sfa", 300, 100, "stepfather", 110) + down((300, 200), [(130, 330), (300, 330), (470, 330)], 270)
    + portrait("ss1", 130, 390, "stepsister", 100, True) + portrait("sb", 300, 390, "stepbrother", 100, True) + portrait("ss2", 470, 390, "stepsister", 100, True))

# p14 If your father and stepmother have children, they are your half brothers or half sisters.
a14, m14 = couple("fa", "smo", 300, 110, "father", "stepmother", 220, 110)
P["p14"] = page(a14 + down(m14, [(300, 300)], 240) + portrait("hb", 300, 370, "half brother", 110, True) + portrait("me", 110, 380, "me", 90))

# p15 The children of your mother and stepfather are also your half brothers or half sisters.
a15, m15 = couple("mo", "sfa", 300, 110, "mother", "stepfather", 220, 110)
P["p15"] = page(a15 + down(m15, [(190, 300), (410, 300)], 240) + portrait("hs", 190, 370, "half sister", 100, True) + portrait("bro", 410, 370, "half brother", 100, True))

# p16 Many people study the history of their family, on a diagram called a family tree.
boxes = [(140, 300), (300, 200), (300, 400), (460, 140), (460, 260), (460, 340), (460, 460)]
P["p16"] = page(f'<rect x="270" y="420" width="60" height="180" fill="#8a5a34" {O}/>' + part("drift", blob([(300, 280, 200), (150, 260, 120), (450, 260, 120), (300, 120, 120)], "#7ccf6a"))
    + dots((140, 300), (300, 200)) + dots((140, 300), (300, 400)) + dots((300, 200), (460, 140)) + dots((300, 200), (460, 260)) + dots((300, 400), (460, 340)) + dots((300, 400), (460, 460))
    + "".join(f'<rect x="{bx - 60}" y="{by - 20}" width="120" height="40" rx="8" fill="#ffffff" {O}/>' for bx, by in boxes) + text(140, 307, "me", 20))

save("families", P)

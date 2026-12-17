"""Taste This — new pictures for Picture books 7th.
A girl (roster zoe, in a striped yellow top) tastes her way through the book: four taste badges (salty
crystals, a bitter leaf, a sour lemon slice, a sweet candy), a table of mystery foods with question marks,
pretzels and a salt shaker, a bowl of spinach (she frowns), a lemon (she puckers), honey drizzled on toast,
red and green apples, and a thought cloud of her favourite foods.  Borrowed: lemon and halflemon
(make6_lemonade.py).
Moving parts: eyes blink, salt sprinkles and honey drips drift, question marks bob, badges twinkle."""
from b7lib import *

_l = borrow7("make6_lemonade.py", ["lemon", "halflemon"])
lemon, halflemon = _l["lemon"], _l["halflemon"]

STRIPES = "".join(f'<path d="M-66 {yy} H66" stroke="#ff8a1f" stroke-width="10"/>' for yy in (-360, -320, -280))
TONGUE = f'<path d="M-20 34 Q0 76 20 34 Z" fill="#ff6b8a" {O4}/>'

def girl(x, y, s=.6, expr="happy", wave=False, over="", tongue=False):
    return person("zoe", x, y, s, expr, wave=wave, hat=TONGUE if tongue else "", over=STRIPES + over, colors=dict(shirt="#ffd23f", pants="#2f9be1", shoes="#ff5fa2"))

def kitchen(wall="#e9f7ef", counter=True):
    g = f'<rect width="600" height="600" fill="{wall}"/>' + "".join(f'<rect x="{x}" y="0" width="40" height="600" fill="#ffffff" opacity=".35"/>' for x in range(0, 600, 80))
    if counter:
        g += f'<rect y="470" width="600" height="130" fill="#d9a86a"/><rect y="450" width="600" height="28" fill="#fff" {O}/>'
    return g

def pretzel(x, y, s=1):
    d = "M0 30 Q-60 30 -50 -10 Q-40 -50 0 -10 Q40 -50 50 -10 Q60 30 0 30 M-20 30 L20 -12 M20 30 L-20 -12"
    salt = "".join(f'<rect x="{dx}" y="{dy}" width="7" height="7" fill="#fff" stroke="{K}" stroke-width="1.5"/>' for dx, dy in ((-40, -16), (30, -20), (-10, 22), (36, 14), (-46, 10)))
    return f'<g transform="translate({x} {y}) scale({s})"><path d="{d}" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#b86a2a" stroke-width="14" stroke-linecap="round"/>{salt}</g>'

def shaker(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 L-24 -90 H24 L30 0 Z" fill="#f2f4f7" {O}/><path d="M-26 -90 Q0 -130 26 -90 Z" fill="#9aa3ad" {O4}/>'
            + "".join(f'<circle cx="{dx}" cy="-106" r="3" fill="{K}"/>' for dx in (-8, 0, 8)) + text(0, -30, "S", 34, "#3d4b5c") + '</g>'
            + part("drift", "".join(f'<rect x="{x + dx * s:.0f}" y="{y + dy * s:.0f}" width="6" height="6" fill="#fff" stroke="{K}" stroke-width="1.5"/>' for dx, dy in ((-20, -150), (6, -170), (24, -140), (-6, -190)))))

def leaf(x, y, s=1, rot=0, c="#2f8f3a"):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 Q-40 -50 0 -100 Q40 -50 0 0 Z" fill="{c}" {O4}/><path d="M0 -4 V-90" stroke="#9fdd7a" stroke-width="4"/></g>'

def spinachbowl(x, y, s=1):
    leaves = "".join(leaf(dx, -40 + abs(dx) * .2, .55, dx * .6) for dx in (-70, -40, -10, 20, 50, 80))
    return f'<g transform="translate({x} {y}) scale({s})">{leaves}<path d="M-120 -40 Q-110 50 0 56 Q110 50 120 -40 Z" fill="#7cc7ff" {O}/></g>'

def candy(x, y, s=1, c="#ff5fa2"):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 L-54 -18 V18 Z M30 0 L54 -18 V18 Z" fill="{c}" {O4}/><circle r="26" fill="{c}" {O4}/><path d="M-14 -14 Q0 0 14 14" stroke="#fff" stroke-width="6"/></g>'

def crystals(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<rect x="{dx}" y="{dy}" width="22" height="22" fill="#fff" {O4} transform="rotate(15 {dx} {dy})"/>' for dx, dy in ((-30, -10), (4, -24), (10, 6), (-14, 16))) + '</g>'

def badge(x, y, inner, label, c):
    return part("twinkle", f'<circle cx="{x}" cy="{y}" r="58" fill="{c}" {O}/>') + inner + text(x, y + 92, label, 26, K)

def toast(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 40 V-30 Q-80 -80 -30 -80 Q0 -96 30 -80 Q80 -80 70 -30 V40 Z" fill="#e8b468" {O}/><path d="M-56 30 V-28 Q-62 -66 -26 -66 Q0 -78 26 -66 Q62 -66 56 -28 V30 Z" fill="#fff0c8"/></g>'

def applefruit(x, y, s=1, c="#e53935"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -40 Q-50 -60 -50 -6 Q-46 46 0 40 Q46 46 50 -6 Q50 -60 0 -40 Z" fill="{c}" {O4}/>'
            f'<path d="M0 -40 q-2 -18 6 -26" fill="none" stroke="{K}" stroke-width="5"/>' + leaf(8, -54, .3, 60, "#3fae49") + '</g>')

def honeyjar(x, y, s=1):
    """a round honey jar with a cloth lid and a little bee on the label, bottom at y"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 -110 Q-90 -50 -70 0 H70 Q90 -50 70 -110 Z" fill="#ffb627" {O}/>'
            f'<path d="M-66 -110 q22 26 44 0 q22 26 44 0 q22 26 44 0" fill="#ffd23f" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-64 -120 L-80 -150 H80 L64 -120 Z" fill="#ef4b3c" {O4}/><path d="M-70 -122 H70" stroke="{K}" stroke-width="6"/>'
            f'<circle cx="0" cy="-50" r="30" fill="#fff8d6" {O4}/><ellipse cx="0" cy="-48" rx="14" ry="10" fill="#ffd23f" {O4}/><path d="M-4 -58 v20 M4 -58 v20" stroke="{K}" stroke-width="3"/>'
            f'<ellipse cx="-6" cy="-64" rx="8" ry="6" fill="#fff" stroke="{K}" stroke-width="2"/><ellipse cx="6" cy="-64" rx="8" ry="6" fill="#fff" stroke="{K}" stroke-width="2"/></g>')

def question(x, y, size=50, c="#7c4dff"):
    return part("bob", text(x, y, "?", size, c))

P = {}
# cover: a plate of tasting foods: a pretzel, a lemon, honey toast, an apple, spinach
P["cover"] = svg("#e9f7ef", kitchen(counter=False) + cut_below(girl(300, 640, .62, "excited", wave=True), 470, "g0") + f'<rect y="470" width="600" height="130" fill="#d9a86a"/><rect y="450" width="600" height="28" fill="#fff" {O}/>'
    + f'<ellipse cx="300" cy="510" rx="250" ry="60" fill="#fff" {O}/>' + pretzel(170, 500, .7) + lemon(300, 525, 1.1, -12) + applefruit(430, 500, .8) + leaf(230, 545, .45, -70) + leaf(380, 550, .45, 70))

# p3 introduction: we use our tongue to taste; four taste badges
P["p3"] = svg("#fff4e0", f'<rect width="600" height="600" fill="#fff4e0"/>' + cut_below(bust("zoe", 300, 470, .9, "excited", hat=TONGUE), 600, "z3")
    + badge(90, 90, crystals(90, 92, 1.1), "salty", "#cfeaff") + badge(230, 70, leaf(230, 128, .7), "bitter", "#d8f2c8")
    + badge(370, 70, halflemon(370, 70, 1.2), "sour", "#fff6b0") + badge(510, 90, candy(510, 90, .9), "sweet", "#ffd6e6"))

# p4 can you guess how these foods can taste?  mystery foods with question marks
P["p4"] = svg("#e9f7ef", kitchen() + pretzel(110, 400, .6) + leaf(230, 440, .6, -20) + leaf(250, 440, .6, 20) + lemon(360, 410, 1, 10) + applefruit(490, 400, .8, "#7fd06a")
    + question(110, 300) + question(240, 290) + question(360, 300) + question(490, 290))

# p5 salty taste: pretzels and a salt shaker
P["p5"] = svg("#fff4e0", kitchen("#fff4e0") + f'<ellipse cx="230" cy="420" rx="170" ry="40" fill="#fff" {O}/>' + pretzel(170, 400, .9) + pretzel(290, 400, .9) + shaker(470, 440, 1.2))

# p6 bitter taste: spinach; she does not like it
P["p6"] = svg("#e9f7ef", kitchen() + spinachbowl(180, 420, 1.1) + girl(450, 600, .58, "sad", over=f'<path d="M92 -226 L40 -170" stroke="#9aa3ad" stroke-width="10" stroke-linecap="round"/>' + leaf(40, -166, .35, 220))
    + text(300, 120, "bitter!", 42, "#2f8f3a"))

# p7 sour taste: a lemon; she puckers
P["p7"] = svg("#fffbe0", kitchen("#fffbe0") + lemon(150, 420, 1.6, -10) + halflemon(280, 420, 1.3) + girl(470, 600, .58, "scared", over=halflemon(92, -226, .7))
    + part("twinkle", text(300, 130, "sour!", 44, "#e0a800")))

# p8 sweet taste: honey drizzled on toast
P["p8"] = svg("#fff4e0", kitchen("#fff4e0") + honeyjar(150, 460, 1.2) + toast(390, 400, 1.2)
    + f'<path d="M300 240 L380 330" stroke="#a0683a" stroke-width="12" stroke-linecap="round"/><ellipse cx="384" cy="336" rx="20" ry="14" fill="#a0683a" {O4}/>'
    + part("drift", f'<path d="M384 350 Q386 380 380 392 Q376 380 384 350 Z" fill="#ffb627" stroke="{K}" stroke-width="3"/>') + f'<path d="M330 380 Q390 410 450 370" fill="none" stroke="#ffb627" stroke-width="12" stroke-linecap="round"/>'
    + text(470, 130, "sweet!", 42, "#ff5fa2"))

# p9 apples can taste sweet or sour: a red one and a green one; which does she like?
P["p9"] = svg("#e9f7ef", kitchen() + applefruit(130, 410, 1.2, "#e53935") + applefruit(470, 410, 1.2, "#7fd06a") + text(130, 300, "sweet", 34, "#e53935") + text(470, 300, "sour", 34, "#3f8f3a")
    + cut_below(bust("zoe", 300, 300, .7, "lookup"), 450, "z9") + question(300, 120, 60))

# p10 conclusion: how do your favourite foods taste?  a thought cloud of favourites
P["p10"] = svg("#fff4e0", f'<rect width="600" height="600" fill="#fff4e0"/><rect y="500" width="600" height="100" fill="#d9a86a"/><path d="M0 500 H600" stroke="{K}" stroke-width="6"/>'
    + thought(300, 160, 380, 200, pretzel(200, 160, .6) + applefruit(300, 150, .7) + candy(400, 160, .8) + lemon(250, 220, .7) + leaf(360, 250, .45, 70), (330, 350))
    + girl(300, 600, .4, "smile"))

save("taste-this", P)

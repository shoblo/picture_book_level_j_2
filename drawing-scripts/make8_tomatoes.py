"""Grow Tomatoes in Six Steps — new pictures for Picture books 8th.
Roster Mia, in a green gardening apron and a sun hat, grows tomatoes: a tomato sandwich, a pot of soil, a pencil
hole and two seeds, a watering can, a seedling on a sunny windowsill, digging it into the garden, watering and
patting the soil, tying the plant to a stake, picking red tomatoes into a basket, and a big bowl of tomato salad.
A big step number sits in a corner of each step page.  Moving parts: eyes blink, water drops and seeds drift,
leaves tilt, the bird bobs."""
from b8lib import *

HR, HL, UP = (92, -226), (-92, -226), (128, -478)   # UP: the raised (waving) hand
APRON = f'<path d="M-56 -330 H56 L66 -150 H-66 Z" fill="#3fae49" {O4}/><rect x="-30" y="-260" width="60" height="40" rx="6" fill="#2f8f3a" {O4}/>'

def mia(x, y, s=.55, expr="happy", over="", wave=False, hat=True):
    return person("mia", x, y, s, expr=expr, over=APRON + over, wave=wave, hat=strawhat("#f2c46a", "#ff5fa2") if hat else "")

def pot(x, y, s=1, soil=True, inner=""):
    return (f'<g transform="translate({x} {y}) scale({s})">{inner}<path d="M-70 -110 H70 L54 0 H-54 Z" fill="#d9774a" {O}/><rect x="-80" y="-130" width="160" height="30" rx="8" fill="#e8895a" {O}/>'
            + (f'<ellipse cx="0" cy="-128" rx="70" ry="10" fill="#6e4a2a"/>' if soil else "") + '</g>')

def tomato(x, y, r=26, c="#ef3b2c"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {O4}/><path d="M{x - 12} {y - r + 4} l12 6 l12 -6 l-12 -10 Z" fill="#3f9a3a" stroke="{K}" stroke-width="3"/><ellipse cx="{x - r * .4:.0f}" cy="{y - r * .3:.0f}" rx="{r * .2:.0f}" ry="{r * .12:.0f}" fill="#fff" opacity=".6"/>'

def seedling(x, y, h=70, leaves=2, s=1):
    g = f'<path d="M{x} {y} V{y - h}" stroke="{K}" stroke-width="{11 * s:.0f}" stroke-linecap="round"/><path d="M{x} {y} V{y - h}" stroke="#5bbf4a" stroke-width="{6 * s:.0f}" stroke-linecap="round"/>'
    for k in range(leaves):
        ly = y - h + 10 + k * 26
        side = -1 if k % 2 == 0 else 1
        g += f'<path d="M{x} {ly} q{side * 30 * s:.0f} -26 {side * 56 * s:.0f} -6 q{-side * 30 * s:.0f} 18 {-side * 56 * s:.0f} 6 Z" fill="#5bbf4a" {O4}/>'
    return part("tilt", g, f"{x / 6:.0f}% {y / 6:.0f}%")

def can(hx, hy, pour=True):
    g = (f'<g transform="translate({hx} {hy}) rotate({30 if pour else 0})"><rect x="-10" y="-40" width="110" height="80" rx="16" fill="#2f9be1" {O}/>'
         f'<path d="M100 -20 L170 -60" stroke="{K}" stroke-width="18" stroke-linecap="round"/><path d="M100 -20 L170 -60" stroke="#2f9be1" stroke-width="10" stroke-linecap="round"/>'
         f'<path d="M0 -40 Q40 -90 80 -40" fill="none" stroke="{K}" stroke-width="10"/></g>')
    return g

def drops(x, y):
    return part("drift", "".join(f'<path d="M{x + dx} {y + dy} q-8 14 0 18 q8 -4 0 -18 Z" fill="#5aa9e6" stroke="{K}" stroke-width="2.5"/>' for dx, dy in ((0, 0), (16, 24), (-12, 30), (6, 52))))

def stepno(n, c="#ff5fa2"):
    return f'<circle cx="530" cy="70" r="48" fill="{c}" {O}/>' + text(530, 92, str(n), 62, "#fff")

def kitchen(wall="#fff4dc"):
    return f'<rect width="600" height="600" fill="{wall}"/><rect y="430" width="600" height="170" fill="#7cc7ff"/><path d="M0 430 H600" stroke="{K}" stroke-width="6"/>'

def garden(sky="#d8f2ff"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + cloud(110, 80, .7)
            + f'<path d="M-10 360 Q300 330 610 360 V610 H-10 Z" fill="#8a5a32" {O}/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="6" fill="#6e4a22"/>' for x, y in ((80, 420), (200, 560), (480, 450), (540, 560), (330, 590))))

def stake(x, y, h=330):
    return f'<rect x="{x - 9}" y="{y - h}" width="18" height="{h}" fill="#c98a4b" {O4}/>'

def tomplant(x, y, h=300, fruit=True, flowers=False):
    g = seedling(x, y, h, 0, 1.6)
    for k, (dx, dy) in enumerate(((-70, -60), (60, -100), (-60, -160), (70, -200), (-40, -250))):
        if dy > -h:
            g += f'<path d="M{x} {y + dy} Q{x + dx * .5} {y + dy - 30} {x + dx} {y + dy - 10}" fill="none" stroke="#3f9a3a" stroke-width="8"/><ellipse cx="{x + dx}" cy="{y + dy - 10}" rx="34" ry="20" fill="#5bbf4a" {O4}/>'
    if flowers:
        g += "".join(f'<circle cx="{x + fx}" cy="{y + fy}" r="11" fill="#ffd23f" {O4}/>' for fx, fy in ((30, -140), (-30, -210), (20, -260)))
    if fruit:
        g += "".join(tomato(x + fx, y + fy, 22, c) for fx, fy, c in ((40, -130, "#ef3b2c"), (-36, -190, "#ef3b2c"), (34, -230, "#ff9f1c"), (-30, -90, "#8ad45a")))
    return g

def birdie_(x, y):
    return part("bob", f'<ellipse cx="{x}" cy="{y}" rx="28" ry="22" fill="#ffd23f" {O4}/><circle cx="{x + 20}" cy="{y - 18}" r="16" fill="#ffd23f" {O4}/><circle cx="{x + 24}" cy="{y - 20}" r="4" fill="{K}"/><path d="M{x + 34} {y - 16} l12 4 l-12 4 Z" fill="#ff9f1c" {O4}/>')

P = {}
# cover: Mia waters her tomato plant, red tomatoes hanging, the sun shining
P["cover"] = svg("#d8f2ff", garden() + sun(520, 90, 40) + stake(330, 560) + tomplant(330, 560, 300) + mia(140, 590, .58, over=can(*UP), wave=True) + drops(250, 340))

# p3 Tasty tomatoes: Mia makes a tomato sandwich in the kitchen
sandwich = (f'<path d="M260 400 Q300 360 340 400 Z" fill="#f2c46a" {O4}/><rect x="250" y="400" width="100" height="14" fill="#ef3b2c" {O4}/><rect x="248" y="414" width="104" height="10" fill="#5bbf4a" {O4}/>'
            f'<rect x="250" y="424" width="100" height="16" rx="6" fill="#f2c46a" {O4}/>')
P["p3"] = svg("#fff4dc", kitchen() + bust("mia", 300, 260, .7, expr="happy") + f'<rect x="-10" y="430" width="620" height="170" fill="#7cc7ff" {O}/>'
    + f'<ellipse cx="300" cy="440" rx="120" ry="20" fill="#fff" {O4}/>' + sandwich + tomato(110, 420, 34) + tomato(500, 410, 30) + f'<rect x="450" y="420" width="90" height="16" fill="#ef3b2c" {O4}/>')

# p4 Step 1: fill a pot with soil, poke a hole halfway down with a pencil, drop in two seeds, fill the hole
pencil = f'<g transform="translate(240 345) rotate(15)"><rect x="-10" y="-150" width="20" height="150" fill="#ffd23f" {O4}/><path d="M-10 0 L0 26 L10 0 Z" fill="#f2c46a" {O4}/><rect x="-10" y="-160" width="20" height="18" fill="#ff8fa3" {O4}/></g>'
hand = f'<path d="M340 -20 L282 186" stroke="{K}" stroke-width="40" stroke-linecap="round"/><path d="M340 -20 L282 186" stroke="#ff5fa2" stroke-width="28" stroke-linecap="round"/><circle cx="281" cy="192" r="20" fill="#7a4a2a" {O4}/>'
seeds = part("drift", f'<ellipse cx="420" cy="300" rx="8" ry="5" fill="#f2e2a0" {O4}/><ellipse cx="436" cy="330" rx="8" ry="5" fill="#f2e2a0" {O4}/>')
P["p4"] = svg("#f4ecff", kitchen("#f4ecff") + stepno(1) + pot(230, 470, 1) + pot(430, 470, 1) + pencil + hand + seeds
    + f'<ellipse cx="430" cy="343" rx="16" ry="6" fill="#3a2614"/>' + f'<rect x="90" y="500" width="90" height="60" rx="6" fill="#fff" {O4}/>' + tomato(135, 528, 16))

# p5 Step 2: water the seeds, but not too much
P["p5"] = svg("#fff4dc", kitchen() + stepno(2, "#2f9be1") + pot(390, 470, 1.1) + mia(170, 590, .6, over=can(*UP), wave=True) + drops(355, 330))

# p6 Step 3: keep the soil a little wet; in a week a seedling pokes out; move the pot to a warm, sunny window
window = f'<rect x="200" y="80" width="300" height="260" rx="10" fill="#bfe6ff" {O}/>' + sun(430, 160, 36) + f'<rect x="180" y="330" width="340" height="24" fill="#fff" {O}/>'
P["p6"] = svg("#fff4dc", f'<rect width="600" height="600" fill="#fff4dc"/>' + stepno(3, "#ffb627") + window + pot(300, 330, .8, inner=seedling(0, -104, 60, 2)) + bust("mia", 120, 330, .6, expr="happy")
    + f'<rect y="430" width="600" height="170" fill="#7cc7ff"/><path d="M0 430 H600" stroke="{K}" stroke-width="6"/>')

# p7 Step 4: time to transplant — dig a deep hole outside and put the seedling inside
hole = f'<ellipse cx="380" cy="470" rx="60" ry="20" fill="#3a2614" {O4}/>' + f'<path d="M440 470 q30 -30 60 0" fill="#6e4a22" {O4}/>'
trowel = f'<path d="M92 -226 L150 -180" stroke="{K}" stroke-width="12"/><path d="M150 -180 l30 10 l-8 30 Z" fill="#b8c0ca" {O4}/>'
P["p7"] = svg("#d8f2ff", garden() + stepno(4, "#3fae49") + hole + seedling(380, 450, 80, 3) + f'<ellipse cx="380" cy="452" rx="22" ry="12" fill="#6e4a22" {O4}/>' + mia(200, 590, .58, over=trowel)
    + pot(520, 590, .5, soil=True))

# p8 Step 5: water the seedling — put water in the hole, fill it with soil, pat the soil (a bird watches)
P["p8"] = svg("#d8f2ff", garden() + stepno(5, "#7c4dff") + f'<ellipse cx="300" cy="470" rx="90" ry="24" fill="#5aa9e6" {O4}/>' + seedling(300, 470, 110, 4, 1.2)
    + mia(110, 590, .58, over=can(*UP), wave=True) + drops(285, 340) + birdie_(470, 330) + tree(560, 360, .6))

# p9 Step 6: tie the plant to a stake as it grows; flowers bloom before the tomatoes grow
tie = f'<path d="M320 400 q-10 6 -20 0 M320 320 q-10 6 -20 0" fill="none" stroke="#ff5fa2" stroke-width="6"/>'
P["p9"] = svg("#d8f2ff", garden() + stepno(6, "#ef4b3c") + stake(320, 560) + tomplant(300, 560, 260, fruit=False, flowers=True) + tie + mia(470, 590, .58))

# p10 Pick the tomatoes! When is it time to taste them? When they turn red!
basket = f'<path d="M90 520 H250 L230 590 H110 Z" fill="#c98a4b" {O}/><path d="M100 520 Q170 450 240 520" fill="none" stroke="{K}" stroke-width="8"/>' + "".join(tomato(x, 516, 22) for x in (130, 170, 210))
P["p10"] = svg("#d8f2ff", garden() + stake(470, 560) + tomplant(450, 560, 320) + basket + mia(300, 590, .58, over=f'<g transform="translate(92 -226)">{tomato(0, 0, 20)}</g>'))

# p11 I like to make fresh tomato salad; how do you like to eat tomatoes?  (a soup, a taco, a pizza in bubbles)
bowl_ = f'<path d="M150 460 H450 Q440 560 300 560 Q160 560 150 460 Z" fill="#7cc7ff" {O}/>' + "".join(tomato(x, y, 22) for x, y in ((210, 450), (260, 440), (330, 446), (390, 452))) + "".join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="14" fill="#5bbf4a" {O4}/>' for x, y in ((240, 462), (300, 456), (360, 464)))
P["p11"] = svg("#fff4dc", kitchen() + bust("mia", 300, 300, .6, expr="happy") + f'<rect x="-10" y="430" width="620" height="170" fill="#7cc7ff" {O}/>' + bowl_
    + in_circle(f'<rect x="20" y="20" width="180" height="180" fill="#fff"/><path d="M60 110 H160 Q150 170 110 170 Q70 170 60 110 Z" fill="#ef4b3c" {O4}/>' + text(110, 80, "soup", 26), 100, 110, 70, "c_soup")
    + in_circle(f'<rect x="400" y="20" width="180" height="180" fill="#fff"/><path d="M440 140 Q500 50 560 140 Z" fill="#ffd23f" {O4}/>' + text(500, 80, "taco", 26), 500, 110, 70, "c_taco"))

save("grow-tomatoes-in-six-steps", P)

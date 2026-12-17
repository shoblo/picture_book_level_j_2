"""Weird Bird Beaks — new pictures for Picture books 9th part 2 (the book is photos; these are new drawings).
Every page is one big side-on cartoon bird, facing right, made by sidebird(): body, wing, tail, legs, one eye,
and the beak that makes it special.  Beaks: a bearded barbet's hairy bristles, a crossbill's crossed tips
(with a cone), a rhinoceros hornbill's horn (knocking down fruit), a sword-billed hummingbird's very long bill
(at a flower), a brown pelican's pouch with a fish, a shoebill's shoe-shaped bill, a spoonbill's spoon tip
and a toucan's huge bright bill.  The last page shows all eight small faces.
Moving parts: eyes blink, wings flap a little, the hummingbird's wings flap fast, leaves drift.  The sun never moves."""
from b9blib import *

def sidebird(x, y, s=1, body="#7c8a99", belly="#d7dde3", wing="#56606b", head=None, beak="", legs="#ff9f1c", crest="", tall=False, flap="flap"):
    """a bird standing (feet at x, y) facing right; beak is drawn in head coordinates (head centre 0, 0, radius 46)"""
    head = head or body
    lg = 120 if tall else 40
    neck = f'<path d="M20 {-lg - 90} Q50 {-lg - 140} 80 {-lg - 190}" stroke="{K}" stroke-width="44" stroke-linecap="round" fill="none"/><path d="M20 {-lg - 90} Q50 {-lg - 140} 80 {-lg - 190}" stroke="{head}" stroke-width="32" stroke-linecap="round" fill="none"/>' if tall else ""
    hx, hy = (80, -lg - 200) if tall else (60, -lg - 150)
    g = f'<path d="M-10 0 V{-lg} M20 0 V{-lg}" stroke="{legs}" stroke-width="10"/><path d="M-30 0 H10 M0 0 H40" stroke="{legs}" stroke-width="8" stroke-linecap="round"/>'
    g += f'<path d="M-90 {-lg - 60} L-170 {-lg - 30} L-160 {-lg - 70} Z" fill="{wing}" {O}/>'
    g += neck + f'<ellipse cx="0" cy="{-lg - 70}" rx="100" ry="66" fill="{body}" {O}/><ellipse cx="20" cy="{-lg - 50}" rx="60" ry="36" fill="{belly}"/>'
    g += part(flap, f'<path d="M-70 {-lg - 90} Q0 {-lg - 120} 50 {-lg - 80} Q0 {-lg - 40} -80 {-lg - 60} Z" fill="{wing}" {O}/>', f"-60px {-lg - 75}px")
    g += f'<g transform="translate({hx} {hy})">{crest}<circle cx="0" cy="0" r="46" fill="{head}" {O}/>{beak}' + part("blink", f'<circle cx="10" cy="-10" r="12" fill="#fff" {O4}/><circle cx="14" cy="-10" r="6" fill="{K}"/>') + '</g>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

def ground(c="#8bd46a", y=500):
    return f'<path d="M-10 {y} Q300 {y - 24} 610 {y} V610 H-10 Z" fill="{c}" {O}/>'

def branch(y=500, c="#8a5a34"):
    return f'<path d="M-10 {y} L610 {y - 30}" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M-10 {y} L610 {y - 30}" stroke="{c}" stroke-width="22" stroke-linecap="round"/>' + \
           "".join(part("drift", f'<path d="M{lx} {y - 10 - lx // 20} q20 -30 40 0 q-20 30 -40 0 Z" fill="#3fbf7f" {O4}/>') for lx in (60, 480))

# beaks, in head coordinates (head radius 46, facing right)
def b_barbet():
    hair = "".join(f'<path d="M{30 + k * 6} 10 q{4 + k * 3} 30 {-6 + k * 4} 54" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>' for k in range(6))
    return f'<path d="M36 -16 L96 2 L36 16 Z" fill="#b9c2cc" {O4}/>' + hair

def b_cross():
    return (f'<path d="M36 -16 Q90 -14 96 30 Q80 6 36 4 Z" fill="#6b6b6b" {O4}/>'
            f'<path d="M36 16 Q90 14 92 -26 Q78 -2 36 -2 Z" fill="#8a8a8a" {O4}/>')

def b_hornbill():
    return (f'<path d="M30 -10 Q120 -10 160 40 Q100 20 30 20 Z" fill="#ffd23f" {O4}/>'
            f'<path d="M24 -24 Q60 -80 130 -60 Q150 -40 140 -20 Q100 -36 30 -10 Z" fill="#ff8a1f" {O4}/>')

def b_sword(L=250):
    return f'<path d="M36 -6 L{L} -2 L36 8 Z" fill="{K}"/>'

def b_pelican(fish=True):
    f = f'<path d="M70 50 q20 -16 40 0 q-20 16 -40 0 Z M110 50 l12 -10 v20 Z" fill="#8fdcff" {O4}/>' if fish else ""
    return (f'<path d="M30 -6 L200 6 L30 10 Z" fill="#c9a24a" {O4}/><path d="M36 10 L196 10 Q150 100 60 70 Z" fill="#f2c98a" fill-opacity=".9" {O4}/>{f}')

def b_shoe():
    return (f'<path d="M20 -30 Q120 -40 150 10 Q150 50 100 60 Q40 70 20 30 Z" fill="#d9c7a0" {O}/>'
            f'<path d="M30 18 Q90 30 148 12" fill="none" stroke="{K}" stroke-width="5"/><path d="M140 6 q16 10 6 28" fill="none" stroke="{K}" stroke-width="6"/>')

def b_spoon():
    return f'<path d="M36 -8 L160 -6 L160 6 L36 10 Z" fill="#4b4b4b" {O4}/><ellipse cx="190" cy="0" rx="40" ry="26" fill="#4b4b4b" {O4}/>'

def b_toucan():
    return (f'<path d="M24 -34 Q150 -60 210 0 Q150 30 24 22 Z" fill="#ffb627" {O}/><path d="M24 -34 Q150 -60 210 0 Q170 -20 90 -26 Q50 -30 24 -20 Z" fill="#7ccf4a"/>'
            f'<path d="M180 -16 Q200 -6 210 0 Q190 6 170 10 Z" fill="#ef3b2c"/><path d="M24 -34 Q150 -60 210 0 Q150 30 24 22 Z" fill="none" {O}/><path d="M30 2 Q120 4 204 2" fill="none" stroke="{K}" stroke-width="4"/>')

BIRDS = {
    "barbet": dict(body="#3fbf7f", belly="#bdeb9a", wing="#2a8a5a", head="#ffd23f", beak=b_barbet()),
    "crossbill": dict(body="#ef4b3c", belly="#ff9a8a", wing="#8a2a2a", beak=b_cross()),
    "hornbill": dict(body="#2b2b3b", belly="#ffffff", wing="#1d1d28", beak=b_hornbill()),
    "sword": dict(body="#3f9a5a", belly="#bdeb9a", wing="#2a6a3a", beak=b_sword()),
    "pelican": dict(body="#8a6a4a", belly="#c9b29a", wing="#5a4632", head="#f2f2e8", beak=b_pelican(), tall=True),
    "shoebill": dict(body="#8a9aaa", belly="#b9c6d2", wing="#5d6b78", beak=b_shoe(), tall=True, legs="#4b4b4b"),
    "spoonbill": dict(body="#ff9ac0", belly="#ffd2e2", wing="#e0507f", head="#fff0f5", beak=b_spoon(), tall=True, legs="#d0406a"),
    "toucan": dict(body="#2b2b3b", belly="#fff6c8", wing="#1d1d28", beak=b_toucan(), legs="#2f9be1"),
}

def bird(name, x, y, s=1, **k):
    d = dict(BIRDS[name]); d.update(k)
    return sidebird(x, y, s, **d)

def cone(x, y, s=1):
    sc = "".join(f'<path d="M{-26 + (r % 2) * 26} {-20 - r * 26} q26 -20 52 0" fill="#c98a4b" {O4}/>' for r in range(4))
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-60" rx="40" ry="72" fill="#a0683a" {O}/>{sc}</g>'

def fruit(x, y, c="#7c4dff", r=18):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {O4}/><path d="M{x} {y - r} l4 -10" stroke="{K}" stroke-width="4"/>'

def tubeflower(x, y, s=1, c="#ff5fa2"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V180" stroke="#3f9a3a" stroke-width="10"/>'
            f'<path d="M-20 0 L-40 -120 Q0 -140 40 -120 L20 0 Z" fill="{c}" {O}/><path d="M-40 -120 Q0 -100 40 -120" fill="none" {O4}/></g>')

def face(name, x, y, s=.5):
    """a round badge with one bird's head and beak, for the last page"""
    d = dict(BIRDS[name], **({"beak": b_sword(150)} if name == "sword" else {}))
    return (f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="0" r="110" fill="#fff6d8" {O}/>'
            f'<g transform="translate(-40 0) scale(.9)"><circle cx="0" cy="0" r="46" fill="{d.get("head", d["body"])}" {O}/>{d["beak"]}'
            + part("blink", f'<circle cx="10" cy="-10" r="12" fill="#fff" {O4}/><circle cx="14" cy="-10" r="6" fill="{K}"/>') + '</g></g>')

def jungle(c="#d8f2ff"):
    return f'<rect width="600" height="600" fill="{c}"/>' + blob([(-20, 60, 120), (120, 10, 90), (500, 20, 100), (620, 90, 110)], "#3f9a3a")

P = {}
# cover: a brown pelican and a toucan side by side
P["cover"] = svg("#d8f2ff", f'<rect width="600" height="600" fill="#d8f2ff"/>' + sun(520, 70, 34) + ground() + bird("pelican", 135, 560, .72) + bird("toucan", 385, 560, .7))

# p3 bearded barbet: feathers on its beak that look like hair
P["p3"] = svg("#d8f2ff", jungle() + branch(520) + bird("barbet", 250, 500, 1.2))

# p4 crossbill: beak crossed like an X, gets seeds out of tree cones
P["p4"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/>' + pine(500, 560, .9) + branch(520) + cone(450, 380, .8) + bird("crossbill", 220, 500, 1.2))

# p5 rhinoceros hornbill: a horn on top of its beak; it knocks down fruit
P["p5"] = svg("#d8f2ff", jungle() + branch(470) + bird("hornbill", 180, 450, 1.0)
    + part("drift", fruit(470, 330) + fruit(510, 400, "#ef3b2c") + fruit(440, 520, "#7c4dff")) + ground(y=560))

# p6 sword-billed hummingbird: uses its long beak to drink from flowers
P["p6"] = svg("#fff1f6", f'<rect width="600" height="600" fill="#fff1f6"/>' + tubeflower(500, 400, 1.0) + tubeflower(560, 480, .7, "#ff8a1f")
    + part("bob", bird("sword", 170, 460, 1.0, flap="flapR", legs="none")) + ground(y=580))

# p7 brown pelican: it can hold fish in the skin under its beak
P["p7"] = svg("#cfeaff", f'<rect width="600" height="600" fill="#cfeaff"/>' + sun(80, 80, 34) + waves(470) + f'<rect x="-10" y="430" width="300" height="50" fill="#8a5a34" {O}/>'
    + bird("pelican", 170, 440, .95))

# p8 shoebill stork: beak shaped like a shoe
P["p8"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/>' + f'<path d="M-10 480 Q300 460 610 480 V610 H-10 Z" fill="#6fae8a" {O}/>'
    + "".join(f'<path d="M{rx} 490 V{380 - (rx % 7) * 10}" stroke="#3f9a3a" stroke-width="8"/>' for rx in (30, 60, 540, 570)) + bird("shoebill", 200, 560, 1.0)
    + f'<g transform="translate(470 530)"><path d="M-70 0 V-60 H-30 Q-20 -30 20 -30 Q70 -24 76 0 Z" fill="#ef4b3c" {O}/><path d="M-74 0 H80" stroke="{K}" stroke-width="12" stroke-linecap="round"/>'
    + "".join(f'<path d="M{lx} -46 l14 8" stroke="#ffffff" stroke-width="5"/>' for lx in (-22, -6)) + '</g>')

# p9 spoonbill: its long beak looks like a spoon
P["p9"] = svg("#ffeef4", f'<rect width="600" height="600" fill="#ffeef4"/>' + waves(500, "#7cc7ff", "#bfe6ff") + bird("spoonbill", 190, 560, 1.0))

# p10 toucan: its huge, colorful beak is very light
P["p10"] = svg("#d8f2ff", jungle() + branch(520) + bird("toucan", 200, 500, 1.15) + part("drift", f'<g transform="translate(520 380)"><path d="M-30 0 Q0 -60 30 0 Q0 20 -30 0 Z" fill="#ffffff" {O4}/></g>'))

# p11 many birds have weird beaks; which beak is your favorite?
P["p11"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/>'
    + "".join(face(n, 110 + (k % 3) * 190, 120 + (k // 3) * 180, .7) for k, n in enumerate(["barbet", "crossbill", "hornbill", "sword", "pelican", "shoebill", "spoonbill", "toucan"]))
    + f'<text x="490" y="500" {FONT} font-size="90" text-anchor="middle" fill="#ef4b3c">?</text>')

save("weird-bird-beaks", P)

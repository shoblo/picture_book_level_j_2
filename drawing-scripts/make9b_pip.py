"""Pip, the Monster Princess — new pictures for Picture books 9th part 2.
Pip is a new monster for this site: lilac with a purple tummy and two round pink antenna-bobbles (b6lib biped,
kind "monster", coloured here), not the book's design.  Her friend Uzzle is the teal monster of the earlier sites
(MON from make6_snag.py).  Pip's princess things are drawn here: a white bedsheet gown with a pink sash (long
enough to trip on, then trimmed), a yellow mop wig, sparkly glitter shoes (one with its heel off, then glued),
and a tiara (straight, then bent, then fixed).  Also new: a climbing tree, a pond with a fish, a mud puddle with
splashes, a "$1" shop, glue, scissors, a cat-free sidewalk, a thought cloud pointing at Pip's head.
Moving parts: eyes blink, tails wag, glitter and the tiara twinkle, mud and tears drift, the fish bobs.
The sun never moves."""
from b9blib import *

_S = borrow9("make6_snag.py", ["mon", "MON"])
MON = _S["MON"]
rod = borrow9("make6_grandpa.py", ["rod"])["rod"]
PIP_C = ("#c9a0f0", "#f0e0ff", "#8a5ac8")
DOWN, OUT, UP, FRONT = ((-80, -100), (80, -100)), ((-150, -210), (150, -210)), ((-100, -360), (100, -360)), ((-34, -160), (34, -160))

def bobbles():
    return "".join(f'<path d="M{sx * 26} -60 Q{sx * 40} -110 {sx * 56} -124" fill="none" stroke="{K}" stroke-width="8"/><circle cx="{sx * 58}" cy="-128" r="18" fill="#ff8fc0" {O4}/>' for sx in (-1, 1))

def tiara(bent=False):
    """head coordinates; bent=True: one side squashed down"""
    pts = "M-50 -54 L-40 -96 L-20 -70 L0 -108 L20 -70 L40 -96 L50 -54 Z" if not bent else "M-50 -54 L-44 -78 L-26 -62 L-6 -84 L12 -74 L40 -96 L50 -54 Z"
    return f'<path d="{pts}" fill="#ffd23f" {O4}/>' + part("twinkle", f'<circle cx="0" cy="-80" r="8" fill="#ff5fa2"/>')

def mopwig(wet=False):
    c = "#e8c86a" if not wet else "#a89a6a"
    return f'<g>' + "".join(f'<path d="M{dx} -60 Q{dx * 1.3:.0f} 0 {dx * 1.2:.0f} 40" fill="none" stroke="{K}" stroke-width="16" stroke-linecap="round"/><path d="M{dx} -60 Q{dx * 1.3:.0f} 0 {dx * 1.2:.0f} 40" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/>' for dx in (-60, -45, 45, 60)) + f'<path d="M-66 -40 Q-60 -96 0 -98 Q60 -96 66 -40 Q30 -60 0 -56 Q-30 -60 -66 -40 Z" fill="{c}" {O}/></g>'

def gown(long=True, torn=False):
    """body coordinates: a white bedsheet gown with a pink sash"""
    hem = 30 if long else -30
    g = f'<path d="M-70 -200 Q0 -220 70 -200 L120 {hem} H-120 Z" fill="#ffffff" {O}/><path d="M-70 -160 Q0 -140 70 -160 L72 -136 Q0 -116 -72 -136 Z" fill="#ff8fc0" {O4}/>'
    g += "".join(f'<path d="M{fx} -100 l-14 {hem + 100}" stroke="#e0e6ee" stroke-width="5"/>' for fx in (-50, 0, 50))
    if torn:
        g += f'<path d="M-120 {hem} l20 -26 l14 26 l20 -26 l14 26" fill="none" stroke="{K}" stroke-width="4"/>'
    return g

def glittershoes(broken=False):
    sh = "".join(f'<path d="M{sx * 40 - 34} -4 Q{sx * 40} -40 {sx * 40 + 34} -4 Z" fill="#ff5fa2" {O4}/>' for sx in (-1, 1))
    heel = "" if broken else f'<rect x="64" y="-6" width="10" height="12" fill="#ff5fa2" {O4}/>'
    return sh + f'<rect x="-74" y="-6" width="10" height="12" fill="#ff5fa2" {O4}/>' + heel + part("twinkle", "".join(f'<circle cx="{gx}" cy="-14" r="4" fill="#ffffff"/>' for gx in (-56, -30, 30, 56)))

def pip(x, y, s=.5, hands=DOWN, expr="happy", held="", flip=False, tilt=0, gown_="", wig="", tiara_="", shoes=""):
    return biped(x, y, s, "monster", hands, expr, hat=bobbles() + wig + tiara_, over=gown_ + shoes, held=held, flip=flip, tilt=tilt, colors=PIP_C)

def uzzle(x, y, s=.5, hands=DOWN, expr="happy", held="", flip=False):
    cols, hat = MON["uzzle"]
    return biped(x, y, s, "monster", hands, expr, hat=hat, held=held, flip=flip, colors=cols)

def tears():
    return part("drift", f'<path d="M-30 -270 q-8 16 0 22 q8 -6 0 -22 Z M34 -270 q-8 16 0 22 q8 -6 0 -22 Z" fill="#7cc7ff" stroke="{K}" stroke-width="3"/>')

def outdoors(sky="#c8ecff", gy=450, sun_at=(510, 80)):
    return f'<rect width="600" height="600" fill="{sky}"/>' + (sun(*sun_at, 36) if sun_at else "") + part("drift", cloud(130, 90, .5)) + f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="#8bd46a" {O}/>'

def mud(x, y, rx=120, ry=30, splash=False):
    g = f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8a5a34" {O}/><ellipse cx="{x - rx * .3:.0f}" cy="{y - 4}" rx="{rx * .25:.0f}" ry="{ry * .3:.0f}" fill="#a8743f"/>'
    if splash:
        g += part("drift", "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="{r}" fill="#8a5a34" {O4}/>' for dx, dy, r in ((-90, -60, 10), (-60, -90, 8), (80, -70, 10), (110, -40, 7))))
    return g

def street(sky="#ffe6f0", gy=470):
    shops = building(20, gy, 180, 240, "#ffd27a") + building(400, gy, 190, 260, "#9ab0d0")
    return f'<rect width="600" height="600" fill="{sky}"/>' + shops + f'<rect y="{gy}" width="600" height="140" fill="#d7dde3" {O}/>' + "".join(f'<path d="M{xx} {gy} L{xx - 30} 610" stroke="{K}" stroke-width="3" opacity=".2"/>' for xx in range(60, 700, 120))

def gluebottle(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-20" y="-60" width="40" height="60" rx="8" fill="#ffffff" {O4}/><path d="M-8 -60 L0 -86 L8 -60 Z" fill="#ff8a1f" {O4}/><rect x="-14" y="-40" width="28" height="18" fill="#2f9be1"/></g>'

def scissors(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><circle cx="-24" cy="30" r="16" fill="none" stroke="#ef3b2c" stroke-width="8"/><circle cx="24" cy="30" r="16" fill="none" stroke="#ef3b2c" stroke-width="8"/>'
            f'<path d="M-14 16 L20 -60 M14 16 L-20 -60" stroke="#9aa3ad" stroke-width="9" stroke-linecap="round"/></g>')

P = {}
# cover: Pip in her homemade princess things, smiling
P["cover"] = svg("#ffe6f0", f'<rect width="600" height="600" fill="#ffe6f0"/>' + part("twinkle", stars([(90, 110, .7), (510, 140, .7), (480, 420, .5), (120, 400, .5)], "#ffd23f"))
    + f'<rect y="500" width="600" height="110" fill="#c9a0f0" {O}/>' + pip(300, 566, .72, OUT, "proud", gown_=gown(), wig=mopwig(), tiara_=tiara(), shoes=glittershoes()))

# p3 Pip dreams of being a princess: "I will need to make changes," she says
P["p3"] = svg("#e8f0ff", outdoors("#e8f0ff", 450, None) + think(400, 150, 260, 170, f'<g transform="translate(400 170)">{tiara()}</g><g transform="translate(440 220) scale(.3)">{gown()}</g>', (310, 310))
    + pip(240, 590, .62, DOWN, "look"))

# p4 "Princesses do not climb trees, do not go fishing, do not stomp in mud puddles"
pond = f'<ellipse cx="460" cy="440" rx="120" ry="34" fill="#5ac8f5" {O}/>' + part("bob", f'<g transform="translate(470 440)"><path d="M-20 0 Q0 -14 20 0 Q0 14 -20 0 Z" fill="#ff8a1f" {O4}/></g>')
P["p4"] = svg("#c8ecff", outdoors("#c8ecff", 420) + tree(110, 430, .7) + pip(110, 290, .3, UP, "happy") + pond
    + pip(430, 420, .3, ((-80, -100), (110, -260)), "happy", held=rod(110, -260, 260, -380, (260, 60))) + mud(300, 560, 120, 26, splash=True) + pip(300, 560, .34, OUT, "happy"))

# p5 Pip gets to work: she makes a gown from a bedsheet and turns a mop into a wig
P["p5"] = svg("#fff1e0", f'<rect width="600" height="600" fill="#fff1e0"/><rect y="470" width="600" height="140" fill="#c98a4b" {O}/>'
    + f'<rect x="380" y="200" width="200" height="160" rx="6" fill="#ffffff" {O}/><path d="M400 230 H560 M400 270 H560" stroke="#e0e6ee" stroke-width="5"/>' + scissors(470, 420, .8, 20)
    + pip(200, 590, .7, ((-34, -160), (120, -300)), "proud", gown_=gown(), held=f'<path d="M120 -300 L170 -470" stroke="{K}" stroke-width="12"/><path d="M120 -300 L170 -470" stroke="#a0683a" stroke-width="6"/><g transform="translate(180 -490) scale(.6)">{mopwig()}</g>'))

# p6 she glues glitter on fancy shoes and buys a tiara at the dollar store: "Now I am a princess!"
shop = (f'<rect x="330" y="120" width="250" height="350" fill="#ffd27a" {O}/><rect x="350" y="70" width="210" height="70" rx="10" fill="#3fbf7f" {O}/>'
        f'<text x="455" y="122" text-anchor="middle" font-size="46" fill="#ffffff" {FONT}>$1</text><rect x="420" y="320" width="80" height="150" fill="#2f9be1" {O4}/><rect x="350" y="180" width="80" height="80" fill="#cfeaff" {O4}/>')
P["p6"] = svg("#ffe6f0", street("#ffe6f0") + shop + gluebottle(120, 520, 1.0)
    + pip(250, 566, .7, UP, "proud", gown_=gown(), wig=mopwig(), tiara_=tiara(), shoes=glittershoes()))

# p7 she strolls down the street: the gown is too long and the heel breaks off her shoe
P["p7"] = svg("#ffe6f0", street("#ffe6f0") + pip(300, 566, .7, OUT, "surprised", tilt=-10, gown_=gown(long=True, torn=True), wig=mopwig(), tiara_=tiara(), shoes=glittershoes(broken=True))
    + f'<rect x="470" y="560" width="14" height="20" fill="#ff5fa2" {O4} transform="rotate(30 477 570)"/>')

# p8 the wig falls in a puddle, the tiara is bent, Pip cries
P["p8"] = svg("#c8d4e4", street("#c8d4e4") + mud(440, 560, 110, 26) + f'<g transform="translate(440 556) scale(.7)">{mopwig(wet=True)}</g>'
    + pip(220, 566, .7, DOWN, "upset", gown_=gown(torn=True), tiara_=tiara(bent=True), shoes=glittershoes(broken=True), held=tears()))

# p9 Uzzle kneels next to Pip: "Pip, you are still a princess"
P["p9"] = svg("#e8f0ff", street("#e8f0ff") + pip(220, 566, .66, DOWN, "upset", gown_=gown(torn=True), tiara_=tiara(bent=True), held=tears())
    + uzzle(430, 590, .5, ((-150, -150), (60, -120)), "happy", flip=True))

# p10 "Princesses are kind," says Uzzle. "They are brave. They are daring."
P["p10"] = svg("#e8f0ff", outdoors("#e8f0ff", 450, None) + think(300, 140, 320, 170, f'<g transform="translate(220 150) scale(.5)">{heart(0, 0, 1.6)}</g><g transform="translate(300 170)">{tiara()}</g><g transform="translate(380 150)">{stars([(0, 0, 1.0)], "#ffd23f")}</g>', (430, 320))
    + pip(170, 590, .6, DOWN, "look", gown_=gown(torn=True)) + uzzle(430, 590, .6, OUT, "happy"))

# p11 "Just like you," says Uzzle. Pip feels better
P["p11"] = svg("#ffe6f0", outdoors("#ffe6f0") + pip(220, 590, .66, OUT, "happy", gown_=gown(torn=True)) + uzzle(420, 590, .6, ((-120, -200), (80, -100)), "happy")
    + heart(320, 180, .9))

# p12 she trims the gown and glues the heel
P["p12"] = svg("#fff1e0", f'<rect width="600" height="600" fill="#fff1e0"/><rect y="470" width="600" height="140" fill="#c98a4b" {O}/>'
    + pip(200, 590, .66, ((-34, -160), (110, -160)), "proud", gown_=gown(long=False), held=scissors(120, -170, .6, 10)) + gluebottle(430, 560, 1.0)
    + f'<g transform="translate(470 560) scale(1.2)">{glittershoes()}</g>')

# p13 she wipes off the wig and fixes the tiara
P["p13"] = svg("#fff1e0", f'<rect width="600" height="600" fill="#fff1e0"/><rect y="470" width="600" height="140" fill="#c98a4b" {O}/>'
    + f'<rect x="360" y="470" width="200" height="16" rx="6" fill="#8a5a34" {O4}/>' + f'<g transform="translate(450 450) scale(.8)">{mopwig()}</g>'
    + pip(200, 590, .66, ((-120, -230), (150, -200)), "proud", gown_=gown(long=False), held=f'<g transform="translate(150 -170) scale(1.1)">{tiara()}</g>'))

# p14 Pip dresses up again; this time she doesn't stroll down the street
P["p14"] = svg("#ffe6f0", street("#ffe6f0") + pip(300, 566, .7, OUT, "proud", gown_=gown(long=False), wig=mopwig(), tiara_=tiara(), shoes=glittershoes()))

# p15 she and Uzzle go fishing instead; they climb trees and stomp in mud puddles
P["p15"] = svg("#c8ecff", outdoors("#c8ecff", 420) + tree(470, 430, .7) + uzzle(470, 300, .3, UP, "happy") + mud(230, 570, 150, 30, splash=True)
    + pip(230, 570, .5, OUT, "happy", gown_=gown(long=False), tiara_=tiara(), wig=mopwig()))

# p16 "Being a princess is easy," says Pip. "All I have to do is be... ME!"
P["p16"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/>' + part("twinkle", stars([(90, 110, .8), (510, 110, .8), (480, 380, .6), (110, 380, .6)], "#ffd23f"))
    + f'<rect y="500" width="600" height="110" fill="#c9a0f0" {O}/>' + pip(300, 580, .74, UP, "proud", gown_=gown(long=False), tiara_=tiara()))

save("pip-the-monster-princess", P)

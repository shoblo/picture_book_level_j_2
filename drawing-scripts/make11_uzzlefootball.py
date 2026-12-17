"""Uzzle, the Football Star — new pictures for Picture books 11th part 2 (our own drawings, not the book's).
Uzzle (he), Jupe (she) and Lurk are the monster friends of the earlier sites (mon from the shared library).
Lurk is drawn bigger than Uzzle, because the story says Lurk's head is much bigger.
New: a football helmet (fits Lurk, far too big on Uzzle: it slips over his eyes, or tipped up so he can see),
a sports shop window with a price tag, thrift-shop shelves of hats (cowboy hats, baseball caps, hard hats, top hats),
a playground with a slide and swings, a curb.
Borrowed, unchanged: football from make_ball.py, tophat from make8_circus.py, mirror from make8_monhalloween.py,
slide and swingset from make5_neighborhood.py, cowboyhat from make11_monstercowboy.py (through borrow11file).
From the shared library: mon, hardhat, think, cloud, sun.
Moving parts: eyes blink, mouths talk, clouds drift, swings swing (wag), the price tag sways (wag),
the thought cloud bobs.  The sun never moves."""
from b11lib import *

football = borrow11file("make_ball.py", ["football"])["football"]
tophat = borrow11file("make8_circus.py", ["tophat"])["tophat"]
mirror = borrow11file("make8_monhalloween.py", ["mirror"])["mirror"]
_N = borrow11file("make5_neighborhood.py", ["slide", "swingset"])
slide, swingset = _N["slide"], _N["swingset"]
cowboyhat = borrow11file("make11_monstercowboy.py", ["cowboyhat"])["cowboyhat"]

HELMET = "#ef4b3c"
POINT = ((-80, -100), (170, -250))          # right hand pointing up and out
HOLD = ((-60, -150), (60, -150))            # both hands in front (holding a ball)


def fbhelmet(c=HELMET):
    """a football helmet in monster head coordinates (head radius about 70) that fits: rim above the eyes"""
    return (f'<path d="M-86 -20 Q-92 -128 0 -128 Q92 -128 86 -20 Q0 -40 -86 -20 Z" fill="{c}" {O}/>'
            f'<path d="M-10 -127 V-36 M10 -127 V-38" stroke="#fff" stroke-width="7"/>'
            f'<circle cx="-70" cy="-34" r="12" fill="#3d4b5c" {O4}/><circle cx="70" cy="-34" r="12" fill="#3d4b5c" {O4}/>')


def bighelmet(tipped=False, c=HELMET):
    """the too-big helmet on Uzzle: slipped down over his eyes, or tipped back so he can just see"""
    t = "translate(0 10) rotate(-12) scale(1.45)" if tipped else "translate(0 52) scale(1.45)"
    return f'<g transform="{t}">{fbhelmet(c)}</g>'


def uzzle(x, y, s=.46, hands=DOWN, expr="happy", helmet="", held="", flip=False, tilt=0):
    return mon("uzzle", x, y, s, hands, expr, held=held, flip=flip, tilt=tilt, helmet=helmet)


def jupe(x, y, s=.44, hands=DOWN, expr="happy", held="", flip=False):
    return mon("jupe", x, y, s, hands, expr, held=held, flip=flip)


def lurk(x, y, s=.64, hands=DOWN, expr="happy", helmet="", held="", flip=False):
    return mon("lurk", x, y, s, hands, expr, held=held, flip=flip, helmet=helmet)


def ball(x, y, s=1, rot=-20):
    return football(x, y, int(44 * s), int(26 * s), rot)


def playground(gy=470):
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(130, 70, .5)) + sun(520, 70, 32)
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#8bd46a"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>'
            + slide(40, gy + 10, .8) + swingset(380, gy + 10, 200, 200))


def street(gy=470):
    """the sidewalk outside the shops, with a curb"""
    return (f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#c9d1d9"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>'
            f'<rect y="565" width="600" height="35" fill="#9aa3ad" {O4}/>')


def shopfront(inner="", tag=False):
    t = part("wag", f'<path d="M300 268 L330 300" stroke="{K}" stroke-width="4"/><path d="M318 292 h70 l16 22 l-16 22 h-70 Z" fill="#fff6a8" {O4}/>'
             f'<text x="352" y="322" font-size="26" font-weight="700" text-anchor="middle" fill="#ef4b3c" font-family="Arial">$$$</text>', "0% 0%") if tag else ""
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(470, 50, .45)) + sun(80, 55, 26)
            + f'<rect x="10" y="100" width="580" height="370" fill="#ffb45c" {O}/><rect x="10" y="100" width="580" height="50" fill="#2f6fd0" {O}/>'
            + f'<rect x="120" y="180" width="360" height="230" fill="#e6f6ff" {O}/>' + inner + t + street())


def shelves(top, bottom):
    """thrift-shop shelves: top row and bottom row of things (already placed)"""
    return (f'<rect width="600" height="600" fill="#fff1d6"/><rect x="40" y="60" width="520" height="380" fill="#c98a4b" {O}/>'
            f'<rect x="56" y="76" width="488" height="348" fill="#e8c28f"/>'
            + "".join(f'<rect x="40" y="{sy}" width="520" height="18" fill="#a0683a" {O4}/>' for sy in (240, 422)) + top + bottom
            + f'<rect y="470" width="600" height="130" fill="#d9a066"/><path d="M0 470 H600" stroke="{K}" stroke-width="5"/>')


def onshelf(x, y, s, hat):
    """a hat sitting on a shelf (hat drawn in head coordinates; its brim at about y=0)"""
    return f'<g transform="translate({x} {y}) scale({s})">{hat}</g>'


def cap(c="#2f9be1"):
    return (f'<path d="M-70 -20 Q-74 -100 0 -100 Q74 -100 70 -20 Z" fill="{c}" {O}/><path d="M60 -26 Q130 -30 140 -8 Q100 -2 60 -14 Z" fill="{c}" {O}/>'
            f'<circle cx="0" cy="-100" r="10" fill="{c}" {O4}/>')


P = {}
# cover: Uzzle hugs a football, the too-big helmet tipped back; Jupe smiles
P["cover"] = svg("#bfe9ff", playground() + jupe(130, 590, .48, DOWN, "happy")
                 + uzzle(360, 590, .62, HOLD, "happy", bighelmet(True), held=ball(0, -150, 1.4)))

# p3 Uzzle loves football. He plays it at the playground. He even dreams about it at night.
P["p3"] = svg("#bfe9ff", playground() + uzzle(260, 590, .56, POINT, "happy", held=ball(170, -260, 1.2))
              + think(470, 300, 180, 120, ball(470, 300, 1.2), head=(275, 350)))

# p4 Uzzle and Jupe see a football helmet in a store window. "If I had that helmet, I would be a star."
P["p4"] = svg("#bfe9ff", shopfront(onshelf(300, 360, .9, fbhelmet())) + jupe(80, 590, .4, DOWN, "look")
              + uzzle(500, 590, .44, ((-80, -100), (170, -250)), "talk", flip=True))

# p5 Uzzle looks at the price. "It costs too much money." "Maybe there is a helmet like that at a thrift store."
P["p5"] = svg("#bfe9ff", shopfront(onshelf(240, 360, .9, fbhelmet()), tag=True) + uzzle(500, 590, .44, DOWN, "upset", flip=True)
              + jupe(80, 590, .4, ((-80, -100), (150, -210)), "talk"))

# p6 The thrift store: cowboy hats and baseball caps, but no football helmets.
P["p6"] = svg("#fff1d6", shelves("".join(onshelf(130 + 115 * k, 240, .55, cowboyhat(c)) for k, c in enumerate(("#c98a4b", "#5a3a24", "#f2c46a", "#a0683a"))),
                                 "".join(onshelf(130 + 115 * k, 422, .7, cap(c)) for k, c in enumerate(("#2f9be1", "#ef4b3c", "#3fae49", "#ffd23f"))))
              + uzzle(150, 600, .4, DOWN, "look") + jupe(450, 600, .38, DOWN, "look", flip=True))

# p7 Another thrift store: hard hats and top hats, but no football helmets.
P["p7"] = svg("#fff1d6", shelves("".join(onshelf(130 + 115 * k, 240, .5, hardhat(c)) for k, c in enumerate(("#ffd23f", "#ff8a1f", "#ffffff", "#ffd23f"))),
                                 "".join(onshelf(130 + 115 * k, 422, .7, tophat()) for k in range(4)))
              + uzzle(150, 600, .4, DOWN, "upset") + jupe(450, 600, .38, DOWN, "look", flip=True))

# p8 The last thrift store. Uzzle sees a football helmet!
P["p8"] = svg("#fff1d6", shelves(onshelf(300, 240, .7, fbhelmet()) + onshelf(160, 240, .5, cap("#7c4dff")) + onshelf(440, 240, .5, hardhat("#ff8a1f")),
                                 "".join(onshelf(160 + 140 * k, 422, .7, tophat()) for k in range(3)))
              + uzzle(160, 600, .44, POINT, "surprised") + jupe(470, 600, .38, DOWN, "happy", flip=True))

# p9 Uzzle tries it on. The helmet slips over his eyes. "Does it fit?" "It is too big, but monster heads grow fast."
P["p9"] = svg("#fff1d6", shelves("", "") + uzzle(220, 600, .6, OUT, "talk", bighelmet()) + jupe(470, 600, .44, ((-150, -210), (80, -100)), "talk", flip=True))

# p10 Uzzle bumps into walls, trips on the curb, tips the helmet to look in the mirror: "I look like a star."
P["p10"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/><rect y="470" width="600" height="130" fill="#d9a066"/><path d="M0 470 H600" stroke="{K}" stroke-width="5"/>'
               + mirror(350, 110, 200, 330, uzzle(450, 570, .62, DOWN, "proud", bighelmet(True), flip=True))
               + uzzle(200, 600, .6, ((-80, -100), (90, -330)), "proud", bighelmet(True)))

# p11 He goes to the playground. Jupe: "You can't play football in a too-big helmet." "Yes, I can."
P["p11"] = svg("#bfe9ff", playground() + uzzle(180, 590, .56, HOLD, "talk", bighelmet(True), held=ball(0, -150, 1.1))
               + jupe(430, 590, .46, ((-150, -210), (80, -100)), "talk", flip=True))

# p12 Uzzle can't pass, punt, or kick: he misses, trips, and falls. Just then, Lurk comes to play football.
P["p12"] = svg("#bfe9ff", playground() + uzzle(200, 600, .5, OUT, "surprised", bighelmet(), tilt=-35) + ball(90, 300, 1, 30)
               + lurk(480, 590, .62, ((-80, -100), (150, -210)), "happy", flip=True))

# p13 Uzzle tips his helmet. Lurk's head is much bigger. "That's a cool helmet," Lurk says. "I wish I had a helmet like that." Uzzle thinks.
P["p13"] = svg("#bfe9ff", playground() + lurk(450, 590, .7, ((-150, -230), (80, -100)), "talk", flip=True)
               + uzzle(170, 590, .46, ((-80, -100), (100, -340)), "look", bighelmet(True))
               + think(200, 140, 190, 130, f'<g transform="translate(200 175) scale(.7)">{fbhelmet()}</g>', head=(185, 360)))

# p14 Uzzle takes off the helmet. "Maybe it will fit you." Lurk slips it on. "It fits! Thank you, Uzzle!"
P["p14"] = svg("#bfe9ff", playground() + uzzle(170, 590, .46, ((-80, -100), (150, -210)), "happy")
               + lurk(430, 590, .7, UP, "happy", fbhelmet(), flip=True))

# p15 Then Uzzle, Jupe, and Lurk play football. Uzzle can pass, punt and kick again. He can even score!
P["p15"] = svg("#bfe9ff", playground() + uzzle(150, 590, .5, UP, "happy") + ball(300, 200, 1.1, -40)
               + jupe(330, 590, .42, UP, "happy") + lurk(490, 590, .58, OUT, "happy", fbhelmet(), flip=True))

# p16 "You're a star even without that too-big helmet," says Jupe. "You are," says Lurk in his helmet that is just right!
P["p16"] = svg("#bfe9ff", playground() + jupe(110, 590, .44, ((-80, -100), (150, -210)), "talk")
               + uzzle(290, 590, .5, UP, "happy", held=ball(100, -380, .9)) + lurk(480, 590, .62, DOWN, "talk", fbhelmet(), flip=True)
               + stars([(290, 330, 1.2), (250, 360, .7), (335, 355, .7)]))

save("uzzle-the-football-star", P)

"""Tag-Along Goat — new pictures for Picture books 9th part 2.
The monsters of the earlier sites (MON from make6_snag.py: pink Bonk, teal Uzzle, green Lurk) visit a petting zoo.
Bonk wears new overalls with a front pocket that has a small hole, so corn kernels drip out.  The goat is part 1's
goat9 (make9_goats.py) with a little beard; hens are b3lib.hen.
New props: a feed shop counter with a bin of corn cobs, carrots and a sack of chicken feed, a coin, the petting zoo
fence and gate with a sign showing a goat, a dotted trail of corn kernels along a path, the monsters' house door,
and push/pull lines.  The donkey is new here (grey, long ears).  Moving parts: eyes blink, tails wag, corn kernels drift, hens peck (tilt), clouds drift.
The sun never moves."""
from b9blib import *

MON = borrow9("make6_snag.py", ["MON"])["MON"]
goat9 = borrow9("make9_goats.py", ["goat9"])["goat9"]
carrot = borrow9("make5_country.py", ["carrot"])["carrot"]
bulb = borrow9("make7_lessenergy.py", ["bulb"])["bulb"]
DOWN, OUT, UP, FRONT = ((-80, -100), (80, -100)), ((-150, -210), (150, -210)), ((-100, -360), (100, -360)), ((-34, -160), (34, -160))

def overalls(hole=True, empty=False):
    """Bonk's blue overalls with a front pocket (body coordinates); hole=True shows the little hole"""
    pocket = f'<rect x="-40" y="-150" width="80" height="60" rx="8" fill="#5a86d8" {O4}/>'
    if not empty:
        pocket += "".join(f'<circle cx="{cx}" cy="-152" r="9" fill="#ffd23f" {O4}/>' for cx in (-20, 0, 20))
    if hole:
        pocket += f'<circle cx="20" cy="-96" r="7" fill="#2b2118"/>'
    return f'<path d="M-80 -40 Q-90 -170 -60 -180 H60 Q90 -170 80 -40 Z" fill="#3f6fd0" {O}/><path d="M-50 -180 L-60 -240 M50 -180 L60 -240" stroke="#3f6fd0" stroke-width="16"/>' + pocket

def mon(who, x, y, s=.5, hands=DOWN, expr="happy", held="", flip=False, over=""):
    cols, horns_ = MON[who]
    return biped(x, y, s, "monster", hands, expr, hat=horns_, over=over, held=held, flip=flip, colors=cols)

def bonk(x, y, s=.5, hands=DOWN, expr="happy", held="", flip=False, hole=True, empty=False):
    return mon("bonk", x, y, s, hands, expr, held, flip, over=overalls(hole, empty))

def goat(x, y, s=.5, flip=False, graze=False, laugh=False):
    return goat9(x, y, s, beard=True, flip=flip, graze=graze, laugh=laugh)

def donkey(x, y, s=1, flip=False):
    """a grey donkey standing, side view facing right, feet at x,y (about 330 tall at s=1)"""
    f = -1 if flip else 1
    c, d = "#9aa3ad", "#5d6670"
    legs = "".join(f'<rect x="{lx}" y="-120" width="30" height="120" rx="10" fill="{c}" {O}/><rect x="{lx - 2}" y="-14" width="34" height="16" rx="4" fill="{d}" {O4}/>' for lx in (-110, -60, 50, 95))
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">' + part("wag", f'<path d="M-140 -190 Q-170 -150 -160 -100" fill="none" stroke="{d}" stroke-width="10"/>', "50% 0%")
            + legs + f'<ellipse cx="0" cy="-180" rx="150" ry="75" fill="{c}" {O}/><path d="M100 -210 L150 -300 L200 -290 L160 -190 Z" fill="{c}" {O}/>'
            f'<path d="M150 -310 Q120 -400 150 -400 Q170 -360 168 -300 Z M176 -300 Q190 -390 214 -380 Q210 -330 190 -292 Z" fill="{c}" {O}/>'
            f'<ellipse cx="200" cy="-270" rx="62" ry="44" fill="{c}" {O}/><ellipse cx="240" cy="-258" rx="26" ry="24" fill="#e3e7ec" {O4}/><circle cx="248" cy="-262" r="4" fill="{K}"/>'
            + part("blink", f'<circle cx="196" cy="-288" r="8" fill="{K}"/>') + f'<path d="M110 -250 L150 -306" stroke="{d}" stroke-width="12"/></g>')

def kernels(pts, r=8):
    return part("drift", "".join(f'<circle cx="{kx}" cy="{ky}" r="{r}" fill="#ffd23f" {O4}/>' for kx, ky in pts))

def corncob(x, y, s=1, rot=0):
    rows = "".join(f'<circle cx="{cx}" cy="{cy}" r="6" fill="#ffd23f" stroke="#c98a1a" stroke-width="2"/>' for cx in (-8, 8) for cy in range(-34, 40, 13))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><ellipse cx="0" cy="0" rx="20" ry="46" fill="#ffe08a" {O4}/>{rows}<path d="M-18 30 Q-30 60 -8 70 M18 30 Q30 60 8 70" fill="#7cbf5a" stroke="{K}" stroke-width="4"/></g>'

def feedsack(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 Q-60 -100 -40 -120 H40 Q60 -100 50 0 Z" fill="#e8d4b0" {O}/><path d="M-40 -120 l10 -20 h60 l10 20" fill="#e8d4b0" {O4}/>'
            f'<g transform="translate(0 -60) scale(.5)">{hen(0, 30, .6)}</g></g>')

def shop(wall="#fff1d6"):
    counter = f'<rect x="-10" y="380" width="620" height="40" fill="#a0683a" {O}/><rect x="-10" y="420" width="620" height="190" fill="#c98a4b" {O}/>'
    shelf = f'<rect x="20" y="120" width="560" height="16" fill="#a0683a" {O4}/>' + "".join(corncob(cx, 80, .7, 0) for cx in (60, 110, 160)) + "".join(carrot(cx, 100, .6) for cx in (400, 460, 520))
    return f'<rect width="600" height="600" fill="{wall}"/>' + shelf + counter

def zoo(sky="#cfeeff", gy=430, sun_at=(520, 80)):
    fence = "".join(f'<rect x="{fx}" y="{gy - 90}" width="14" height="100" fill="#c9935a" {O4}/>' for fx in range(0, 600, 60)) + f'<path d="M-10 {gy - 70} H610 M-10 {gy - 30} H610" stroke="#c9935a" stroke-width="12"/>'
    return f'<rect width="600" height="600" fill="{sky}"/>' + (sun(*sun_at, 34) if sun_at else "") + part("drift", cloud(140, 90, .5)) + fence + f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="#8bd46a" {O}/>'

def zoogate(x, y):
    sign = f'<rect x="{x - 90}" y="{y - 300}" width="180" height="70" rx="10" fill="#ffd23f" {O}/><g transform="translate({x} {y - 238}) scale(.18)">{goat(0, 0, 1)}</g>'
    return f'<rect x="{x - 110}" y="{y - 250}" width="24" height="250" fill="#a0683a" {O}/><rect x="{x + 86}" y="{y - 250}" width="24" height="250" fill="#a0683a" {O}/><path d="M{x - 98} {y - 240} H{x + 98}" stroke="#a0683a" stroke-width="16"/>' + sign

def trail(gy=470):
    return f'<path d="M-10 {gy + 60} Q300 {gy + 20} 610 {gy + 60} V{gy + 130} Q300 {gy + 90} -10 {gy + 130} Z" fill="#d9c7a0" {O}/>'

def home(sky="#cfeeff", gy=470):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + sun(90, 80, 34) + f'<rect x="300" y="120" width="300" height="{gy - 120}" fill="#c77ee0" {O}/><path d="M280 130 L450 30 L620 130 Z" fill="#7c4dff" {O}/>'
            f'<rect x="400" y="{gy - 180}" width="110" height="180" rx="8" fill="#ffd23f" {O}/><circle cx="490" cy="{gy - 90}" r="8" fill="{K}"/>' + f'<path d="M-10 {gy} H610 V610 H-10 Z" fill="#8bd46a" {O}/>')

P = {}
# cover: the goat munches corn from Bonk's paw while Lurk and Uzzle laugh
P["cover"] = svg("#cfeeff", zoo() + goat(150, 580, .55) + bonk(360, 590, .55, ((-150, -170), (80, -100)), "proud") + kernels([(260, 470), (230, 500)]))

# p3 "Let's go to the petting zoo!" says Bonk. "First, let's stop to get food for the animals," says Lurk
P["p3"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + sun(520, 80, 34) + building(20, 470, 200, 260, "#ffd27a") + f'<rect y="470" width="600" height="140" fill="#d7dde3" {O}/>'
    + bonk(300, 590, .5, UP, "proud") + mon("lurk", 470, 590, .55, OUT, "happy"))

# p4 "I'm so glad they let us feed the animals," says Uzzle. "I'll get carrots for the donkey," says Lurk
P["p4"] = svg("#fff1d6", shop() + mon("uzzle", 160, 600, .48, OUT, "happy") + mon("lurk", 430, 600, .55, FRONT, "happy", held=carrot(0, -170, .9)))

# p5 "I'll get chicken feed," says Uzzle
P["p5"] = svg("#fff1d6", shop() + mon("uzzle", 250, 600, .55, FRONT, "proud", held=feedsack(0, -110, .8)) + carrot(470, 360, .8))

# p6 "I'll get corn for the goats," says Bonk
P["p6"] = svg("#fff1d6", shop() + bonk(300, 600, .58, ((-90, -170), (34, -160)), "happy", held=corncob(-90, -190, .8, -20)))

# p7 at the zoo, Bonk puts the corn in his pocket; his pocket has a small hole
P["p7"] = svg("#cfeeff", zoo() + zoogate(150, 470) + bonk(380, 600, .66, ((34, -150), (80, -100)), "happy") + f'<circle cx="400" cy="537" r="18" fill="none" stroke="#ef3b2c" stroke-width="6"/>')

# p8 the monsters play with the animals and feed them, too; Bonk forgets about the corn
P["p8"] = svg("#cfeeff", zoo() + donkey(120, 520, .45) + mon("lurk", 230, 590, .45, FRONT, "happy", held=carrot(0, -150, .7))
    + hen(380, 590, .5) + part("tilt", hen(450, 590, .45, flip=True), "50% 100%") + mon("uzzle", 530, 590, .42, OUT, "happy") + goat(330, 470, .35) + bonk(110, 600, .38, OUT, "happy"))

# p9 on the way home, the corn drops out on the trail
P["p9"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + sun(520, 80, 34) + tree(80, 470, .6) + f'<path d="M-10 470 H610 V610 H-10 Z" fill="#8bd46a" {O}/>' + trail()
    + kernels([(70, 560), (120, 556), (170, 552), (220, 550), (270, 548)]) + bonk(400, 580, .5, DOWN, "happy") + mon("lurk", 540, 580, .5, DOWN, "happy"))

# p10 one of the goats escapes and follows Bonk's trail of corn; the monsters do not notice
P["p10"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + sun(520, 80, 34) + f'<path d="M-10 470 H610 V610 H-10 Z" fill="#8bd46a" {O}/>' + trail()
    + kernels([(250, 560), (300, 556), (350, 552)]) + goat(170, 580, .4) + bonk(470, 580, .44, DOWN, "happy") + mon("uzzle", 560, 580, .4, DOWN, "happy"))

# p11 at home they notice: "Baa!" says the goat. "How do we get him back to the zoo?" says Bonk
P["p11"] = svg("#cfeeff", home() + goat(150, 590, .5, laugh=True) + bonk(320, 590, .5, UP, "surprised") + mon("lurk", 500, 590, .5, OUT, "surprised"))

# p12 Bonk and the monsters gently push and pull the goat; the goat doesn't move
push = part("drift", f'<path d="M200 380 h-40 M200 410 h-50" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>')
P["p12"] = svg("#cfeeff", home() + mon("uzzle", 90, 590, .42, ((80, -150), (150, -150)), "upset") + goat(290, 590, .5) + bonk(470, 590, .5, ((-150, -170), (-100, -140)), "upset") + push)

# p13 "Mr. Goat," says Lurk. "You need to go back to the zoo." The goat doesn't move
P["p13"] = svg("#cfeeff", home() + goat(170, 590, .5, graze=True) + mon("lurk", 420, 590, .58, ((-150, -230), (80, -100)), "look"))

# p14 "I know what will work!" says Bonk, and sprinkles a trail of corn; the goat moves as he eats it
P["p14"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + sun(520, 80, 34) + f'<path d="M-10 470 H610 V610 H-10 Z" fill="#8bd46a" {O}/>' + trail()
    + kernels([(200, 560), (250, 556), (300, 552)]) + goat(110, 590, .42, graze=True) + bonk(430, 590, .5, ((-150, -180), (80, -100)), "proud") + bulb(430, 330, .6))

# p15 Bonk keeps sprinkling corn: "Munch, munch," says the goat; finally the goat is back at the zoo
P["p15"] = svg("#cfeeff", zoo() + zoogate(470, 470) + kernels([(260, 560), (310, 556)]) + goat(160, 590, .45, graze=True) + bonk(380, 590, .44, ((-150, -180), (80, -100)), "happy"))

# p16 Bonk's pockets are empty. "Baa!" says the goat. "You're welcome," says Bonk
P["p16"] = svg("#cfeeff", zoo() + goat(170, 580, .5, laugh=True) + bonk(400, 590, .56, OUT, "proud", empty=True) + heart(290, 200, .7))

save("tag-along-goat", P)

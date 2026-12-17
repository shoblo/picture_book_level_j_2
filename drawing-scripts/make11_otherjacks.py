"""The Thanksgiving the Other Jacks Built — new pictures for Picture books 11th part 2 (our own drawings, not the book's).
The same rhyme as The Thanksgiving the Jacks Built, told by a friendly alien family in a space town: Mother Pat,
Father in his chef's hat, Grandpa, the boy, the grocer and the farmer are all green aliens in different suit colours,
and their dog is a purple-spotted space pup.
New: a space-town sky with planets and stars, a dome kitchen with a round window, a dome grocery with roast turkeys in
the window, a moon farm with glowing pumpkins and star-corn, a moon truck with patched tires, an alien apron.
Borrowed, unchanged: alien from make9_grounded.py, planet from make_space4.py, turkey (the roast on its platter)
from make9_thanksgiving.py, graintruck from make5_workers.py (through borrow11file).
From the shared library: table, chefhat, strawhat, standdog, stars.
Moving parts: alien eyes blink, antenna tips and stars twinkle, truck wheels spin, steam drifts, the pup's tail wags.
There is no sun in these pictures."""
from b11lib import *

alien = borrow11file("make9_grounded.py", ["alien"])["alien"]
planet = borrow11file("make_space4.py", ["planet"])["planet"]
roast = borrow11file("make9_thanksgiving.py", ["turkey"])["turkey"]
graintruck = borrow11file("make5_workers.py", ["graintruck"])["graintruck"]

SUIT = dict(pat="#ff5fa2", dad="#3fae49", boy="#ef4b3c", grandpa="#a8673f", grocer="#2f9be1", farmer="#ffd23f")
UP = ((-90, -120), (130, -400))   # right hand waving


def on_head(x, y, s, hat):
    """a hat placed on an alien's head (alien feet at x,y; head centre 330 up)"""
    return f'<g transform="translate({x} {y - 330 * s:.0f}) scale({s})">{hat}</g>'


def apron(x, y, s, c="#fff6e0"):
    """an apron over an alien's suit"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -238 H40 L50 -116 Q0 -106 -50 -116 Z" fill="{c}" {O}/>'
            f'<rect x="-20" y="-170" width="40" height="28" rx="5" fill="none" stroke="{K}" stroke-width="3"/></g>')


def mother(x, y, s=.62, expr="happy", hands=((-90, -120), (90, -120))):
    return alien(x, y, s, SUIT["pat"], expr, hands) + apron(x, y, s)


def father(x, y, s=.64, expr="happy", hands=((-90, -120), (90, -120))):
    return alien(x, y, s, SUIT["dad"], expr, hands) + apron(x, y, s, "#ffffff") + on_head(x, y, s, chefhat())


def grocer(x, y, s=.6, expr="happy", hands=((-90, -120), (90, -120))):
    return alien(x, y, s, SUIT["grocer"], expr, hands) + apron(x, y, s, "#3fae49")


def farmer(x, y, s=.62, expr="happy", hands=((-90, -120), (90, -120))):
    return alien(x, y, s, SUIT["farmer"], expr, hands) + on_head(x, y, s, strawhat())


def knees(x, y, s):
    """plasters on the boy's knees"""
    return "".join(f'<g transform="translate({x + kx * s:.0f} {y - 70 * s:.0f}) rotate({r})"><rect x="{-14 * s:.0f}" y="{-7 * s:.0f}" width="{28 * s:.0f}" height="{14 * s:.0f}" rx="4" fill="#f2c49a" {O4}/></g>'
                   for kx, r in ((-29, -15), (29, 15)))


def boy(x, y, s=.44, expr="happy", hands=((-90, -120), (90, -120))):
    return alien(x, y, s, SUIT["boy"], expr, hands) + knees(x, y, s)


def pup(x, y, s=.5, flip=False):
    return standdog(x, y, s, flip, patch="#9b6bff")


def sky(gy=470, ground="#b9a6e0"):
    return (f'<rect width="600" height="600" fill="#2a2350"/>'
            + stars([(60, 60, 1), (200, 40, .8), (330, 90, 1), (560, 160, .8), (40, 200, .7)], "#ffe066")
            + planet(470, 90, 46, "#ff8a1f", "#ffb36b", "#ffd23f")
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="{ground}"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>'
            + "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * .4:.0f}" fill="#a28ed0" {O4}/>' for cx, cy, r in ((90, 540, 30), (300, 575, 22), (520, 520, 26))))


def dome_room(win=(470, 110)):
    """inside a dome house: purple wall, round window full of stars"""
    wx, wy = win
    return (f'<rect width="600" height="470" fill="#e8ddff"/><rect y="470" width="600" height="130" fill="#b9a6e0"/>'
            f'<path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
            f'<circle cx="{wx}" cy="{wy}" r="70" fill="#2a2350" {O}/>' + stars([(wx - 30, wy - 20, .7), (wx + 26, wy + 18, .6)], "#ffe066")
            + f'<circle cx="{wx}" cy="{wy}" r="70" fill="none" stroke="#9aa3ad" stroke-width="10"/>')


def feast(people=("pat", "dad", "boy", "grandpa"), win=(480, 100)):
    folks = "".join(alien(110 + 125 * k, 470, .5, SUIT[w], "happy" if k % 2 else "shout", seat=True)
                    + (on_head(110 + 125 * k, 470, .5, chefhat()) if w == "dad" else "") for k, w in enumerate(people))
    steam = part("drift", '<path d="M280 360 q-12 -20 0 -40 M320 360 q-12 -20 0 -40" fill="none" stroke="#fff" stroke-width="6"/>')
    return dome_room(win) + folks + table(300, 600, 540, 200, "#9b6bff", "#fff6e0") + roast(300, 410, .55) + steam


def kitchen():
    oven = (f'<rect x="380" y="250" width="200" height="220" rx="30" fill="#c9ced6" {O}/><rect x="404" y="320" width="152" height="110" rx="20" fill="#3d4b5c" {O4}/>'
            + "".join(part("twinkle", f'<circle cx="{kx}" cy="282" r="10" fill="#7cfc9a" {O4}/>') for kx in (424, 464, 504, 544)))
    return dome_room((110, 110)) + oven


def grocery():
    return (sky() + f'<path d="M20 470 V250 Q300 60 580 250 V470 Z" fill="#7cc7ff" {O}/>'
            + f'<path d="M80 300 H330 V430 H80 Z" fill="#e8f6ff" {O4}/>' + "".join(roast(125 + 80 * k, 400, .22) for k in range(3))
            + f'<path d="M400 470 V340 Q450 300 500 340 V470 Z" fill="#3d4b5c" {O4}/>')


def farm(gy=470):
    pumpkins = "".join(part("twinkle", f'<ellipse cx="{px}" cy="{gy + 60}" rx="26" ry="20" fill="#ff8a1f" {O4}/>') for px in (60, 130, 200))
    corn = "".join(f'<path d="M{cx} {gy} V{gy - 110}" stroke="#7cfc9a" stroke-width="10"/>'
                   f'<path transform="translate({cx} {gy - 120}) scale(.8)" d="M0 -16 L4 -5 L16 -5 L6 2 L10 14 L0 7 L-10 14 L-6 2 L-16 -5 L-4 -5 Z" fill="#ffe066" stroke="{K}" stroke-width="2.5"/>'
                   for cx in range(440, 600, 34))
    return sky(gy, "#c9b07a") + corn + pumpkins


def patch(x, y, s):
    return (f'<rect x="{x - 16 * s:.0f}" y="{y - 12 * s:.0f}" width="{32 * s:.0f}" height="{14 * s:.0f}" fill="#e0c48a" {O4}/>'
            f'<path d="M{x - 8 * s:.0f} {y - 12 * s:.0f} v{14 * s:.0f} M{x + 8 * s:.0f} {y - 12 * s:.0f} v{14 * s:.0f}" stroke="{K}" stroke-width="2"/>')


def oldtruck(x, y, s=1):
    return graintruck(x, y, s) + "".join(patch(x + wx * s, y, s) for wx in (-200, -110, 140))


def crate(x, y, s=1, star=False):
    inner = (f'<path transform="translate(0 -66)" d="M0 -16 L4 -5 L16 -5 L6 2 L10 14 L0 7 L-10 14 L-6 2 L-16 -5 L-4 -5 Z" fill="#ffe066" stroke="{K}" stroke-width="2.5"/>'
             if star else f'<ellipse cx="0" cy="-60" rx="28" ry="20" fill="#ff8a1f" {O4}/>')
    return f'<g transform="translate({x} {y}) scale({s})">{inner}<rect x="-50" y="-60" width="100" height="60" fill="#9aa3ad" {O}/><path d="M-50 -30 H50" stroke="#6b7480" stroke-width="5"/></g>'


P = {}
# cover: the alien Jack family around their Thanksgiving table, with the space pup
P["cover"] = svg("#e8ddff", feast() + pup(520, 600, .42, True))

# p3 This is the Thanksgiving the Jacks built.
P["p3"] = svg("#e8ddff", feast(("grandpa", "pat", "boy", "dad")))

# p4 This is the family that ate the Thanksgiving the Jacks built.
P["p4"] = svg("#2a2350", sky() + alien(90, 600, .5, SUIT["grandpa"], "happy") + mother(210, 600, .54) + father(340, 600, .58, "shout")
              + boy(460, 600, .4, "shout", UP) + pup(550, 600, .3, True))

# p5 This is the turkey all stuffed and fat ...
P["p5"] = svg("#e8ddff", dome_room((480, 110)) + table(300, 600, 500, 200, "#9b6bff", "#fff6e0") + roast(300, 420, 1.2)
              + part("drift", '<path d="M260 230 q-14 -24 0 -48 M320 230 q-14 -24 0 -48" fill="none" stroke="#fff" stroke-width="8"/>'))

# p6 This is the mother whose name is Pat who cooked the turkey ...
P["p6"] = svg("#e8ddff", kitchen() + mother(220, 600, .66) + roast(480, 250, .5))

# p7 This is the father in a chef's hat who helped the mother whose name is Pat ...
P["p7"] = svg("#e8ddff", kitchen() + mother(140, 600, .6) + father(320, 600, .64, "shout", UP) + roast(480, 250, .45))

# p8 This is the grocer who lives in the town who waited on Father in a chef's hat ...
P["p8"] = svg("#2a2350", grocery() + father(190, 600, .6) + grocer(470, 600, .58, "happy", UP))

# p9 This is the truck with tires worn down that supplied the grocer ...
P["p9"] = svg("#2a2350", grocery() + oldtruck(350, 590, .8))

# p10 who helped the mother whose name is Pat who cooked the turkey ... the Thanksgiving the Jacks built.
P["p10"] = svg("#e8ddff", kitchen() + mother(180, 600, .64, "shout", UP) + father(340, 600, .62) + roast(480, 250, .45))

# p11 This is the farmer all smiles and no frown who loaded the truck with tires worn down ...
P["p11"] = svg("#2a2350", farm() + oldtruck(440, 560, .66) + crate(212, 560, .9) + crate(212, 500, .9, True) + farmer(85, 600, .56, "shout"))

# p12 who helped the mother whose name is Pat who cooked the turkey ...
P["p12"] = svg("#e8ddff", feast(("pat", "dad", "grandpa")) + boy(520, 600, .44, "happy"))

# p13 This is the boy with scratched up knees who watched the farmer ...
P["p13"] = svg("#2a2350", farm() + oldtruck(440, 560, .6) + farmer(260, 600, .56, "happy", UP) + boy(100, 600, .46, "shout"))

# p14 who waited on Father in a chef's hat ...
P["p14"] = svg("#2a2350", grocery() + father(220, 600, .6, "shout") + grocer(450, 600, .58))

# p15 This is the dog as proud as you please that followed the boy with the scratched up knees ...
P["p15"] = svg("#2a2350", farm() + boy(220, 600, .52, "happy") + pup(420, 600, .6, True))

# p16 that supplied the grocer ... that fed the family that ate the Thanksgiving the Jacks built.
P["p16"] = svg("#e8ddff", feast(("pat", "dad", "boy", "grocer")) + pup(520, 600, .42, True))

save("the-thanksgiving-the-other-jacks-built", P)

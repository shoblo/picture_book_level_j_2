"""The Thanksgiving the Jacks Built — new pictures for Picture books 11th part 2 (our own drawings, not the book's).
The Jack family (Mother Pat, Father, Grandpa, the boy), the grocer and the farmer are roster people with our own
looks; the dog is the shared standing dog.
New: a feast table, a kitchen with an oven, a chef's hat on Father, a town grocery with turkeys in the window, an old
truck with worn, patched tires, a farm with pumpkins and corn, a boy in shorts with plasters on his knees.
Borrowed, unchanged: turkey (the roast turkey on its platter) from make9_thanksgiving.py, graintruck from
make5_workers.py (through borrow11file).
From the shared library: person, bust, cut_below, room, table, chefhat, strawhat, apron, standdog, tree, cloud, sun.
Moving parts: eyes blink, mouths talk, truck wheels spin, steam and clouds drift, the dog's tail wags.
The sun never moves."""
from b11lib import *

roast = borrow11file("make9_thanksgiving.py", ["turkey"])["turkey"]
graintruck = borrow11file("make5_workers.py", ["graintruck"])["graintruck"]

ROSTER.update({
    "pat": (KD.P(style="long", hair="#c0582b", shirt="#ff8a1f"), SKINS["light"], dict(shirt="#ff8a1f", pants="#5a3a24", shoes="#2b2b2b")),
    "jackdad": (KD.P(style="short", hair="#5a3a24", shirt="#3fae49"), SKINS["light"], dict(shirt="#3fae49", pants="#3d4b5c", shoes="#2b2b2b")),
    "jackboy": (KD.P(style="messy", hair="#c0582b", shirt="#ef4b3c"), SKINS["light"], dict(shirt="#ef4b3c", pants="#2f6fd0", shoes="#ffffff")),
    "farmerjo": (KD.P(style="short", hair="#8a5a33", shirt="#2f6fd0", beard=True), SKINS["tan"], dict(shirt="#2f6fd0", pants="#5a6f9a", shoes="#5a3a24")),
    "grocer": (KD.P(style="bald", hair="#c9c9c9", shirt="#7cc7ff", moustache=True), SKINS["brown"], dict(shirt="#7cc7ff", pants="#3d4b5c", shoes="#2b2b2b")),
})


def knees():
    """a plaster on each knee (body coordinates)"""
    return "".join(f'<g transform="translate({kx} -120) rotate({r})"><rect x="-16" y="-8" width="32" height="16" rx="6" fill="#f2c49a" {O4}/>'
                   f'<path d="M-4 -4 v8 M4 -4 v8" stroke="#c98a5a" stroke-width="2"/></g>' for kx, r in ((-34, -15), (34, 15)))


def feast(people=("pat", "jackdad", "jackboy", "grandpa"), steam=True):
    heads = cut_below("".join(bust(w, 110 + 125 * k, 290, .46, "excited" if k % 2 else "happy") for k, w in enumerate(people)), 400, "feast")
    st = part("drift", '<path d="M280 360 q-12 -20 0 -40 M320 360 q-12 -20 0 -40" fill="none" stroke="#fff" stroke-width="6"/>') if steam else ""
    return (room("#fff1d6", "#c9a77a", 470, (480, 60)) + heads + table(300, 600, 540, 200, "#c98a4b", "#fff6e0")
            + roast(300, 410, .55) + st)


def kitchen():
    oven = (f'<rect x="380" y="250" width="200" height="220" rx="10" fill="#e8e8e8" {O}/><rect x="400" y="320" width="160" height="110" rx="8" fill="#3d4b5c" {O4}/>'
            + "".join(f'<circle cx="{kx}" cy="280" r="10" fill="#5a5f66" {O4}/>' for kx in (420, 460, 500, 540)))
    return room("#fff4dc", "#c9a77a", 470, (90, 60)) + oven


def grocery():
    window = (f'<rect x="60" y="180" width="300" height="200" fill="#cfeaff" {O}/>'
              + "".join(roast(110 + 100 * k, 300, .25) for k in range(3)))
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(470, 70, .5)) + sun(80, 70, 30)
            + f'<rect x="20" y="110" width="560" height="360" fill="#ffd27a" {O}/><rect x="20" y="110" width="560" height="50" fill="#3fae49" {O}/>'
            + window + f'<rect x="400" y="230" width="140" height="240" fill="#a0683a" {O4}/>'
            + f'<rect y="470" width="600" height="130" fill="#c9d1d9"/><path d="M0 470 H600" stroke="{K}" stroke-width="5"/>')


def patch(x, y, s):
    """a stitched patch on the bottom of a worn tire"""
    return (f'<rect x="{x - 16 * s:.0f}" y="{y - 12 * s:.0f}" width="{32 * s:.0f}" height="{14 * s:.0f}" fill="#e0c48a" {O4}/>'
            f'<path d="M{x - 8 * s:.0f} {y - 12 * s:.0f} v{14 * s:.0f} M{x + 8 * s:.0f} {y - 12 * s:.0f} v{14 * s:.0f}" stroke="{K}" stroke-width="2"/>')


def farm(gy=450):
    pumpkins = "".join(f'<ellipse cx="{px}" cy="{gy + 60}" rx="26" ry="20" fill="#ff8a1f" {O4}/>' for px in (60, 130, 200))
    corn = "".join(f'<path d="M{cx} {gy} V{gy - 120}" stroke="#7fae3a" stroke-width="10"/><ellipse cx="{cx + 10}" cy="{gy - 70}" rx="8" ry="20" fill="#ffd23f" {O4}/>' for cx in range(440, 600, 30))
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(130, 70, .5)) + sun(520, 70, 32)
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#c9a04a"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>' + corn + pumpkins)


def oldtruck(x, y, s=1, driver=""):
    """the truck with worn-down tires: the grain truck with patches on its tires"""
    return graintruck(x, y, s, driver) + "".join(patch(x + wx * s, y, s) for wx in (-200, -110, 140))


def crate(x, y, s=1, fill="pumpkin"):
    inner = (f'<ellipse cx="0" cy="-60" rx="28" ry="20" fill="#ff8a1f" {O4}/>' if fill == "pumpkin" else
             f'<ellipse cx="0" cy="-60" rx="10" ry="26" fill="#ffd23f" {O4}/>')
    return f'<g transform="translate({x} {y}) scale({s})">{inner}<rect x="-50" y="-60" width="100" height="60" fill="#c98a4b" {O}/><path d="M-50 -30 H50" stroke="#8a5a33" stroke-width="5"/></g>'


def mother(x, y, s=.58, expr="happy", **k):
    return person("pat", x, y, s, expr, over=apron("#fff6e0"), **k)


def father(x, y, s=.62, expr="happy", **k):
    return person("jackdad", x, y, s, expr, hat=chefhat(), over=apron(), **k)


def grocer(x, y, s=.58, expr="happy", **k):
    return person("grocer", x, y, s, expr, over=apron("#3fae49"), **k)


def farmer(x, y, s=.6, expr="happy", **k):
    return person("farmerjo", x, y, s, expr, hat=strawhat(), **k)


def boy(x, y, s=.44, expr="happy", **k):
    return person("jackboy", x, y, s, expr, over=knees(), **k)


def dog(x, y, s=.5, flip=False):
    return standdog(x, y, s, flip)


P = {}
# cover: the Jack family smiles round their Thanksgiving table
P["cover"] = svg("#fff1d6", feast() + dog(520, 600, .4, True))

# p3 This is the Thanksgiving the Jacks built.
P["p3"] = svg("#fff1d6", feast())

# p4 This is the family that ate the Thanksgiving the Jacks built.
P["p4"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470, (480, 60)) + person("grandpa", 100, 600, .54) + mother(220, 600, .56)
              + father(350, 600, .6) + boy(470, 600, .42, "excited", wave=True) + dog(555, 600, .32, True))

# p5 This is the turkey all stuffed and fat that fed the family that ate the Thanksgiving the Jacks built.
P["p5"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470, (480, 60)) + table(300, 600, 500, 200, "#c98a4b", "#fff6e0") + roast(300, 420, 1.2)
              + part("drift", '<path d="M260 230 q-14 -24 0 -48 M320 230 q-14 -24 0 -48" fill="none" stroke="#fff" stroke-width="8"/>'))

# p6 This is the mother whose name is Pat who cooked the turkey all stuffed and fat ...
P["p6"] = svg("#fff4dc", kitchen() + mother(220, 600, .62, "happy") + roast(460, 250, .5))

# p7 This is the father in a chef's hat who helped the mother whose name is Pat ...
P["p7"] = svg("#fff4dc", kitchen() + mother(150, 600, .58) + father(330, 600, .64, "excited", wave=True) + roast(480, 250, .45))

# p8 This is the grocer who lives in the town who waited on Father in a chef's hat ...
P["p8"] = svg("#bfe9ff", grocery() + grocer(470, 600, .54, "happy", wave=True) + father(200, 600, .58))

# p9 This is the truck with tires worn down that supplied the grocer who lives in the town who waited on Father in a chef's hat
P["p9"] = svg("#bfe9ff", grocery() + oldtruck(340, 590, .8))

# p10 who helped the mother whose name is Pat who cooked the turkey ... that fed the family that ate the Thanksgiving the Jacks built.
P["p10"] = svg("#fff1d6", feast(("pat", "jackboy", "grandpa")) + father(520, 600, .6, "excited"))

# p11 This is the farmer all smiles and no frown who loaded the truck with tires worn down ...
P["p11"] = svg("#bfe9ff", farm() + oldtruck(430, 560, .7) + crate(225, 560, .9) + crate(225, 500, .9, "corn") + farmer(80, 600, .58, "excited"))

# p12 who helped the mother whose name is Pat who cooked the turkey ... the Thanksgiving the Jacks built.
P["p12"] = svg("#fff4dc", kitchen() + mother(200, 600, .6, "excited") + father(360, 600, .62) + roast(480, 250, .45))

# p13 This is the boy with scratched up knees who watched the farmer all smiles and no frown who loaded the truck ...
P["p13"] = svg("#bfe9ff", farm() + oldtruck(420, 560, .6) + farmer(230, 600, .58, "happy", wave=True) + boy(90, 600, .46, "excited"))

# p14 who waited on Father in a chef's hat who helped the mother whose name is Pat ... the Thanksgiving the Jacks built.
P["p14"] = svg("#bfe9ff", grocery() + grocer(450, 600, .54) + father(250, 600, .58, "excited"))

# p15 This is the dog as proud as you please that followed the boy with the scratched up knees ...
P["p15"] = svg("#bfe9ff", farm() + boy(220, 600, .5, "happy") + dog(420, 600, .6, True))

# p16 that supplied the grocer who lives in the town ... that fed the family that ate the Thanksgiving the Jacks built.
P["p16"] = svg("#fff1d6", feast(("pat", "jackdad", "jackboy", "grocer")) + dog(520, 600, .42, True))

save("the-thanksgiving-the-jacks-built", P)

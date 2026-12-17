"""Thank You, Everyone! — new pictures for Picture books 7th.
Ben (roster ben, in a green knit top) and his sister Lisa (roster nina, in a plum jumper) play in autumn
leaves, help Mom and Dad cook, buy apples and a pumpkin, and bake a pie.  The farmer (roster grandpa, straw
hat and blue overalls) runs a small farm with a red barn; two pickers (roster uncle and aunt) fill baskets;
an orange flatbed truck drives the baskets to a city grocery whose owner wears a striped apron.  The last
page is the whole family and friends round the table.  Borrowed: crown_tree (make7_seasons.py), leafpile
(make7_seasons.py), pumpkin (make_fall.py), pie (make5_clouds.py), barn and appletree (make5_country.py), basket and
shop (shared libs).  Moving parts: eyes blink, leaves twinkle, the truck bobs, pie steam drifts."""
from b7lib import *

_s = borrow7("make7_seasons.py", ["crown_tree", "leafpile"])
crown_tree, leafpile = _s["crown_tree"], _s["leafpile"]
pumpkin = borrow7("make_fall.py", ["pumpkin"])["pumpkin"]
pie = borrow7("make5_clouds.py", ["pie"])["pie"]
_c = borrow7("make5_country.py", ["barn", "appletree"])
barn, appletree_ = _c["barn"], _c["appletree"]

STRAW = f'<path d="M-150 -70 Q0 -40 150 -70 Q120 -50 100 -56 L80 -150 Q0 -170 -80 -150 L-100 -56 Q-120 -50 -150 -70 Z" fill="#f2cf5a" {O}/><path d="M-96 -70 Q0 -56 96 -70" fill="none" stroke="#d94a3a" stroke-width="12"/>'
APRON = f'<path d="M-50 -330 H50 L60 -170 H-60 Z" fill="#fff" {O4}/>' + "".join(f'<path d="M{dx} -330 L{dx * 1.2:.0f} -170" stroke="#2f9be1" stroke-width="6"/>' for dx in (-30, -10, 10, 30))
FALL = ("#ef4b3c", "#ff8a1f", "#ffd23f", "#c9783a")

def ben(x, y, s=.5, expr="happy", wave=False, over=""):
    return person("ben", x, y, s, expr, wave=wave, over=over, colors=dict(shirt="#3f8f3a", pants="#3d4b5c", shoes="#a0683a"))

def lisa(x, y, s=.46, expr="happy", wave=False, over=""):
    return person("nina", x, y, s, expr, wave=wave, over=over, colors=dict(shirt="#8a3a8a", pants="#3d4b5c", shoes="#ff8a1f"))

def mom(x, y, s=.6, expr="happy", wave=False, over=""):
    return person("mom", x, y, s, expr, wave=wave, over=over, colors=dict(shirt="#ff8a1f", pants="#6b5a4a", shoes="#5a3a24"))

def dad(x, y, s=.64, expr="happy", wave=False, over=""):
    return person("dad", x, y, s, expr, wave=wave, over=over, colors=dict(shirt="#2f6fb5", pants="#3d4b5c", shoes="#5a3a24"))

def farmer(x, y, s=.62, expr="happy", wave=False, over=""):
    return person("grandpa", x, y, s, expr, hat=STRAW, wave=wave, over=f'<path d="M-60 -330 H60 V-200 H-60 Z" fill="#3f6fb5" {O4}/><path d="M-50 -330 V-380 M50 -330 V-380" stroke="#3f6fb5" stroke-width="14"/>' + over,
                  colors=dict(shirt="#ef4b3c", pants="#3f6fb5", shoes="#5a3a24"))

def picker(who, x, y, s=.58, over=""):
    return person(who, x, y, s, "happy", over=over, colors=dict(shirt="#3fbf7f" if who == "uncle" else "#ffd23f", pants="#6b5a4a", shoes="#5a3a24"))

def owner(x, y, s=.6, expr="happy", wave=False):
    return person("aunt", x, y, s, expr, wave=wave, over=APRON, colors=dict(shirt="#7c4dff", pants="#3d4b5c", shoes="#2b2b2b"))

def falling(seed, n=10, y0=20, y1=360):
    r = random.Random(seed)
    return part("twinkle", "".join(f'<ellipse cx="{r.randint(20, 580)}" cy="{r.randint(y0, y1)}" rx="14" ry="8" fill="{FALL[i % 4]}" stroke="{K}" stroke-width="3" transform="rotate({r.randint(0, 180)} 300 300)"/>' for i in range(n)))

def applebasket(x, y, s=1, fruit="#e53935"):
    top = "".join(f'<circle cx="{dx}" cy="{-74 + abs(dx) * .15:.0f}" r="18" fill="{fruit}" {O4}/>' for dx in (-60, -30, 0, 30, 60))
    return f'<g transform="translate({x} {y}) scale({s})">{top}</g>' + basket(x, y, s)

def flatbed(x, y, s=1, load=""):
    """an orange farm truck facing right, wheels on y; load is drawn on the bed (bed top at y-110*s, x-190..x+60)"""
    return part("bob", f'<g transform="translate({x} {y}) scale({s})">{load}<rect x="-200" y="-110" width="270" height="40" fill="#ff8a1f" {O}/>'
                f'<path d="M70 -200 H150 L200 -130 V-60 H70 Z" fill="#ff8a1f" {O}/><path d="M90 -184 H144 L180 -132 H90 Z" fill="#cfeaff" {O4}/>'
                f'<rect x="-210" y="-74" width="420" height="20" fill="#3d4b5c" {O4}/>'
                + "".join(f'<circle cx="{wx}" cy="-34" r="34" fill="#3d4b5c" {O}/><circle cx="{wx}" cy="-34" r="12" fill="#c9d1d9" {O4}/>' for wx in (-130, 140)) + '</g>')

def diningtable(x, y, w=520):
    food = (f'<ellipse cx="{x - 140}" cy="{y - 110}" rx="60" ry="18" fill="#fff" {O4}/><ellipse cx="{x - 140}" cy="{y - 124}" rx="40" ry="22" fill="#c9783a" {O4}/>'
            + pie(x + 10, y - 104, .6) + pumpkin(x + 160, y - 100, .3))
    return f'<rect x="{x - w / 2}" y="{y - 100}" width="{w}" height="26" rx="6" fill="#a0683a" {O}/><rect x="{x - w / 2 + 10}" y="{y - 80}" width="{w - 20}" height="34" fill="#ef4b3c" {O4}/>' + food

def house_inside(wall="#fff1d6", floor="#c9a77a", fy=470):
    return room(wall, floor, fy, None) + f'<rect x="420" y="80" width="140" height="150" fill="#cfeaff" {O}/><path d="M490 80 V230 M420 155 H560" stroke="{K}" stroke-width="6"/>'

def autumn(sky="#ffe9c2", gy=470, g="#c9b25a"):
    return f'<rect width="600" height="600" fill="{sky}"/><rect y="{gy}" width="600" height="{600 - gy}" fill="{g}"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="6"/>'

P = {}
# cover: Ben and Lisa hold up a warm apple pie, leaves falling round them
P["cover"] = svg("#ffe9c2", autumn() + crown_tree(90, 480, .8, "#ff8a1f") + crown_tree(520, 480, .7, "#ef4b3c") + falling(1)
    + ben(220, 600, .52, "excited", over=pie(92, -250, .9)) + lisa(390, 600, .48, "excited", wave=True) + pumpkin(500, 600, .5))

# p3 Ben and Lisa love fall and the fall leaves: they jump in a leaf pile
P["p3"] = svg("#dff3ff", autumn("#dff3ff") + crown_tree(110, 480, .95, "#ff8a1f") + crown_tree(500, 470, .8, "#ffd23f") + falling(3, 14)
    + leafpile(300, 600, 2.2) + cut_below(ben(220, 640, .5, "excited", wave=True), 560, "b3") + cut_below(lisa(390, 640, .46, "excited", wave=True), 560, "l3"))

# p4 Mom and Dad make Thanksgiving a big day: the long table is set for everyone
plates = "".join(f'<ellipse cx="{x}" cy="476" rx="26" ry="9" fill="#fff" {O4}/>' for x in range(150, 470, 64))
P["p4"] = svg("#fff1d6", house_inside() + dad(110, 590, .6, wave=True) + mom(500, 590, .58)
    + f'<rect x="120" y="480" width="360" height="22" rx="6" fill="#a0683a" {O}/><rect x="130" y="500" width="14" height="90" fill="#7a4a22" {O4}/><rect x="456" y="500" width="14" height="90" fill="#7a4a22" {O4}/>'
    + plates + pumpkin(300, 470, .25))

# p5 friends will come too; Ben and Lisa help Mom and Dad cook
P["p5"] = svg("#fff1d6", house_inside() + mom(470, 590, .58, over=f'<path d="M92 -226 L120 -280" stroke="#a0683a" stroke-width="8"/>')
    + f'<rect x="40" y="430" width="360" height="160" fill="#d9a86a" {O}/><rect x="30" y="410" width="380" height="26" fill="#fff" {O}/>'
    + bowl(150, 400, .8, "#7cc7ff", "#f2d3a2") + f'<path d="M150 370 L190 290" stroke="#a0683a" stroke-width="10" stroke-linecap="round"/>' + apple(270, 395, 18) + apple(310, 395, 18, "#7fd06a")
    + cut_below(ben(110, 520, .5, "excited"), 410, "b5") + cut_below(lisa(330, 520, .46, "smile"), 410, "l5"))

# p6 the farmer loves Thanksgiving too; his small farm is busy
P["p6"] = svg("#dff3ff", autumn("#dff3ff", 430, "#8bbf4a") + barn(330, 430, 220, 170) + crown_tree(90, 440, .7, "#ff8a1f")
    + pumpkin(400, 520, .4) + pumpkin(500, 540, .35) + pumpkin(330, 560, .3) + farmer(170, 600, .62, wave=True))

# p7 farm workers pick apples and pumpkins and fill big baskets
P["p7"] = svg("#dff3ff", autumn("#dff3ff", 450, "#8bbf4a") + appletree_(140, 460, 1.0) + picker("uncle", 250, 600, .56, over=f'<circle cx="128" cy="-478" r="20" fill="#e53935" {O4}/>')
    + applebasket(110, 590, .8) + picker("aunt", 450, 600, .56, over=pumpkin(-92, -200, .25)) + pumpkin(560, 590, .35) + applebasket(330, 590, .7, "#7fd06a"))

# p8 workers load the baskets on the truck; "Thank you," says the farmer
load = applebasket(-140, -110, .55) + applebasket(-40, -110, .55, "#7fd06a") + pumpkin(40, -110, .22)
P["p8"] = svg("#dff3ff", autumn("#dff3ff", 450, "#8bbf4a") + barn(-40, 450, 200, 150) + flatbed(330, 560, 1.0, load) + farmer(80, 600, .54, wave=True) + bubble(220, 90, "Thank you!", 32, "left"))

# p9 the truck goes to the store in the city; "Thank you," says the store owner
P["p9"] = svg("#dff3ff", street("#dff3ff", 440) + shop(300, 440, 290, 330, "#fff1c2", "#3fae49", "GROCERY") + f'<rect x="-20" y="190" width="120" height="250" fill="#9fb3c8" {O}/><rect x="120" y="250" width="100" height="190" fill="#c9b5e0" {O}/>'
    + "".join(f'<rect x="{x}" y="{y}" width="26" height="30" fill="#fff6b0" {O4}/>' for x in (10, 60) for y in (220, 290, 360)) + flatbed(200, 590, .8, load)
    + owner(500, 600, .5, wave=True) + bubble(380, 330, "Thank you!", 30, "right"))

# p10 Ben and Lisa buy apples and a pumpkin; "Thank you," says the store worker
P["p10"] = svg("#fff1c2", f'<rect width="600" height="600" fill="#fff1c2"/>' + f'<rect x="20" y="150" width="560" height="14" fill="#a0683a" {O4}/><rect x="20" y="280" width="330" height="14" fill="#a0683a" {O4}/>'
    + "".join(applebasket(x, 150, .45, c) for x, c in ((80, "#e53935"), (200, "#7fd06a"), (320, "#ffd23f"), (440, "#e53935"), (540, "#ff8a1f")))
    + "".join(pumpkin(x, 280, .25) for x in (70, 170, 270)) + cut_below(owner(470, 610, .56, wave=True), 440, "o10")
    + f'<rect x="300" y="440" width="300" height="170" fill="#c98a4b" {O}/>' + applebasket(400, 440, .5) + ben(120, 600, .5, "excited", over=pumpkin(-92, -200, .25)) + lisa(240, 600, .46, "excited")
    + bubble(440, 215, "Thank you!", 30, "right"))

# p11 they make a big apple pie; "Thank you," say Mom and Dad
P["p11"] = svg("#fff1d6", house_inside() + dad(90, 590, .58) + mom(510, 590, .56, wave=True) + f'<rect x="150" y="470" width="300" height="20" rx="6" fill="#a0683a" {O}/>'
    + pie(300, 460, 1.4) + ben(220, 600, .42, "excited") + lisa(380, 600, .4, "excited", wave=True) + bubble(300, 90, "Thank you!", 32, "left"))

# p12 family and friends together: "Thank you, everyone!"
heads = "".join(cut_below(bust(w, x, 400, .36, e), 500, f"h12{x}") for w, x, e in (("dad", 70, "happy"), ("ben", 160, "excited"), ("grandpa", 250, "happy"), ("mia", 340, "excited"), ("nina", 430, "excited"), ("mom", 530, "happy")))
P["p12"] = svg("#fff1d6", house_inside() + heads + diningtable(300, 600, 580) + bubble(300, 110, "Thank you, everyone!", 30, "left"))

save("thank-you-everyone", P)

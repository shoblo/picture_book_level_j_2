"""Farm Friends — new pictures for Picture books 7th.
Lilac Jupe and pink Bonk (the monster friends borrowed from make6_snag.py) ride the bus to Jupe's
grandpa's farm.  Grandpa and Grandma are new monsters of our own: Grandpa is mossy green with round glasses
and a straw hat, Grandma is peach with curly horns and an apron.  Bonk feeds hay to the cows, Jupe gives
corn to the pigs, the farm cats get their dinner, the two swing on the tire swing - and in the end the
monsters get Grandma's cookies.
Moving parts: eyes blink, tails wag, the swing and the bus stop sign sway (tilt), thought clouds bob."""
from b7lib import *

_s = borrow7("make6_snag.py", ["mon"])
mon = _s["mon"]
_c = borrow7("make5_country.py", ["barn", "farmhouse", "fence"])
barn, farmhouse, fence = _c["barn"], _c["farmhouse"], _c["fence"]
_g = borrow7("make5_getaround.py", ["citybus", "busstop"])
citybus, busstop = _g["citybus"], _g["busstop"]

def strawhat_m():
    """a straw hat for a monster biped (head coordinates, head radius 68)"""
    return f'<g transform="translate(0 -40)"><ellipse cx="0" cy="0" rx="100" ry="22" fill="#f2c46a" {O}/><path d="M-50 0 Q-50 -60 0 -62 Q50 -60 50 0 Z" fill="#f2c46a" {O}/><path d="M-50 -10 H50" stroke="#ef4b3c" stroke-width="10"/></g>'

def grandpa(x, y, s=.85, hands=((-80, -100), (80, -100)), expr="happy", held="", flip=False):
    return biped(x, y, s, "monster", hands, expr, hat=b_glasses() + strawhat_m(), held=held, flip=flip, colors=("#8fbf6a", "#dcefc8", "#5a8f3a"),
                 over=f'<path d="M-60 -200 H60 V-40 H-60 Z" fill="#5a8fd9" {O4}/><path d="M-40 -200 V-250 M40 -200 V-250" stroke="#5a8fd9" stroke-width="12"/>')

def grandma(x, y, s=.8, hands=((-80, -100), (80, -100)), expr="happy", held="", flip=False):
    return biped(x, y, s, "monster", hands, expr, hat=horns("#ff8fb1", "curly"), held=held, flip=flip, colors=("#ffc9a0", "#fff0e2", "#d98a5a"), over=b_apron("#a8e6ff", "#5ab8e6"))

def jupe(x, y, s=.7, hands=((-80, -100), (80, -100)), expr="happy", held="", flip=False, tilt=0):
    return mon("jupe", x, y, s, hands, expr, held, flip, tilt)

def bonk(x, y, s=.7, hands=((-80, -100), (80, -100)), expr="happy", held="", flip=False, tilt=0):
    return mon("bonk", x, y, s, hands, expr, held, flip, tilt)

def cookie(x, y, r=26):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d9a35a" {O4}/>' + "".join(f'<circle cx="{x + dx * r / 26:.0f}" cy="{y + dy * r / 26:.0f}" r="{4 * r / 26:.0f}" fill="#5a3a24"/>' for dx, dy in ((-10, -8), (8, -10), (0, 6), (12, 8), (-12, 10)))

def cookies_inner(x, y):
    return cookie(x - 40, y + 10) + cookie(x + 10, y - 14) + cookie(x + 40, y + 16, 22)

def mall_icon(x, y):
    return f'<rect x="{x - 50}" y="{y - 30}" width="100" height="60" fill="#ffd27a" {O4}/><path d="M{x - 56} {y - 30} H{x + 56} L{x + 40} {y - 52} H{x - 40} Z" fill="#ef4b3c" {O4}/>' + text(x, y + 10, "MALL", 22)

def skate_icon(x, y):
    return f'<path d="M{x - 60} {y + 30} Q{x - 60} {y - 30} {x - 20} {y - 30} H{x + 20} Q{x + 60} {y - 30} {x + 60} {y + 30} Z" fill="#c9d1d9" {O4}/><rect x="{x - 30}" y="{y - 46}" width="60" height="10" rx="5" fill="#7c4dff" {O4}/>'

def pigs_cows(x, y):
    return A.baby(x - 40, y + 30, .28, "cow") + A.baby(x + 50, y + 30, .26, "pig")

def farm_bg(sky="#dff3ff", gy=430):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + hills(gy - 40) + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#8bd46a"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="6"/>')

def porch():
    return (f'<rect width="600" height="600" fill="#fff4e0"/>' + "".join(f'<rect x="0" y="{y}" width="600" height="40" fill="{("#ffe0b0", "#ffd49a")[k % 2]}"/>' for k, y in enumerate(range(0, 460, 40)))
            + f'<rect x="380" y="120" width="160" height="140" rx="6" fill="#bfe6ff" {O}/><path d="M460 120 V260 M380 190 H540" stroke="{K}" stroke-width="5"/>'
            + f'<rect y="460" width="600" height="140" fill="#b07a4a"/><path d="M0 460 H600" stroke="{K}" stroke-width="6"/>' + "".join(f'<path d="M0 {y} H600" stroke="#8a5a33" stroke-width="3"/>' for y in (500, 540, 580)))

def street_stop():
    return street("#e3f4ff", 470) + house(20, 470, 170, 150, "#ffd27a", "#ef6f6c") + house(400, 470, 180, 160, "#cfe6ff", "#7c4dff")

def hay(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 Q-50 -40 -20 -50 Q0 -64 20 -50 Q50 -40 40 0 Z" fill="#f2c94c" {O4}/>' + "".join(f'<path d="M{dx} -40 l6 -20" stroke="#c9a020" stroke-width="3"/>' for dx in (-24, -8, 10, 26)) + '</g>'

def corn(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><ellipse rx="16" ry="34" fill="#ffd23f" {O4}/>' + "".join(f'<path d="M-12 {dy} H12" stroke="#d9a020" stroke-width="3"/>' for dy in (-20, -8, 4, 16)) + f'<path d="M0 34 Q-24 10 -18 -20 M0 34 Q24 10 18 -20" fill="none" stroke="#5bbf4a" stroke-width="6"/></g>'

def tireswing(x, top, y, rider="", c="#2b2118"):
    return part("tilt", f'<path d="M{x} {top} V{y - 110}" stroke="{K}" stroke-width="8"/>{rider}<ellipse cx="{x}" cy="{y - 60}" rx="70" ry="60" fill="none" stroke="{K}" stroke-width="40"/><ellipse cx="{x}" cy="{y - 60}" rx="70" ry="60" fill="none" stroke="#3d4b5c" stroke-width="28"/>', "50% 0%")

def bigtree(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-40" y="-420" width="80" height="420" fill="#8a5a33" {O}/><path d="M0 -330 L180 -380" stroke="{K}" stroke-width="40"/><path d="M0 -330 L180 -380" stroke="#8a5a33" stroke-width="28"/>' + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#4fae4a" {O}/>' for cx, cy, r in ((-60, -470, 110), (90, -480, 120), (20, -560, 110), (200, -430, 80))) + '</g>'

def growl(x, y):
    return part("bob", soundword(x, y, "GRRR", 34, "#fff36b", -8, "#ff8a1f"))

P = {}
# cover: Jupe and Bonk on the tire swing; chickens and a goat in the grass
P["cover"] = svg("#dff3ff", farm_bg() + barn(380, 430, 200, 170) + bigtree(130, 600, .95)
    + tireswing(301, 240, 520, jupe(301, 470, .42, ((-60, -150), (60, -150)), "proud")) + bonk(470, 600, .5, ((-120, -260), (120, -260)), "happy")
    + hen(70, 590, .45) + A.baby(560, 590, .28, "kid", True))

# p3 on the porch Jupe asks Bonk to come to her grandpa's farm; Bonk thinks of a mall and a skatepark
P["p3"] = svg("#fff4e0", porch() + thought(160, 110, 230, 140, mall_icon(110, 110) + skate_icon(220, 120), (180, 260))
    + bonk(170, 600, .78, ((-80, -100), (100, -220)), "look") + jupe(440, 600, .8, ((-130, -260), (80, -100)), "happy", flip=True))

# p4 at the bus stop: "there are cows and pigs"; Bonk is not sure about farms
P["p4"] = svg("#e3f4ff", street_stop() + busstop(540, 520, .9) + thought(170, 110, 220, 130, pigs_cows(170, 100), (210, 250))
    + bonk(180, 600, .72, ((40, -170), (-40, -170)), "upset") + jupe(400, 600, .74, ((-130, -260), (80, -100)), "happy", flip=True))

# p5 Jupe tells Bonk about Grandma's cookies; Bonk smiles at the thought
P["p5"] = svg("#e3f4ff", street_stop() + busstop(540, 520, .9) + thought(190, 110, 220, 130, cookies_inner(190, 110), (210, 250))
    + bonk(190, 600, .72, ((-130, -260), (130, -260)), "proud") + jupe(410, 600, .74, ((-80, -100), (80, -100)), "happy", flip=True))

# p6 the bus pulls in: ready?
P["p6"] = svg("#e3f4ff", street("#e3f4ff", 470) + house(400, 470, 190, 150, "#cfe6ff", "#7c4dff") + citybus(225, 560, 1.0, (), "#ffd23f", "#fff")
    + jupe(535, 600, .5, ((-130, -260), (80, -100)), "happy", flip=True) + bubble(480, 250, "Ready?", 34, "right"))

# p7 Bonk looks out of the bus window: hills, fences and horses go by
win = (f'<rect width="600" height="600" fill="#ffd23f"/><rect x="40" y="40" width="520" height="380" rx="30" fill="#bfe6ff" {O}/>'
       f'<clipPath id="buswin"><rect x="44" y="44" width="512" height="372" rx="28"/></clipPath><g clip-path="url(#buswin)">{hills(260)}<rect x="0" y="300" width="600" height="200" fill="#8bd46a"/>'
       + fence(330, gap=60) + horse(200, 300, .45) + horse(420, 290, .4, True) + smallcloud(450, 100, .8) + '</g>')
P["p7"] = svg("#ffd23f", win + f'<rect x="0" y="420" width="600" height="180" fill="#2f9be1"/><path d="M0 420 H600" stroke="{K}" stroke-width="6"/>'
    + bonk(130, 650, .8, ((60, -260), (90, -230)), "look") + f'<rect x="0" y="520" width="600" height="80" fill="#2f5bd9"/><path d="M0 520 H600" stroke="{K}" stroke-width="6"/>')

# p8 at the farm gate Grandpa says hello: just in time to help feed the animals
P["p8"] = svg("#dff3ff", farm_bg() + farmhouse(330, 430, 260, 170) + fence(470, gap=70)
    + grandpa(430, 600, .82, ((-150, -280), (80, -100)), "happy") + jupe(130, 600, .6, ((-80, -100), (80, -100)), "happy") + bonk(260, 600, .6, ((-120, -250), (80, -100)), "happy"))

# p9 feeding time: Bonk gives hay to a cow, Jupe gives corn to the pigs, the cats meow for dinner
P["p9"] = svg("#dff3ff", farm_bg() + barn(20, 430, 220, 170)
    + A.baby(200, 520, .5, "cow") + bonk(330, 600, .6, ((-140, -170), (80, -100)), "happy", held=hay(-140, -170, .9))
    + A.baby(470, 590, .35, "pig", True) + A.baby(560, 560, .3, "pig", True) + jupe(430, 600, .5, ((-90, -150), (60, -100)), "happy", held=corn(-90, -160, 1.1), flip=True)
    + sitcat(60, 590, .32) + sitcat(130, 595, .3, (), "#ef4b3c") + part("bob", text(80, 510, "meow!", 28, "#7c4dff")))

# p10 Jupe and Bonk on the tire swing near the barn; Bonk's tummy growls and he smells cookies
P["p10"] = svg("#dff3ff", farm_bg() + barn(380, 430, 200, 170) + bigtree(130, 600, .95)
    + tireswing(301, 240, 520, bonk(301, 470, .42, ((-60, -150), (60, -150)), "surprised")) + growl(470, 140)
    + thought(160, 110, 160, 100, cookies_inner(160, 110), (250, 250)) + jupe(500, 600, .5, ((-80, -100), (80, -100)), "happy", flip=True))

# p11 "I think it's time to feed someone else": the goats? the chickens?
P["p11"] = svg("#dff3ff", farm_bg() + fence(470, gap=70) + A.baby(470, 590, .4, "kid", True) + A.baby(560, 560, .3, "kid", True) + hen(90, 590, .45) + hen(170, 580, .38)
    + bonk(250, 600, .66, ((-80, -100), (100, -240)), "look") + jupe(390, 600, .6, ((-120, -260), (80, -100)), "happy", flip=True)
    + part("bob", text(470, 130, "?", 70, "#7c4dff")) + part("bob", text(120, 200, "?", 60, "#7c4dff")))

# p12 Grandma brings a plate of cookies: the monsters!  Bonk and Jupe munch happily
plate = f'<ellipse cx="0" cy="0" rx="90" ry="24" fill="#fff" {O4}/>' + cookies_inner(0, -18)
P["p12"] = svg("#fff4e0", porch() + grandma(440, 600, .85, ((-150, -250), (80, -100)), "happy", held=f'<g transform="translate(-150 -260)">{plate}</g>', flip=False)
    + bonk(130, 600, .62, ((40, -230), (-60, -100)), "chew", held=cookie(40, -240, 30)) + jupe(280, 600, .58, ((-40, -230), (60, -100)), "chew", held=cookie(-40, -240, 28)))

save("farm-friends", P)

"""The Cinnamon Bun Mystery — new pictures for Picture books 11th part 2 (our own drawings, not the book's).
Erica, her dad, her mom, Mr. Hoffman the baker, the lady in the polka-dot dress, the man, the boy, the woman on
the sidewalk and Mrs. Garcia are roster people with our own looks.
New: cinnamon buns (a sugar-glazed swirl), an empty bakery tray, a big paper bakery bag, a polka-dot dress, a black
motor scooter, a house with a driveway, a street corner with a turn arrow, an art center with a flag, a hall with
a doorway and cinnamon smell lines, an art room with easels and a tray of buns.
Borrowed, unchanged: bakery from make5_neighborhood.py, rider from make8_laws.py, easel from make_school.py
(through borrow11file).
From the shared library: person, chefhat, house, table, tree, bush, cloud, sun, think, wheel4, V.bike.
Moving parts: eyes blink, mouths talk, bike and scooter wheels spin, steam, smell lines and clouds drift.
The sun never moves."""
from b11lib import *

bakery = borrow11file("make5_neighborhood.py", ["bakery"])["bakery"]
rider = borrow11file("make8_laws.py", ["rider"])["rider"]
easel = borrow11file("make_school.py", ["easel"])["easel"]

ROSTER.update({
    "erica": (KD.P(style="long", hair="#c0582b", bow="#3fbf7f", shirt="#7c4dff"), SKINS["light"], dict(shirt="#7c4dff", pants="#2f6fd0", shoes="#ff5fa2")),
    "ericadad": (KD.P(style="short", hair="#c0582b", shirt="#3fae49", beard=True), SKINS["light"], dict(shirt="#3fae49", pants="#5a6f9a", shoes="#2b2b2b")),
    "ericamom": (KD.P(style="bun", hair="#c0582b", shirt="#ffd23f"), SKINS["light"], dict(shirt="#ffd23f", pants="#3f6fb5", shoes="#5a3a24")),
    "hoffman": (KD.P(style="bald", hair="#c9c9c9", shirt="#ffffff", moustache=True), SKINS["light"], dict(shirt="#ffffff", pants="#9aa3ad", shoes="#2b2b2b")),
    "dotlady": (KD.P(style="long", hair="#1f1a17", shirt="#2f6fd0"), SKINS["tan"], dict(shirt="#2f6fd0", pants="#2f6fd0", shoes="#ef4b3c")),
    "garcia": (KD.P(style="bun", hair="#1f1a17", shirt="#ff8a1f"), SKINS["tan"], dict(shirt="#ff8a1f", pants="#7c4dff", shoes="#2b2b2b")),
})
ERICA, DAD = "erica", "ericadad"


def bun(x, y, s=1):
    """a cinnamon bun: a brown swirl with white glaze"""
    return (f'<g transform="translate({x} {y}) scale({s})"><circle r="34" fill="#d9944a" {O4}/>'
            f'<path d="M0 0 m-4 0 a6 6 0 1 1 10 4 a14 14 0 1 1 -22 -10 a22 22 0 1 1 30 22" fill="none" stroke="#8a4a1a" stroke-width="5"/>'
            f'<path d="M-20 -20 q10 8 18 -2 M10 16 q8 6 16 -4" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/></g>')


def bunplate(x, y, n=4, s=.8):
    return f'<ellipse cx="{x}" cy="{y}" rx="{30 + 34 * n * s:.0f}" ry="18" fill="#fff" {O4}/>' + "".join(bun(x + (k - (n - 1) / 2) * 60 * s, y - 20 * s, s) for k in range(n))


def bag(x, y, s=1, empty=False):
    top = '<path d="M-60 -170 L-40 -190 L-20 -170 L0 -190 L20 -170 L40 -190 L60 -170" fill="none" stroke="#2b2118" stroke-width="4"/>' if empty else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 0 L-66 -170 H66 L60 0 Z" fill="#e8c890" {O}/>{top}'
            f'<circle cx="0" cy="-90" r="30" fill="#fff" {O4}/>{bun(0, -90, .6)}</g>')


def dots():
    """white polka dots on the lady's dress (body coordinates)"""
    return "".join(f'<circle cx="{dx}" cy="{dy}" r="9" fill="#fff"/>' for dx, dy in ((-40, -340), (20, -320), (-10, -280), (40, -260), (-50, -230), (10, -200), (-30, -150), (30, -120)))


def dress():
    return f'<path d="M-62 -380 L-110 -60 H110 L62 -380 Z" fill="#2f6fd0" {O}/>' + dots()


def dotlady(x, y, s=.5, expr="happy", **k):
    return person("dotlady", x, y, s, expr, over=dress(), **k)


def scooter(x, y, s=1, flip=False):
    """a small black motor scooter with a seat, side view facing right, wheels on y"""
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><path d="M-120 -40 Q-130 -110 -40 -110 H20 L60 -40 Z" fill="#2b2b3a" {O}/>'
            f'<rect x="-110" y="-140" width="100" height="26" rx="12" fill="#5a5f66" {O4}/><path d="M60 -40 L100 -200 M80 -200 H130" fill="none" stroke="{K}" stroke-width="14"/>'
            f'<path d="M20 -40 H110" stroke="#2b2b3a" stroke-width="20"/>' + wheel4(-90, -30, 30) + wheel4(110, -30, 30) + '</g>')


def street(gy=470):
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(330, 70, .5)) + sun(70, 70, 34)
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#c9d1d9"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>'
            f'<rect y="{gy + 50}" width="600" height="80" fill="#7d8794"/>')


def artcenter(x, y, w=360, h=300):
    return (f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="#ffe9c9" {O}/><rect x="{x - w / 2 - 10}" y="{y - h - 20}" width="{w + 20}" height="30" fill="#7c4dff" {O}/>'
            f'<rect x="{x - 50}" y="{y - 150}" width="100" height="150" fill="#ef4b3c" {O4}/>'
            + "".join(f'<rect x="{x + dx}" y="{y - 230}" width="70" height="60" fill="#cfeaff" {O4}/>' for dx in (-150, 80))
            + f'<g transform="translate({x - 120} {y - h - 20})"><path d="M0 0 V-70" stroke="{K}" stroke-width="6"/>'
            f'<path d="M0 -70 h50 v34 h-50 Z" fill="#ff5fa2" {O4}/><circle cx="16" cy="-56" r="6" fill="#ffd23f"/><circle cx="32" cy="-48" r="6" fill="#3fbf7f"/></g>')


def hall(door_x=470, smelly=True):
    smell = part("drift", "".join(f'<path d="M{door_x - 80 - 50 * k} {300 + 10 * k} q-15 -15 0 -30 q15 -15 0 -30" fill="none" stroke="#d9944a" stroke-width="7" stroke-linecap="round"/>' for k in range(3))) if smelly else ""
    return (f'<rect width="600" height="600" fill="#fff1d6"/><rect y="470" width="600" height="130" fill="#c9a77a"/><path d="M0 470 H600" stroke="{K}" stroke-width="5"/>'
            f'<rect x="{door_x - 60}" y="200" width="120" height="270" fill="#ffd27a" {O}/>{smell}')


def driveway():
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(130, 80, .5)) + sun(520, 80, 34)
            + f'<rect y="440" width="600" height="160" fill="#8bd46a"/><path d="M0 440 H600" stroke="{K}" stroke-width="5"/>'
            + house(150, 440, 220, 180, "#ffd27a", "#ef6f6c") + f'<path d="M220 440 L300 600 H470 L330 440 Z" fill="#c9d1d9" {O}/>')


def tray(x, y, w=180):
    """an empty bakery tray with a few crumbs"""
    return (f'<rect x="{x - w / 2}" y="{y - 14}" width="{w}" height="20" rx="6" fill="#c9ced6" {O}/>'
            + "".join(f'<circle cx="{x + cx}" cy="{y - 18}" r="3" fill="#d9944a"/>' for cx in (-40, -10, 30)))


def corner():
    """a street corner seen from above at an angle: the road turns right, with a turn arrow"""
    return (f'<rect width="600" height="600" fill="#8bd46a"/><path d="M-10 330 H340 V610 H500 V170 H-10 Z" fill="#7d8794" {O}/>'
            f'<path d="M-10 250 H420 V610" fill="none" stroke="#ffd23f" stroke-width="8" stroke-dasharray="40 30"/>'
            f'<path d="M150 290 H250 Q290 290 290 330 V380" fill="none" stroke="#fff" stroke-width="18"/><path d="M270 370 L290 410 L310 370 Z" fill="#fff"/>'
            + tree(80, 160, .5) + tree(560, 150, .45) + bush(220, 140, .6) + house(120, 600, 150, 130, "#bfe3ff", "#3fae49"))


P = {}
# cover: Erica holds a hot cinnamon bun outside the bakery
P["cover"] = svg("#bfe9ff", street() + bakery(150, 470) + person(ERICA, 420, 600, .52, "excited", over=bun(92, -260, 1.3)))

# p3 It is Saturday morning. Erica and her dad ride bikes to the bakery every Saturday. Erica always gets a hot cinnamon bun.
P["p3"] = svg("#bfe9ff", street() + bakery(250, 470) + rider(180, 580, ERICA, .34, "#7c4dff", "#ff5fa2") + rider(380, 580, DAD, .4, "#3fae49", "#2f9be1"))

# p4 "Bye, Mom," Erica says as she runs out the door. "See you later," Mom says.
P["p4"] = svg("#bfe9ff", driveway() + person("ericamom", 150, 520, .42, "happy", wave=True) + person(ERICA, 380, 600, .44, "excited", wave=True))

# p5 Erica's dad waits at the end of the drive with his bike. Erica jumps on her bike, and they ride to the bakery.
P["p5"] = svg("#bfe9ff", driveway() + rider(250, 560, ERICA, .32, "#7c4dff", "#ff5fa2") + person(DAD, 470, 600, .52, "happy", wave=True))

# p6 When they get there, Erica parks her bike. She runs inside ... "I'm so sorry," the baker says. "A lady just bought all the cinnamon buns."
shop6 = (f'<rect width="600" height="600" fill="#ffe9f0"/><rect x="40" y="80" width="520" height="40" fill="#ff5fa2" {O}/>'
         f'<rect x="60" y="150" width="300" height="16" rx="6" fill="#c98a4b" {O4}/>' + tray(210, 150))
P["p6"] = svg("#ffe9f0", shop6 + person("hoffman", 210, 470, .5, "sorry", hat=chefhat()) + f'<rect x="20" y="380" width="380" height="220" fill="#f2d7b0" {O}/>'
              + tray(210, 395, 220) + person(ERICA, 480, 600, .46, "scared"))

# p7 Erica runs out of the bakery. "Dad, someone bought all the cinnamon buns," ... "A lady with a big bag just came out of the bakery," says Dad.
P["p7"] = svg("#bfe9ff", street() + bakery(170, 470) + person(ERICA, 380, 600, .44, "sad") + person(DAD, 510, 600, .54, "happy"))

# p8 "She was wearing a polka-dot dress," says another man ... "I saw her go down the street on a black scooter," says a boy.
P["p8"] = svg("#bfe9ff", street() + person("ben", 90, 600, .5, "happy") + person(ERICA, 230, 600, .42, "sorry")
              + person("kai", 360, 600, .4, "excited", wave=True)
              + think(130, 130, 210, 150, dotlady(120, 210, .14) + bag(165, 205, .3), (90, 292))
              + scooter(530, 540, .3))

# p9 Erica and her dad ride after the lady on their bikes.
P["p9"] = svg("#bfe9ff", street() + tree(80, 470, .6) + bush(520, 480, .7) + rider(200, 580, ERICA, .34, "#7c4dff", "#ff5fa2") + rider(420, 580, DAD, .4, "#3fae49", "#2f9be1"))

# p10 Soon, they ride past a woman on the sidewalk. Erica asks, "Did you see a lady in a polka-dot dress?" "She turned right at the corner," ...
P["p10"] = svg("#bfe9ff", street() + person("aunt", 480, 510, .4, "happy", wave=True) + rider(150, 590, ERICA, .32, "#7c4dff", "#ff5fa2")
               + rider(330, 590, DAD, .38, "#3fae49", "#2f9be1"))

# p11 Erica and her dad turn right at the corner.
P["p11"] = svg("#8bd46a", corner() + rider(150, 320, ERICA, .22, "#7c4dff", "#ff5fa2") + rider(400, 330, DAD, .26, "#3fae49", "#2f9be1"))

# p12 They see a black scooter in front of the art center. They park their bikes next to it.
P["p12"] = svg("#bfe9ff", street() + artcenter(300, 470) + scooter(160, 560, .45) + V.bike(370, 560, .4, "#7c4dff") + V.bike(480, 560, .45, "#3fae49"))

# p13 They go inside and see a bag on a table. "That looks like a bag from the bakery," Erica says. "I think you're right," says Dad.
P["p13"] = svg("#fff1d6", hall(520, False) + table(250, 600, 260, 150) + bag(250, 450, .8) + person(ERICA, 80, 600, .42, "excited") + person(DAD, 420, 600, .52, "happy"))

# p14 The bag is empty. "We'll have to use our noses to find the cinnamon buns," Dad says. Erica smells the smell of cinnamon coming from a room down the hall.
P["p14"] = svg("#fff1d6", hall(480) + table(120, 600, 200, 150) + bag(120, 450, .6, empty=True) + person(ERICA, 280, 600, .44, "happy") + person(DAD, 160, 600, .5, "happy"))

# p15 Erica walks into the room. "Hello, Erica," says Mrs. Garcia ... "Help yourself to a cinnamon bun," ... "Then come help us paint." ...
P["p15"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/><rect y="470" width="600" height="130" fill="#c9a77a"/><path d="M0 470 H600" stroke="{K}" stroke-width="5"/>'
               + easel(110, 470, .7, f'<circle cx="0" cy="-250" r="40" fill="#ffd23f"/>') + easel(510, 470, .7, f'<path d="M-80 -180 L0 -300 L80 -180 Z" fill="#3fbf7f"/>')
               + table(330, 600, 260, 150) + bunplate(330, 440, 4, .7) + person("garcia", 470, 600, .52, "happy", wave=True)
               + person(ERICA, 140, 600, .44, "excited", over=bun(92, -260, 1)))

save("the-cinnamon-bun-mystery", P)

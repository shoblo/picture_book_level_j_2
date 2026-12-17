"""How Glooskap Found Summer — new pictures for Picture books 10th part 1 (our own drawings, not the book's).
Glooskap, Summer and the giant Winter are new roster people with our own looks: Glooskap in a fringed buckskin
tunic, Summer in a yellow dress with a crown of flowers, Winter a tall pale-blue giant with white hair and a
fur-trimmed coat. Borrowed, unchanged: igloo from make_hotcold.py (Winter's house of ice).
From the shared library: person, cornstalk, flower, pine, sun, cloud, greycloud, hills, notes, zzz.
New: a loon (Glooskap's bird) standing or flying, dome bark houses with or without snow, a crown of flowers,
fur trim, fringes, footprints in the snow, the inside of the ice house, drips, tears that run into a river.
Moving parts: eyes blink, wings flap, snowflakes and drips twinkle, notes bob, the wind swirls drift.
The sun never moves."""
from b10lib import *

igloo = borrow10("make_hotcold.py", ["igloo"])["igloo"]

ROSTER.update({
    "glooskap": (KD.P(style="long", hair="#1f1a17", shirt="#c99a62"), SKINS["brown"], dict(shirt="#c99a62", pants="#8a5a34", shoes="#6b4a33")),
    "summer": (KD.P(style="long", hair="#1f1a17", shirt="#ffd66b"), SKINS["brown"], dict(shirt="#ffd66b", pants="#ffd66b", shoes="#c98a4b")),
    "winter": (KD.P(style="long", hair="#f4f8ff", shirt="#dbe8f6"), "#c8dbef", dict(shirt="#dbe8f6", pants="#9fb6d0", shoes="#6f86a6")),
})
SNOW = "#f4f8ff"


def crown():
    """a crown of little flowers for person(hat=...) (head coordinates, head radius 98)"""
    pts = [(-84, -54), (-56, -80), (-20, -94), (20, -94), (56, -80), (84, -54)]
    cols = ["#ff5fa2", "#7c4dff", "#ffffff", "#ff5fa2", "#7c4dff", "#ffffff"]
    return f'<path d="M-90 -46 Q0 -126 90 -46" fill="none" stroke="#3f8f3a" stroke-width="8"/>' + "".join(
        "".join(f'<circle cx="{x + 9 * math.cos(a):.0f}" cy="{y + 9 * math.sin(a):.0f}" r="7" fill="{c}" {O4}/>' for a in (0, 1.6, 3.2, 4.8)) + f'<circle cx="{x}" cy="{y}" r="6" fill="#ffd23f"/>'
        for (x, y), c in zip(pts, cols))


def fringe(c="#8a5a34"):
    """a fringe and stitched yoke on a tunic for person(over=...) (body coordinates)"""
    return (f'<path d="M-60 -392 L-40 -360 L-20 -392 L0 -360 L20 -392 L40 -360 L60 -392" fill="none" stroke="#b5452a" stroke-width="6"/>'
            + "".join(f'<path d="M{fx} -262 v26" stroke="{c}" stroke-width="5" stroke-linecap="round"/>' for fx in range(-70, 80, 14)))


def furtrim():
    """white fur at the collar and cuffs of Winter's coat (body coordinates)"""
    return (f'<ellipse cx="0" cy="-404" rx="80" ry="22" fill="#ffffff" {O4}/>'
            f'<circle cx="-92" cy="-240" r="22" fill="#ffffff" {O4}/><circle cx="92" cy="-240" r="22" fill="#ffffff" {O4}/>')


def glooskap(x, y, s=.6, expr="happy", wave=False):
    return person("glooskap", x, y, s, expr, over=fringe(), wave=wave)


def summer(x, y, s=.6, expr="happy", wave=True):
    return person("summer", x, y, s, expr, hat=crown(), over=fringe("#c98a4b"), wave=wave)


def winter(x, y, s=.9, expr="happy", wave=False):
    return person("winter", x, y, s, expr, over=furtrim(), wave=wave)


def loon(x, y, s=1, fly=False, flip=False):
    """Glooskap's bird: a loon, black head with a red eye, chequered back; feet at y when standing, facing right"""
    f = -1 if flip else 1
    wing = (part("flap", f'<path d="M-10 -60 Q-60 -150 -120 -130 Q-80 -90 -40 -50 Z" fill="#2b2b2b" {O4}/>', "100% 100%") if fly
            else f'<path d="M-70 -50 Q-20 -86 40 -60 Q-10 -36 -70 -50 Z" fill="#2b2b2b" {O4}/>')
    dots = "".join(f'<circle cx="{dx}" cy="{dy}" r="4" fill="#fff"/>' for dx, dy in ((-50, -56), (-30, -62), (-10, -64), (10, -60), (-40, -44), (-20, -48), (0, -48)))
    legs = "" if fly else f'<path d="M-10 -20 V0 M10 -20 V0" stroke="{K}" stroke-width="6"/>'
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">' + legs
            + f'<path d="M-90 -40 Q-60 -80 20 -70 Q70 -64 70 -36 Q40 -10 -40 -16 Q-80 -20 -90 -40 Z" fill="#2b2b2b" {O4}/>'
            + f'<path d="M-60 -26 Q0 -10 60 -34" fill="none" stroke="#ffffff" stroke-width="10"/>' + dots + wing
            + f'<path d="M50 -60 Q60 -100 90 -100 Q114 -100 114 -80 Q110 -64 80 -62 Z" fill="#1f3a2a" {O4}/>'
            + f'<path d="M110 -84 L150 -78 L110 -72 Z" fill="#2b2b2b" {O4}/><circle cx="96" cy="-86" r="6" fill="#d9302a"/>'
            + f'<path d="M64 -66 Q80 -60 98 -66" fill="none" stroke="#fff" stroke-width="4"/></g>')


def domehouse(x, y, s=1, snow=True):
    """a round bark-covered house (bottom middle x, y) with a dark door; snow=True puts a cap of snow on top"""
    cap = f'<path d="M-104 -60 Q-90 -150 0 -152 Q90 -150 104 -60 Q80 -84 50 -70 Q20 -96 -10 -76 Q-50 -96 -104 -60 Z" fill="{SNOW}" {O4}/>' if snow else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-120 0 Q-120 -150 0 -150 Q120 -150 120 0 Z" fill="#a8783e" {O}/>'
            f'<path d="M-110 -50 Q0 -70 110 -50 M-90 -100 Q0 -118 90 -100" fill="none" stroke="#7a5428" stroke-width="5"/>'
            f'<path d="M-28 0 V-60 Q0 -80 28 -60 V0 Z" fill="#4a3018" {O4}/>' + cap + '</g>')


def flakes(pts, s=1):
    return "".join(part("twinkle", f'<g transform="translate({x} {y}) scale({s})"><path d="M-10 0 H10 M0 -10 V10 M-7 -7 L7 7 M-7 7 L7 -7" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/></g>') for x, y in pts)


def bluflakes(pts, s=1):
    """snowflakes that show on a light background"""
    return "".join(part("twinkle", f'<g transform="translate({x} {y}) scale({s})"><path d="M-10 0 H10 M0 -10 V10 M-7 -7 L7 7 M-7 7 L7 -7" stroke="#6f86a6" stroke-width="4" stroke-linecap="round"/></g>') for x, y in pts)


def steps(pts):
    """footprints in the snow"""
    return "".join(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="6" fill="#c9d6e6"/>' for x, y in pts)


def snowland(y=420):
    return (f'<rect width="600" height="600" fill="#dfe7f2"/>' + greycloud(140, 80, 1) + greycloud(470, 110, .8)
            + f'<path d="M0 {y} Q160 {y - 40} 320 {y - 10} T600 {y - 20} V600 H0 Z" fill="{SNOW}" {O}/>')


def deadcorn(x, y, s=1):
    """a bent, frozen brown corn stalk poking out of the snow"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 Q4 -80 -20 -150" fill="none" stroke="#8a6a3a" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M2 -50 Q30 -70 40 -40 M-6 -100 Q-40 -110 -46 -80" fill="none" stroke="#8a6a3a" stroke-width="7" stroke-linecap="round"/>'
            f'<ellipse cx="-22" cy="-156" rx="16" ry="8" fill="{SNOW}" {O4}/></g>')


def summerland(y=440):
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(510, 90, 46) + cloud(170, 90, .8) + hills(y))


def iceroom():
    """inside Winter's house of ice: walls of pale blue blocks and a snowy floor"""
    blocks = "".join(f'<rect x="{bx + (30 if row % 2 else 0)}" y="{row * 70}" width="120" height="70" fill="#e3eefa" stroke="#a9c1dd" stroke-width="4"/>'
                     for row in range(7) for bx in range(-60, 600, 120))
    return f'<rect width="600" height="600" fill="#e3eefa"/>' + blocks + f'<rect y="500" width="600" height="110" fill="{SNOW}" {O}/>'


def drips(pts):
    return "".join(part("twinkle", f'<path d="M{x} {y} q-10 16 0 24 q10 -8 0 -24 Z" fill="#6ec3ff" stroke="#2f7de1" stroke-width="3"/>') for x, y in pts)


def swirl(x, y, s=1):
    return part("drift", f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 0 Q-40 -60 20 -30 Q60 -10 30 20 Q0 40 -10 10" fill="none" stroke="#ffffff" stroke-width="10" stroke-linecap="round"/></g>')


P = {}

# cover: Summer dances in the warm field
P["cover"] = svg("#bfe9ff", summerland(430) + flower(80, 560, .9, "#ff5fa2") + flower(170, 590, .7, "#7c4dff") + flower(450, 580, .8, "#ffd23f") + flower(540, 560, .9, "#ff5fa2")
    + summer(300, 600, .62, "happy"))

# p3 Long ago, it grew very cold. Ice and snow covered the land. Corn could not grow. Glooskap had to do something.
P["p3"] = svg("#dfe7f2", snowland(400) + domehouse(110, 420, .8) + domehouse(260, 400, .6) + pine(560, 400, .7, "#3f7f4a")
    + deadcorn(360, 520, .8) + deadcorn(420, 540, .7) + deadcorn(480, 520, .8)
    + glooskap(190, 600, .48, "sorry") + flakes([(60, 180), (200, 240), (330, 160), (430, 230), (560, 200), (300, 300)]))

# p4 Glooskap went far to the north ... white with snow ... a house made of ice. A giant named Winter lived there.
P["p4"] = svg("#dfe7f2", snowland(380) + igloo(440, 440, 1.1) + steps([(60, 560), (100, 540), (130, 520), (170, 500)])
    + glooskap(220, 540, .36, "scared") + loon(120, 160, .7, fly=True) + flakes([(60, 260), (300, 200), (560, 250), (360, 320)]))

# p5 Winter invited Glooskap inside and began to tell stories. Glooskap fell asleep under Winter's spell. But his bird woke him up.
P["p5"] = svg("#e3eefa", iceroom() + winter(170, 600, .72, "happy") + glooskap(440, 600, .5, "sleepy") + zzz(530, 200, .8)
    + loon(320, 200, .6, fly=True) + bluflakes([(60, 60), (300, 80), (560, 90)]))

# p6 "Go south, Glooskap!" said the bird. "You will find a woman who can help you." He came to a land that was warm and sunny.
P["p6"] = svg("#dfe7f2", f'<rect width="600" height="600" fill="#dfe7f2"/><rect x="330" width="270" height="600" fill="#bfe9ff"/>' + sun(510, 100, 44)
    + f'<rect y="440" width="330" height="170" fill="{SNOW}" {O}/><rect x="330" y="440" width="270" height="170" fill="#8bd46a" {O}/>'
    + flower(420, 560, .7, "#ff5fa2") + flower(530, 580, .6, "#ffd23f")
    + glooskap(200, 600, .55, "happy") + loon(430, 470, .8, flip=True) + bluflakes([(60, 90), (200, 60), (280, 200)]))

# p7 Grass grew and flowers bloomed. Glooskap saw Summer dancing in the field. She had a crown of flowers in her hair.
P["p7"] = svg("#bfe9ff", summerland(430) + flower(60, 580, .8, "#ff5fa2") + flower(250, 590, .6, "#ffd23f") + flower(520, 590, .8, "#7c4dff")
    + summer(380, 600, .6, "happy") + glooskap(130, 600, .45, "happy"))

# p8 Glooskap asked Summer to come north. She came with him to Winter's house of ice. Winter invited them in. He told stories again.
P["p8"] = svg("#dfe7f2", snowland(380) + igloo(480, 460, 1.0) + winter(340, 600, .52, "happy", wave=True)
    + glooskap(110, 600, .42, "happy") + summer(230, 600, .42, "happy", wave=False))

# p9 But Winter's spells did not work on Summer. She sang her own spell. The house of ice began to melt. "I am stronger than you."
P["p9"] = svg("#e3eefa", iceroom() + winter(170, 600, .72, "scared") + summer(440, 600, .52, "happy")
    + notes([(360, 160, 1), (520, 120, .9), (560, 220, 1.1)], "#ff5fa2") + drips([(60, 60), (150, 40), (260, 70), (380, 50), (500, 40)])
    + f'<ellipse cx="300" cy="560" rx="120" ry="18" fill="#9fd8ff" {O4}/>')

# p10 "You must leave this land." Old Winter cried. His tears became rivers of melted snow. The corn grew. The flowers bloomed again.
P["p10"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(520, 80, 40) + f'<rect y="380" width="600" height="230" fill="#8bd46a" {O}/>'
    + f'<path d="M150 600 Q200 520 320 500 Q460 480 600 420 V480 Q470 530 340 550 Q240 570 230 600 Z" fill="#5aa9e6" {O}/>'
    + cornstalk(420, 470, 200, .8) + cornstalk(490, 460, 220, .8) + cornstalk(560, 470, 200, .8)
    + flower(330, 470, .6, "#ff5fa2") + flower(90, 560, .6, "#ffd23f")
    + winter(140, 560, .45, "sad"))

# p11 Summer spoke to Winter. "You will live in the north. You may visit the other lands. But in the spring, I will make you leave."
P["p11"] = svg("#bfe9ff", f'<rect width="300" height="600" fill="#ffe8b8"/><rect x="300" width="300" height="600" fill="#dfe7f2"/>'
    + f'<rect y="470" width="300" height="140" fill="#8bd46a" {O}/><rect x="300" y="470" width="300" height="140" fill="{SNOW}" {O}/>'
    + flower(60, 560, .6, "#ff5fa2") + flower(250, 580, .5, "#7c4dff")
    + summer(160, 600, .55, "happy") + winter(440, 600, .55, "sorry") + bluflakes([(360, 90), (480, 60), (560, 160), (330, 220)]))

# p12 Since that day Winter rules for part of the year. But every spring Summer drives him away. But spring will always come.
P["p12"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(110, 90, 42)
    + f'<path d="M0 420 Q200 360 340 410 V600 H0 Z" fill="#8bd46a" {O}/>'
    + f'<path d="M340 410 Q470 360 600 390 V600 H340 Z" fill="{SNOW}" {O}/><rect x="340" width="260" height="400" fill="#dfe7f2" opacity=".5"/>'
    + domehouse(110, 500, .7, snow=False) + domehouse(240, 480, .55, snow=False) + pine(420, 450, .6, "#3f7f4a") + pine(540, 460, .7, "#3f7f4a")
    + flower(60, 560, .6, "#ff5fa2") + flower(300, 570, .5, "#ffd23f")
    + swirl(470, 220, 1.1) + swirl(540, 320, .8) + bluflakes([(400, 120), (520, 100), (580, 220)]))

save("how-glooskap-found-summer", P)

"""Number Twelve — new pictures for Picture books 11th part 2 (our own drawings; the book has photographs).
New: a big friendly 12, a year of twelve month squares, a twelve-inch ruler, an open hand with its twelve finger
parts marked (dots light up while counting), a long-ago farmer with goats and a pile of bricks, a row of twelve
thumbs, a carrying stick with twelve notches, a stick-and-shadow sundial, a box of twelve pencils, a box of twelve
doughnuts, a carton of twelve eggs.
Borrowed, unchanged: goat9 from make9_goats.py, sheep from make5_clouds.py, donut from make7_superzero.py,
pencil from make6_readyschool.py (through borrow11file).
From the shared library: person, clockface, hen, cloud, sun, text.
Counted finger parts are filled red.  Moving parts: eyes blink, tails wag, clouds drift.  The sun never moves."""
import math
from b11lib import *

goat9 = borrow11file("make9_goats.py", ["goat9"])["goat9"]
sheep = borrow11file("make5_clouds.py", ["sheep"])["sheep"]
donut = borrow11file("make7_superzero.py", ["donut"])["donut"]
pencil = borrow11file("make6_readyschool.py", ["pencil"])["pencil"]

SKIN = "#f2c49a"


def big12(x, y, s=1, c="#ef4b3c"):
    return text(x, y, "12", int(220 * s), c, extra=f'stroke="{K}" stroke-width="{int(8 * s)}" paint-order="stroke"')


def months(x, y, cell=56):
    """twelve little month squares in 3 rows of 4, each with a coloured top"""
    cols = ("#ef4b3c", "#ff8a1f", "#ffd23f", "#3fbf7f", "#2f9be1", "#7c4dff")
    return "".join(f'<rect x="{x + (k % 4) * (cell + 10)}" y="{y + (k // 4) * (cell + 10)}" width="{cell}" height="{cell}" rx="6" fill="#fff" {O4}/>'
                   f'<rect x="{x + (k % 4) * (cell + 10)}" y="{y + (k // 4) * (cell + 10)}" width="{cell}" height="14" rx="4" fill="{cols[k % 6]}" {O4}/>'
                   for k in range(12))


def ruler(x, y, w=360, rot=0):
    step = w / 12
    ticks = "".join(f'<path d="M{x + step * k:.0f} {y} v{24 if k % 3 == 0 else 14}" stroke="{K}" stroke-width="4"/>' for k in range(1, 12))
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x}" y="{y}" width="{w}" height="56" rx="6" fill="#ffd23f" {O}/>{ticks}'
            + "".join(f'<circle cx="{x + step * k - step / 2:.0f}" cy="{y + 42}" r="4" fill="{K}"/>' for k in range(1, 13)) + '</g>')


def hand(x, y, s=1, lit=0, pointer=False):
    """an open left hand, palm towards us, wrist at x,y; the twelve finger parts are marked with dots, the first
    `lit` of them filled (counted); pointer=True adds the other hand's thumb touching the next part"""
    fingers = ((-75, 150, -8), (-25, 175, -2), (25, 168, 3), (72, 135, 9))
    g, n = [], 0
    for fx, fl, rot in fingers:
        g.append(f'<g transform="rotate({rot} {fx} -150)"><rect x="{fx - 22}" y="{-150 - fl}" width="44" height="{fl + 20}" rx="22" fill="{SKIN}" {O}/>')
        for j in range(3):
            yy = -150 - fl + 14 + j * (fl / 3)
            if j:
                g.append(f'<path d="M{fx - 14} {yy - 6:.0f} h28" stroke="#c98a5a" stroke-width="4"/>')
            g.append(f'<circle cx="{fx}" cy="{yy + fl / 6 - 8:.0f}" r="9" fill="{"#ef4b3c" if n < lit else "#fff"}" stroke="{K}" stroke-width="3"/>')
            n += 1
        g.append('</g>')
    palm = f'<path d="M-100 -150 Q-110 -40 -60 0 H60 Q110 -40 100 -150 Z" fill="{SKIN}" {O}/>'
    thumb = f'<path d="M-96 -80 Q-170 -110 -170 -170 Q-150 -190 -130 -160 Q-110 -120 -80 -120 Z" fill="{SKIN}" {O}/>'
    other = (f'<path d="M330 60 Q220 -60 62 -262 Q48 -286 70 -292 Q88 -288 96 -268 Q250 -80 370 20 Z" fill="{SKIN}" {O}/>' if pointer else "")
    return f'<g transform="translate({x} {y}) scale({s})">{thumb}{palm}{"".join(g)}{other}</g>'


def bricks(x, y, s=1):
    return "".join(f'<rect x="{x + (k % 3) * 50 * s + (25 * s if (k // 3) % 2 else 0):.0f}" y="{y - (k // 3 + 1) * 26 * s:.0f}" width="{48 * s:.0f}" height="{24 * s:.0f}" fill="#c9502c" {O4}/>' for k in range(8))


def outdoors(gy=470, sky="#bfe9ff"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + part("drift", cloud(130, 80, .5)) + sun(520, 80, 34)
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#8bd46a"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>')


def oldfarmer(x, y, s=.55, expr="happy", **k):
    return person("grandpa", x, y, s, expr, colors=dict(shirt="#c98a4b", pants="#8a5a33", shoes="#5a3a24"), **k)


def thumbs(x, y, n=12, w=40):
    return "".join(f'<g transform="translate({x + k * w} {y})"><rect x="-18" y="-60" width="36" height="70" rx="18" fill="{SKIN}" {O4}/>'
                   f'<ellipse cx="0" cy="-44" rx="11" ry="13" fill="#ffe4e8" stroke="#c98a5a" stroke-width="2"/></g>' for k in range(n))


def notchstick(x, y, w=420, rot=0):
    notches = "".join(f'<path d="M{x + 20 + k * (w - 40) / 11:.0f} {y - 14} v18" stroke="{K}" stroke-width="5"/>' for k in range(12))
    return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x}" y="{y - 16}" width="{w}" height="28" rx="14" fill="#c98a4b" {O}/>{notches}</g>')


def sundial(x, y, s=1):
    marks = "".join(f'<path d="M0 0 L{140 * math.cos(math.radians(a)):.0f} {-50 * math.sin(math.radians(a)):.0f}" stroke="#9aa3ad" stroke-width="4"/>' for a in range(15, 180, 15))
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="160" ry="60" fill="#e8e8e8" {O}/>{marks}'
            f'<path d="M0 0 L-90 -10" stroke="#5a5f66" stroke-width="16" stroke-linecap="round"/><path d="M0 0 L40 -110 L50 0 Z" fill="#c9a060" {O}/></g>')


def box(x, y, w, h, c="#2f9be1"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{c}" {O}/>'


def eggs12(x, y):
    tray = f'<rect x="{x}" y="{y}" width="260" height="110" rx="12" fill="#d9c49a" {O}/>'
    return tray + "".join(f'<ellipse cx="{x + 30 + (k % 6) * 40}" cy="{y + 32 + (k // 6) * 46}" rx="17" ry="21" fill="#fff8ea" {O4}/>' for k in range(12))


def donuts12(x, y):
    return box(x, y, 300, 140, "#ffb3c7") + "".join(donut(x + 40 + (k % 6) * 44, y + 38 + (k // 6) * 64, .5, ("#ff8fb1", "#7a4a22", "#fff1d6")[k % 3]) for k in range(12))


def pencils12(x, y):
    cols = ("#ffd23f", "#ef4b3c", "#2f9be1", "#3fbf7f")
    return box(x, y, 230, 190, "#7c4dff") + "".join(pencil(x + 40 + (k % 6) * 30, y + 95, .9, -90, cols[k % 4]) for k in range(12))


P = {}
# cover: a big 12 with a clock, a ruler and a dozen eggs
P["cover"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + big12(300, 400, 1.2) + clockface(110, 120, 70, 12, 0)
                 + ruler(120, 470, 360) + eggs12(300, 60))

# p3 Number Twelve Is Everywhere! We use the number twelve ... count things, measure length, and tell time.
P["p3"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + big12(300, 330, 1.1, "#2f9be1") + clockface(470, 140, 80, 3, 0)
              + ruler(60, 470, 300, -8) + f'<g transform="translate(130 150) scale(.5)">{months(-140, -100)}</g>')

# p4 Did you ever wonder why a year has twelve months? A ruler has twelve inches? A clock has twelve hours?
P["p4"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + months(40, 60, 60) + clockface(450, 160, 100, 12, 0) + ruler(60, 420, 480))

# p5 How We Learned to Count. Long ago, people needed an easy way to count things. How many goats? How many bricks?
P["p5"] = svg("#bfe9ff", outdoors() + oldfarmer(140, 600, .56, "sorry") + goat9(330, 560, .32) + goat9(450, 590, .3, flip=True)
              + bricks(410, 470, 1.1) + text(250, 220, "?", 110, "#ef4b3c") + text(470, 300, "?", 80, "#2f9be1"))

# p6 They didn't have pencils, but they always had their fingers. How could their fingers help them count things?
P["p6"] = svg("#bfe9ff", outdoors() + oldfarmer(160, 600, .6, "happy", wave=True) + goat9(420, 590, .34, flip=True) + text(300, 180, "?", 100, "#7c4dff"))

# p7 Your hand has four fingers and one thumb. Fingers bend into three parts. All of your finger parts add up to—twelve!
P["p7"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + hand(300, 560, 1.25, lit=12))

# p8 To learn how people counted, use the thumb of your other hand. Count the parts of each finger. One, two, three ...
P["p8"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + hand(260, 560, 1.2, lit=6, pointer=True))

# p9 Using their fingers, people could count their farm animals ... six chickens, three sheep, and three goats ... twelve!
P["p9"] = svg("#bfe9ff", outdoors(440) + "".join(hen(60 + k * 90, 500, .35, k % 2 == 1) for k in range(6))
              + "".join(sheep(90 + k * 110, 590, .35) for k in range(3)) + "".join(goat9(400 + k * 70, 600, .2) for k in range(3)))

# p10 When their animals had babies, it was easy to count them, too. Using both hands ... twenty-four is two twelves!
P["p10"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + hand(170, 560, .85, lit=12)
               + f'<g transform="translate(430 560) scale(-.85 .85)">{hand(0, 0, 1, lit=12)}</g>')

# p11 A Ruler Is Twelve Thumbs Long. ... An inch was the width of an adult man's thumb. A foot was twelve thumbs long.
P["p11"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + thumbs(80, 300, 12, 40) + ruler(60, 380, 480))

# p12 Soon, people cut twelve marks for thumb widths on a stick ... That stick was the first kind of twelve-inch ruler!
P["p12"] = svg("#bfe9ff", outdoors() + oldfarmer(380, 600, .62, "happy", over=notchstick(-420, -226, 520)))

# p13 Twelve Hours in a Day. People used the number twelve to divide their days into parts, or hours ... a sundial ...
P["p13"] = svg("#bfe9ff", outdoors() + sundial(300, 520, 1.2) + clockface(110, 220, 70, 12, 0))

# p14 Twelve things are also called a dozen. We buy a dozen pencils in a box ... doughnuts ... eggs ...
P["p14"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + pencils12(40, 60) + eggs12(310, 100) + donuts12(150, 360))

save("number-twelve", P)

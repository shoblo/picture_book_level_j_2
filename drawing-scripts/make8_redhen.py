"""The Little Red Hen — new pictures for Picture books 8th.
The hen is b3lib's hen coloured red, wearing a little blue apron with white dots (no hat, unlike the book).
Her friends: a sleepy gray cat (b4lib sidecat, curled up with Zzz), a busy dog (b4lib runpup, always running
off with a ball) and a chewing cow (cow8 from make8_food, munching grass).  Each step happens in a new spot
on the farm: the seed bed, the wheat field, the mill shed and the kitchen.
Moving parts: eyes blink, the hen's tail wags and wing flaps, Zzz and the bread smell drift,
the mill wheel spins, wheat sways (tilt)."""
from b8lib import *

cow8 = borrow8("make8_food.py", ["cow8"])["cow8"]
wheat = borrow8("make6_countryanimals.py", ["wheat"])["wheat"]

RED = "#d0402a"

def apron():
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#fff"/>' for x, y in ((14, -66), (32, -54), (22, -40)))
    return f'<path d="M4 -78 Q30 -84 52 -72 Q54 -44 36 -30 Q16 -28 8 -44 Z" fill="#2f9be1" {O4}/><path d="M6 -78 Q30 -96 54 -74" fill="none" stroke="#2f9be1" stroke-width="5"/>' + dots

def redhen(x, y, s=.9, flip=False, held=""):
    f = -1 if flip else 1
    return hen(x, y, s, flip, RED) + f'<g transform="translate({x} {y}) scale({s * f} {s})">{apron()}{held}</g>'

def sleepycat(x, y, s=.6):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-40" rx="80" ry="40" fill="#9aa3ad" {O}/><circle cx="60" cy="-56" r="34" fill="#9aa3ad" {O}/>'
            f'<path d="M40 -84 l-4 -26 l20 16 M76 -84 l6 -26 l-20 16" fill="#9aa3ad" stroke="{K}" stroke-width="4"/><path d="M44 -58 q8 6 16 0 M66 -58 q8 6 16 0" fill="none" stroke="{K}" stroke-width="4"/>'
            f'<path d="M-80 -30 Q-110 0 -50 -6" fill="none" stroke="{K}" stroke-width="18" stroke-linecap="round"/><path d="M-80 -30 Q-110 0 -50 -6" fill="none" stroke="#9aa3ad" stroke-width="10" stroke-linecap="round"/>'
            + "".join(f'<path d="M{dx} -76 q8 14 0 28" fill="none" stroke="#5d6670" stroke-width="6"/>' for dx in (-40, -16, 8)) + "</g>"
            + part("drift", text(x + 30 * s * 3, y - 140 * s, "z z", 36, "#7c4dff")))

def busydog(x, y, s=.8, flip=False):
    ball = f'<circle cx="{x + (90 if not flip else -90) * s}" cy="{y - 20}" r="16" fill="#c8f03a" {O4}/>'
    return runpup(x, y, s, flip=flip) + ball

def chewcow(x, y, s=.45, flip=False):
    grass = f'<path d="M{x + (-100 if not flip else 100) * s} {y - 150 * s} l-14 26 l10 -4 l2 20" fill="none" stroke="#3fae49" stroke-width="5"/>'
    return cow8(x, y, s, "beef", flip) + grass

def farm(sky="#cfeeff"):
    barn = (f'<rect x="420" y="220" width="160" height="200" fill="#c0392b" {O}/><path d="M400 222 L500 140 L600 222 Z" fill="#8a2a1a" {O}/>'
            f'<path d="M460 420 V320 H540 V420 M460 320 L540 420 M540 320 L460 420" fill="none" stroke="#fff" stroke-width="8"/>')
    fence = "".join(f'<rect x="{x}" y="360" width="14" height="80" fill="#fff" {O4}/>' for x in range(10, 400, 50)) + f'<path d="M0 380 H400 M0 410 H400" stroke="#fff" stroke-width="10"/><path d="M0 380 H400 M0 410 H400" fill="none" stroke="{K}" stroke-width="2"/>'
    return (f'<rect width="600" height="600" fill="{sky}"/>' + sun(80, 80, 34) + cloud(260, 70, .7) + barn
            + f'<path d="M-10 420 H610 V610 H-10 Z" fill="#8bd46a" {O}/>' + fence)

def seedbed(x, y, w=260):
    return f'<rect x="{x - w / 2}" y="{y - 30}" width="{w}" height="60" rx="10" fill="#8a5a33" {O}/>' + "".join(f'<path d="M{x - w / 2 + 20} {y + k} H{x + w / 2 - 20}" stroke="#6b4426" stroke-width="5"/>' for k in (-14, 0, 14))

def seedbag(hx, hy):
    return f'<path d="M{hx - 22} {hy} Q{hx - 30} {hy - 50} {hx - 14} {hy - 60} H{hx + 14} Q{hx + 30} {hy - 50} {hx + 22} {hy} Z" fill="#f2d48a" {O4}/>' + text(hx, hy - 22, "seeds", 13, "#7a4a22")

def sprouts(x, y, w=260):
    return part("tilt", "".join(f'<path d="M{sx} {y} v-20 M{sx} {y - 12} q-12 -8 -16 -2 M{sx} {y - 16} q12 -8 16 -2" fill="none" stroke="#3fae49" stroke-width="5"/>' for sx in range(int(x - w / 2 + 30), int(x + w / 2 - 20), 40)), "50% 100%")

def wheatfield(x0=0, x1=600, y=470, h=260):
    return part("tilt", "".join(wheat(x, y + (x % 3) * 6, h - (x % 5) * 10, (x % 7) - 3) for x in range(x0, x1, 34)), "50% 100%")

def sheaf(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(wheat(dx, 0, 160, dx / 3) for dx in (-16, -6, 4, 14)) + f'<rect x="-20" y="-70" width="40" height="12" fill="#ef4b3c" {O4}/></g>'

def mill(x, y):
    spokes = "".join(f'<path d="M0 0 L{60 * c:.0f} {60 * s_:.0f}" stroke="#a0683a" stroke-width="10"/>' for c, s_ in ((1, 0), (0, 1), (-1, 0), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)))
    return (f'<rect x="{x - 80}" y="{y - 160}" width="160" height="160" fill="#e8d8b0" {O}/><path d="M{x - 100} {y - 158} L{x} {y - 230} L{x + 100} {y - 158} Z" fill="#8a5a33" {O}/>'
            + f'<g transform="translate({x - 110} {y - 90})">' + part("spin", f'<circle r="66" fill="none" stroke="{K}" stroke-width="10"/><circle r="66" fill="none" stroke="#c98a4b" stroke-width="6"/>{spokes}', "50% 50%") + "</g>"
            + f'<rect x="{x - 20}" y="{y - 80}" width="40" height="80" fill="#7a4a22" {O4}/>')

def flourbag(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 Q-50 -70 -30 -90 H30 Q50 -70 40 0 Z" fill="#fff8ee" {O}/>' + text(0, -34, "FLOUR", 18, "#a0683a") + "</g>"

def kitchen(wall="#fff1d6"):
    return (f'<rect width="600" height="600" fill="{wall}"/><rect x="60" y="80" width="200" height="170" rx="8" fill="#cfeeff" {O}/><path d="M160 80 V250 M60 165 H260" stroke="{K}" stroke-width="6"/>'
            f'<rect y="470" width="600" height="130" fill="#c9d6f6"/>' + "".join(f'<rect x="{x}" y="470" width="50" height="65" fill="#e8eeff"/><rect x="{x + 50}" y="535" width="50" height="65" fill="#e8eeff"/>' for x in range(0, 600, 100))
            + f'<path d="M0 470 H600" stroke="{K}" stroke-width="6"/>')

def oven(x, y):
    return (f'<rect x="{x - 90}" y="{y - 200}" width="180" height="200" rx="10" fill="#fff" {O}/><rect x="{x - 70}" y="{y - 140}" width="140" height="100" rx="8" fill="#3d4651" {O4}/>'
            + "".join(f'<circle cx="{x + dx}" cy="{y - 172}" r="10" fill="#b8c0ca" {O4}/>' for dx in (-50, -20, 10, 40)))

def bread(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 0 Q-80 -60 0 -64 Q80 -60 70 0 Z" fill="#d9903a" {O}/><path d="M-36 -40 l14 -14 M-6 -46 l14 -14 M24 -40 l14 -14" stroke="#a0602a" stroke-width="6" stroke-linecap="round"/></g>'

def smell(x, y):
    return part("drift", "".join(f'<path d="M{x + dx} {y} q-20 -30 0 -60 q20 -30 0 -60" fill="none" stroke="#ffb627" stroke-width="7" stroke-linecap="round" opacity=".8"/>' for dx in (-30, 0, 30)))

def friends(y=590, x0=300):
    return sleepycat(x0, y, .5) + busydog(x0 + 130, y, .5) + chewcow(x0 + 280, y, .32)

def askbubble(x, y, label="Will you help?"):
    return bubble(x, y, label, 26)

P = {}
# cover: the little red hen in her apron with a sheaf of wheat, the barn behind
P["cover"] = svg("#cfeeff", farm() + wheatfield(0, 240, 470, 200) + redhen(360, 580, 1.5) + sheaf(500, 590, .8))

# p3 she wanted some yummy bread; first, plant wheat seeds.  "Will you help me plant wheat seeds?"
P["p3"] = svg("#cfeeff", farm() + seedbed(240, 500, 220) + redhen(110, 590, 1.0) + seedbag(190, 590) + friends(590, 250) + askbubble(150, 230))

# p4 "No way," said the sleepy cat, busy dog and chewing cow. "Then I'll do it myself." And she did.
P["p4"] = svg("#cfeeff", farm() + seedbed(300, 490, 360) + sprouts(300, 480, 360) + redhen(250, 590, 1.0) + sleepycat(80, 590, .5) + busydog(500, 600, .5, flip=True) + bubble(160, 180, "No way!", 30))

# p5 next, she had to harvest all the tall wheat. "Will you help me harvest the wheat?"
P["p5"] = svg("#cfeeff", farm() + wheatfield(0, 600, 470, 260) + redhen(200, 580, 1.0) + chewcow(480, 600, .4, flip=True) + askbubble(260, 150, "Will you help?"))

# p6 "No way" — so she harvests the wheat herself and stacks the sheaves
P["p6"] = svg("#cfeeff", farm() + sheaf(120, 560, .9) + sheaf(190, 560, .9) + redhen(330, 580, 1.1) + sheaf(260, 580, .7) + sleepycat(500, 590, .45) + bubble(470, 230, "No way!", 30))

# p7 then she had to grind the wheat into flour. "Will you help me grind the wheat into flour?"
P["p7"] = svg("#cfeeff", farm() + mill(420, 470) + sheaf(250, 560, .8) + redhen(140, 580, 1.0) + busydog(320, 600, .45) + askbubble(200, 160))

# p8 "No way" — so she grinds it herself: a full sack of flour
P["p8"] = svg("#cfeeff", farm() + mill(420, 470) + flourbag(250, 580, 1.2) + redhen(120, 580, 1.0) + chewcow(530, 600, .3, flip=True) + bubble(510, 180, "No way!", 30))

# p9 finally she baked the yummy bread; the yummy smell went all over the farm (the friends sniff at the window)
peek = f'<clipPath id="win"><rect x="64" y="84" width="192" height="162"/></clipPath><g clip-path="url(#win)">{busydog(120, 270, .5)}{sleepycat(210, 270, .4)}</g>'
P["p9"] = svg("#fff1d6", kitchen() + peek + f'<path d="M160 80 V250 M60 165 H260" stroke="{K}" stroke-width="6"/>' + oven(430, 470) + bread(430, 270, .8) + smell(430, 200) + redhen(250, 580, 1.0))

# p10 "I'd like a piece!" "No way. You didn't help. I'll eat it myself," said the little red hen.  And she did.
P["p10"] = svg("#fff1d6", kitchen() + peek + f'<path d="M160 80 V250 M60 165 H260" stroke="{K}" stroke-width="6"/>' + table(400, 600, 300, 140, "#e8b468")
    + bread(400, 430, .7) + redhen(240, 580, 1.0) + f'<path d="M480 452 l40 -12 l6 28 Z" fill="#d9903a" {O4}/>' + bubble(160, 360, "I'd like a piece!", 22))

save("the-little-red-hen", P)

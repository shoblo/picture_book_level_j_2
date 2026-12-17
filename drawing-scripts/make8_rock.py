"""Rock Hunting — new pictures for Picture books 8th (the book uses photos; these are new drawings).
The rock hunter is roster Mia in an orange rain jacket and yellow boots, with a little bucket; Dad is roster
Dad.  Four rocks drawn here (rock8): flat gray slate, glassy black obsidian with bright streaks, light brown
limestone with little pits, and speckled gray-and-black granite.  Each "I found" page is a new place
(creek, hillside path, beach, garden); each "Dad said" page shows where the rock is used (slate floor tiles,
an arrowhead, an old stone building, a granite kitchen counter).
Moving parts: eyes blink, water ripples bob, the found rock twinkles, the magnifier tilts."""
import random
from b8lib import *

magnifier = borrow8("make5_whatsee.py", ["magnifier"])["magnifier"]

HR, HL, UP = (92, -226), (-92, -226), (128, -478)
ME = dict(shirt="#ff8a1f", pants="#3f6fb5", shoes="#ffd23f")

def jacket():
    return f'<path d="M-70 -372 L-20 -380 L-16 -250 H-68 Z M70 -372 L20 -380 L16 -250 H68 Z" fill="#ff8a1f" {O4}/><path d="M0 -376 V-250" stroke="{K}" stroke-width="4"/>'

def bucket(hx, hy):
    return f'<path d="M{hx - 22} {hy - 6} Q{hx} {hy - 40} {hx + 22} {hy - 6}" fill="none" stroke="{K}" stroke-width="5"/><path d="M{hx - 26} {hy} L{hx - 20} {hy + 46} H{hx + 20} L{hx + 26} {hy} Z" fill="#2f9be1" {O4}/>'

def me(x, y, s=.55, expr="happy", over="", wave=False):
    return person("mia", x, y, s, expr=expr, over=jacket() + over, wave=wave, colors=ME)

def dad(x, y, s=.66, expr="happy", over="", wave=False):
    return person("dad", x, y, s, expr=expr, over=over, wave=wave)

def rock8(x, y, s=1, kind="slate"):
    """one rock centred at x,y (about 120 across at s=1)"""
    r = random.Random(len(kind))
    if kind == "slate":
        body = f'<path d="M-56 -50 L40 -60 L62 -20 L50 52 L-50 58 L-66 10 Z" fill="#6f7a80" {O}/><path d="M-40 -30 L30 -36 M-44 20 L40 14" stroke="#5a646a" stroke-width="5"/>'
    elif kind == "obsidian":
        body = (f'<path d="M-50 -40 L-10 -66 L48 -44 L62 10 L30 58 L-36 52 L-62 4 Z" fill="#1f1a2e" {O}/>'
                f'<path d="M-30 -30 L10 -50 M-20 10 L30 -20 M0 40 L40 10" stroke="#8a86b8" stroke-width="6" stroke-linecap="round"/><path d="M-10 -66 L-30 0 L30 58" fill="none" stroke="#3a3452" stroke-width="4"/>')
    elif kind == "limestone":
        pits = "".join(f'<circle cx="{r.randint(-44, 44)}" cy="{r.randint(-36, 40)}" r="{r.randint(3, 6)}" fill="#b8925a"/>' for _ in range(12))
        body = f'<path d="M-60 -20 Q-56 -58 -10 -58 Q50 -62 60 -16 Q66 40 20 56 Q-40 62 -60 30 Z" fill="#d9b47a" {O}/>' + pits
    else:
        dots = "".join(f'<circle cx="{r.randint(-48, 48)}" cy="{r.randint(-44, 44)}" r="{r.randint(3, 7)}" fill="{c}"/>' for c in ("#2b2b2b", "#7a7a7a") * 14)
        body = f'<path d="M-50 -48 Q0 -70 50 -44 Q66 0 48 46 Q0 66 -48 46 Q-66 0 -50 -48 Z" fill="#e2ddd2" {O}/>' + dots
    return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'

def shine(x, y):
    return part("twinkle", f'<path d="M{x} {y - 24} l6 18 18 6 -18 6 -6 18 -6 -18 -18 -6 18 -6 Z" fill="#fff36b" {O4}/>')

def creek():
    return (f'<rect width="600" height="600" fill="#d8f2ff"/>' + sun(520, 80, 34) + tree(80, 380, .8)
            + f'<path d="M-10 380 Q300 350 610 380 V610 H-10 Z" fill="#8bd46a" {O}/><path d="M-10 470 Q200 430 360 480 Q470 520 610 470 V560 Q450 600 300 560 Q150 520 -10 560 Z" fill="#5ab8e6" {O}/>'
            + part("bob", "".join(f'<path d="M{x} {y} q16 -8 32 0" fill="none" stroke="#fff" stroke-width="5"/>' for x, y in ((80, 510), (260, 500), (430, 530))))
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="12" fill="#b8b0a6" {O4}/>' for x, y, rx in ((200, 580, 30), (520, 585, 24))))

def hillpath():
    return (f'<rect width="600" height="600" fill="#cfeeff"/>' + cloud(120, 80, .8) + f'<path d="M-10 330 Q200 240 610 320 V610 H-10 Z" fill="#6fbf55" {O}/>'
            + f'<path d="M180 610 Q260 480 300 330 L340 330 Q340 480 420 610 Z" fill="#e0c07a" {O4}/>' + bush(80, 470, 1) + bush(520, 450, 1.1))

def beach():
    return (f'<rect width="600" height="600" fill="#bfe8ff"/>' + sun(90, 90, 40) + f'<rect y="300" width="600" height="110" fill="#3f9be0"/>'
            + part("bob", "".join(f'<path d="M{x} 350 q20 -10 40 0" fill="none" stroke="#fff" stroke-width="5"/>' for x in (100, 300, 480)))
            + f'<path d="M-10 400 Q300 380 610 400 V610 H-10 Z" fill="#f2d48a" {O}/>' + "".join(f'<path d="M{x} {y} l10 -10 l10 10 l-10 10 Z" fill="#ff8fb1" {O4}/>' for x, y in ((90, 560), (480, 520))))

def garden():
    flowers = "".join(f'<path d="M{x} 470 v-50" stroke="#3fae49" stroke-width="5"/><circle cx="{x}" cy="416" r="14" fill="{c}" {O4}/><circle cx="{x}" cy="416" r="5" fill="#ffd23f"/>' for x, c in ((60, "#ff5fa2"), (110, "#7c4dff"), (500, "#ef4b3c"), (550, "#ff8a1f")))
    return (f'<rect width="600" height="600" fill="#e8f7ff"/><rect y="250" width="600" height="220" fill="#f4d6a0"/>' + "".join(f'<path d="M{x} 250 V470" stroke="#d9b47a" stroke-width="6"/>' for x in range(40, 600, 80))
            + f'<path d="M0 250 H600" stroke="{K}" stroke-width="5"/><path d="M-10 470 H610 V610 H-10 Z" fill="#8bd46a" {O}/>' + flowers)

def slatefloor():
    tiles = "".join(f'<path d="M{x} 380 L{x * 1.6 - 180:.0f} 600" stroke="#4a545a" stroke-width="5"/>' for x in range(0, 700, 100)) + "".join(f'<path d="M-10 {y} H610" stroke="#4a545a" stroke-width="5"/>' for y in (430, 500))
    return (f'<rect width="600" height="600" fill="#f4e6d0"/><rect x="380" y="80" width="170" height="300" fill="#c98a4b" {O}/><circle cx="530" cy="240" r="8" fill="#ffd23f" {O4}/>'
            + f'<rect y="380" width="600" height="220" fill="#6f7a80"/>' + tiles + f'<path d="M0 380 H600" stroke="{K}" stroke-width="6"/>')

def arrowhead(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -60 L32 20 L14 16 L8 40 L-8 40 L-14 16 L-32 20 Z" fill="#1f1a2e" {O4}/><path d="M-6 -30 L10 10" stroke="#8a86b8" stroke-width="4"/></g>'

def oldbuilding():
    cols = "".join(f'<rect x="{x}" y="200" width="34" height="230" fill="#e8cf9a" {O4}/>' for x in (120, 220, 346, 446))
    blocks = "".join(f'<path d="M80 {y} H520" stroke="#c9a874" stroke-width="3"/>' for y in range(170, 430, 30))
    return (f'<rect width="600" height="600" fill="#bfe6ff"/><rect x="80" y="150" width="440" height="280" fill="#d9bb84" {O}/>' + blocks
            + f'<path d="M60 152 L300 60 L540 152 Z" fill="#e8cf9a" {O}/>' + cols + f'<rect x="270" y="300" width="60" height="130" fill="#7a4a22" {O4}/>'
            + f'<rect y="430" width="600" height="170" fill="#c9ced6"/><path d="M0 430 H600" stroke="{K}" stroke-width="6"/>')

def kitchenwall():
    return f'<rect width="600" height="600" fill="#fff3e0"/><rect x="60" y="60" width="200" height="120" fill="#e8c99a" {O}/><rect x="340" y="60" width="200" height="120" fill="#e8c99a" {O}/>'

def counterkitchen():
    """the granite counter and cupboards (draw people between kitchenwall() and this)"""
    r = random.Random(9)
    specks = "".join(f'<circle cx="{r.randint(30, 570)}" cy="{r.randint(392, 420)}" r="{r.randint(2, 4)}" fill="{c}"/>' for c in ("#2b2b2b", "#7a7a7a") * 30)
    return (f'<rect x="10" y="430" width="580" height="170" fill="#e8c99a" {O}/>' + "".join(f'<rect x="{x}" y="450" width="120" height="120" fill="#f2dcb4" {O4}/>' for x in (40, 240, 440))
            + f'<rect x="10" y="388" width="580" height="44" rx="6" fill="#e2ddd2" {O}/>' + specks)

def paper(cards):
    return (f'<rect width="600" height="600" fill="#ffe9c9"/><rect y="440" width="600" height="160" fill="#c98a4b"/>'
            + f'<rect x="60" y="60" width="480" height="460" fill="#fff" {O}/>' + cards)

P = {}
# cover: the rock hunter by the creek, bucket in hand, a rock in the other
P["cover"] = svg("#d8f2ff", creek() + me(300, 590, .7, over=bucket(*HL) + rock8(HR[0], HR[1] - 30, .5, "granite")))

# p3 I went hunting for rocks; I found a flat gray rock (on the creek bank)
P["p3"] = svg("#d8f2ff", creek() + me(200, 590, .6, expr="excited", over=bucket(*HL)) + rock8(410, 430, 1.2, "slate") + shine(470, 370))

# p4 I showed the rock to my dad; it was slate; some houses have floors made of slate
P["p4"] = svg("#f4e6d0", slatefloor() + dad(200, 590, .7, over=rock8(HR[0] + 10, HR[1] - 20, .5, "slate")) + me(420, 590, .55))

# p5 I went hunting for rocks; I found a glassy black rock (on a hillside path)
P["p5"] = svg("#cfeeff", hillpath() + me(160, 590, .58, expr="excited", over=bucket(*HL)) + rock8(400, 500, 1.1, "obsidian") + shine(450, 440))

# p6 Dad said it was obsidian; obsidian can be used to make arrowheads
P["p6"] = svg("#e8f0ff", f'<rect width="600" height="600" fill="#e8f0ff"/><rect y="470" width="600" height="130" fill="#c9a77a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + f'<rect x="330" y="80" width="230" height="230" rx="16" fill="#fff" {O}/>' + arrowhead(445, 210, 1.6)
    + dad(170, 590, .7, over=rock8(HR[0] + 10, HR[1] - 20, .45, "obsidian")) + me(330, 590, .5, expr="lookup"))

# p7 I went hunting for rocks; I found a light brown rock (at the beach)
P["p7"] = svg("#bfe8ff", beach() + me(420, 590, .58, expr="excited", over=bucket(*HL)) + rock8(190, 500, 1.1, "limestone") + shine(250, 440))

# p8 Dad said it was limestone; some old buildings are made from limestone
P["p8"] = svg("#bfe6ff", oldbuilding() + dad(130, 590, .62, over=rock8(HR[0] + 10, HR[1] - 20, .45, "limestone")) + me(480, 590, .5, wave=True))

# p9 I went hunting for rocks; I found a rock with gray and black spots (in the garden)
P["p9"] = svg("#e8f7ff", garden() + me(200, 590, .58, expr="excited", over=bucket(*HL)) + rock8(400, 520, 1.1, "granite") + shine(450, 460))

# p10 Dad said it was granite; some kitchen counters are made from granite
P["p10"] = svg("#fff3e0", kitchenwall() + f'<clipPath id="kc"><rect width="600" height="400"/></clipPath><g clip-path="url(#kc)">{bust("dad", 200, 290, .62)}{bust("mia", 420, 320, .5, expr="lookdown")}</g>'
    + counterkitchen() + rock8(300, 370, .4, "granite"))

# p11 I put my rocks on a piece of paper and wrote their names under each one
cards = "".join(rock8(x, y, .9, k) + text(x, y + 92, k, 30) for x, y, k in ((190, 170, "slate"), (410, 170, "obsidian"), (190, 380, "limestone"), (410, 380, "granite")))
P["p11"] = svg("#ffe9c9", paper(cards))

# p12 my dad knows a lot about rocks; now I know about them too! (looking through a magnifying glass)
P["p12"] = svg("#e8f0ff", f'<rect width="600" height="600" fill="#e8f0ff"/>' + f'<clipPath id="tb2"><rect width="600" height="420"/></clipPath><g clip-path="url(#tb2)">{bust("mia", 230, 310, .6, expr="happy")}{bust("dad", 450, 280, .55, expr="smile")}</g>'
    + table(300, 600, 560, 180, "#ffd23f") + rock8(140, 400, .5, "slate") + rock8(400, 400, .5, "limestone") + rock8(500, 404, .45, "obsidian")
    + part("tilt", magnifier(300, 330, .9, -30), "50% 50%") + rock8(300, 400, .5, "granite"))

save("rock-hunting", P)

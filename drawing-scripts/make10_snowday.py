"""Monster Snow Day — new pictures for Picture books 10th part 2 (our own drawings, not the book's).
Bonk (pink), Lurk (green) and Uzzle (teal) are the monster friends of the earlier sites (b10lib.mon).
Borrowed, unchanged: woolhat and wintercoat from make9b_wheels.py.
From the shared library: room, yard, pine, leaf, greycloud, lines, stars, flake-free snow dots are new.
New: paper snowflakes and scissors, cardboard skis and real skis with poles, a pillow snow monster, a giant
snow monster with horns, a snowy hill, a pile of snowballs, a window with snow falling, crash stars.
Moving parts: eyes blink, tails wag, paper snowflakes and snow twinkle, motion lines twinkle, the leaves drift.
The sun never moves (there is no sun in this book: it is grey and snowy)."""
from b10lib import *

_W = borrow10("make9b_wheels.py", ["woolhat", "wintercoat"])
woolhat, wintercoat = _W["woolhat"], _W["wintercoat"]
SNOW = "#f4f8ff"


def paperflake(x, y, s=1, rot=0):
    """a cut-paper snowflake (six arms with notches)"""
    arms = "".join(f'<g transform="rotate({a})"><rect x="-6" y="-46" width="12" height="46" fill="#fff"/><path d="M0 -30 l-14 -12 M0 -30 l14 -12" stroke="#fff" stroke-width="7"/></g>' for a in range(0, 360, 60))
    edge = "".join(f'<g transform="rotate({a})"><path d="M-6 0 V-46 H6 V0 M0 -30 l-14 -12 M0 -30 l14 -12" fill="none" stroke="{K}" stroke-width="10"/></g>' for a in range(0, 360, 60))
    return part("twinkle", f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{edge}{arms}<circle r="10" fill="#fff"/></g>')


def scissors(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 L50 -8 M0 0 L50 8" stroke="#9aa3ad" stroke-width="8" stroke-linecap="round"/>'
            f'<circle cx="-14" cy="-10" r="10" fill="none" stroke="#2f6fd0" stroke-width="7"/><circle cx="-14" cy="10" r="10" fill="none" stroke="#2f6fd0" stroke-width="7"/></g>')


def skis(x, y, s=1, c="#c98a4b", rot=0, poles=False):
    """a pair of skis under a monster's feet at (x, y)"""
    p = (f'<path d="M-90 -40 L-110 30 M90 -40 L110 30" stroke="{K}" stroke-width="6"/><circle cx="-110" cy="24" r="9" fill="none" stroke="{K}" stroke-width="4"/><circle cx="110" cy="24" r="9" fill="none" stroke="{K}" stroke-width="4"/>') if poles else ""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + p
            + f'<path d="M-120 -2 H120 Q140 -2 140 -20" fill="none" stroke="{K}" stroke-width="20" stroke-linecap="round"/><path d="M-120 -2 H120 Q140 -2 140 -20" fill="none" stroke="{c}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M-130 14 H110 Q130 14 130 -4" fill="none" stroke="{K}" stroke-width="20" stroke-linecap="round"/><path d="M-130 14 H110 Q130 14 130 -4" fill="none" stroke="{c}" stroke-width="12" stroke-linecap="round"/></g>')


def pillowmonster(x, y, s=1):
    """a snow monster made of pillows, bottom middle x, y"""
    pil = lambda cx, cy, w, h: f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="{h / 2.4:.0f}" fill="#fbfbff" {O}/><path d="M{cx - w / 2 + 10} {cy - h / 2 + 10} l12 8 M{cx + w / 2 - 10} {cy - h / 2 + 10} l-12 8" stroke="#c9d3e0" stroke-width="4"/>'
    return (f'<g transform="translate({x} {y}) scale({s})">' + pil(0, -60, 220, 120) + pil(0, -170, 170, 100) + pil(0, -260, 130, 90)
            + f'<circle cx="-24" cy="-270" r="14" fill="#ff8a1f" {O4}/><circle cx="24" cy="-270" r="14" fill="#2f9be1" {O4}/><path d="M-30 -236 Q0 -220 30 -236" fill="none" stroke="{K}" stroke-width="6"/></g>')


def snowmonster(x, y, s=1):
    """a giant snow monster made of three snowballs, with horns, stone eyes and a scarf"""
    return (f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-110" r="120" fill="#fff" {O}/><circle cx="0" cy="-300" r="90" fill="#fff" {O}/>'
            f'<rect x="-90" y="-230" width="180" height="34" rx="14" fill="#ff8a1f" {O4}/><path d="M50 -210 l30 90 l30 -6 l-30 -90 Z" fill="#ff8a1f" {O4}/>'
            f'<circle cx="0" cy="-450" r="70" fill="#fff" {O}/><path d="M-50 -500 L-80 -570 L-24 -512 Z M50 -500 L80 -570 L24 -512 Z" fill="#9be0c8" {O4}/>'
            f'<circle cx="-24" cy="-460" r="10" fill="{K}"/><circle cx="24" cy="-460" r="10" fill="{K}"/><path d="M-30 -420 Q0 -400 30 -420" fill="none" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<circle cx="0" cy="{cy}" r="9" fill="{K}"/>' for cy in (-320, -280, -150, -90)) + '</g>')


def snowballs(x, y, r=26):
    """a tall pile of snowballs, bottom middle x, y"""
    g = []
    for row, n in enumerate((4, 3, 2, 1)):
        for i in range(n):
            g.append(f'<circle cx="{x + (i - (n - 1) / 2) * r * 2:.0f}" cy="{y - r - row * r * 1.7:.0f}" r="{r}" fill="#fff" {O4}/>')
    return "".join(g)


def snowfall(n=24, seed=3, y1=470):
    import random
    rnd = random.Random(seed)
    return part("twinkle", "".join(f'<circle cx="{rnd.randint(10, 590)}" cy="{rnd.randint(10, y1)}" r="{rnd.randint(5, 9)}" fill="#fff" stroke="#9aa5b1" stroke-width="2"/>' for _ in range(n)))


def hall():
    """inside the house: a long hall with a wall, doorway and wood floor"""
    return (room("#ffe3c4", "#c9a06a", 440) + f'<rect x="40" y="110" width="120" height="330" fill="#ff8a6b" {O}/><circle cx="140" cy="290" r="8" fill="#ffd23f" {O4}/>'
            + f'<rect x="440" y="80" width="120" height="100" fill="#fff" {O}/><path d="M460 100 Q500 160 540 100" fill="none" stroke="#9aa3ad" stroke-width="6"/>')


def windowroom(snowing=False):
    """a room with a big window on the left; snow outside when snowing=True"""
    sky = "#cfd8e6" if snowing else "#bfe9ff"
    g = room("#c8f0a8", "#c9a06a", 470) + f'<rect x="40" y="60" width="300" height="300" fill="{sky}" {O}/>'
    if snowing:
        g += f'<path d="M40 300 Q190 270 340 300 V360 H40 Z" fill="{SNOW}"/>' + part("twinkle", "".join(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#fff" stroke="#9aa5b1" stroke-width="2"/>' for cx, cy in ((80, 100), (150, 170), (230, 110), (300, 200), (110, 240), (260, 260), (190, 80))))
    return g + f'<path d="M190 60 V360 M40 210 H340" stroke="{K}" stroke-width="6"/><rect x="30" y="360" width="320" height="20" fill="#fff" {O4}/>'


def crash(x, y, s=1):
    pts = " ".join(f'{x + (110 if k % 2 == 0 else 60) * s * math.cos(k * math.pi / 8):.0f},{y + (110 if k % 2 == 0 else 60) * s * math.sin(k * math.pi / 8):.0f}' for k in range(16))
    return part("twinkle", f'<polygon points="{pts}" fill="#bfe9ff" {O}/>')


P = {}

# cover: Bonk tosses paper snowflakes
P["cover"] = svg("#d9f2ff", f'<rect width="600" height="600" fill="#d9f2ff"/>' + mon("bonk", 300, 640, 1.05, ((-160, -330), (150, -260)), "happy", held=scissors(150, -260, 1.2, -30))
    + paperflake(100, 110, 1.1, 10) + paperflake(260, 80, .9) + paperflake(430, 110, 1, 20) + paperflake(520, 260, .9) + paperflake(80, 300, .8, 30))

# p3 "When will it snow, Bonk?" asks Lurk as he kicks the ground. "The sky is gray, and the air is cold" ... "I am sure."
P["p3"] = svg("#cfd8e6", f'<rect width="600" height="600" fill="#cfd8e6"/>' + greycloud(160, 80, 1.1) + greycloud(460, 100, .9)
    + f'<path d="M520 440 V200 M520 300 L470 240 M520 260 L570 210" stroke="#6b4a33" stroke-width="14" stroke-linecap="round"/>'
    + f'<rect y="440" width="600" height="170" fill="#9cc07a" {O}/>' + part("drift", leaf(120, 560, .8, 20, "#e0902a") + leaf(330, 520, .7, -30, "#c0601e") + leaf(450, 580, .8, 60, "#d9b02a"))
    + mon("lurk", 160, 600, .65, DOWN, "upset", over=wintercoat("#2f6fd0")) + mon("bonk", 360, 580, .5, OUT, "happy") + mon("uzzle", 500, 600, .42, DOWN, "look"))

# p4 Inside the house, Bonk cuts out paper snowflakes. He tosses them high in the air to make it snow.
P["p4"] = svg("#d9f2ff", room("#d9f2ff", "#c9a06a", 500) + mon("bonk", 300, 620, .8, ((-150, -330), (150, -330)), "happy", held=scissors(150, -330, 1, -60))
    + paperflake(110, 120, 1.1) + paperflake(280, 70, .9, 15) + paperflake(470, 110, 1.1, 30) + paperflake(80, 300, .8) + paperflake(520, 300, .9, 10))

# p5 Uzzle makes cardboard skis. He skis quickly down the hall.
P["p5"] = svg("#ffe3c4", hall() + mon("bonk", 100, 470, .35, DOWN, "surprised") + mon("lurk", 200, 470, .4, DOWN, "surprised")
    + mon("uzzle", 360, 560, .62, OUT, "happy") + skis(360, 566, .8) + lines(200, 500, 3, 180, 50) + standdog(520, 590, .4))

# p6 Lurk makes a snow monster out of pillows. "My snow monster looks like it is made of real snow." "I don't think so," says Bonk.
P["p6"] = svg("#ffe3c4", room("#ffe3c4", "#c9a06a", 470) + pillowmonster(160, 580, .8) + mon("lurk", 360, 590, .65, ((-150, -220), (80, -100)), "happy")
    + mon("bonk", 510, 600, .48, DOWN, "look", flip=True) + paperflake(110, 560, .5) + paperflake(500, 520, .4))

# p7 Lurk frowns. "Your paper snowflakes taste yucky." "You weren't supposed to eat them," says Bonk.
P["p7"] = svg("#ffe3c4", room("#ffe3c4", "#c9a06a", 470) + mon("lurk", 170, 600, .72, DOWN, "mean") + paperflake(170, 425, .35)
    + mon("bonk", 400, 590, .55, ((-80, -100), (-150, -230)), "upset") + skis(520, 590, .5) + paperflake(320, 560, .5))

# p8 Just then, Uzzle crashes hard into Bonk. "Watch out!" ... "You should watch out! I was skiing down the hall first."
P["p8"] = svg("#ffe3c4", room("#ffe3c4", "#c9a06a", 470) + crash(300, 330, 1.8)
    + f'<g transform="rotate(-25 230 470)">{mon("bonk", 230, 520, .55, UP, "upset")}</g>'
    + f'<g transform="rotate(30 400 380)">{mon("uzzle", 400, 380, .45, OUT, "surprised")}</g>' + skis(430, 200, .5, rot=-30) + skis(300, 560, .5, rot=10)
    + stars([(160, 130, 1), (460, 110, .8), (520, 300, .7)]))

# p9 Bonk stomps his feet. Uzzle scowls. Lurk makes two fists.
P["p9"] = svg("#ffe3c4", room("#ffe3c4", "#c9a06a", 470) + f'<rect x="440" y="230" width="140" height="16" fill="#c98a4b" {O4}/>' + potplant(510, 230, .6)
    + mon("bonk", 120, 600, .5, OUT, "mean") + lines(70, 595, 3, 200, 30) + lines(170, 595, 3, -20, 30)
    + mon("uzzle", 290, 600, .42, DOWN, "mean") + mon("lurk", 460, 600, .72, ((-110, -150), (110, -150)), "mean"))

# p10 Outside, snowflakes begin to fall. Soon the ground is covered with piles of snow! But the three monsters are mad at each other.
P["p10"] = svg("#c8f0a8", windowroom(True) + mon("bonk", 110, 600, .5, DOWN, "mean") + mon("lurk", 300, 610, .7, ((-60, -160), (60, -160)), "mean") + mon("uzzle", 490, 600, .45, DOWN, "mean"))

# p11 "We should say we are sorry," says Lurk. "You are right," says Bonk. ... "You go first," Bonk says.
P["p11"] = svg("#c8f0a8", windowroom(True) + mon("uzzle", 110, 600, .45, DOWN, "look") + mon("lurk", 300, 610, .7, ((-150, -220), (80, -100)), "upset") + mon("bonk", 490, 600, .5, OUT, "look", flip=True))

# p12 Lurk and Uzzle say they are sorry ... "I'm sorry, too," says Bonk. "Now we can play in the snow and have fun!"
P["p12"] = svg("#c8f0a8", windowroom(True) + mon("bonk", 110, 560, .5, UP, "happy") + lines(110, 590, 3, 90, 24) + mon("uzzle", 290, 600, .45, UP, "happy")
    + mon("lurk", 460, 610, .7, UP, "happy"))

# p13 Outside, Lurk builds a giant snow monster from the piles of snow.
P["p13"] = svg("#cfd8e6", f'<rect width="600" height="600" fill="#cfd8e6"/><rect y="460" width="600" height="150" fill="{SNOW}" {O}/>' + snowfall(26, 4)
    + snowmonster(360, 580, .95) + mon("lurk", 140, 600, .65, ((-80, -100), (150, -200)), "happy", over=wintercoat("#2f6fd0")))

# p14 Uzzle skis swiftly down the hill on real skis.
P["p14"] = svg("#cfd8e6", f'<rect width="600" height="600" fill="#cfd8e6"/>' + snowfall(20, 7)
    + f'<path d="M0 250 Q250 330 600 560 V600 H0 Z" fill="{SNOW}" {O}/>' + pine(520, 330, .7, "#3f7f4a")
    + f'<g transform="rotate(25 260 330)">{mon("uzzle", 260, 330, .5, OUT, "happy", helmet=woolhat())}{skis(260, 336, .7, "#ef4b3c", poles=True)}</g>'
    + lines(120, 280, 3, 205, 50))

# p15 Bonk makes a tall pile of snowballs on the ground.
P["p15"] = svg("#cfd8e6", f'<rect width="600" height="600" fill="#cfd8e6"/><rect y="460" width="600" height="150" fill="{SNOW}" {O}/>' + snowfall(22, 9)
    + snowballs(430, 580, 30) + mon("bonk", 200, 600, .65, ((-80, -100), (100, -170)), "happy", helmet=woolhat("#2f9be1"), over=wintercoat("#7c4dff"),
                                       held=f'<circle cx="100" cy="-190" r="30" fill="#fff" {O4}/>'))

# p16 "Do you want to have a snowball fight?" ... "We already had a fight ... Let's play catch!" Bonk says.
P["p16"] = svg("#cfd8e6", f'<rect width="600" height="600" fill="#cfd8e6"/><rect y="460" width="600" height="150" fill="{SNOW}" {O}/>' + snowfall(22, 11)
    + mon("bonk", 130, 600, .55, ((-80, -100), (150, -300)), "happy", helmet=woolhat("#2f9be1"), over=wintercoat("#7c4dff"))
    + f'<circle cx="300" cy="190" r="26" fill="#fff" {O4}/>' + part("twinkle", f'<path d="M240 230 q20 -30 40 -30" fill="none" stroke="{K}" stroke-width="4"/>')
    + mon("lurk", 360, 610, .68, UP, "happy", over=wintercoat("#2f6fd0")) + mon("uzzle", 520, 600, .42, UP, "happy", helmet=woolhat("#ff5fa2")))

save("monster-snow-day", P)

"""Places People Live — new pictures for Picture books 8th (the book uses photos; these are new drawings).
Homes around the world drawn flat: an ice-block igloo, a snowy log cabin, a desert earth house, a house on
stilts in the rain, a mountain-top hut and a space station, a valley village and a cut-away underground home,
stone and grass houses, stick, glass and ice houses, a tower block and an undersea dome, cliff homes, a
camper van and a houseboat, and some strange shapes (a dome, a round tree house, a shoe-shaped cottage).
Pages with two ideas are split into side-by-side panels.  Small invented people wave from some doors.
Moving parts: eyes blink, rain and snow drift, smoke and bubbles bob, the space station turns."""
import random
from b8lib import *

def panels(left, right, gap=8):
    """two framed halves (each drawn in its own 0-600 space, squeezed to half width)"""
    return (f'<rect width="600" height="600" fill="#fff"/>'
            f'<clipPath id="pl"><rect x="0" y="0" width="{300 - gap / 2}" height="600"/></clipPath><clipPath id="pr"><rect x="{300 + gap / 2}" y="0" width="{300 - gap / 2}" height="600"/></clipPath>'
            f'<g clip-path="url(#pl)"><g transform="translate(-150 0)">{left}</g></g><g clip-path="url(#pr)"><g transform="translate(150 0)">{right}</g></g>'
            f'<rect x="{300 - gap / 2}" y="0" width="{gap}" height="600" fill="{K}"/>')

def sc(body, cx, cy, s):
    """scale a drawing about the point cx,cy (to fit it into a half-width panel)"""
    return f'<g transform="translate({cx} {cy}) scale({s}) translate({-cx} {-cy})">{body}</g>'

def snowfall(seed=2, n=26):
    r = random.Random(seed)
    return part("drift", "".join(f'<circle cx="{r.randint(0, 600)}" cy="{r.randint(0, 420)}" r="{r.randint(4, 8)}" fill="#fff" {O4}/>' for _ in range(n)))

def raindrops(seed=3, n=26):
    r = random.Random(seed)
    return part("drift", "".join(f'<path d="M{x} {y} l-8 22" stroke="#5ab8e6" stroke-width="5" stroke-linecap="round"/>' for x, y in ((r.randint(0, 600), r.randint(40, 420)) for _ in range(n))))

def smoke(x, y):
    return part("bob", "".join(f'<circle cx="{x + dx}" cy="{y - dy}" r="{r}" fill="#e8ecf2" {O4}/>' for dx, dy, r in ((0, 0, 14), (14, 30, 18), (4, 66, 22))))

def igloo8(cx, cy, r=170):
    """a dome of ice blocks: rows of joints on a half circle, with an arched entrance tunnel"""
    half = lambda h: max(0.0, r * r - h * h) ** .5
    rows = "".join(f'<path d="M{cx - half(k * 34):.0f} {cy - k * 34} H{cx + half(k * 34):.0f}" stroke="#a8cfe8" stroke-width="4"/>' for k in range(1, 5))
    joints = "".join(f'<path d="M{cx + dx} {cy - k * 34} v-34" stroke="#a8cfe8" stroke-width="4"/>'
                     for k in range(4) for dx in ((-90, -30, 30, 90) if k % 2 else (-120, -60, 0, 60, 120)) if abs(dx) < half((k + 1) * 34) - 10)
    return (f'<path d="M{cx - r} {cy} A{r} {r} 0 0 1 {cx + r} {cy} Z" fill="#f4fbff" {O}/>' + rows + joints
            + f'<path d="M{cx - 60} {cy} V{cy - 60} Q{cx - 60} {cy - 110} {cx} {cy - 110} Q{cx + 60} {cy - 110} {cx + 60} {cy - 60} V{cy} Z" fill="#f4fbff" {O}/>'
            + f'<path d="M{cx - 34} {cy} V{cy - 44} Q{cx - 34} {cy - 76} {cx} {cy - 76} Q{cx + 34} {cy - 76} {cx + 34} {cy - 44} V{cy} Z" fill="#24407a" {O4}/>')

def snowland(sky="#cfe6ff"):
    return (f'<rect width="600" height="600" fill="{sky}"/><path d="M-10 330 L120 170 L220 300 L330 140 L470 320 L560 220 L620 330 Z" fill="#9fb4d0" {O4}/>'
            f'<path d="M120 170 L90 210 L120 230 L150 205 Z M330 140 L300 180 L332 200 L360 178 Z" fill="#fff"/><path d="M-10 420 Q300 380 610 420 V610 H-10 Z" fill="#f4fbff" {O}/>')

def cabin(x, y, w=260):
    logs = "".join(f'<path d="M{x - w / 2} {y - k * 24} H{x + w / 2}" stroke="#7a4a22" stroke-width="5"/>' for k in range(1, 6))
    return (smoke(x + w / 3, y - 220) + f'<rect x="{x + w / 4}" y="{y - 210}" width="34" height="70" fill="#8a8f9e" {O4}/>'
            + f'<rect x="{x - w / 2}" y="{y - 140}" width="{w}" height="140" fill="#b8742a" {O}/>' + logs
            + f'<path d="M{x - w / 2 - 30} {y - 136} L{x} {y - 230} L{x + w / 2 + 30} {y - 136} Z" fill="#fff" {O}/><path d="M{x - w / 2 - 30} {y - 136} L{x} {y - 230} L{x + w / 2 + 30} {y - 136}" fill="none" stroke="#8a5626" stroke-width="10"/>'
            + f'<rect x="{x - 26}" y="{y - 90}" width="52" height="90" fill="#5a3a24" {O4}/><rect x="{x - w / 2 + 24}" y="{y - 110}" width="50" height="44" fill="#ffe08a" {O4}/>')

def desert(sky="#ffe2a8"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + sun(470, 100, 50)
            + f'<path d="M60 380 V280 H90 L100 250 H170 L180 280 H220 V380 Z" fill="#c9673a" {O4}/><path d="M-10 380 Q300 360 610 380 V610 H-10 Z" fill="#f2c46a" {O}/>')

def earthhouse(x, y):
    return (f'<path d="M{x - 150} {y} Q{x - 140} {y - 170} {x} {y - 180} Q{x + 140} {y - 170} {x + 150} {y} Z" fill="#c98a4b" {O}/>'
            + "".join(f'<path d="M{x + dx} {y - dy} q20 -6 40 0" fill="none" stroke="#a0683a" stroke-width="4"/>' for dx, dy in ((-90, 60), (20, 110), (-30, 140), (60, 40)))
            + f'<path d="M{x - 40} {y} V{y - 70} H{x + 40} V{y} Z" fill="#5a3a24" {O4}/><path d="M{x - 52} {y - 70} H{x + 52}" stroke="#7a4a22" stroke-width="10"/>')

def stilthouse(x, y):
    return (f'<rect x="-10" y="{y - 20}" width="620" height="140" fill="#5ab8e6"/>' + "".join(f'<rect x="{x + dx}" y="{y - 150}" width="14" height="170" fill="#7a4a22" {O4}/>' for dx in (-110, -30, 50, 110))
            + f'<rect x="{x - 130}" y="{y - 280}" width="260" height="140" fill="#e0b070" {O}/><path d="M{x - 160} {y - 276} L{x} {y - 380} L{x + 160} {y - 276} Z" fill="#8bb04a" {O}/>'
            + f'<rect x="{x - 24}" y="{y - 250}" width="48" height="110" fill="#7a4a22" {O4}/><rect x="{x + 50}" y="{y - 250}" width="50" height="44" fill="#cfeaff" {O4}/>'
            + part("bob", "".join(f'<path d="M{a} {y + 30} q20 -10 40 0" fill="none" stroke="#fff" stroke-width="5"/>' for a in (80, 300, 470))))

def peak():
    return (f'<rect width="600" height="600" fill="#cfeeff"/>' + cloud(110, 380, 1.0, "#fff") + cloud(500, 420, .9, "#fff")
            + f'<path d="M80 610 L300 180 L520 610 Z" fill="#8a8f9e" {O}/><path d="M300 180 L250 280 L290 300 L330 270 L350 280 Z" fill="#fff" {O4}/>'
            + f'<rect x="250" y="120" width="100" height="70" fill="#ef6f6c" {O}/><path d="M236 124 L300 76 L364 124 Z" fill="#7a4a22" {O}/><rect x="285" y="150" width="30" height="40" fill="#5a3a24" {O4}/>')

def station(x, y, s=1):
    panel = lambda px: f'<rect x="{px}" y="-60" width="70" height="120" fill="#2f5bd9" {O4}/>' + "".join(f'<path d="M{px} {k} h70" stroke="#7cc7ff" stroke-width="3"/>' for k in (-30, 0, 30))
    body = (panel(-200) + panel(130) + f'<rect x="-130" y="-8" width="260" height="16" fill="#b8c0ca" {O4}/>'
            + f'<rect x="-50" y="-34" width="100" height="68" rx="16" fill="#e8ecf2" {O}/><circle cx="-18" cy="0" r="10" fill="#7cc7ff" {O4}/><circle cx="18" cy="0" r="10" fill="#7cc7ff" {O4}/>')
    return f'<g transform="translate({x} {y}) scale({s})">' + part("tilt", body, "50% 50%") + '</g>'

def space():
    return (f'<rect width="600" height="600" fill="#141c44"/>' + stars([(60, 60, 1), (520, 90, .8), (200, 130, .6), (420, 40, .7), (90, 300, .6), (540, 300, .7)])
            + f'<path d="M-60 610 Q300 380 660 610 Z" fill="#2f9be1" {O}/><path d="M100 560 q60 -40 120 -10 q40 20 90 -20 M380 520 q50 10 90 -20" fill="none" stroke="#8bd46a" stroke-width="18" stroke-linecap="round"/>'
            + station(300, 230, .62))

def valley():
    return (f'<rect width="600" height="600" fill="#d8f2ff"/>' + sun(80, 70, 30)
            + f'<path d="M-10 300 Q150 160 300 340 Q450 160 610 300 V610 H-10 Z" fill="#6fbf55" {O}/><path d="M-10 420 Q300 380 610 420 V610 H-10 Z" fill="#8bd46a" {O}/>'
            + "".join(house(hx, hy, 70, 56, c, r, "#2f9be1") for hx, hy, c, r in ((180, 450, "#fff3d6", "#ef6f6c"), (260, 470, "#ffd27a", "#7a8fa6"), (340, 450, "#fff3d6", "#c0582b")))
            + f'<path d="M330 380 v-60 l14 -24 l14 24 v60 Z" fill="#fff" {O4}/>')

def underground():
    roots = "".join(f'<path d="M{x} 300 q-20 40 -6 80" fill="none" stroke="#7a4a22" stroke-width="5"/>' for x in (90, 480, 540))
    return (f'<rect width="600" height="600" fill="#d8f2ff"/><rect y="300" width="600" height="300" fill="#a0683a"/>'
            + f'<path d="M-10 300 H610" stroke="{K}" stroke-width="6"/><path d="M-10 300 Q300 280 610 300 V320 H-10 Z" fill="#6fbf55" {O4}/>' + roots
            + f'<rect x="150" y="380" width="300" height="170" rx="20" fill="#ffe9c9" {O}/><rect x="190" y="420" width="70" height="60" fill="#ffd23f" {O4}/>'
            + f'<rect x="300" y="430" width="100" height="40" fill="#ef6f6c" {O4}/><path d="M380 380 V300 M380 300 h40 v-40 h-80 v40 Z" fill="#c9ced6" stroke="{K}" stroke-width="5"/>'
            + person("kai", 340, 545, .24, expr="happy", wave=True) + tree(500, 300, .7))

def stonehouse(x, y):
    stones = "".join(f'<ellipse cx="{x + dx}" cy="{y - dy}" rx="22" ry="14" fill="#b8b0a6" {O4}/>' for dx in range(-110, 120, 44) for dy in range(20, 150, 28))
    return (f'<rect x="{x - 130}" y="{y - 160}" width="260" height="160" fill="#a89f94" {O}/>' + stones
            + f'<path d="M{x - 150} {y - 156} L{x} {y - 250} L{x + 150} {y - 156} Z" fill="#6b5a4a" {O}/><rect x="{x - 28}" y="{y - 90}" width="56" height="90" fill="#7a4a22" {O4}/>')

def grasshut(x, y):
    straw = "".join(f'<path d="M{x + dx} {y - 120} q4 60 -2 120" fill="none" stroke="#b8862a" stroke-width="4"/>' for dx in range(-140, 150, 22))
    return (f'<path d="M{x - 160} {y} Q{x - 170} {y - 150} {x} {y - 230} Q{x + 170} {y - 150} {x + 160} {y} Z" fill="#e0b050" {O}/>' + straw
            + f'<path d="M{x - 30} {y} V{y - 70} Q{x - 30} {y - 100} {x} {y - 100} Q{x + 30} {y - 100} {x + 30} {y - 70} V{y} Z" fill="#5a3a24" {O4}/>')

def sticks(x, y):
    st = "".join(f'<path d="M{x + dx} {y} L{x + dx * .2:.0f} {y - 190}" stroke="#8a5626" stroke-width="10" stroke-linecap="round"/>' for dx in range(-90, 100, 20))
    return st + f'<path d="M{x - 26} {y} L{x} {y - 80} L{x + 26} {y} Z" fill="#3d2a1a" {O4}/>'

def glasshouse(x, y):
    panes = "".join(f'<path d="M{x + dx} {y - 150} V{y}" stroke="#4a8ec8" stroke-width="5"/>' for dx in (-60, -20, 20, 60))
    return (f'<rect x="{x - 100}" y="{y - 150}" width="200" height="150" fill="#cfeaff" fill-opacity=".85" {O}/>' + panes
            + f'<path d="M{x - 100} {y - 75} H{x + 100}" stroke="#4a8ec8" stroke-width="5"/><path d="M{x - 110} {y - 150} H{x + 110}" stroke="{K}" stroke-width="10"/>'
            + f'<path d="M{x - 70} {y - 120} l30 -20 M{x + 30} {y - 60} l30 -20" stroke="#fff" stroke-width="6" stroke-linecap="round"/>')

def tower(x, y):
    win = "".join(f'<rect x="{x - 70 + c * 40}" y="{y - 440 + r * 50}" width="26" height="30" fill="{"#ffe08a" if (r + c) % 3 == 0 else "#cfeaff"}" {O4}/>' for r in range(8) for c in range(4))
    return f'<rect x="{x - 90}" y="{y - 460}" width="180" height="460" fill="#9aa3ad" {O}/>' + win + f'<rect x="{x - 20}" y="{y - 50}" width="40" height="50" fill="#5a3a24" {O4}/>'

def seadome():
    bubbles = part("bob", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#fff" stroke-width="4"/>' for x, y, r in ((420, 200, 12), (440, 150, 9), (430, 110, 7), (150, 260, 10))))
    return (f'<rect width="600" height="600" fill="#2a7fc0"/><rect width="600" height="60" fill="#7cc7ff"/>' + fish(120, 160, .5, "#ffd23f", "#ff7a1a")
            + f'<path d="M-10 520 Q300 480 610 520 V610 H-10 Z" fill="#e0c07a" {O}/>'
            + f'<path d="M170 510 A130 130 0 0 1 430 510 Z" fill="#cfeaff" fill-opacity=".7" {O}/><path d="M200 420 Q300 380 400 420" fill="none" stroke="#fff" stroke-width="8" opacity=".7"/>'
            + f'<rect x="240" y="440" width="120" height="70" fill="#ffe9c9" {O4}/><rect x="285" y="470" width="30" height="40" fill="#ef6f6c" {O4}/>' + bubbles
            + "".join(f'<path d="M{x} 520 q-14 -40 0 -80 q14 -40 0 -80" fill="none" stroke="#3fae49" stroke-width="12"/>' for x in (60, 540)))

def cliffs():
    homes = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f2d6a8" {O4}/><rect x="{x + w / 2 - 10}" y="{y + h - 34}" width="20" height="34" fill="#5a3a24"/><rect x="{x + 8}" y="{y + 10}" width="16" height="16" fill="#5a3a24"/>'
                    for x, y, w, h in ((150, 300, 90, 70), (250, 280, 120, 90), (380, 310, 80, 60), (190, 230, 70, 60), (330, 220, 90, 60)))
    return (f'<rect width="600" height="600" fill="#cfeeff"/><path d="M-10 0 H610 V200 Q450 170 300 210 Q150 170 -10 200 Z" fill="#c9673a" {O}/>'
            + f'<path d="M-10 200 Q150 170 300 210 Q450 170 610 200 V380 H-10 Z" fill="#8a4a2a"/>' + homes
            + f'<path d="M-10 380 H610 V610 H-10 Z" fill="#d9a066" {O}/><path d="M100 380 l-20 60 M480 380 l30 70" stroke="#a0683a" stroke-width="5"/>'
            + f'<path d="M440 380 L470 300" stroke="#a0683a" stroke-width="8"/>' + "".join(f'<path d="M{440 + k * 6} {380 - k * 16} h18" stroke="#a0683a" stroke-width="5"/>' for k in range(1, 5)))

def camper(x, y):
    wheel = lambda wx: f'<circle cx="{wx}" cy="{y - 24}" r="26" fill="#3d4651" {O4}/><circle cx="{wx}" cy="{y - 24}" r="9" fill="#b8c0ca"/>'
    return (f'<path d="M{x - 160} {y - 40} V{y - 180} Q{x - 160} {y - 200} {x - 140} {y - 200} H{x + 100} L{x + 160} {y - 120} V{y - 40} Z" fill="#fff" {O}/>'
            + f'<path d="M{x - 160} {y - 110} H{x + 160}" stroke="#ef6f6c" stroke-width="14"/><rect x="{x - 130}" y="{y - 180}" width="60" height="44" fill="#cfeaff" {O4}/>'
            + f'<path d="M{x + 100} {y - 190} L{x + 146} {y - 126} H{x + 96} Z" fill="#cfeaff" {O4}/><rect x="{x - 40}" y="{y - 170}" width="40" height="120" fill="#ffd27a" {O4}/>'
            + wheel(x - 100) + wheel(x + 90))

def houseboat(x, y):
    return (f'<path d="M{x - 180} {y - 40} H{x + 180} L{x + 150} {y + 10} H{x - 150} Z" fill="#7a8fa6" {O}/>'
            + f'<rect x="{x - 120}" y="{y - 160}" width="230" height="120" fill="#fff3d6" {O}/><path d="M{x - 140} {y - 156} L{x} {y - 220} L{x + 130} {y - 156} Z" fill="#c0582b" {O}/>'
            + f'<rect x="{x - 90}" y="{y - 130}" width="50" height="40" fill="#cfeaff" {O4}/><rect x="{x + 20}" y="{y - 130}" width="50" height="40" fill="#cfeaff" {O4}/>'
            + part("bob", "".join(f'<path d="M{a} {y + 20} q20 -10 40 0 t40 0" fill="none" stroke="#fff" stroke-width="5"/>' for a in (60, 330))))

P = {}
# cover: an ice-block igloo in the snow; someone waves from the door
P["cover"] = svg("#cfe6ff", snowland() + igloo8(300, 520, 190) + person("leo", 300, 520, .22, wave=True, colors=dict(shirt="#ef4b3c")) + snowfall(4))

# p3 people live in many places: where it's cold (snowy cabin) and where it's hot (sunny desert)
P["p3"] = svg("#fff", panels(snowland() + cabin(300, 520) + snowfall(5), desert() + sc(earthhouse(300, 520), 300, 520, .8) + cactus_tall(420, 540, .4)))

# p4 they live where it is dry (desert earth house) and where it is wet (a house on stilts in the rain)
P["p4"] = svg("#fff", panels(desert("#ffd98a") + sc(earthhouse(300, 500), 300, 500, .8) + cactus_tall(190, 520, .4),
    f'<rect width="600" height="600" fill="#9fb4c8"/>' + cloud(200, 80, 1.1, "#7a8a9e") + cloud(430, 100, 1, "#7a8a9e") + stilthouse(300, 520) + raindrops()))

# p5 some people like to live high up (a hut on a peak); a few live way high up (a space station)
P["p5"] = svg("#fff", panels(peak(), space()))

# p6 some people live down low (a village in a valley); some even live below the ground
P["p6"] = svg("#fff", panels(valley(), underground()))

# p7 many kinds of houses: houses made of stone, houses made of grass
grassy = f'<rect width="600" height="600" fill="#d8f2ff"/>' + cloud(450, 90, .8, "#fff") + f'<path d="M-10 520 Q300 490 610 520 V610 H-10 Z" fill="#8bd46a" {O}/>'
P["p7"] = svg("#fff", panels(grassy + stonehouse(300, 530), grassy + grasshut(300, 530)))

# p8 houses made of sticks, houses made of glass — and even houses made of ice
P["p8"] = svg("#d8f2ff", f'<rect width="600" height="600" fill="#d8f2ff"/>' + sun(520, 80, 34) + f'<path d="M-10 470 Q300 440 610 470 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + f'<path d="M380 610 Q400 470 610 460 V610 Z" fill="#f4fbff" {O}/>' + sticks(110, 500) + glasshouse(300, 500) + igloo8(500, 520, 100))

# p9 some live high above the ground (a tall tower block); some live deep below the water (an undersea dome)
P["p9"] = svg("#fff", panels(f'<rect width="600" height="600" fill="#cfeeff"/>' + cloud(140, 120, .8, "#fff") + f'<rect y="540" width="600" height="60" fill="#9aa3ad"/>' + tower(300, 560), seadome()))

# p10 some people live in the ground; some build homes in caves or on cliffs
P["p10"] = svg("#cfeeff", cliffs() + person("zoe", 330, 280, .2, wave=True))

# p11 some houses move: some are on wheels, and some float on the water
road = f'<rect width="600" height="600" fill="#d8f2ff"/>' + cloud(150, 90, .8, "#fff") + f'<path d="M-10 420 H610 V610 H-10 Z" fill="#8bd46a" {O}/><rect y="500" width="600" height="80" fill="#5a6470"/><path d="M0 540 H600" stroke="#ffd23f" stroke-width="6" stroke-dasharray="30 24"/>'
lake = f'<rect width="600" height="600" fill="#d8f2ff"/>' + cloud(420, 90, .8, "#fff") + f'<path d="M-10 330 Q150 280 300 320 T610 310 V420 H-10 Z" fill="#3f8a4a" {O}/><rect y="420" width="600" height="180" fill="#5ab8e6"/>'
P["p11"] = svg("#fff", panels(road + part("bob", sc(camper(300, 580), 300, 580, .8)), lake + sc(houseboat(300, 470), 300, 470, .75)))

# p12 houses can be strange — strange shapes, strange things — but a house is a home (a family waves)
dome = f'<path d="M30 470 A90 90 0 0 1 210 470 Z" fill="#ff8fb1" {O}/><circle cx="90" cy="420" r="16" fill="#cfeaff" {O4}/><circle cx="150" cy="420" r="16" fill="#cfeaff" {O4}/>'
treehome = (f'<rect x="282" y="300" width="36" height="170" fill="#8a5626" {O4}/><circle cx="300" cy="260" r="90" fill="#6fbf55" {O}/>'
            f'<circle cx="300" cy="270" r="44" fill="#ffd27a" {O}/><path d="M290 314 v-26 a10 10 0 0 1 20 0 v26" fill="#5a3a24"/><circle cx="300" cy="256" r="12" fill="#cfeaff" {O4}/>')
shoe = (f'<path d="M380 470 V350 Q380 320 410 320 H460 Q480 320 480 350 V400 Q560 400 580 450 V470 Z" fill="#7cc7ff" {O}/>'
        f'<path d="M420 340 L470 360 M420 360 L470 380" stroke="{K}" stroke-width="4"/><rect x="500" y="420" width="30" height="50" fill="#ffd23f" {O4}/><circle cx="430" cy="420" r="14" fill="#fff" {O4}/>')
P["p12"] = svg("#fff4d6", f'<rect width="600" height="600" fill="#fff4d6"/>' + sun(80, 80, 34) + f'<path d="M-10 470 Q300 450 610 470 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + dome + treehome + shoe + person("mom", 200, 590, .28, wave=True) + person("mia", 260, 590, .22) + person("dad", 330, 590, .28) + person("sam", 400, 590, .22, wave=True))

save("places-people-live", P)

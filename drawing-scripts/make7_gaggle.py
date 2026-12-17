"""Gaggle, Herd, and Murder — new pictures for Picture books 7th.
Animal group names: a gaggle of geese standing together on a meadow, a colony of bats streaming out of a
cave at dusk, a murder of crows in a bare tree at sunset, a pod of whales leaping in the sea, a smack of
jellyfish drifting on the waves, a herd of zebras racing across the plain, a pack of wolves trotting through
the snowy woods, and a family and a neighbourhood of people.  The wolves are borrowed from make_nearfar.py
and the jellyfish from make_ocean.py; the standing geese and the zebras are new here.
Moving parts: eyes blink, bats and crows flap, whales' tails wag, jellyfish bob, the sun sinks (drift)."""
from b7lib import *

def goose(x, y, s=1, flip=False):
    """a standing Canada goose (grey-brown body, black neck, white chin strap), side view facing right, feet at x,y"""
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><path d="M-14 -40 V0 M16 -40 V0" stroke="{K}" stroke-width="12"/><path d="M-14 -40 V0 M16 -40 V0" stroke="#3d3330" stroke-width="6"/>'
            f'<path d="M-30 0 h28 M0 0 h28" stroke="#3d3330" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M-110 -80 L-140 -96 L-120 -60 Z" fill="#3d3330" {O4}/><ellipse cx="-20" cy="-74" rx="96" ry="46" fill="#a8988a" {O}/><path d="M-90 -80 Q-20 -40 50 -70" fill="none" stroke="#7a6a5a" stroke-width="6"/>'
            f'<ellipse cx="10" cy="-44" rx="50" ry="16" fill="#f2ece4"/>'
            f'<path d="M50 -96 Q70 -170 90 -190" fill="none" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M50 -96 Q70 -170 90 -190" fill="none" stroke="#2b2b2b" stroke-width="22" stroke-linecap="round"/>'
            f'<ellipse cx="102" cy="-196" rx="30" ry="20" fill="#2b2b2b" {O4}/><path d="M128 -200 l30 6 l-30 8 Z" fill="#2b2b2b" {O4}/><path d="M86 -188 Q100 -176 112 -184" fill="none" stroke="#fff" stroke-width="7"/>'
            + part("blink", f'<circle cx="108" cy="-202" r="4" fill="#fff"/>', "50% 50%") + '</g>')

wolf = borrow7("make_nearfar.py", ["wolf"])["wolf"]
jelly = borrow7("make_ocean.py", ["jelly"])["jelly"]

def zebra(x, y, s=1, flip=False, run=True, cid="z"):
    """a zebra side view facing right, feet at x,y; cid must be unique in the picture"""
    f = -1 if flip else 1
    body = "M-130 -170 Q-140 -230 -60 -236 H90 Q140 -236 150 -200 L230 -300 Q250 -320 270 -300 L290 -250 Q280 -230 250 -236 L180 -170 Q170 -130 120 -126 H-90 Q-130 -126 -130 -170 Z"
    legs = [(-100, -130, -150 if run else -100, -10), (-60, -130, -20 if run else -60, -10), (80, -130, 40 if run else 80, -10), (110, -130, 170 if run else 110, -10)]
    g = []
    g.append(part("wag", f'<path d="M-130 -190 Q-170 -170 -170 -120" fill="none" stroke="{K}" stroke-width="10"/><path d="M-176 -126 l6 -24 l10 24 Z" fill="{K}"/>', "100% 0%"))
    for x0, y0, x1, y1 in legs:
        g.append(f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M{x0} {y0} L{x1} {y1}" stroke="#fff" stroke-width="20" stroke-linecap="round"/>'
                 f'<path d="M{(x0 + x1) / 2 - 10} {(y0 + y1) / 2} h20 M{(x0 * .3 + x1 * .7) - 10} {(y0 * .3 + y1 * .7)} h20" stroke="{K}" stroke-width="7"/>')
    stripes = "".join(f'<path d="M{sx} -250 Q{sx + 20} -180 {sx} -110" fill="none" stroke="{K}" stroke-width="14"/>' for sx in range(-110, 160, 34)) + "".join(f'<path d="M{150 + k * 22} {-200 - k * 22} l30 30" stroke="{K}" stroke-width="10"/>' for k in range(5))
    g.append(f'<clipPath id="{cid}"><path d="{body}"/></clipPath><path d="{body}" fill="#fff"/><g clip-path="url(#{cid})">{stripes}</g><path d="{body}" fill="none" {O}/>')
    g.append(f'<path d="M150 -220 L230 -310" fill="none" stroke="{K}" stroke-width="14" stroke-dasharray="10 8"/><ellipse cx="282" cy="-264" rx="16" ry="12" fill="#3d3330"/>'
             f'<path d="M232 -300 l-10 -30 l20 18 Z" fill="#fff" {O4}/>' + part("blink", f'<circle cx="250" cy="-280" r="6" fill="{K}"/>', "50% 50%"))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">' + "".join(g) + '</g>'

def crow(x, y, s=1, flip=False, fly=False):
    f = -1 if flip else 1
    wing = (part("flap", f'<path d="M-10 -40 Q-60 -110 -100 -90 Q-60 -60 -20 -20 Z" fill="#2b2b38" {O4}/>', "100% 100%") if fly else f'<path d="M-30 -40 Q20 -60 40 -30 Q10 -10 -30 -20 Z" fill="#3d3d4a" {O4}/>')
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><path d="M-50 -30 L-80 -10 L-56 -16 Z" fill="#2b2b38" {O4}/><ellipse cx="0" cy="-34" rx="50" ry="26" fill="#2b2b38" {O4}/>'
            f'<circle cx="44" cy="-56" r="20" fill="#2b2b38" {O4}/><path d="M60 -60 l26 8 l-24 6 Z" fill="#6b6b78" {O4}/><circle cx="50" cy="-60" r="4" fill="#fff"/>{wing}'
            + ("" if fly else f'<path d="M-6 -8 v14 M10 -8 v14" stroke="#ffb03a" stroke-width="4"/>') + '</g>')

def bat(x, y, s=1):
    return part("flap", flybat(x, y, s, "#5a4a7a"), "50% 50%")

def orca(x, y, s=1, flip=False, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + whale(0, 0, s, flip, "#2b2b38") + f'<g transform="scale({s * (-1 if flip else 1)} {s})"><ellipse cx="110" cy="-80" rx="26" ry="12" fill="#fff"/></g></g>'

def sea(y=300):
    return (f'<rect width="600" height="600" fill="#cfeaff"/><rect y="{y}" width="600" height="{600 - y}" fill="#3f86d0"/><path d="M0 {y} H600" stroke="{K}" stroke-width="6"/>'
            + part("drift", "".join(f'<path d="M{x} {yy} q25 -14 50 0 t50 0" fill="none" stroke="#bfe6ff" stroke-width="6"/>' for x, yy in ((30, y + 60), (330, y + 50), (150, y + 150), (420, y + 200), (60, y + 250)))))

def bare(x, y, s=1):
    br = "M0 0 V-260 M0 -150 L-120 -250 M0 -190 L130 -300 M-60 -200 L-90 -300 M70 -250 L80 -340 M0 -260 L-30 -360 M0 -260 L40 -380"
    return f'<g transform="translate({x} {y}) scale({s})"><path d="{br}" stroke="{K}" stroke-width="34" fill="none" stroke-linecap="round"/><path d="{br}" stroke="#4a3a30" stroke-width="22" fill="none" stroke-linecap="round"/></g>'

P = {}
# cover: geese in front, zebras behind, a crow and a bat overhead
P["cover"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + hills(400) + f'<rect y="440" width="600" height="160" fill="#9ad66a"/><path d="M0 440 H600" stroke="{K}" stroke-width="6"/>'
    + zebra(300, 470, .5, cid="zc1") + zebra(450, 480, .45, True, cid="zc2") + goose(120, 560, .6) + goose(240, 580, .6) + goose(380, 580, .55, True) + crow(120, 150, .8, fly=True) + bat(480, 120, .6))

# p3 animals are everywhere: geese in the sky, a whale in the sea, zebras on land
P["p3"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + "".join(goose(x, y, .3, fl) for x, y, fl in ((100, 120, False), (180, 90, False), (260, 130, False), (150, 170, False)))
    + f'<rect y="230" width="600" height="160" fill="#3f86d0"/><path d="M0 230 H600 M0 390 H600" stroke="{K}" stroke-width="6"/>' + orca(380, 320, .45, rot=-15)
    + f'<rect y="390" width="600" height="210" fill="#e8c86a"/>' + zebra(200, 560, .45, cid="z31") + zebra(420, 570, .42, cid="z32"))

# p4 a gaggle of geese stands together on the meadow
P["p4"] = svg("#e6f7e0", f'<rect width="600" height="600" fill="#e6f7e0"/>' + "".join(pine(x, 330, .35) for x in (40, 130, 470, 560)) + f'<rect y="330" width="600" height="270" fill="#9ad66a"/><path d="M0 330 H600" stroke="{K}" stroke-width="6"/>'
    + "".join(goose(x, y, s, fl) for x, y, s, fl in ((110, 420, .45, False), (250, 410, .45, True), (390, 420, .45, False), (520, 430, .42, True), (180, 540, .55, False), (340, 560, .55, True), (480, 560, .52, False))))

# p5 a colony of bats pours out of a cave at dusk
P["p5"] = svg("#ffb37a", f'<rect width="600" height="600" fill="#ffb37a"/><rect y="0" width="600" height="250" fill="#7a5aa8"/><rect y="250" width="600" height="80" fill="#c97aa8"/>'
    + f'<path d="M-10 600 V380 Q60 300 160 320 Q260 260 340 330 Q420 300 610 360 V600 Z" fill="#8a7a6a" {O}/><path d="M120 600 Q140 440 220 430 Q300 440 320 600 Z" fill="#2b2118" {O}/>'
    + "".join(bat(x, y, s) for x, y, s in ((220, 380, .5), (260, 300, .55), (330, 250, .6), (380, 180, .55), (450, 140, .5), (300, 160, .45), (520, 90, .45), (420, 260, .5), (200, 220, .45), (550, 200, .4))))

# p6 a murder of crows gathers in a bare tree at sunset
P["p6"] = svg("#ffcf8a", f'<rect width="600" height="600" fill="#ffcf8a"/>' + part("drift", f'<circle cx="450" cy="420" r="90" fill="#ff8a3a"/>') + f'<rect y="470" width="600" height="130" fill="#8a6a4a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + bare(260, 480, 1.25) + "".join(crow(x, y, .45, fl) for x, y, fl in ((120, 186, False), (180, 160, True), (300, 120, False), (330, 92, True), (360, 66, False), (260, 30, True), (230, 220, False)))
    + crow(520, 150, .5, True, True) + crow(80, 300, .45, False, True))

# p7 a pod of whales swims together, one leaping out of the water
P["p7"] = svg("#cfeaff", sea(280) + orca(170, 400, .55) + orca(400, 330, .6, rot=-25) + orca(330, 500, .5) + smallcloud(100, 90) + smallcloud(480, 70, .8))

# p8 a smack of jellyfish drifts on the ocean waves
P["p8"] = svg("#2f86d0", f'<rect width="600" height="600" fill="#2f86d0"/><path d="M0 70 q30 -20 60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 V0 H0 Z" fill="#7cc7ff" {O4}/>'
    + "".join(part("bob", jelly(x, y, s, c)) for x, y, s, c in ((120, 200, .8, "#ffd06a"), (300, 160, .9, "#ff9fd0"), (480, 220, .8, "#ffd06a"), (200, 380, .7, "#ff9fd0"), (400, 400, .75, "#ffd06a"), (540, 420, .6, "#ff9fd0"), (70, 450, .6, "#ffd06a")))
    + bubbles([(60, 120, 8), (250, 300, 6), (500, 120, 7), (350, 520, 9)]))

# p9 a herd of zebras races across the dry plain
P["p9"] = svg("#ffe9b0", f'<rect width="600" height="600" fill="#ffe9b0"/>' + sun(520, 90, 40) + f'<rect y="360" width="600" height="240" fill="#e8c86a"/><path d="M0 360 H600" stroke="{K}" stroke-width="6"/>'
    + zebra(140, 460, .5, cid="z91") + zebra(330, 440, .45, cid="z92") + zebra(250, 560, .55, cid="z93") + zebra(440, 570, .5, cid="z94")
    + part("drift", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d9b46a" opacity=".7"/>' for x, y, r in ((40, 560, 30), (60, 520, 22), (20, 470, 18)))))

# p10 a pack of wolves trots together through the snowy woods
P["p10"] = svg("#e3f0ff", f'<rect width="600" height="600" fill="#e3f0ff"/>' + "".join(pine(x, 380, .6, "#3f7f5a") for x in (40, 180, 420, 560)) + f'<path d="M-10 380 Q300 350 610 380 V610 H-10 Z" fill="#fff" {O}/>'
    + wolf(160, 480, .55) + wolf(340, 470, .5) + wolf(260, 580, .62) + wolf(470, 570, .55))

# p11 a group of humans: a family in front, a neighbourhood of houses behind
P["p11"] = svg("#dff3ff", street("#dff3ff", 450) + house(10, 450, 150, 130, "#ffd27a", "#ef6f6c") + house(170, 450, 130, 150, "#cfe6ff", "#7c4dff") + house(310, 450, 140, 120, "#ffd0e0", "#3fbf7f") + house(460, 450, 130, 140, "#e8ffc8", "#ef8a3a")
    + person("grandpa", 90, 590, .5, "smile") + person("dad", 200, 590, .55, "happy") + person("mom", 310, 590, .52, "happy") + person("mia", 410, 590, .4, "excited") + person("leo", 500, 590, .36, "excited", wave=True)
    + part("bob", text(540, 80, "?", 70, "#7c4dff")))

save("gaggle-herd-and-murder", P)

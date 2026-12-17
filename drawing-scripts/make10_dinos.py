"""Discovering Dinosaurs — new pictures for Picture books 10th part 1 (a photo book: every picture is a new
drawing).  Scientists are roster grown-ups with sun hats; a visiting child is a roster kid.  Borrowed, unchanged:
skeleton from make9_city.py (a dinosaur skeleton on a stand), trex from make8_baddream.py (happy mood), dino from
make6_grandpa.py, magnifier from make5_whatsee.py.
New: a fossil bone in the ground, three-toed footprints, a sharp tooth and a flat tooth, a nest of dinosaur eggs,
a swimming and a flying reptile, a big bone next to a small bone, brushes, a stone with a fossil fish, leaf or
insect pressed in it, layers of rock with labels, labelled little pictures.
Moving parts: eyes blink, tails wag, the flying reptile's wings flap, water and clouds drift, sparkles twinkle.
The sun never moves."""
from b10lib import *

skeleton = borrow10("make9_city.py", ["skeleton"])["skeleton"]
trex = borrow10("make8_baddream.py", ["trex"])["trex"]
dino = borrow10("make6_grandpa.py", ["dino"])["dino"]
magnifier = borrow10("make5_whatsee.py", ["magnifier"])["magnifier"]
BONE = "#f6efe0"
ROSTER.update({
    "sci1": (KD.P(style="short", hair="#2b2118", shirt="#e8a84a"), SKINS["tan"], dict(shirt="#e8a84a", pants="#6b5a4a", shoes="#5a3a24")),
    "sci2": (KD.P(style="bun", hair="#a0522d", shirt="#3fbf7f"), SKINS["light"], dict(shirt="#3fbf7f", pants="#5a6a7a", shoes="#5a3a24")),
})

def sunhat(c="#e8d08a"):
    return f'<ellipse cx="0" cy="-70" rx="150" ry="28" fill="{c}" {O}/><path d="M-90 -76 Q-90 -160 0 -160 Q90 -160 90 -76 Z" fill="{c}" {O}/><path d="M-88 -90 H88" stroke="#a0683a" stroke-width="10"/>'

def bone(x, y, s=1, rot=0, c=BONE):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-90" y="-16" width="180" height="32" rx="12" fill="{c}" {O}/>'
            + "".join(f'<circle cx="{bx}" cy="{by}" r="24" fill="{c}" {O}/>' for bx, by in ((-96, -18), (-96, 18), (96, -18), (96, 18))) + f'<rect x="-90" y="-14" width="180" height="28" fill="{c}"/></g>')

def footprint(x, y, s=1, rot=0, c="#8a6a4a"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><ellipse cx="0" cy="10" rx="22" ry="18" fill="{c}"/>'
            + "".join(f'<path d="M0 0 L{tx} {ty}" stroke="{c}" stroke-width="16" stroke-linecap="round"/>' for tx, ty in ((-24, -40), (0, -50), (24, -40))) + '</g>')

def tooth(x, y, s=1, sharp=True):
    d = "M-30 0 Q-24 -70 10 -110 Q20 -60 30 0 Z" if sharp else "M-40 0 Q-44 -50 -20 -60 Q0 -50 20 -60 Q44 -50 40 0 Z"
    return f'<g transform="translate({x} {y}) scale({s})"><path d="{d}" fill="#fff8e6" {O}/><rect x="-34" y="0" width="68" height="20" rx="6" fill="#c98a4b" {O4}/></g>'

def eggnest(x, y, s=1, n=5):
    eggs = "".join(f'<ellipse cx="{ex}" cy="{ey}" rx="34" ry="44" fill="#e8dcc0" {O4}/><path d="M{ex - 14} {ey - 10} l10 8 l8 -10" fill="none" stroke="#b8a88a" stroke-width="3"/>' for ex, ey in [(-80, -40), (-30, -56), (24, -56), (76, -40), (0, -20)][:n])
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="150" ry="44" fill="#a0683a" {O}/>{eggs}<path d="M-150 0 Q0 50 150 0" fill="#8a5a34" {O4}/></g>'

def swimmer(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="120" ry="50" fill="#5ab0c8" {O}/>'
            f'<path d="M80 -20 Q160 -120 220 -110 Q250 -100 240 -80 Q200 -86 140 10 Z" fill="#5ab0c8" {O}/><circle cx="226" cy="-98" r="5" fill="{K}"/>'
            + "".join(f'<ellipse cx="{fx}" cy="40" rx="40" ry="14" fill="#4a90a8" {O4} transform="rotate({r} {fx} 40)"/>' for fx, r in ((-60, 20), (50, -20)))
            + f'<path d="M-120 0 L-180 -10 L-170 20 Z" fill="#5ab0c8" {O4}/></g>')

def flyer(x, y, s=1):
    return part("flap", f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 L-160 -40 Q-120 20 -10 20 Z M0 0 L160 -40 Q120 20 10 20 Z" fill="#c98a4b" {O}/>'
                f'<ellipse cx="0" cy="6" rx="24" ry="40" fill="#a0683a" {O}/><path d="M0 -30 L-10 -60 L60 -50 Z" fill="#a0683a" {O4}/><path d="M-6 -56 L-40 -80" stroke="{K}" stroke-width="6"/><circle cx="6" cy="-46" r="4" fill="{K}"/></g>', "50% 50%")

def fossilstone(x, y, s=1, kind="fish"):
    if kind == "fish":
        inner = f'<path d="M-60 0 Q0 -40 60 0 Q0 40 -60 0 Z M-60 0 L-90 -24 V24 Z" fill="none" stroke="#6a5a4a" stroke-width="5"/>' + "".join(f'<path d="M{fx} -20 V20" stroke="#6a5a4a" stroke-width="3"/>' for fx in range(-40, 50, 14))
    elif kind == "leaf":
        inner = f'<path d="M-70 30 Q0 -80 70 -30 Q0 60 -70 30 Z M-70 30 L70 -30" fill="none" stroke="#6a5a4a" stroke-width="5"/>' + "".join(f'<path d="M{lx} {(-lx * 30) // 70} l14 -24" stroke="#6a5a4a" stroke-width="3"/>' for lx in range(-40, 50, 22))
    else:
        inner = f'<ellipse cx="0" cy="0" rx="20" ry="40" fill="none" stroke="#6a5a4a" stroke-width="5"/><path d="M-20 -10 L-60 -30 M20 -10 L60 -30 M-20 10 L-60 20 M20 10 L60 20 M-14 -40 L-30 -70 M14 -40 L30 -70" stroke="#6a5a4a" stroke-width="4"/>'
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="120" ry="80" fill="#c9b08a" {O}/>{inner}</g>'

def cell(x, y, w, h, inner, label, cid, bg="#fff6d8"):
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/></clipPath><g clip-path="url(#{cid})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>{inner}</g>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="none" {O}/><rect x="{x + 10}" y="{y + h - 40}" width="{w - 20}" height="30" rx="8" fill="#ffffff" {O4}/>' + text(x + w / 2, y + h - 18, label, 20))

def dig(gy=380):
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(520, 70, 34) + f'<path d="M-10 {gy} L120 {gy - 120} L240 {gy - 40} L360 {gy - 140} L480 {gy - 60} L610 {gy - 100} V{gy} Z" fill="#d9a066" {O}/>'
            + f'<rect y="{gy}" width="600" height="{620 - gy}" fill="#e8c088" {O}/>')

def museum():
    return (f'<rect width="600" height="600" fill="#e9e4f5"/><rect y="490" width="600" height="120" fill="#c9b8a0" {O}/>'
            + "".join(f'<rect x="{x}" y="60" width="40" height="430" fill="#f6f2ea" {O4}/>' for x in (30, 530)))

def layers():
    cols = ("#e8c088", "#d9a066", "#c08050", "#9a6a40")
    return "".join(f'<rect y="{140 + k * 115}" width="600" height="115" fill="{c}" {O4}/>' for k, c in enumerate(cols)) + f'<rect width="600" height="140" fill="#bfe9ff"/>'

def tag(x, y, t):
    return f'<rect x="{x - 60}" y="{y - 22}" width="120" height="32" rx="8" fill="#ffffff" {O4}/>' + text(x, y, t, 20)

P = {}
# cover: a dinosaur skeleton in a museum, a child looks up
P["cover"] = svg("#e9e4f5", museum() + skeleton(330, 480, 1.1) + person("kai", 110, 600, .45, "excited"))

# p3 Finding Fossils. How do we know dinosaurs lived on Earth? We have found fossils in rocks all over the world.
P["p3"] = svg("#bfe9ff", dig(300) + bone(240, 470, .9, 10, "#f2e2c0") + bone(420, 540, .6, -30, "#f2e2c0") + footprint(110, 380, .9) + footprint(160, 430, .9)
    + magnifier(470, 520, 1.1, -100))

# p4 Scientists have found fossils of dinosaur bones, footprints, teeth, nests, and eggs.
P["p4"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/>'
    + cell(20, 20, 270, 270, bone(155, 140, .9, -20), "bone", "a1") + cell(310, 20, 270, 270, footprint(400, 140, 1.2) + footprint(490, 100, 1.2, 10), "footprints", "a2")
    + cell(20, 310, 270, 270, tooth(155, 500, 1.4), "tooth", "a3") + cell(310, 310, 270, 270, eggnest(445, 480, .8), "nest and eggs", "a4"))

# p5 Scientists carefully dig fossils out of the ground, wrap them up, and take them to a museum.
P["p5"] = svg("#bfe9ff", dig(330) + f'<ellipse cx="300" cy="500" rx="220" ry="70" fill="#c9a06a" {O}/>' + bone(300, 500, 1.1, 0, "#f2e2c0")
    + person("sci1", 110, 610, .6, "happy", hat=sunhat()) + person("sci2", 500, 610, .58, "excited", hat=sunhat()))

# p6 At the museum, scientists fit bone fossils together to make a skeleton. Some pieces might be missing.
P["p6"] = svg("#e9e4f5", museum() + skeleton(330, 480, 1) + person("sci2", 520, 600, .6, "happy", over=bone(92, -226, .35, -40)) + tag(300, 90, "?"))

# p7 Learning From Fossils. Scientists study other animals ... bones may be bigger, but many are shaped the same.
P["p7"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/>' + bone(300, 240, 1.6, 0) + bone(300, 420, .7, 0) + tag(300, 140, "dinosaur") + tag(300, 360, "horse")
    + person("sci1", 520, 620, .5, "smile"))

# p8 Scientists compare dinosaur bones to other animals: some dinosaurs walked, some swam, some flew.
P["p8"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(120, 80, .5)) + f'<rect y="380" width="600" height="230" fill="#2f86d0" {O}/>'
    + f'<path d="M-10 380 L260 380 L240 610 H-10 Z" fill="#8bd46a" {O}/>' + dino(190, 370, .5) + swimmer(390, 480, .7) + flyer(400, 160, .9))

# p9 Scientists study fossil footprints to see how fast dinosaurs moved. Some moved faster than humans.
P["p9"] = svg("#e8c088", f'<rect width="600" height="600" fill="#e8c088"/>' + "".join(footprint(80 + k * 90, 540 - k * 90, .8, 40) for k in range(6))
    + "".join(footprint(230 + k * 60, 580 - k * 45, .5, 50, "#6a4a2a") for k in range(6)) + person("sci2", 520, 620, .5, "excited", hat=sunhat()))

# p10 Scientists study fossil teeth: sharp like meat eaters', flat like plant eaters'.
P["p10"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/>' + trex(160, 560, .55, "happy") + dino(450, 560, .45) + tooth(150, 200, 1.1) + tooth(450, 200, 1.1, sharp=False)
    + tag(150, 250, "sharp") + tag(450, 250, "flat"))

# p11 Scientists learn about dinosaur babies from fossil nests and eggs. Some dinosaurs may have sat on their eggs.
P["p11"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/><rect y="430" width="600" height="180" fill="#c9a06a" {O}/>' + eggnest(300, 500, 1.2)
    + dino(510, 470, .36) + part("twinkle", stars([(150, 380, .6), (450, 360, .5)])))

# p12 Scientists also find fossils of plants, fish, insects, and other animals.
P["p12"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/>' + fossilstone(160, 150, 1, "leaf") + fossilstone(440, 160, 1, "fish") + fossilstone(300, 420, 1, "bug")
    + tag(160, 260, "plant") + tag(440, 270, "fish") + tag(300, 530, "insect"))

# p13 How Long Ago? Scientists study rocks where fossils are found. Older fossils are deeper in the ground.
P["p13"] = svg("#bfe9ff", layers() + sun(80, 70, 30) + bone(200, 200, .5, 10) + flyer(450, 80, .5) + bone(380, 315, .6, -20) + fossilstone(200, 430, .55, "fish") + fossilstone(420, 540, .5, "bug")
    + tag(520, 200, "newer") + tag(520, 330, "older") + tag(100, 560, "oldest"))

# p14 No one knows for sure why the dinosaurs disappeared millions of years ago.
P["p14"] = svg("#e8c088", f'<rect width="600" height="600" fill="#e8c088"/>' + footprint(150, 460, 1.6, 20) + footprint(300, 340, 1.6, 20) + footprint(450, 220, 1.6, 20)
    + f'<circle cx="480" cy="460" r="60" fill="#ffffff" {O}/>' + text(480, 485, "?", 80, "#ef4b3c"))

save("discovering-dinosaurs", P)

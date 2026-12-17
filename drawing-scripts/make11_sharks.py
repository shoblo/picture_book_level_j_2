"""Sharks — new pictures for Picture books 11th part 2 (our own drawings; the book has photographs).
New: an undersea background, a friendly long-neck dinosaur on the shore, a shark skeleton of cartilage, a big ear,
smell lines in dark water, a size line-up (a tiny catshark, a person, a great white, a whale shark), a shark seen
from above and below (dark back, light belly), tail-swing marks, rows of teeth, a pile of lost teeth, a whale shark
sipping tiny plankton, a calm diver, a fishing boat, a heart.
Gentle on purpose: no hunting or biting is shown; the great white and the seal stay far apart, and the fishing
boat is just a boat on the sea.
Borrowed, unchanged: whaleshark from make10_fish.py, dino from make6_grandpa.py, crab from make_coast.py,
boat from make7_fishing.py (through borrow11file).
From the shared library: sharkk, person, heart, cloud, sun.
New too: swish marks behind a swinging tail.
Moving parts: eyes blink, tails wag, bubbles, plankton and clouds drift, the heart bobs.  The sun never moves."""
from b11lib import *

whaleshark = borrow11file("make10_fish.py", ["whaleshark"])["whaleshark"]
dino = borrow11file("make6_grandpa.py", ["dino"])["dino"]
crab = borrow11file("make_coast.py", ["crab"])["crab"]
boat_with = borrow11file("make7_fishing.py", ["boat_with"])["boat_with"]


def sea(top="#5ac8f5", deep="#2f7de1", sand=True, cid="sg"):
    bubbles = part("drift", "".join(f'<circle cx="{bx}" cy="{by}" r="{r}" fill="none" stroke="#e6f7ff" stroke-width="4"/>' for bx, by, r in ((520, 110, 10), (540, 70, 7), (80, 200, 8))))
    floor = f'<path d="M0 540 Q300 505 600 540 V600 H0 Z" fill="#f2d79a" {O}/>' if sand else ""
    return (f'<defs><linearGradient id="{cid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{deep}"/></linearGradient></defs>'
            f'<rect width="600" height="600" fill="url(#{cid})"/>{floor}{bubbles}')


def fishy(x, y, s=1, c="#ffd23f", flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><path d="M-30 0 L-52 -16 V16 Z" fill="{c}" {O4}/>'
            f'<ellipse cx="0" cy="0" rx="32" ry="18" fill="{c}" {O4}/><circle cx="16" cy="-4" r="4" fill="{K}"/></g>')


def school(x, y, n=6, c="#ffd23f", flip=False):
    return "".join(fishy(x + (k % 3) * 60 + (k // 3) * 30, y + (k // 3) * 40, .8, c, flip) for k in range(n))


def skeleton(x, y, s=1):
    """a shark's skeleton outline made of soft blue-white cartilage"""
    ribs = "".join(f'<path d="M{rx} -20 v40" stroke="#cfeaff" stroke-width="8" stroke-linecap="round"/>' for rx in range(-130, 100, 26))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-180 0 H140" stroke="#cfeaff" stroke-width="14" stroke-linecap="round"/>{ribs}'
            f'<path d="M-180 0 L-240 -50 M-180 0 L-230 40" stroke="#cfeaff" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M140 -30 Q200 -30 200 0 Q200 30 140 30 Z" fill="none" stroke="#cfeaff" stroke-width="12"/></g>')


def ear(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -80 Q70 -80 70 -10 Q70 40 30 60 Q10 90 -10 70 Q-30 50 -10 30 Q-50 0 -40 -40 Q-30 -80 0 -80 Z" fill="#f2c49a" {O}/>'
            f'<path d="M-6 -50 Q40 -56 40 -10 Q40 20 10 30" fill="none" stroke="#c98a5a" stroke-width="8"/></g>')


def smell(x, y):
    return part("drift", "".join(f'<path d="M{x + 40 * k} {y} q15 -15 0 -30 q-15 -15 0 -30" fill="none" stroke="#bfe9b6" stroke-width="6"/>' for k in range(3)))


def diver(x, y, s=1):
    """a scuba diver swimming calmly, facing right (body along y)"""
    skin = ROSTER["kai"][1]
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-160 0 L-220 -30 L-220 30 Z" fill="#ffd23f" {O4}/>'
            f'<rect x="-170" y="-26" width="210" height="52" rx="26" fill="#3d4b5c" {O}/><rect x="-110" y="-60" width="120" height="34" rx="16" fill="#ef4b3c" {O}/>'
            f'<circle cx="70" cy="0" r="40" fill="{skin}" {O}/><rect x="60" y="-20" width="44" height="26" rx="10" fill="#cfeaff" {O4}/>'
            f'<path d="M30 -30 Q70 -50 104 -30" fill="none" stroke="{K}" stroke-width="10"/></g>')


def tiny_person(x, y, s=1):
    return person("kai", x, y, s, "happy")


def plankton(pts):
    return part("drift", "".join(f'<circle cx="{px}" cy="{py}" r="5" fill="#bfe9b6" {O4}/>' for px, py in pts))


def seal_on_rock(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 0 Q-80 -60 0 -70 Q80 -60 110 0 Z" fill="#9aa3ad" {O}/>'
            f'<path d="M-60 -60 Q-30 -110 30 -100 Q70 -90 60 -64 Z" fill="#8f9aa8" {O}/><circle cx="40" cy="-96" r="22" fill="#8f9aa8" {O}/>'
            + part("blink", f'<circle cx="48" cy="-100" r="4" fill="{K}"/>') + f'<circle cx="60" cy="-92" r="3" fill="{K}"/></g>')


def teeth_rows(x, y, s=1):
    rows = ""
    for r in range(3):
        rows += "".join(f'<path d="M{tx} {-r * 26} l12 -22 l12 22 Z" fill="#fff" stroke="{K}" stroke-width="3"/>' for tx in range(-120 + r * 8, 120 - r * 8, 24))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-150 30 Q0 -150 150 30 Q0 90 -150 30 Z" fill="#ff9fb0" {O}/>'
            f'<g transform="translate(0 0)">{rows}</g></g>')


P = {}
# cover: a great white shark swims by with a school of little fish
P["cover"] = svg("#5ac8f5", sea(cid="sgc") + sharkk(300, 280, 1.1, "blue") + school(380, 460, 6, "#ffd23f"))

# p3 Introduction. Sharks have lived in the oceans since before dinosaurs walked on Earth. Hundreds of kinds of sharks ...
P["p3"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(130, 70, .5)) + sun(520, 70, 30)
              + f'<path d="M-10 260 H260 Q300 280 280 320 H-10 Z" fill="#c9a060" {O}/>' + dino(170, 270, .45)
              + f'<rect y="300" width="600" height="300" fill="#2f9be1"/>' + sharkk(360, 430, .7, "blue") + sharkk(150, 520, .4, "lemon", True))

# p4 Sharks are fish, but their skeletons are made of cartilage instead of bones. Cartilage is what gives human ears their shape ...
P["p4"] = svg("#5ac8f5", sea(cid="sg4") + skeleton(300, 220, 1.1) + ear(170, 430, 1.1) + sharkk(430, 450, .45, "grey"))

# p5 Sharks have a good sense of smell. They also see well in the dark. Sharks can sense other animals moving in the water.
P["p5"] = svg("#1f3a6b", sea("#2a4f8a", "#10203f", True, "sg5") + sharkk(260, 300, .95, "grey") + smell(420, 280) + school(420, 450, 3, "#ffd23f", True))

# p6 Description. Sharks come in many sizes. Some sharks are only a few inches long. The huge whale shark is the largest fish ...
P["p6"] = svg("#e6f7ff", f'<rect width="600" height="600" fill="#e6f7ff"/><path d="M0 560 H600" stroke="#9aa3ad" stroke-width="6"/>'
              + whaleshark(300, 170, .7) + sharkk(400, 420, .45, "white") + tiny_person(180, 560, .24) + fishy(80, 520, .45, "#c9a060"))

# p7 Many sharks are dark on the top and light on the bottom. This shading makes it harder for other animals to see them.
P["p7"] = svg("#5ac8f5", sea(cid="sg7") + sharkk(300, 250, 1.05, "tiger") + school(200, 460, 3, "#ff8a1f"))

# p8 Sharks swim by swinging their tails from side to side. Fins help sharks steer, turn, and keep their balance.
P["p8"] = svg("#5ac8f5", sea(cid="sg8") + sharkk(330, 290, 1.1, "grey") + "".join(f'<path d="M{70 - 18 * k} {230 - 10 * k} Q{40 - 18 * k} 290 {70 - 18 * k} {350 + 10 * k}" fill="none" stroke="#e6f7ff" stroke-width="6" stroke-linecap="round"/>' for k in range(2)))

# p9 Eating. Most sharks have many rows of teeth. When one tooth breaks off, another one moves up to take its place.
P["p9"] = svg("#5ac8f5", sea(cid="sg9") + teeth_rows(300, 320, 1.6))

# p10 Do You Know? A shark may wear out and regrow a thousand teeth during its lifetime.
P["p10"] = svg("#f2d79a", sea(cid="sg10") + "".join(f'<path d="M{tx} {ty} l14 -30 l14 30 Z" fill="#fff" stroke="{K}" stroke-width="3" transform="rotate({(tx * 7) % 50 - 25} {tx} {ty})"/>'
                                                for tx, ty in ((120, 560), (160, 570), (210, 560), (260, 575), (320, 562), (380, 572), (430, 560), (480, 574), (230, 545), (350, 548)))
               + sharkk(300, 250, .9, "lemon"))

# p11 Most sharks eat fish. Large sharks eat sea lions, dolphins, and other sharks. Some sharks eat shellfish ... flat teeth for crushing shells.
P["p11"] = svg("#5ac8f5", sea(cid="sg11") + sharkk(250, 220, .8, "grey") + school(380, 360, 6, "#7cc7ff") + crab(130, 560, .7)
               + f'<path d="M420 560 q20 -30 40 0 Z" fill="#ffb3c7" {O4}/><path d="M480 566 q16 -26 32 0 Z" fill="#ffd23f" {O4}/>')

# p12 Do You Know? A great white shark can swallow a whole seal in one gulp.
P["p12"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(130, 70, .5)) + sun(520, 70, 30)
               + f'<rect y="240" width="600" height="360" fill="#2f9be1"/><path d="M0 240 H600" stroke="{K}" stroke-width="5"/>'
               + seal_on_rock(470, 250, .9) + sharkk(240, 450, .9, "white"))

# p13 The huge whale shark has tiny teeth but doesn't use them when eating. It swallows very small ocean plants and animals ...
P["p13"] = svg("#5ac8f5", sea(cid="sg13") + whaleshark(260, 320, 1.0) + plankton([(470, 300), (500, 340), (530, 290), (480, 380), (540, 360), (510, 260)]))

# p14 Shark Attacks. Many people are afraid of sharks, but most sharks do not attack humans. Great white sharks are one of the few ...
P["p14"] = svg("#5ac8f5", sea(cid="sg14") + diver(260, 180, .9) + sharkk(360, 420, .7, "nurse", True))

# p15 Shark Hunting. People hunt sharks for their skin, oil, and teeth. Many people eat shark meat, and shark fins are used to make soup.
P["p15"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(130, 70, .5)) + sun(520, 70, 30)
               + f'<rect y="330" width="600" height="270" fill="#2f9be1"/><path d="M0 330 H600" stroke="{K}" stroke-width="5"/>'
               + boat_with(300, 330, 1.2) + sharkk(300, 500, .5, "grey"))

# p16 Many kinds of sharks are now in danger of being completely killed off. Sharks are an important part of the balance of life ...
P["p16"] = svg("#5ac8f5", sea(cid="sg16") + sharkk(290, 300, .95, "blue") + heart(470, 140, 1.2) + school(70, 460, 6, "#ffd23f"))

save("sharks", P)

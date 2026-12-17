"""Smart Crows — new pictures for Picture books 7th.
A crow with a light bulb and a twig tool; a crow perched between an elephant and an ape; a crow hooking a
grub out of a log with a bent twig; a nest woven from string, straws, a bottle cap and a ribbon; a red light
with a crow hopping out to grab a cracked nut while the car waits; a crow on a lamp post picking one face
in a crowd; soft calls to the family vs loud calls to other crows; crows sharing bread; crows chasing a hawk
away from a stranger crow; crows gathering quietly in a bare tree at dusk round one fallen feather; and a
girl and a crow looking at each other.  Borrowed: crow (make7_gaggle.py), elephant (make7_india.py),
hawk (make6_cityanimals.py), bread (make5_helpers.py), log (make5_froghungry.py).
Moving parts: eyes blink, wings flap, the bulb twinkles, music notes drift, the hawk flaps."""
from b7lib import *

crow = borrow7("make7_gaggle.py", ["crow"])["crow"]
elephant = borrow7("make7_india.py", ["elephant"])["elephant"]
hawk = borrow7("make6_cityanimals.py", ["hawk"])["hawk"]
bread = borrow7("make5_helpers.py", ["bread"])["bread"]
log = borrow7("make5_froghungry.py", ["log"])["log"]

def bird(x, y, s=1, flip=False, fly=False, beak_open=False, mad=False):
    """a crow that blinks; beak_open for calling, mad adds a frown line"""
    f = -1 if flip else 1
    extra = part("blink", f'<circle cx="50" cy="-60" r="5" fill="#fff"/><circle cx="51" cy="-60" r="2.5" fill="{K}"/>', "50px -60px")
    if beak_open:
        extra += f'<path d="M60 -56 l24 10 l-22 0 Z" fill="#6b6b78" {O4}/>'
    if mad:
        extra += f'<path d="M40 -72 l18 6" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'
    return crow(x, y, s, flip, fly) + f'<g transform="translate({x} {y}) scale({s * f} {s})">{extra}</g>'

def bulb(x, y, s=1):
    return part("twinkle", f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-30" r="30" fill="#fff6b0" {O4}/><rect x="-14" y="-4" width="28" height="18" fill="#9aa3ad" {O4}/>'
                f'<path d="M-50 -60 l-14 -10 M50 -60 l14 -10 M0 -76 v-18 M-44 -20 h-16 M44 -20 h16" stroke="#ffd23f" stroke-width="6" stroke-linecap="round"/></g>')

def twig(x0, y0, x1, y1, hook=False):
    d = f"M{x0} {y0} L{x1} {y1}" + (f" q{(x1 - x0) * .1:.0f} {18} {-(x1 - x0) * .08:.0f} {24}" if hook else "")
    return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="9" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#a0683a" stroke-width="4" stroke-linecap="round"/>'

def grub(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-20 0 q10 -16 20 0 q10 16 20 0" fill="none" stroke="{K}" stroke-width="14" stroke-linecap="round"/><path d="M-20 0 q10 -16 20 0 q10 16 20 0" fill="none" stroke="#fff2c2" stroke-width="8" stroke-linecap="round"/></g>'

def nut(x, y, s=1, cracked=False):
    if cracked:
        return f'<g transform="translate({x} {y}) scale({s})"><path d="M-22 0 a18 18 0 0 1 18 -18 l4 10 l-6 8 Z" fill="#c98a4b" {O4}/><path d="M22 0 a18 18 0 0 0 -18 -18 l-4 10 l6 8 Z" fill="#c98a4b" {O4}/><ellipse cx="0" cy="4" rx="10" ry="8" fill="#f2d3a2" {O4}/></g>'
    return f'<g transform="translate({x} {y}) scale({s})"><circle r="18" fill="#c98a4b" {O4}/><path d="M0 -18 V18" stroke="#8a5a33" stroke-width="3"/></g>'

def redlight(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-6" y="-200" width="12" height="200" fill="#3d4b5c" {O4}/>'
            f'<rect x="-30" y="-310" width="60" height="140" rx="14" fill="#3d4b5c" {O}/>' + part("twinkle", f'<circle cx="0" cy="-284" r="15" fill="#ff3b30" {O4}/>')
            + f'<circle cx="0" cy="-240" r="14" fill="#7a6a2a"/><circle cx="0" cy="-196" r="14" fill="#2a6a3a"/></g>')

def notes(x, y, s=1, c="#7c4dff"):
    return part("drift", f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 v-50 l30 -8 v46" fill="none" stroke="{c}" stroke-width="6"/><ellipse cx="-8" cy="0" rx="10" ry="8" fill="{c}"/><ellipse cx="22" cy="-12" rx="10" ry="8" fill="{c}"/></g>')

def feather(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 Q-16 -40 0 -80 Q16 -40 0 0 Z" fill="#2b2b38" {O4}/><path d="M0 4 V-74" stroke="#6b6b78" stroke-width="3"/></g>'

def tree_bare(x, y, s=1, c="#5a4030"):
    br = "M0 0 V-300 M0 -160 L-160 -260 M0 -220 L170 -320 M-80 -210 L-120 -310 M90 -270 L110 -360 M0 -300 L-40 -400 M0 -300 L50 -410"
    return f'<g transform="translate({x} {y}) scale({s})"><path d="{br}" stroke="{K}" stroke-width="34" fill="none" stroke-linecap="round"/><path d="{br}" stroke="{c}" stroke-width="22" fill="none" stroke-linecap="round"/></g>'

def sky(c="#cfeaff", gy=470, gc="#8bd46a"):
    return f'<rect width="600" height="600" fill="{c}"/><rect y="{gy}" width="600" height="{600 - gy}" fill="{gc}"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="6"/>'

P = {}
# cover: a crow on a branch with a twig tool and a light bulb idea
P["cover"] = svg("#cfeaff", sky() + cloud(110, 90, .8) + f'<path d="M-10 330 Q300 300 610 340" stroke="{K}" stroke-width="40" fill="none"/><path d="M-10 330 Q300 300 610 340" stroke="#7a5236" stroke-width="28" fill="none"/>'
    + bird(250, 330, 2.2) + twig(440, 205, 560, 260) + bulb(360, 110, 1.1))

# p3 crows are as smart as elephants and apes: a crow on a rock between them
P["p3"] = svg("#e8f6ff", sky("#e8f6ff", 470, "#c9e08a") + elephant(130, 600, .5, False) + A.sitter(500, 600, .6, "ape")
    + rock(330, 600, 1.1, "#9aa3ad") + bird(320, 525, .9) + bulb(300, 220, .8))

# p4 crows solve problems and use tools: a bent twig hooks a grub out of a log
P["p4"] = svg("#dff3ff", sky("#dff3ff", 480, "#8bd46a") + "".join(pine(x, 480, .5, "#3f8f3a") for x in (60, 540)) + log(300, 600, 420)
    + f'<circle cx="440" cy="560" r="14" fill="#5a3a24"/>' + bird(240, 530, 1.1) + twig(330, 470, 430, 552, True) + grub(466, 560, .8) + bulb(140, 150, .8))

# p5 crows build nests from things we throw away
nest = (f'<path d="M-140 0 Q0 80 140 0 Q120 -40 -120 -40 Z" fill="#a0683a" {O}/>'
        + f'<path d="M-130 -20 Q0 40 130 -20 M-120 -4 Q0 50 120 -4" fill="none" stroke="#ffd23f" stroke-width="6"/>'  # string
        + f'<path d="M-110 -30 L-60 30 M60 -34 L110 20" stroke="#ff5fa2" stroke-width="10" stroke-linecap="round"/>'  # straws
        + f'<path d="M-30 -36 q20 50 40 0 q20 50 40 0" fill="none" stroke="#9aa3ad" stroke-width="5"/>'  # wire
        + f'<circle cx="-70" cy="10" r="14" fill="#ef3b2c" {O4}/><path d="M20 10 l30 -10 l-6 24 Z" fill="#7cc7ff" {O4}/>')  # bottle cap, ribbon bow
P["p5"] = svg("#cfeaff", sky() + tree_bare(300, 600, 1.15, "#6a4a32") + f'<g transform="translate(300 300)">{nest}</g>' + bird(250, 280, .9) + bird(370, 290, .75, True))

# p6 crows let cars crack nuts: at the red light the car waits; a crow hops out for the cracked nut
P["p6"] = svg("#dff3ff", street("#dff3ff", 400) + f'<rect y="470" width="600" height="80" fill="#5a6270"/>' + "".join(f'<rect x="{x}" y="500" width="40" height="10" fill="#fff"/>' for x in range(20, 600, 80))
    + "".join(f'<rect x="{x}" y="470" width="22" height="80" fill="#fff"/>' for x in range(330, 470, 36))
    + redlight(540, 470, .9) + V.familycar(130, 560, .8, "#2f9be1") + nut(470, 530, 1, True) + bird(390, 540, .7) + bird(480, 150, .8, fly=True) + nut(470, 200, .7))

# p7 crows learn human faces and pick them out in a crowd
crowd = "".join(bust(w, x, y, .42, e) for w, x, y, e in (("ben", 80, 460, "happy"), ("zoe", 200, 480, "smile"), ("teacher", 330, 460, "happy"), ("jack", 460, 480, "smile"), ("aunt", 560, 460, "happy"),
                                                           ("kai", 140, 560, "smile"), ("uncle", 280, 570, "happy"), ("leo", 410, 570, "smile"), ("mia", 530, 570, "happy")))
P["p7"] = svg("#ffe9c2", f'<rect width="600" height="600" fill="#ffe9c2"/>' + f'<rect x="90" y="150" width="14" height="230" fill="#3d4b5c" {O4}/><rect x="60" y="130" width="80" height="30" rx="10" fill="#3d4b5c" {O4}/>'
    + bird(100, 130, .8) + crowd + part("pulse", f'<circle cx="330" cy="460" r="58" fill="none" stroke="#ff3b30" stroke-width="8" stroke-dasharray="14 8"/>')
    + f'<path d="M150 110 Q270 180 290 400" fill="none" stroke="#ff3b30" stroke-width="5" stroke-dasharray="10 10"/>')

# p8 soft calls for family, loud calls for other crows (two halves)
left = sky("#e8f6ff", 470) + bird(90, 520, .8, beak_open=True) + bird(220, 520, .6, True) + notes(160, 360, .6, "#7c4dff") + text(150, 120, "caw", 28, "#7c4dff")
right = (f'<rect x="305" y="10" width="285" height="580" fill="#ffe0d0"/><rect x="305" y="470" width="285" height="120" fill="#8bd46a"/>' + bird(390, 540, 1.0, beak_open=True, mad=True)
         + bird(530, 130, .55, True, fly=True) + soundword(440, 320, "CAW!", 46, "#fff"))
P["p8"] = svg("#fff8e8", f'<rect width="600" height="600" fill="#fff8e8"/><clipPath id="l8"><rect x="10" y="10" width="285" height="580" rx="20"/></clipPath><g clip-path="url(#l8)">{left}</g>'
    + f'<clipPath id="r8"><rect x="305" y="10" width="285" height="580" rx="20"/></clipPath><g clip-path="url(#r8)">{right}</g>'
    + f'<rect x="10" y="10" width="285" height="580" rx="20" fill="none" {O}/><rect x="305" y="10" width="285" height="580" rx="20" fill="none" {O}/>')

# p9 crows work together to find food and protect their family: sharing a loaf, one on lookout
P["p9"] = svg("#dff3ff", sky("#dff3ff", 440, "#8bd46a") + cloud(450, 80, .7) + f'<rect x="60" y="200" width="20" height="240" fill="#a0683a" {O4}/>' + bird(70, 200, .8)
    + bread(300, 540, 1.6) + bird(190, 560, .8) + bird(420, 560, .8, True) + bird(300, 470, .6, fly=True) + bird(530, 590, .5, True))

# p10 crows even defend crows they don't know: they chase a hawk away from a stranger crow
P["p10"] = svg("#cfeaff", sky("#cfeaff", 500, "#8bd46a") + part("flap", hawk(450, 160, .9, True, True), "50% 50%")
    + bird(260, 220, .7, fly=True, mad=True) + bird(140, 300, .7, fly=True, mad=True) + bird(300, 360, .6, fly=True, mad=True)
    + f'<rect x="60" y="500" width="480" height="20" fill="#b98a5e" {O4}/>' + bird(480, 500, .7, True) + text(500, 420, "?", 40, "#ff3b30"))

# p11 crows gather to say good-bye: many crows sit quietly in a bare tree at dusk; one feather on the ground
P["p11"] = svg("#ffc3a0", f'<defs><linearGradient id="d11" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a6ab8"/><stop offset="1" stop-color="#ffb08a"/></linearGradient></defs><rect width="600" height="600" fill="url(#d11)"/>'
    + f'<rect y="500" width="600" height="100" fill="#6a7a4a"/><path d="M0 500 H600" stroke="{K}" stroke-width="6"/>' + tree_bare(300, 560, 1.2)
    + bird(140, 260, .55) + bird(470, 180, .55, True) + bird(230, 330, .5) + bird(420, 290, .5, True) + bird(300, 140, .5) + bird(360, 390, .45, True)
    + bird(80, 590, .6) + bird(520, 590, .6, True) + feather(190, 570, .8, 70))

# p12 crows watch and learn and feel, like us: a girl and a crow look at each other on a fence
P["p12"] = svg("#e8f6ff", sky("#e8f6ff", 470) + sun(520, 90, 40, True) + f'<rect x="-10" y="380" width="620" height="20" fill="#c9a06a" {O4}/>' + "".join(f'<rect x="{x}" y="380" width="18" height="100" fill="#b98a5e" {O4}/>' for x in (30, 200, 380, 560))
    + bird(420, 380, 1.1, True) + person("mia", 200, 600, .62, "excited", colors=dict(shirt="#2ec4b6", pants="#7c4dff", shoes="#fff")) + heart(320, 200, .7))

save("smart-crows", P)

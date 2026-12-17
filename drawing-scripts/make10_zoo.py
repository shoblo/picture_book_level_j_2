"""A Visit to the Zoo — new pictures for Picture books 10th part 1 (a photo book: every picture is a new drawing).
Fran, Danni and their aunt are new roster people (our own looks, not the photos' children).  Borrowed, unchanged:
zoo from make_zoo4.py, giraffe (and its eye) from make5_tongues.py, rhino from make_stripes.py, zebra from
make7_gaggle.py, elephant from make7_india.py, fountain from make_takingturns.py; tortoise and icecream come from
the shared library.
New: a lioness and a maned lion lying down, a pink flamingo on one leg, a talking info box with a key, a dust
cloud, the zoo school with its sign, a ferret, a mandrill with blue cheeks and a red nose, a cup with a straw.
Moving parts: eyes blink, tails wag, the dust and clouds drift, sound waves twinkle, fountain water bobs.
The sun never moves."""
from b10lib import *

zoo = borrow10("make_zoo4.py", ["zoo"])["zoo"]
_G = borrow10("make5_tongues.py", ["giraffe", "eye"])
giraffe = _G["giraffe"]
rhino = borrow10("make_stripes.py", ["rhino"])["rhino"]
zebra = borrow10("make7_gaggle.py", ["zebra"])["zebra"]
elephant = borrow10("make7_india.py", ["elephant"])["elephant"]
fountain = borrow10("make_takingturns.py", ["fountain"])["fountain"]
ROSTER.update({
    "fran": (KD.P(style="long", hair="#5a2f1b", bow="#7c4dff", shirt="#2f6fd0"), SKINS["light"], dict(shirt="#2f6fd0", pants="#3f6fb5", shoes="#ef4b3c")),
    "danni": (KD.P(style="braids", hair="#3b2414", bow="#ff5fa2", shirt="#ff8a1f"), SKINS["light"], dict(shirt="#ff8a1f", pants="#3d4b5c", shoes="#7c4dff")),
    "zooaunt": (KD.P(style="bun", hair="#c0601e", shirt="#3fbf7f"), SKINS["tan"], dict(shirt="#3fbf7f", pants="#5a4a3a", shoes="#5a3a24")),
    "volunteer": (KD.P(style="bald", hair="#d9d9d9", shirt="#2e8b57", moustache=True), SKINS["light"], dict(shirt="#2e8b57", pants="#6b5a4a", shoes="#2b2b2b")),
    "zooboy": (KD.P(style="short", hair="#c09060", shirt="#2f9be1"), SKINS["light"], dict(shirt="#2f9be1", pants="#3d4b5c", shoes="#ffd23f")),
})

def lion(x, y, s=1, mane=False, flip=False):
    """a big cat lying down, side view facing right, belly on the ground at y; mane=True for the male"""
    f = -1 if flip else 1
    c, d = "#e8b062", "#c98a3a"
    mn = f'<circle cx="150" cy="-120" r="80" fill="#a0522d" {O}/>' + "".join(f'<circle cx="{150 + 74 * math.cos(a):.0f}" cy="{-120 + 74 * math.sin(a):.0f}" r="26" fill="#a0522d" {O4}/>' for a in [k * .7 for k in range(9)]) if mane else ""
    return (f'<g transform="translate({x} {y}) scale({f * s} {s})">' + part("wag", f'<path d="M-160 -40 Q-230 -40 -240 10" fill="none" stroke="{K}" stroke-width="16"/><path d="M-160 -40 Q-230 -40 -240 10" fill="none" stroke="{c}" stroke-width="8"/><ellipse cx="-242" cy="16" rx="14" ry="18" fill="{d}" {O4}/>', "100% 0%")
            + f'<path d="M-170 0 Q-180 -110 -40 -120 Q100 -130 140 -60 Q150 0 120 0 Z" fill="{c}" {O}/>'
            + f'<rect x="80" y="-30" width="120" height="30" rx="14" fill="{c}" {O}/><rect x="-40" y="-26" width="100" height="26" rx="12" fill="{c}" {O4}/>'
            + mn + f'<circle cx="150" cy="-120" r="56" fill="{c}" {O}/><ellipse cx="180" cy="-100" rx="30" ry="22" fill="#fff1d6" {O4}/><path d="M174 -110 l12 0 l-6 8 Z" fill="#5a3a24"/>'
            + f'<circle cx="118" cy="-168" r="16" fill="{c}" {O4}/><circle cx="168" cy="-174" r="16" fill="{c}" {O4}/>'
            + part("blink", f'<circle cx="160" cy="-132" r="6" fill="{K}"/><circle cx="194" cy="-130" r="6" fill="{K}"/>') + '</g>')

def flamingo(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-200 M0 -110 L40 -150 L0 -170" fill="none" stroke="#e85a8a" stroke-width="8"/>'
            f'<ellipse cx="0" cy="-250" rx="90" ry="54" fill="#ff8fb1" {O}/>' + part("flap", f'<path d="M-60 -270 Q0 -300 50 -250 Q-10 -230 -70 -240 Z" fill="#ff5f8f" {O4}/>', "100% 50%")
            + f'<path d="M70 -270 Q120 -340 80 -400 Q40 -460 90 -480" fill="none" stroke="{K}" stroke-width="28" stroke-linecap="round"/><path d="M70 -270 Q120 -340 80 -400 Q40 -460 90 -480" fill="none" stroke="#ff8fb1" stroke-width="18" stroke-linecap="round"/>'
            f'<circle cx="100" cy="-486" r="28" fill="#ff8fb1" {O}/><path d="M122 -490 Q160 -480 156 -440 Q140 -460 120 -470 Z" fill="#2b2b2b" {O4}/>'
            + part("blink", f'<circle cx="104" cy="-494" r="5" fill="{K}"/>') + '</g>')

def infobox(x, y, s=1, talking=True):
    waves = part("twinkle", f'<path d="M{x + 60 * s} {y - 100 * s} q16 20 0 40 M{x + 80 * s} {y - 116 * s} q24 36 0 72" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>') if talking else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-10" y="-60" width="20" height="60" fill="#3fbf7f" {O4}/><rect x="-50" y="-150" width="100" height="90" rx="10" fill="#ffd23f" {O}/>'
            f'<circle cx="-20" cy="-120" r="12" fill="#ef4b3c" {O4}/><circle cx="20" cy="-120" r="12" fill="#2f9be1" {O4}/><rect x="-6" y="-96" width="12" height="26" rx="4" fill="#c9ced6" {O4}/></g>') + waves

def dust(x, y, s=1):
    return part("drift", f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="#e8d4b0" fill-opacity=".85"/>' for dx, dy, r in ((0, 0, 50), (50, -30, 40), (-40, -40, 36), (20, -70, 30), (80, 10, 30))) + '</g>')

def school():
    return (f'<rect width="600" height="600" fill="#dff3ff"/><rect y="470" width="600" height="140" fill="#d7dde3" {O}/><rect x="60" y="150" width="480" height="320" fill="#a0683a" {O}/>'
            f'<rect x="200" y="90" width="200" height="56" rx="10" fill="#ffffff" {O}/>' + text(300, 128, "ZOO SCHOOL", 30)
            + f'<rect x="230" y="250" width="140" height="220" fill="#cfeaff" {O}/><path d="M300 250 V470" stroke="{K}" stroke-width="5"/><rect x="90" y="220" width="110" height="110" fill="#cfeaff" {O4}/><rect x="400" y="220" width="110" height="110" fill="#cfeaff" {O4}/>')

def ferret(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-120 0 Q-60 -50 40 -30 Q90 -20 110 -40" fill="none" stroke="{K}" stroke-width="56" stroke-linecap="round"/>'
            f'<path d="M-120 0 Q-60 -50 40 -30 Q90 -20 110 -40" fill="none" stroke="#c9a27a" stroke-width="44" stroke-linecap="round"/><circle cx="120" cy="-50" r="30" fill="#f2e2c8" {O}/>'
            f'<path d="M100 -60 Q120 -40 140 -60" fill="none" stroke="#5a3a24" stroke-width="12"/><circle cx="150" cy="-44" r="6" fill="{K}"/><circle cx="104" cy="-74" r="10" fill="#c9a27a" {O4}/>'
            + part("blink", f'<circle cx="112" cy="-58" r="4" fill="{K}"/><circle cx="130" cy="-60" r="4" fill="{K}"/>') + '</g>')

def mandrill(x, y, s=1):
    c = "#5a5a6a"
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-110" rx="100" ry="110" fill="{c}" {O}/><ellipse cx="0" cy="-90" rx="60" ry="70" fill="#7a7a8a"/>'
            f'<rect x="-120" y="-30" width="80" height="34" rx="16" fill="{c}" {O}/><rect x="40" y="-30" width="80" height="34" rx="16" fill="{c}" {O}/>'
            f'<circle cx="0" cy="-260" r="80" fill="{c}" {O}/><path d="M-60 -300 Q0 -360 60 -300" fill="#8a7a3a" {O4}/>'
            f'<path d="M-36 -270 Q-50 -190 -10 -180 L-6 -270 Z M36 -270 Q50 -190 10 -180 L6 -270 Z" fill="#4a7fd8" {O4}/>'
            f'<path d="M-10 -280 H10 L14 -190 Q0 -180 -14 -190 Z" fill="#e8302a" {O4}/>'
            + part("blink", f'<circle cx="-24" cy="-290" r="8" fill="#ffb627"/><circle cx="24" cy="-290" r="8" fill="#ffb627"/><circle cx="-24" cy="-290" r="4" fill="{K}"/><circle cx="24" cy="-290" r="4" fill="{K}"/>') + '</g>')

def drinkcup(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M10 -120 L40 -180" stroke="#ef4b3c" stroke-width="8"/><path d="M-36 -120 H36 L28 0 H-28 Z" fill="#cfeaff" {O}/><path d="M-32 -80 H32 L28 0 H-28 Z" fill="#c97a3a"/><path d="M-36 -120 H36 L28 0 H-28 Z" fill="none" {O}/></g>'

def rocks(y=470):
    return blob([(80, y, 60), (180, y + 10, 50), (500, y, 70)], "#c9b8a0")

P = {}
# cover: a giraffe looks over the fence at the zoo
P["cover"] = svg("#dff3ff", zoo() + sun(80, 80, 34) + giraffe(220, 590, .95, tongue_out=False) + person("danni", 470, 600, .42, "excited", wave=True))

# p3 Fran and Danni are sisters ... visiting the zoo with their aunt.
P["p3"] = svg("#dff3ff", zoo() + sun(520, 80, 34) + person("zooaunt", 130, 600, .74, "happy") + person("fran", 320, 600, .62, "happy") + person("danni", 470, 600, .54, "excited", wave=True))

# p4 The first animal they see is a beautiful lion ... not in a cage ... a huge home at the zoo.
P["p4"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + sun(520, 80, 34) + f'<rect y="380" width="600" height="230" fill="#c9e8a0" {O}/>'
    + rocks(400) + blob([(-20, 330, 90), (620, 320, 90)], "#6cc04a") + lion(310, 540, 1.05))

# p5 A colorful box is near each animal. When Danni turns a key, she hears a voice ... male lion ... mane ... lioness.
P["p5"] = svg("#dff3ff", zoo() + lion(380, 450, .7, mane=True) + infobox(160, 600, 1.4) + person("danni", 70, 600, .52, "excited"))

# p6 Next, they visit the elephants ... African and Indian ... giving itself a dust shower.
P["p6"] = svg("#f2e2c0", f'<rect width="600" height="600" fill="#f2e2c0"/>' + sun(80, 80, 34) + f'<rect y="420" width="600" height="190" fill="#d9b86a" {O}/>'
    + elephant(260, 560, 1, spray=False) + dust(420, 150, 1.2) + dust(470, 240, .8))

# p7 "The flamingo is beautiful," says Fran. "Look at its long, skinny legs."
P["p7"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/><rect y="460" width="600" height="150" fill="#7ccbd8" {O}/>' + flamingo(300, 560, 1))

# p8 "Look at the rhinoceroses and their pointed horns ... thick, wrinkly skin."
P["p8"] = svg("#dff3ff", zoo() + rhino(380, 560, .9) + person("danni", 90, 600, .55, "excited"))

# p9 The girls are surprised to find a school in the zoo. They go into the school to find out.
P["p9"] = svg("#dff3ff", school() + person("fran", 200, 600, .52, "excited") + person("danni", 420, 600, .46, "happy"))

# p10 There are volunteers inside the school. They teach children about the animals. This boy is learning about ferrets.
P["p10"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470) + person("volunteer", 200, 600, .78, "happy", over=ferret(60, -240, .8)) + person("zooboy", 470, 600, .55, "excited"))

# p11 After leaving the school, the girls visit the mandrill baboon. He has colorful cheeks. Danni: "my favorite animal."
P["p11"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/>' + blob([(-20, 100, 120), (620, 80, 120)], "#6cc04a") + f'<rect y="470" width="600" height="140" fill="#c9b8a0" {O}/>'
    + mandrill(330, 520, 1.1))

# p12 Danni finds a water fountain. "Which is your favorite animal?" "You'll have to guess," says Fran.
P["p12"] = svg("#dff3ff", zoo() + fountain(300, 560, 1.1) + person("danni", 160, 600, .52, "happy") + person("fran", 460, 600, .6, "smile"))

# p13 "I think your favorite is the giraffe." "I like giraffes, but they're not my favorite."
P["p13"] = svg("#dff3ff", zoo() + giraffe(170, 590, .8, tongue_out=False) + giraffe(400, 600, .68, tongue_out=False))

# p14 "The zebra looks like he's wearing pajamas ... Zebras must be your favorite." "No they aren't." "I give up."
P["p14"] = svg("#dff3ff", zoo() + zebra(260, 560, .95, run=False))

# p15 "The tortoise is my favorite ... They carry their houses on their backs."
P["p15"] = svg("#dff3ff", zoo() + tortoise(220, 540, 1.3) + person("fran", 500, 600, .55, "excited") + heart(500, 200, .7))

# p16 The sisters are tired and thirsty. They enjoy drinks and treats. They had fun learning about the animals.
P["p16"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/>' + table(300, 470, 560, 30)
    + bust("danni", 180, 300, .7, "happy") + bust("fran", 420, 290, .75, "excited") + icecream(90, 470, .7) + drinkcup(490, 470, .7))

save("a-visit-to-the-zoo", P)

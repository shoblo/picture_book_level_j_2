"""Turkeys in the Trees — new pictures for Picture books 10th part 2 (our own drawings, not the book's).
Tom and his grandma are new roster people with our own looks. Borrowed, unchanged: the roast turkey on a
platter from make9_thanksgiving.py, corncob from make9b_goat.py. From the shared library: person, house, tree, pine, hills, sun, cloud,
think, lines, notes, pumpkin, table.
New: a wild turkey (walking, pecking, perched, flying, or a tom showing off with his tail fanned), a white farm
turkey, three-toed tracks, autumn trees with orange leaves, a split-rail fence, a turkey feather, arrows with
feather fletching, a feathered cape on a stand, a long harvest table.
Moving parts: eyes blink, wings flap, tails wag, leaves drift, the purring notes twinkle. The sun never moves."""
from b10lib import *

roast = borrow10("make9_thanksgiving.py", ["turkey"])["turkey"]
corncob = borrow10("make9b_goat.py", ["corncob"])["corncob"]

ROSTER.update({
    "tomkid": (KD.P(style="short", hair="#5a2f1b", shirt="#d9304a"), SKINS["light"], dict(shirt="#d9304a", pants="#7cb0e0", shoes="#ffd23f")),
    "tgran": (KD.P(style="bun", hair="#a0a0a0", shirt="#2f4fa0"), SKINS["light"], dict(shirt="#2f4fa0", pants="#8a5a34", shoes="#2f6f6a")),
    "pal1": (KD.P(style="short", hair="#2b2118", shirt="#c9a06a"), SKINS["brown"], dict(shirt="#c9a06a", pants="#5a4a3a", shoes="#3a2a20")),
    "pal2": (KD.P(style="long", hair="#2b2118", shirt="#8a6a4a"), SKINS["tan"], dict(shirt="#8a6a4a", pants="#5a4a3a", shoes="#3a2a20")),
    "pal3": (KD.P(style="bun", hair="#c0601e", shirt="#e8e2d0"), SKINS["light"], dict(shirt="#e8e2d0", pants="#3d4b5c", shoes="#2b2b2b")),
})
BODY, WING, HEAD = "#6b4a33", "#8a6a4a", "#9ab8e0"


def turkey(x, y, s=1, pose="walk", flip=False, white=False):
    """a wild turkey facing right, feet at y. pose: walk | peck | perch (sitting on a branch at y) | fly | fan (a tom with its tail spread)"""
    f = -1 if flip else 1
    body, wing = ("#fbfbf6", "#e8e8e0") if white else (BODY, WING)
    head = (f'<path d="M40 -90 Q60 -140 80 -150" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M40 -90 Q60 -140 80 -150" fill="none" stroke="{HEAD}" stroke-width="12" stroke-linecap="round"/>'
            f'<circle cx="84" cy="-152" r="16" fill="{HEAD}" {O4}/><path d="M98 -152 L114 -146 L98 -142 Z" fill="#ffd23f" {O4}/><path d="M88 -140 q4 20 -4 30" fill="none" stroke="#d9302a" stroke-width="7" stroke-linecap="round"/>'
            + part("blink", f'<circle cx="88" cy="-156" r="4" fill="{K}"/>'))
    if pose == "peck":
        head = (f'<path d="M40 -90 Q80 -60 90 -20" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M40 -90 Q80 -60 90 -20" fill="none" stroke="{HEAD}" stroke-width="12" stroke-linecap="round"/>'
                f'<circle cx="92" cy="-16" r="16" fill="{HEAD}" {O4}/><path d="M104 -10 L118 2 L100 0 Z" fill="#ffd23f" {O4}/>' + part("blink", f'<circle cx="96" cy="-20" r="4" fill="{K}"/>'))
    legs = "" if pose in ("perch", "fly") else f'<path d="M-10 -40 V0 M20 -40 V0 M-10 0 l-14 6 M-10 0 l14 6 M20 0 l-14 6 M20 0 l14 6" stroke="#d98a3a" stroke-width="6" stroke-linecap="round"/>'
    tail = part("wag", f'<path d="M-60 -80 Q-130 -100 -140 -50 Q-110 -40 -60 -50 Z" fill="{wing}" {O4}/>', "100% 50%")
    if pose == "fan":
        tail = "".join(f'<path d="M-20 -80 L{-20 + 150 * math.cos(math.radians(a)):.0f} {-80 - 150 * math.sin(math.radians(a)):.0f}" stroke="{K}" stroke-width="40" stroke-linecap="round"/>'
                       f'<path d="M-20 -80 L{-20 + 150 * math.cos(math.radians(a)):.0f} {-80 - 150 * math.sin(math.radians(a)):.0f}" stroke="{wing if k % 2 else body}" stroke-width="30" stroke-linecap="round"/>' for k, a in enumerate(range(60, 181, 15)))
    wings = ""
    if pose == "fly":
        wings = part("flap", f'<path d="M-20 -90 Q-60 -220 -140 -230 Q-110 -170 -60 -80 Z" fill="{wing}" {O4}/>', "100% 100%") + part("flapR", f'<path d="M10 -90 Q40 -220 120 -240 Q90 -170 30 -80 Z" fill="{wing}" {O4}/>', "0% 100%")
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">' + tail + legs
            + f'<ellipse cx="0" cy="-70" rx="70" ry="46" fill="{body}" {O}/><path d="M-40 -80 Q0 -100 40 -70 Q0 -40 -40 -60 Z" fill="{wing}" {O4}/>' + wings + head + '</g>')


def autumntree(x, y, s=1, c="#e8803a"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 0 L-10 -180 Q-60 -220 -100 -230 M-10 -170 Q40 -220 110 -230" fill="none" stroke="{K}" stroke-width="30" stroke-linecap="round"/>'
            f'<path d="M-14 0 L-10 -180 Q-60 -220 -100 -230 M-10 -170 Q40 -220 110 -230" fill="none" stroke="#8a6a5a" stroke-width="20" stroke-linecap="round"/>'
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" {O4}/>' for cx, cy, r in ((-90, -260, 60), (0, -300, 80), (90, -260, 64), (-40, -230, 50), (50, -230, 50))) + '</g>')


def fall(gy=440, sky="#cfeaff"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + cloud(470, 70, .7) + f'<path d="M0 {gy} Q300 {gy - 40} 600 {gy} V600 H0 Z" fill="#a8d070" {O}/>'
            + part("drift", "".join(leaf(x, yy, .6, r, c) for x, yy, r, c in ((80, 160, 20, "#e0902a"), (300, 120, -40, "#c0601e"), (520, 200, 30, "#d9b02a")))))


def railfence(y=430):
    return "".join(f'<path d="M{x} {y} V{y - 60}" stroke="#6b4a33" stroke-width="10"/>' for x in range(20, 600, 120)) + f'<path d="M0 {y - 50} H600 M0 {y - 25} H600" stroke="#8a6a4a" stroke-width="8"/>'


def tracks(pts):
    return "".join(f'<path d="M{x} {y} l-14 -24 M{x} {y} l0 -28 M{x} {y} l14 -24 M{x} {y} l0 10" stroke="#6b4a33" stroke-width="5" stroke-linecap="round"/>' for x, y in pts)


def feather(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 60 Q-30 0 0 -70 Q30 0 0 60 Z" fill="#8a6a4a" {O4}/>'
            + "".join(f'<path d="M0 {k} l-16 -10 M0 {k} l16 -10" stroke="#fff" stroke-width="3"/>' for k in (-40, -14, 12, 38)) + f'<path d="M0 60 V-70" stroke="{K}" stroke-width="3"/></g>')


def arrow_(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-150 0 H150" stroke="#a8743a" stroke-width="8"/><path d="M150 -12 L180 0 L150 12 Z" fill="#9aa3ad" {O4}/>'
            f'<path d="M-150 0 L-120 -24 H-90 L-110 0 Z M-150 0 L-120 24 H-90 L-110 0 Z" fill="#8a6a4a" {O4}/></g>')


def cape(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-260" stroke="#6b4a33" stroke-width="10"/>'
            f'<path d="M-60 -240 H60 L90 -60 Q0 -40 -90 -60 Z" fill="#c9a06a" {O}/>'
            + "".join(feather(fx, fy, .45, r) for fx, fy, r in ((-50, -120, 10), (0, -110, 0), (50, -120, -10), (-30, -180, 0), (30, -180, 0))) + '</g>')


P = {}

# cover: a big turkey flies up in front of Grandma and Tom
P["cover"] = svg("#cfeaff", fall() + autumntree(470, 460, .9) + person("tgran", 120, 600, .45, "excited") + person("tomkid", 220, 600, .36, "excited")
    + turkey(330, 300, 1, "fly"))

# p3 Tom was visiting Grandma for a week. Her house was in a valley near the deep woods.
P["p3"] = svg("#cfeaff", fall(380) + hills(400, "#b8e080", "#a8d070") + house(380, 330, 150, 110, "#fff6e0", "#8a5a34", "#2f6fd0")
    + pine(80, 330, .6, "#3f7f4a") + autumntree(250, 420, .6) + railfence(500) + f'<path d="M300 600 Q300 480 440 340" fill="none" stroke="#d9c08a" stroke-width="40"/>'
    + person("tgran", 260, 590, .32, "happy") + person("tomkid", 320, 590, .26, "happy"))

# p4 After lunch, Grandma took Tom on a walk ... tracks with three long toes. "Those are big bird feet."
P["p4"] = svg("#cfeaff", fall(420) + autumntree(80, 440, .8) + f'<path d="M0 470 H600 V600 H0 Z" fill="#c9a06a" {O}/>' + tracks([(200, 560), (260, 530), (320, 570), (380, 540)])
    + person("tomkid", 160, 600, .4, "excited", wave=True) + person("tgran", 470, 600, .5, "happy"))

# p5 "Those are wild turkey tracks," said Grandma. "If we are quiet, maybe we will see them!"
P["p5"] = svg("#cfeaff", fall(420) + pine(440, 430, .6, "#3f7f4a") + autumntree(540, 440, .6, "#d9b02a") + tracks([(300, 560), (360, 590)])
    + person("tgran", 200, 600, .52, "smile") + person("tomkid", 420, 600, .4, "happy"))

# p6 Grandma and Tom walked quietly toward the trees. Suddenly, there was a loud whoosh right in front of them.
P["p6"] = svg("#cfeaff", fall() + autumntree(470, 460, .9) + person("tgran", 110, 600, .45, "scared") + person("tomkid", 210, 600, .36, "scared")
    + turkey(360, 330, .9, "fly") + lines(260, 300, 3, 200, 40))

# p7 Two big, dark birds flew up from the tall grass ... into the lowest branches ... Tom saw pale blue heads looking at him.
P["p7"] = svg("#cfeaff", fall() + f'<path d="M0 230 Q300 200 600 250" fill="none" stroke="#8a6a5a" stroke-width="26" stroke-linecap="round"/>'
    + part("drift", "".join(leaf(x, 190, .8, r, "#e8803a") for x, r in ((60, 10), (200, -20), (360, 30), (520, 0))))
    + turkey(170, 222, .7, "perch") + turkey(420, 226, .7, "perch", flip=True) + person("tomkid", 300, 600, .45, "excited"))

# p8 The turkeys were almost as big as he was. "I didn't know turkeys could fly." "Wild turkeys like to show off."
P["p8"] = svg("#cfeaff", fall() + autumntree(110, 460, .9) + turkey(150, 220, .6, "perch") + turkey(300, 560, .8, "fan") + turkey(90, 560, .5, "peck", flip=True)
    + person("tgran", 450, 600, .45, "happy") + person("tomkid", 540, 600, .36, "excited"))

# p9 "During the day, turkeys look for bugs and seeds in the grass. At night they like to sleep in trees."
P["p9"] = svg("#cfeaff", fall() + autumntree(470, 460, .9) + turkey(130, 560, .6, "peck") + turkey(300, 520, .6, "walk") + turkey(200, 600, .55, "peck", flip=True)
    + turkey(480, 200, .45, "perch"))

# p10 "Are these the turkeys we eat on Thanksgiving?" "No, those turkeys live on turkey farms," said Grandma.
P["p10"] = svg("#cfeaff", fall() + person("tgran", 200, 600, .48, "happy") + person("tomkid", 360, 600, .38, "happy")
    + think(300, 110, 300, 150, turkey(250, 175, .4, "walk", white=True) + turkey(370, 175, .4, "walk", white=True), (330, 340)) + turkey(510, 590, .5, "walk", flip=True))

# p11 "Wild turkeys have always lived here ... Native Americans hunted turkeys for food. They used turkey feathers on arrows and clothing."
P["p11"] = svg("#e8f0d8", f'<rect width="600" height="600" fill="#e8f0d8"/><rect y="460" width="600" height="150" fill="#a8d070" {O}/>'
    + cape(150, 520, 1) + arrow_(400, 200, .9, -10) + arrow_(400, 290, .9, -10) + feather(500, 430, 1, 20) + feather(330, 420, .9, -15)
    + turkey(470, 590, .5, "walk", flip=True))

# p12 "Native Americans taught the early Pilgrims to hunt turkeys. Everyone ate a turkey dinner together at the first Thanksgiving."
P["p12"] = svg("#cfeaff", fall() + person("pal1", 110, 560, .42, "happy") + person("pal2", 230, 560, .4, "happy") + person("pal3", 370, 560, .4, "happy") + person("pal1", 490, 560, .42, "happy")
    + table(300, 600, 580, 140, "#c9a06a") + roast(300, 450, .7) + pumpkin(120, 460, .4) + corncob(480, 450, .7))

# p13 "Lots of people like to watch wild turkeys. Maybe we like the way turkeys walk or how big they are."
P["p13"] = svg("#cfeaff", fall() + pine(90, 460, .7, "#3f7f4a") + autumntree(500, 450, .7) + person("tgran", 180, 600, .48, "happy") + person("tomkid", 280, 600, .38, "excited")
    + turkey(400, 590, .62, "fan", flip=True))

# p14 Tom watched as one turkey flew to the ground ... feathers shining in the sun. Another flew next to it. They made soft, purring sounds.
P["p14"] = svg("#cfeaff", fall() + sun(520, 80, 38) + turkey(150, 220, .6, "fly", flip=True) + turkey(240, 560, .65, "walk") + turkey(430, 560, .65, "walk", flip=True)
    + notes([(330, 360, .7), (360, 320, .6)], "#8a6a4a"))

# p15 "Don't turkeys gobble?" "Only the big tom turkeys gobble." "Tom turkey?" Tom laughed.
P["p15"] = svg("#cfeaff", fall() + person("tgran", 140, 560, .4, "happy") + person("tomkid", 240, 560, .32, "excited") + turkey(390, 600, .8, "fan", flip=True)
    + lines(290, 470, 3, 200, 26))

# p16 "A male turkey is called a tom," Grandma smiled. "So am I!" Tom said.
P["p16"] = svg("#cfeaff", fall() + autumntree(110, 450, .8) + person("tomkid", 250, 600, .42, "excited") + person("tgran", 420, 600, .5, "smile")
    + turkey(330, 600, .5, "fan"))

save("turkeys-in-the-trees", P)

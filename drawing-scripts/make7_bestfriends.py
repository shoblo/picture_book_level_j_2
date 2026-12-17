"""Best of Friends — new pictures for Picture books 7th.
Two house cats: Tiger, a ginger cat with a green collar, and Lily, a grey cat with a pink collar (the grey
cat of b4lib/b5lib, given her own collar here).  They hiss at each other over the food bowl, a toy mouse,
the cat bed, a lap and the back door - but when nobody is home they curl up together in one bed.
Moving parts: eyes blink, tails wag, the HISS! bursts and hearts bob, Zzz drifts."""
from b7lib import *

TIGER = ("#ffad5a", "#fff1de", "#e07a2a")
LILYC = ("#b9c3cf", "#eef2f6", "#8794a3")
TIGER_COLLAR, LILY_COLLAR = "#3fbf7f", "#ff5fa2"
SIT_TIGER = ()                                   # the critter cat is ginger already
SIT_LILY = [("#ff9f43", "#b9c3cf"), ("#ffe0bd", "#eef2f6"), ("#d9782a", "#8794a3")]

def tiger_side(x, y, s=.6, pose="walk", flip=False):
    return sidecat(x, y, s, *TIGER, TIGER_COLLAR, pose, flip)

def lily_side(x, y, s=.6, pose="walk", flip=False):
    return sidecat(x, y, s, *LILYC, LILY_COLLAR, pose, flip)

def tiger_sit(x, y, s=.6, flip=False):
    return sitcat(x, y, s, SIT_TIGER, TIGER_COLLAR, flip)

def lily_sit(x, y, s=.6, flip=False):
    return sitcat(x, y, s, SIT_LILY, LILY_COLLAR, flip)

def hiss(x, y, rot=-8, size=40):
    return part("bob", soundword(x, y, "HISS!", size, "#fff36b", rot, "#ff6b5b"))

def home(wall="#f3e6ff", floor="#c9a77a", fy=440):
    return (f'<rect width="600" height="600" fill="{wall}"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#e2cff7"/>' for x in range(30, 600, 60) for y in range(30, fy, 60))
            + f'<rect y="{fy}" width="600" height="{600 - fy}" fill="{floor}"/><path d="M0 {fy} H600" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<path d="M{x} {fy} L{x - 60} 600" stroke="#b08a5a" stroke-width="4"/>' for x in range(80, 700, 120)))

def catbed(x, y, s=1, front=True):
    """a round woven cat bed with a red cushion, bottom-centre x,y; draw back first, cats, then front"""
    if not front:
        return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-70" rx="200" ry="60" fill="#d9a35a" {O}/><ellipse cx="0" cy="-64" rx="170" ry="44" fill="#ef6f6c"/>' + "".join(f'<circle cx="{dx}" cy="{-64 + dy}" r="6" fill="#fff"/>' for dx, dy in ((-120, 0), (-60, -20), (0, 10), (60, -16), (120, 4), (-20, -30), (90, 20), (-90, 22))) + '</g>'
    weave = "".join(f'<path d="M{dx} -60 Q{dx + 10} -30 {dx} 0" fill="none" stroke="#b07a3a" stroke-width="4"/>' for dx in range(-180, 200, 30))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-200 -70 Q-200 0 0 0 Q200 0 200 -70 Q190 -40 0 -40 Q-190 -40 -200 -70 Z" fill="#d9a35a" {O}/>'
            f'<clipPath id="bedweave{int(x)}"><path d="M-200 -70 Q-200 0 0 0 Q200 0 200 -70 Q190 -40 0 -40 Q-190 -40 -200 -70 Z"/></clipPath><g clip-path="url(#bedweave{int(x)})">{weave}</g></g>')

def foodbowl(x, y, c="#2f9be1"):
    return f'<path d="M{x - 60} {y - 36} H{x + 60} L{x + 46} {y} H{x - 46} Z" fill="{c}" {O4}/><ellipse cx="{x}" cy="{y - 36}" rx="60" ry="12" fill="#a0683a" {O4}/>' + "".join(f'<circle cx="{x + dx}" cy="{y - 40}" r="7" fill="#7a4a22"/>' for dx in (-30, -10, 12, 32))

def toymouse(x, y, s=1, string_to=None):
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-44 4 Q-30 -40 20 -30 Q40 -24 44 0 Z" fill="#9aa8b8" {O4}/><circle cx="0" cy="-36" r="12" fill="#ff8fa3" {O4}/><circle cx="34" cy="-12" r="4" fill="{K}"/></g>'
    if string_to:
        g = f'<path d="M{x - 40} {y} Q{(x + string_to[0]) / 2} {y + 40} {string_to[0]} {string_to[1]}" fill="none" stroke="{K}" stroke-width="3"/>' + g
    return g

def backdoor(x, y, open_=True):
    g = f'<rect x="{x - 90}" y="{y - 330}" width="180" height="330" fill="#fff" {O}/>'
    if open_:
        return (g + f'<rect x="{x - 80}" y="{y - 320}" width="160" height="320" fill="#bfe6ff"/><rect x="{x - 80}" y="{y - 110}" width="160" height="110" fill="#8bd46a"/>'
                + flower(x - 40, y - 20, .5, "#ff5fa2", 60) + flower(x + 40, y - 10, .5, "#ffd23f", 70)
                + f'<path d="M{x + 80} {y - 320} L{x + 150} {y - 300} V{y + 10} L{x + 80} {y} Z" fill="#3fbf7f" {O}/>')
    return g + f'<rect x="{x - 80}" y="{y - 320}" width="160" height="320" fill="#3fbf7f" {O4}/><circle cx="{x - 56}" cy="{y - 160}" r="10" fill="#ffd23f" {O4}/>'

def lap_scene(cat_on_lap, cat_on_floor):
    seat = sofa(300, 560, 460, "#7cc7ff", "#5aa9e6")
    return home("#e8f6ff", "#d9b47a", 450) + seat + cut_below(bust("leo", 330, 250, .8, expr="smile"), 470, "lapcut") + cat_on_lap + cat_on_floor

P = {}
# cover: Tiger and Lily sit together by the window with a heart between them
window = f'<rect x="170" y="60" width="260" height="200" rx="8" fill="#bfe6ff" {O}/><path d="M300 60 V260 M170 160 H430" stroke="{K}" stroke-width="6"/>' + smallcloud(240, 110, .5)
P["cover"] = svg("#f3e6ff", home() + window + rug(300, 550, 240, 40, "#7cc7ff", "#fff") + tiger_sit(215, 560, .72) + lily_sit(385, 560, .72, flip=True)
    + heart(300, 330, .9) + heart(200, 300, .4) + heart(400, 290, .45))

# p3 enemies: the two cats face each other, backs up, both hissing
P["p3"] = svg("#f3e6ff", home() + tiger_side(135, 520, .72, "crouch") + lily_side(465, 520, .72, "crouch", flip=True)
    + hiss(150, 170) + hiss(450, 170, 8))

# p4 the food bowl: Lily got there first and eats; Tiger hisses at her
P["p4"] = svg("#fff4e0", home("#fff4e0", "#c9a77a") + foodbowl(470, 540) + lily_side(375, 540, .7, "crouch")
    + tiger_side(95, 520, .55, "walk") + hiss(130, 230))

# p5 the toy: Tiger bats the toy mouse on its string; Lily hisses from the rug
P["p5"] = svg("#e8f6ff", home("#e8f6ff", "#c9a77a") + rug(300, 540, 260, 40, "#ffd23f", "#ef4b3c")
    + part("tilt", toymouse(260, 470, 1, (300, 0)), "50% 0%") + tiger_side(140, 530, .7, "run") + lily_sit(470, 560, .62, flip=True) + hiss(470, 200, 8))

# p6 the bed: Lily is fast asleep; Tiger pokes her awake with his paw
P["p6"] = svg("#f3e6ff", home() + catbed(330, 560, 1, False) + curlcat(330, 520, .8, *LILYC) + catbed(330, 560, 1)
    + tiger_side(110, 520, .6, "walk") + part("drift", text(420, 300, "Z z z", 44, "#7c4dff")) + text(200, 320, "Wake up!", 34, "#e07a2a"))

# p7 the lap: Tiger curls up in Leo's lap on the sofa; Lily hisses from the floor
P["p7"] = svg("#e8f6ff", lap_scene(curlcat(330, 470, .75, *TIGER), lily_sit(110, 590, .55)) + hiss(120, 220))

# p8 the back door opens and both cats race for it, hissing on the way
P["p8"] = svg("#fff4e0", home("#fff4e0", "#c9a77a") + backdoor(470, 450) + tiger_side(290, 560, .62, "run") + lily_side(130, 520, .55, "run")
    + hiss(140, 260) + soundword(220, 120, "ME FIRST!", 32, "#fff", -6, "#2f9be1"))

# p9 nobody home: the room is quiet; the cats sit side by side and peek at each other
clock = f'<circle cx="480" cy="120" r="50" fill="#fff" {O}/><path d="M480 120 V86 M480 120 L504 130" stroke="{K}" stroke-width="6" stroke-linecap="round"/>'
P["p9"] = svg("#e9e2ff", home("#e9e2ff", "#b9a07e") + clock + armchair(120, 450, .8, "#7cc7ff", "#5aa9e6")
    + tiger_sit(270, 560, .6) + lily_sit(400, 560, .6, flip=True) + part("bob", text(335, 300, "?", 70, "#7c4dff")))

# p10 best of friends: curled up together, hearts floating up
P["p10"] = svg("#ffe9f2", home("#ffe9f2", "#c9a77a") + catbed(300, 560, 1.15, False) + curlcat(240, 520, .85, *TIGER) + curlcat(360, 515, .85, *LILYC)
    + catbed(300, 560, 1.15) + heart(300, 210, .9) + heart(180, 270, .5) + heart(420, 260, .5))

save("best-of-friends", P)

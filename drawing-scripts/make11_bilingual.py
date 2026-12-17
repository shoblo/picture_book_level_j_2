"""Being Bilingual — new pictures for Picture books 11th part 1 (the book is photos; these are our own drawings,
with made-up children, not the people in the photos).
New roster kids: andre, manuel, waya, doli, nelli, itati, inti (our own looks) and the music group.
New: two-language hello bubbles, a laptop, a keyboard with letters, a bluebird, a mug of cocoa and a chocolate bar,
a white stone, a hand drum, a weaving loom with a striped cloth.
Borrowed, unchanged: guitar from make9b_owl.py.  From the shared library: person, room, board, desk, street,
skyline, hills, cloud, sun, flyer (the bluebird), bubble, stars.
Moving parts: eyes blink, bubbles bob, the bluebird's wing flaps, notes twinkle, clouds drift.  The sun never moves."""
from b11lib import *

guitar = borrow11("make9b_owl.py", ["guitar"])["guitar"]

ROSTER.update({
    "andre": (KD.P(style="short", hair="#1f1a17", shirt="#8a5a34"), SKINS["dark"], dict(shirt="#8a5a34", pants="#3d4b5c", shoes="#ef4b3c")),
    "manuel": (KD.P(style="messy", hair="#3b2414", shirt="#2f4fb5"), SKINS["tan"], dict(shirt="#2f4fb5", pants="#3d4b5c", shoes="#ffffff")),
    "waya": (KD.P(style="long", hair="#1f1a17", shirt="#2fc4d9"), SKINS["tan"], dict(shirt="#2fc4d9", pants="#3f6fb5", shoes="#7c4dff")),
    "doli": (KD.P(style="long", hair="#1f1a17", shirt="#3d3d55", bow="#2f9be1"), SKINS["brown"], dict(shirt="#3d3d55", pants="#2f9be1", shoes="#ffd23f")),
    "nelli": (KD.P(style="long", hair="#3b2414", shirt="#ffffff"), SKINS["tan"], dict(shirt="#ffffff", pants="#ff5fa2", shoes="#3fbf7f")),
    "itati": (KD.P(style="braids", hair="#1f1a17", bow="#ef4b3c", shirt="#d94a4a"), SKINS["tan"], dict(shirt="#d94a4a", pants="#3f6fb5", shoes="#ffd23f")),
    "inti": (KD.P(style="braids", hair="#2b2118", bow="#ff8a1f", shirt="#ff5fa2"), SKINS["brown"], dict(shirt="#ff5fa2", pants="#7c4dff", shoes="#3d2a1a")),
    "abuelo": (KD.P(style="bald", hair="#e9e9e9", shirt="#ffffff", beard=True), SKINS["light"], dict(shirt="#ffffff", pants="#6b5a8a", shoes="#3d2a1a")),
    "signer": (KD.P(style="short", hair="#e8c050", shirt="#2b4a3a"), SKINS["light"], dict(shirt="#2b4a3a", pants="#3d4b5c", shoes="#2b2b2b")),
})


def two_hellos(x, y, a, b, side="left"):
    """two speech bubbles stacked, one word in each language"""
    return bubble(x, y, a, 40, side) + bubble(x + (40 if side == "left" else -40), y + 90, b, 40, side, "#fff6b0")


def classroom(wall="#fff1d6", text_="ABC"):
    return room(wall, "#d9a066", 470) + board(150, 60, 300, 170, text_)


def laptop(x, y, s=1, screen=""):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 0 H110 L130 20 H-130 Z" fill="#c9ced6" {O}/>'
            f'<rect x="-100" y="-150" width="200" height="150" rx="10" fill="#3d4b5c" {O}/><rect x="-88" y="-138" width="176" height="126" rx="6" fill="#dff3ff"/>{screen}</g>')


def keyboard(x, y, s=1):
    keys = "".join(f'<rect x="{-150 + i * 30}" y="{-50 + j * 32}" width="26" height="28" rx="5" fill="#ffffff" {O4}/>'
                   f'<text x="{-137 + i * 30}" y="{-29 + j * 32}" text-anchor="middle" {FONT} font-size="16" fill="{K}">{"ABCDEFGHIJKLMNOPQRSTUVWX"[(i + j * 10) % 24]}</text>'
                   for i in range(10) for j in range(3))
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-166" y="-64" width="332" height="128" rx="14" fill="#3d4b5c" {O}/>{keys}</g>'


def bluebird(x, y, s=1, flip=False):
    return flyer(x, y, s, "#2f6fd0", "#cfe6ff", "#1f4fa0", flip=flip)


def cocoa(x, y, s=1):
    steam = part("bob", '<path d="M-20 -80 q-10 -20 0 -40 M10 -80 q10 -20 0 -40" fill="none" stroke="#c9b8a8" stroke-width="6" stroke-linecap="round"/>')
    return (f'<g transform="translate({x} {y}) scale({s})">{steam}<path d="M-46 -70 H46 L38 0 H-38 Z" fill="#ef4b3c" {O}/>'
            f'<path d="M46 -54 q34 0 30 26 q-4 20 -34 14" fill="none" stroke="{K}" stroke-width="14"/><path d="M46 -54 q34 0 30 26 q-4 20 -34 14" fill="none" stroke="#ef4b3c" stroke-width="6"/>'
            f'<ellipse cx="0" cy="-70" rx="46" ry="10" fill="#7a4a2a" {O4}/></g>')


def chocbar(x, y, s=1, rot=-10):
    sq = "".join(f'<rect x="{-54 + i * 36}" y="{-34 + j * 34}" width="32" height="30" rx="4" fill="#8a5426" stroke="#5a3418" stroke-width="3"/>' for i in range(3) for j in range(2))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-62" y="-42" width="124" height="80" rx="8" fill="#7a4a22" {O}/>{sq}</g>'


def whitestone(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-34 0 Q-40 -30 -6 -36 Q34 -38 36 -8 Q36 14 0 16 Q-30 16 -34 0 Z" fill="#f4f4f0" {O}/><path d="M-10 -22 q10 -6 22 0" fill="none" stroke="#c9c9c0" stroke-width="4"/></g>'


def handdrum(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 -60 L-40 40 Q0 56 40 40 L50 -60 Z" fill="#c98a4b" {O}/>'
            f'<ellipse cx="0" cy="-60" rx="50" ry="16" fill="#f6e6c8" {O}/><path d="M-46 -40 L40 30 M46 -40 L-40 30" stroke="#8a5a34" stroke-width="5"/></g>')


def loom(x, y, s=1, rows=6):
    """a little weaving frame with a striped cloth growing from the bottom; bottom centre x,y"""
    cols = ("#ef4b3c", "#ffd23f", "#2fb5c9", "#ff5fa2", "#3fbf7f", "#ff8a1f")
    cloth = "".join(f'<rect x="-100" y="{-30 - i * 22}" width="200" height="22" fill="{cols[i % 6]}"/>' for i in range(rows))
    zig = "".join(f'<path d="M{-90 + k * 40} {-30 - i * 22 - 4} l20 -14 l20 14" fill="none" stroke="#fff" stroke-width="3"/>' for i in range(0, rows, 2) for k in range(5))
    warp = "".join(f'<path d="M{wx} -250 V{-30 - rows * 22}" stroke="#e8d8b8" stroke-width="3"/>' for wx in range(-90, 100, 20))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-120" y="-260" width="240" height="250" rx="8" fill="none" stroke="{K}" stroke-width="18"/>'
            f'<rect x="-120" y="-260" width="240" height="250" rx="8" fill="none" stroke="#a0683a" stroke-width="10"/>{warp}{cloth}{zig}</g>')


def notes_(x, y):
    return notes([(x, y, 1), (x + 60, y - 40, .9), (x + 120, y - 10, 1)], "#7c4dff")


def sky(c="#bfe9ff"):
    return f'<rect width="600" height="600" fill="{c}"/>' + part("drift", cloud(130, 90, .6) + cloud(470, 120, .5))


P = {}
# cover: four kids say hello in different languages
P["cover"] = svg("#bfe9ff", sky() + hills(470) + person("andre", 90, 590, .5) + person("itati", 230, 590, .5, wave=True)
                 + person("manuel", 370, 590, .5) + person("inti", 510, 590, .5, wave=True)
                 + bubble(110, 110, "Bonjour!", 34, "left") + bubble(300, 190, "¡Hola!", 34, "left") + bubble(480, 110, "Hello!", 34, "right"))

# p3 Introduction: What language do you speak? One language or more than one?
P["p3"] = svg("#fff1d6", classroom("#fff1d6", "Hi!") + person("signer", 150, 590, .62, "happy", wave=True)
              + person("lola", 400, 590, .48) + person("finn", 520, 590, .48) + bubble(430, 300, "?", 44, "left"))

# p4 French and English: Andre, Quebec, Canada
P["p4"] = svg("#fff1d6", classroom("#eaf3ff", "A B C") + person("andre", 380, 590, .62, "happy", wave=True)
              + two_hellos(150, 290, "Bonjour!", "Hello!", "right"))

# p5 Spanish and English: Manuel, New York
P["p5"] = svg("#bfe9ff", sky() + skyline(470) + sidewalk(470, 130) + person("manuel", 380, 590, .62, "happy", wave=True)
              + two_hellos(150, 170, "¡Hola!", "Hello!", "right"))

# p6 My grandfather taught me to sing Spanish songs and play guitar
P["p6"] = svg("#fff1d6", room("#ffe9d0", "#d9a066", 470) + armchair(430, 590, 1.1) + person("abuelo", 440, 590, .62)
              + person("manuel", 200, 590, .54) + guitar(230, 430, 1.4, -40) + notes_(60, 200))

# p7 Cherokee and English: Waya ("wolf")
P["p7"] = svg("#fff1d6", classroom("#eaf3ff", "Hello") + table(300, 600, 440, 110) + person("waya", 300, 520, .55)
              + laptop(300, 492, .8) + two_hellos(480, 260, "Hello!", "Siyo!", "right"))

# p8 Special keyboards: write in English and in Cherokee
P["p8"] = svg("#fff1d6", room("#ffe9f0", "#c9a77a", 470) + table(300, 600, 520, 120) + laptop(300, 470, 1.0) + keyboard(300, 520, .9)
              + text(300, 400, "Hello", 40, "#2f6fd0"))

# p9 Navajo and English: Doli ("bluebird")
P["p9"] = svg("#bfe9ff", sky() + hills(460, "#e8c27a", "#d9a85a") + person("doli", 300, 590, .62, "happy", wave=True)
              + bluebird(490, 140, .6) + bubble(140, 180, "Hello!", 40, "right"))

# p10 Nahuatl and Spanish: Nelli; chocolate was first made by the Aztecs; chocolate is a Nahuatl word
P["p10"] = svg("#fff1d6", kitchen_bg("#fff1d6", 470) + person("nelli", 300, 590, .56) + table(300, 600, 520, 120)
               + cocoa(150, 470, .9) + chocbar(450, 460, .9) + bubble(470, 130, "¡Hola!", 40, "left"))

# p11 Guarani and Spanish: Itati ("white stone"), Paraguay
P["p11"] = svg("#bfe9ff", sky() + hills(460) + person("itati", 300, 590, .62) + whitestone(392, 448, .9)
               + bubble(140, 170, "¡Hola!", 40, "right"))

# p12 Guarani is spoken by most of the people of Paraguay; music and songs
P["p12"] = svg("#bfe9ff", sky() + hills(470) + person("papa", 160, 590, .58) + guitar(190, 440, 1.3, -40)
               + person("pablo", 330, 590, .45, wave=True) + person("lola", 470, 590, .45) + handdrum(470, 520, .9) + notes_(250, 160))

# p13 Quechua and Spanish: Inti ("sun"); we speak Quechua as we weave
P["p13"] = svg("#bfe9ff", sun(510, 90, 46) + part("drift", cloud(140, 100, .6)) + hills(470, "#d9b98a", "#c9a06a")
               + person("inti", 150, 590, .55) + loom(390, 580, 1.0) + bubble(170, 180, "¡Hola!", 38, "left"))

# p14 Conclusion: We are bilingual! Are you bilingual?
KIDS = "".join(person(w, 58 + 81 * i, 590, .34) for i, w in enumerate(("andre", "manuel", "waya", "doli", "nelli", "itati", "inti")))
P["p14"] = svg("#bfe9ff", sky() + hills(480) + KIDS + bubble(300, 160, "Hello!", 50, "left") + stars([(110, 250, 1), (500, 240, 1.1)]))

save("being-bilingual", P)

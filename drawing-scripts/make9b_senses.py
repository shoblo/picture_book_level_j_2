"""Our Five Senses — new pictures for Picture books 9th part 2.
The book is photographs, so every page is a new cartoon.  Kids from the roster (Kai, Nina, Sam, Leo, Zoe) use
their senses; a friendly pink brain with a face is drawn here, with dashed "message" lines running from an eye,
ear, nose, tongue or hand to it.  Also new: five sense icons (eye, ear, nose, tongue, hand), a camera, a
singer's microphone and a drum, smell wiggles from a pie, a big tongue with taste buds, the four tastes (a cupcake,
a pretzel, a lemon and a cup of dark coffee-free "bitter" greens), and touch things (a hot cocoa, an ice cube,
a soft teddy, a hard rock and a scratchy cactus).  Captions and labels in the book are not read aloud, so the
pictures carry no words.  Moving parts: eyes blink, notes and smell wiggles drift, the brain and stars twinkle,
popcorn twinkles, bubbles drift.  The sun never moves."""
from b9blib import *

tub = borrow9("make5_whycant.py", ["tub"])["tub"]
popcorn = borrow9("make6_grandpa.py", ["popcorn"])["popcorn"]
pie = borrow9("make5_clouds.py", ["pie"])["pie"]
lemon = borrow9("make6_lemonade.py", ["lemon"])["lemon"]
pretzel = borrow9("make7_taste.py", ["pretzel"])["pretzel"]
cactus = borrow9("make_hotcold.py", ["cactus"])["cactus"]
teddy = borrow9("make8_beanie.py", ["teddy"])["teddy"]
drum = borrow9("make_school.py", ["drum"])["drum"]

def brain(x, y, s=1, expr="happy"):
    """a friendly pink brain with a face, centre x,y (about 200 wide at s=1)"""
    folds = "".join(f'<path d="{d}" fill="none" stroke="#d9668a" stroke-width="6" stroke-linecap="round"/>' for d in (
        "M-60 -40 q20 -20 40 0", "M0 -60 q20 20 40 0", "M-80 10 q20 -16 40 0", "M30 -20 q20 16 40 0", "M0 -70 V40"))
    mouth = {"happy": '<path d="M-20 34 q20 16 40 0" fill="none" stroke="#2b2118" stroke-width="5" stroke-linecap="round"/>',
             "wow": '<ellipse cx="0" cy="38" rx="10" ry="12" fill="#2b2118"/>'}[expr]
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("twinkle", f'<path d="M-110 -10 Q-120 -90 -40 -90 Q0 -120 40 -90 Q120 -90 110 -10 Q120 60 40 60 Q0 80 -40 60 Q-120 60 -110 -10 Z" fill="#ffb3c8" {O}/>')
            + folds + part("blink", '<circle cx="-30" cy="0" r="9" fill="#2b2118"/><circle cx="30" cy="0" r="9" fill="#2b2118"/>') + mouth + '</g>')

def message(x1, y1, x2, y2, c="#7c4dff"):
    """a dashed message line running from a sense to the brain, with a moving dot"""
    return (f'<path d="M{x1} {y1} Q{(x1 + x2) / 2} {min(y1, y2) - 60} {x2} {y2}" fill="none" stroke="{c}" stroke-width="7" stroke-dasharray="4 14" stroke-linecap="round"/>'
            + part("drift", f'<circle cx="{(x1 + x2) / 2}" cy="{min(y1, y2) - 30}" r="10" fill="{c}" {O4}/>'))

def icon(kind, x, y, r=46, c="#ffffff"):
    inner = {"eye": f'<ellipse cx="0" cy="0" rx="32" ry="20" fill="#fff" stroke="#2b2118" stroke-width="4"/><circle cx="0" cy="0" r="12" fill="#3f8a5a"/><circle cx="0" cy="0" r="5" fill="#2b2118"/>',
             "ear": f'<path d="M-10 -30 Q24 -34 24 0 Q24 20 6 26 Q0 34 -10 30" fill="#f2c19a" stroke="#2b2118" stroke-width="4"/><path d="M-2 -14 q14 0 12 12 q-2 10 -10 10" fill="none" stroke="#2b2118" stroke-width="3"/>',
             "nose": f'<path d="M0 -30 Q8 0 20 14 Q10 24 0 18 Q-10 24 -20 14 Q-8 0 0 -30 Z" fill="#f2c19a" stroke="#2b2118" stroke-width="4"/>',
             "tongue": f'<path d="M-26 -10 H26 V8 Q26 34 0 34 Q-26 34 -26 8 Z" fill="#ff7a9a" stroke="#2b2118" stroke-width="4"/><path d="M0 -6 V20" stroke="#d9465f" stroke-width="3"/>',
             "hand": f'<path d="M-20 30 V-6 Q-20 -14 -14 -14 V-30 Q-8 -36 -2 -30 V-34 Q4 -40 10 -34 V-28 Q16 -32 20 -26 V14 Q20 30 0 30 Z" fill="#f2c19a" stroke="#2b2118" stroke-width="4"/>'}[kind]
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {O}/><g transform="translate({x} {y}) scale({r / 46:.2f})">{inner}</g>'

def bigface(who, x, y, s=1.4, expr="happy", cid="bf"):
    """a big close-up: the person's head and shoulders, clipped at the frame bottom"""
    return f'<clipPath id="{cid}"><rect x="0" y="0" width="600" height="600"/></clipPath><g clip-path="url(#{cid})">{person(who, x, y, s, expr)}</g>'

def camera(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-70" y="-46" width="140" height="92" rx="12" fill="#3d4b5c" {O}/><rect x="-40" y="-64" width="40" height="20" rx="4" fill="#3d4b5c" {O4}/>'
            f'<circle cx="0" cy="0" r="32" fill="#9fb0c8" {O}/><circle cx="0" cy="0" r="16" fill="#2b2118"/>' + part("twinkle", '<circle cx="46" cy="-30" r="8" fill="#ffd23f"/>') + '</g>')

def mic(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-10" y="0" width="20" height="90" rx="8" fill="#3d4b5c" {O4}/><circle cx="0" cy="-10" r="26" fill="#9aa3ad" {O}/></g>'

def smellwiggles(x, y, c="#ff8a1f"):
    return part("drift", "".join(f'<path d="M{x + dx} {y} q-16 -24 0 -48 q16 -24 0 -48" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round"/>' for dx in (-30, 0, 30)))

def cupcake(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -50 H40 L30 0 H-30 Z" fill="#7cc7ff" {O}/><path d="M-46 -50 Q-50 -100 0 -104 Q50 -100 46 -50 Z" fill="#ff9fc0" {O}/>'
            f'<circle cx="0" cy="-110" r="12" fill="#ef3b2c" {O4}/></g>')

def greens(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 -20 H50 Q46 20 0 22 Q-46 20 -50 -20 Z" fill="#ffffff" {O}/>'
            + blob([(-24, -32, 22), (4, -42, 24), (28, -30, 20)], "#3f8a3a", w=4) + '</g>')

def cocoa(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -70 H40 V0 Q40 10 30 10 H-30 Q-40 10 -40 0 Z" fill="#ef3b2c" {O}/><path d="M40 -50 q30 0 30 24 q0 24 -30 24" fill="none" stroke="{K}" stroke-width="8"/>'
            + part("drift", '<path d="M-14 -80 q-8 -16 0 -32 M14 -80 q8 -16 0 -32" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>') + '</g>')

def icecube(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-34" y="-68" width="68" height="68" rx="10" fill="#cfeeff" {O}/><path d="M-20 -54 h20" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/></g>'

def rock(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 Q-60 -50 -10 -60 Q50 -66 56 -20 Q60 0 40 4 Z" fill="#9aa3ad" {O}/></g>'

def bubbles(pts):
    return part("drift", "".join(f'<circle cx="{bx}" cy="{by}" r="{br}" fill="#ffffff" fill-opacity=".7" stroke="#9fc8ef" stroke-width="3"/>' for bx, by, br in pts))

P = {}
# cover: five icons around a smiling kid
P["cover"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/>' + icon("eye", 90, 120) + icon("ear", 510, 120) + icon("nose", 70, 300)
    + icon("tongue", 530, 300) + icon("hand", 300, 70) + person("nina", 300, 600, .78, "excited", wave="both"))

# p3 Introduction: how do we feel a warm bath, see friends, hear a song, smell a flower and taste an apple? our brain uses our five senses
P["p3"] = svg("#e8f6ff", f'<rect width="600" height="600" fill="#e8f6ff"/>' + "".join(icon(k, x, y, 44, "#fff6d8") + message(x, y, 300, 300, c)
    for k, x, y, c in (("eye", 90, 110, "#2f9be1"), ("ear", 510, 110, "#7c4dff"), ("nose", 80, 470, "#ff8a1f"), ("tongue", 520, 470, "#ef3b2c"), ("hand", 300, 540, "#3fbf7f")))
    + brain(300, 300, 1.1))

# p4 Sight: look around, there is so much to see; we use our eyes to see everything around us
P["p4"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(520, 80, 36) + part("drift", cloud(130, 90, .5)) + f'<path d="M-10 430 Q300 410 610 430 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + tree(470, 440, .7) + flower(120, 470, .7, "#ff5fa2") + flower(170, 480, .6, "#ffd23f") + monarch(350, 200, .5, 10) + person("kai", 260, 600, .6, "lookup", wave=True))

# p5 our eyes take pictures and send the information to our brain; our brain tells us what we see
P["p5"] = svg("#f3ecff", f'<rect width="600" height="600" fill="#f3ecff"/>' + icon("eye", 120, 380, 80) + camera(130, 170, .9) + message(200, 380, 430, 330, "#2f9be1") + brain(450, 330, 1.0))

# p6 Sound: sound is all around us; we use our ears to hear all the sounds and noises
P["p6"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/><rect y="470" width="600" height="140" fill="#c98a4b" {O}/>' + bigface("sam", 300, 860, 1.5, "smile", "f6")
    + notes([(90, 160, 1), (130, 110, .8), (500, 150, 1), (470, 100, .8)]) + bubbles([(90, 300, 14), (520, 280, 12)]))

# p7 sound can be quiet or LOUD; our ears send sounds to our brain
P["p7"] = svg("#ffe6f0", f'<rect width="600" height="600" fill="#ffe6f0"/><rect y="470" width="600" height="140" fill="#b07a4a" {O}/>'
    + person("zoe", 160, 600, .6, "excited", over=mic(92, -260, .9, 20)) + notes([(220, 170, 1.2), (300, 120, 1.0)]) + person("leo", 450, 590, .5, "excited", wave="both") + drum(450, 520, .9))

# p8 Smell: the air is full of smells; we use our nose to smell them
P["p8"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/>' + sun(520, 80, 34) + f'<path d="M-10 470 Q300 450 610 470 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + "".join(flower(fx, 520, .7, c) for fx, c in ((90, "#ff5fa2"), (420, "#ffd23f"), (510, "#c77ee0"))) + smellwiggles(470, 370, "#ff5fa2") + person("nina", 250, 600, .62, "smile"))

# p9 air carries smells inside our nose; our nose sends the smells to our brain
P["p9"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/><rect y="470" width="600" height="140" fill="#c98a4b" {O}/>' + pie(130, 470, 1.4) + smellwiggles(130, 380)
    + icon("nose", 300, 200, 60) + message(340, 200, 470, 180, "#ff8a1f") + brain(490, 170, .8))

# p10 Taste: foods can be sweet, salty, sour or bitter; we use our tongue to taste our food
P["p10"] = svg("#e8f6ff", f'<rect width="600" height="600" fill="#e8f6ff"/>' + "".join(f'<rect x="{x}" y="{y}" width="240" height="210" rx="24" fill="{c}" {O}/>' for x, y, c in ((40, 70, "#ffe2ec"), (320, 70, "#fff1c0"), (40, 330, "#fff8b0"), (320, 330, "#dff3d8")))
    + cupcake(160, 250, 1.3) + pretzel(440, 190, 1.2) + lemon(160, 450, 1.3) + greens(440, 470, 1.6))

# p11 our tongue has tiny bumps called taste buds; they send information about food to our brain
bumps = "".join(f'<circle cx="{bx}" cy="{by}" r="7" fill="#ff9fb0" stroke="#d9465f" stroke-width="2"/>' for bx in range(-90, 100, 30) for by in (-40, -10, 20, 50) if abs(bx) + abs(by) < 130)
P["p11"] = svg("#ffe6f0", f'<rect width="600" height="600" fill="#ffe6f0"/><g transform="translate(220 330)"><path d="M-130 -110 H130 V30 Q130 150 0 150 Q-130 150 -130 30 Z" fill="#ff7a9a" {O}/><path d="M0 -100 V80" stroke="#d9465f" stroke-width="6"/>{bumps}</g>'
    + message(330, 250, 470, 200, "#ef3b2c") + brain(490, 170, .75))

# p12 Touch: hot, cold, soft, hard or scratchy? we use parts of our skin to touch
P["p12"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/><rect y="430" width="600" height="180" fill="#e0b070" {O}/>'
    + cocoa(90, 470, 1.0) + icecube(200, 470, 1.0) + teddy(300, 470, .3) + rock(420, 470, 1.0) + cactus(530, 470, .5) + icon("hand", 300, 160, 70))

# p13 our skin sends our brain information about things we touch; what does this paper feel like?
P["p13"] = svg("#e8f6ff", f'<rect width="600" height="600" fill="#e8f6ff"/>' + f'<rect x="60" y="320" width="300" height="220" rx="6" fill="#ffffff" {O} transform="rotate(-6 210 430)"/>'
    + "".join(f'<path d="M{100} {360 + k * 30} H{320}" stroke="#9fc8ef" stroke-width="4" transform="rotate(-6 210 430)"/>' for k in range(6)) + icon("hand", 230, 400, 70)
    + message(300, 380, 460, 200, "#3fbf7f") + brain(470, 170, .8))

# p14 Conclusion: our brain tells us what we are seeing, hearing, smelling, tasting and feeling
P["p14"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/>' + f'<path d="M-10 470 Q300 450 610 470 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + person("kai", 300, 600, .62, "excited", over=popcorn(92, -170, 1.6)) + icon("eye", 80, 100, 40) + icon("ear", 80, 230, 40) + icon("nose", 520, 100, 40)
    + icon("tongue", 520, 230, 40) + icon("hand", 300, 70, 40))

save("our-five-senses", P)

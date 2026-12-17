"""What in the World Is That? — new pictures for Picture books 8th (the book uses photos; these are new drawings).
A guessing book: each clue page shows one part of the mystery animal inside a dashed "mystery" frame with a
question mark (a webbed foot with claws, a flat tail, small round eggs beside a wide bill, a patch of thick
fur); each "No" page shows the animal it is not (penguins, a beaver at a tree, a quacking duck, an otter with
whiskers).  The end reveals platypus8, drawn here: brown, with a flat bill, a flat tail and webbed feet.
The thinking kid is roster Zoe in a purple T-shirt.  Penguin from make8_penny (no scarf or hat).
Moving parts: eyes blink, the ? marks bob, the duck's QUACK drifts, ripples and bubbles bob."""
from b8lib import *

penguin8 = borrow8("make8_penny.py", ["penguin8", "face", "scarf", "bobblehat"], BODY="#2b2b3b", BELLY="#ffffff", BEAK="#ff9f1c")["penguin8"]

BROWN, BROWN2, BILL = "#8a5a3a", "#6b4426", "#4a4a52"

def platypus8(x, y, s=1, rot=0, flip=False, shadow=None):
    """a platypus facing right, centred at x,y (about 420 long at s=1); shadow: one colour for a mystery shape"""
    fur, fur2, bill, belly = (shadow,) * 4 if shadow else (BROWN, BROWN2, BILL, "#c9a07a")
    feet = "".join(f'<path d="M{fx} 30 l-26 34 l14 -4 l6 14 l10 -14 l10 10 l4 -22 Z" fill="{fur2}" {O4}/>' for fx in (-80, 60))
    tail = f'<path d="M-130 -10 Q-230 -40 -250 10 Q-230 50 -130 30 Z" fill="{fur2}" {O}/>' + "".join(f'<path d="M{-220 + k * 24} -10 l10 16" stroke="#4a3018" stroke-width="3"/>' for k in range(4))
    body = f'<ellipse cx="0" cy="10" rx="140" ry="56" fill="{fur}" {O}/><ellipse cx="20" cy="30" rx="90" ry="26" fill="{belly}"/>'
    head = (f'<circle cx="140" cy="0" r="44" fill="{fur}" {O}/><path d="M170 -24 Q260 -30 270 0 Q262 30 170 24 Z" fill="{bill}" {O}/><circle cx="246" cy="-6" r="4" fill="#2b2b2b"/><circle cx="258" cy="-2" r="4" fill="#2b2b2b"/>'
            + part("blink", f'<circle cx="150" cy="-16" r="7" fill="{K}"/><circle cx="152" cy="-18" r="2.5" fill="#fff"/>'))
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({sx} {s})">{feet}{tail}{body}{head}</g>'

def otter8(x, y, s=1, flip=False):
    legs = "".join(f'<rect x="{lx}" y="-50" width="26" height="50" rx="10" fill="#7a4e2a" {O4}/>' for lx in (-90, -50, 60, 92))
    whisk = "".join(f'<path d="M190 {wy} l{dx} {dy}" stroke="#fff" stroke-width="3" stroke-linecap="round"/><path d="M190 {wy} l{dx} {dy}" stroke="{K}" stroke-width="1"/>' for wy, dx, dy in ((-96, 50, -10), (-90, 54, 4), (-84, 48, 16)))
    return (f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">' + part("wag", f'<path d="M-130 -60 Q-220 -40 -250 -10 Q-200 -30 -130 -40 Z" fill="#7a4e2a" {O4}/>', "100% 50%")
            + legs + f'<ellipse cx="0" cy="-70" rx="140" ry="44" fill="#8a5a33" {O}/><ellipse cx="40" cy="-56" rx="80" ry="22" fill="#d8b890"/>'
            + f'<circle cx="150" cy="-96" r="42" fill="#8a5a33" {O}/><ellipse cx="172" cy="-84" rx="26" ry="18" fill="#d8b890" {O4}/><circle cx="194" cy="-92" r="7" fill="{K}"/>'
            + f'<circle cx="130" cy="-132" r="10" fill="#8a5a33" {O4}/>' + part("blink", f'<circle cx="160" cy="-108" r="6" fill="{K}"/>') + whisk + "</g>")

def mystery(x, y, w, h, inner, label=True):
    q = part("bob", text(x + w - 26, y + 48, "?", 54, "#7c4dff")) if label else ""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="#fff" stroke="#7c4dff" stroke-width="6" stroke-dasharray="18 12"/>'
            f'<clipPath id="my{x}{y}"><rect x="{x + 6}" y="{y + 6}" width="{w - 12}" height="{h - 12}" rx="16"/></clipPath><g clip-path="url(#my{x}{y})">{inner}</g>' + q)

def thinker(x, y, s=.55, expr="lookup"):
    chin = f'<path d="M92 -226 Q120 -330 40 -420" fill="none" stroke="{K}" stroke-width="40" stroke-linecap="round"/><path d="M92 -226 Q120 -330 40 -420" fill="none" stroke="#7c4dff" stroke-width="28" stroke-linecap="round"/><circle cx="36" cy="-428" r="20" fill="{ROSTER["zoe"][1]}" {O4}/>'
    return person("zoe", x, y, s, expr=expr, over=chin, colors=dict(shirt="#7c4dff", pants="#3f6fb5"))

def scene(sky="#d8f2ff", ground="#8bd46a", gy=470):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + sun(520, 70, 30) + cloud(150, 70, .7)
            + f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="{ground}" {O}/>')

def underwater():
    return (f'<rect width="600" height="600" fill="#2a8ac8"/><rect width="600" height="60" fill="#7cc7ff"/>'
            + "".join(f'<path d="M{x} 600 q-14 -60 0 -120 q14 -60 0 -120" fill="none" stroke="#3fae49" stroke-width="12"/>' for x in (60, 120, 500, 550))
            + part("bob", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#fff" stroke-width="4"/>' for x, y, r in ((420, 200, 12), (440, 150, 9), (430, 110, 7)))))

def qmarks():
    return part("bob", text(470, 180, "?", 90, "#7c4dff") + text(530, 260, "?", 60, "#ff5fa2") + text(410, 280, "?", 50, "#2f9be1"))

P = {}
# cover: a giant question mark and the mystery animal's dark shape in the water
P["cover"] = svg("#2a8ac8", underwater() + f'<g opacity=".85">{platypus8(300, 360, 1.0, -20, shadow="#1f2a44")}</g>'
    + text(300, 300, "?", 260, "#fff"))

# p3 at the end of this book is a very strange animal.  Can you guess what it is?
P["p3"] = svg("#fff4e8", f'<rect width="600" height="600" fill="#fff4e8"/>' + qmarks() + thinker(230, 600, .7))

# p4 it has webbed feet to help it swim and a short claw on each toe.  Is it a penguin?
foot = f'<g transform="translate(300 300) scale(4)"><path d="M0 -30 l-30 34 l14 -4 l6 14 l10 -14 l10 10 l4 -22 Z" fill="{BROWN2}" {O4}/></g>' + "".join(f'<path d="M{x} {y} l-8 22" stroke="#f2ead8" stroke-width="7" stroke-linecap="round"/>' for x, y in ((190, 320), (240, 350), (300, 350)))
P["p4"] = svg("#fff4e8", f'<rect width="600" height="600" fill="#fff4e8"/>' + mystery(90, 90, 420, 360, f'<rect width="600" height="600" fill="#c9a07a"/>' + foot) + text(300, 540, "penguin?", 50, "#2f9be1"))

# p5 no, it doesn't have a white belly.  If it's not a penguin, what is it?
P["p5"] = svg("#dff3ff", scene("#dff3ff", "#f4fbff", 480) + penguin8(200, 580, .95, "", "happy", "down") + penguin8(420, 570, .85, "", "happy", "out", flip=True))

# p6 its long flat tail helps it move through water; it lives in rivers, lakes and ponds.  Is it a beaver?
tailpic = f'<rect width="600" height="600" fill="#5ab8e6"/><g transform="translate(720 300) scale(2.2)">{platypus8(0, 0, 1)}</g>'
P["p6"] = svg("#fff4e8", f'<rect width="600" height="600" fill="#fff4e8"/>' + mystery(90, 90, 420, 360, tailpic) + text(300, 540, "beaver?", 50, "#a0683a"))

# p7 no, it doesn't gnaw on trees.  If it's not a beaver, what is it?
chips = "".join(f'<path d="M{x} {y} l12 -6 l4 10 Z" fill="#e8c99a" {O4}/>' for x, y in ((380, 560), (420, 580), (350, 590), (460, 570)))
trunk = f'<path d="M380 600 L390 100 H470 L480 600 Z" fill="#9a6235" {O}/><path d="M390 380 Q420 400 390 430 Q440 420 470 430 Q440 400 470 380 Q430 396 390 380 Z" fill="#f2d6a0" {O4}/>'
P["p7"] = svg("#d8f2ff", scene() + trunk + chips + biped(260, 590, .9, "beaver", hands=((60, -210), (70, -180)), expr="chew"))

# p8 it lays small round eggs; it has a wide bill for getting food.  Is it a duck?
eggs = "".join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="24" fill="#fffbe8" {O4}/>' for x, y in ((170, 360), (230, 380), (200, 330)))
bill = f'<g transform="translate(180 -40) scale(1.6)">{platypus8(0, 200, 1)}</g>'
P["p8"] = svg("#fff4e8", f'<rect width="600" height="600" fill="#fff4e8"/>' + mystery(40, 90, 250, 360, f'<rect width="600" height="600" fill="#d8c8a0"/>' + eggs, False)
    + mystery(310, 90, 250, 360, f'<rect width="600" height="600" fill="#5ab8e6"/>' + bill) + text(300, 540, "duck?", 50, "#3fae49"))

# p9 no, it doesn't quack or have feathers.  If it's not a duck, what is it?
pond = scene() + f'<ellipse cx="300" cy="560" rx="260" ry="50" fill="#5ab8e6" {O}/>'
P["p9"] = svg("#d8f2ff", pond + duck(280, 560, 1.7) + part("drift", soundword(470, 200, "Quack!", 44)))

# p10 it has thick, shiny fur; its long sleek body helps it swim fast.  Is it an otter?
fur = f'<rect width="600" height="600" fill="{BROWN}"/>' + "".join(f'<path d="M{x} {y} q10 -20 20 0" fill="none" stroke="#a87a5a" stroke-width="4"/>' for x in range(0, 600, 30) for y in range(100, 500, 40)) + f'<path d="M140 160 q60 -40 120 -10" fill="none" stroke="#fff" stroke-width="10" opacity=".4" stroke-linecap="round"/>'
P["p10"] = svg("#fff4e8", f'<rect width="600" height="600" fill="#fff4e8"/>' + mystery(90, 90, 420, 360, fur) + text(300, 540, "otter?", 50, "#8a5a33"))

# p11 no, it doesn't have whiskers.  If it's not an otter, what is it?
P["p11"] = svg("#d8f2ff", scene("#d8f2ff", "#8bd46a", 480) + f'<rect y="520" width="600" height="80" fill="#5ab8e6"/>' + otter8(300, 520, 1.1))

# p12 it's a platypus!  What in the world is that?
namecard = f'<rect x="40" y="450" width="250" height="110" rx="12" fill="#fff" {O}/>' + text(165, 494, "Platypus", 34, K) + text(165, 536, "home: Australia", 22, "#5a6470")
P["p12"] = svg("#2a8ac8", underwater() + platypus8(290, 300, 1.0, 12) + namecard + soundword(460, 120, "Ta-da!", 44))

save("what-in-the-world-is-that", P)

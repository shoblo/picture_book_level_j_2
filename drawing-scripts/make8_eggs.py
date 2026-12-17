"""Whose Eggs Are These? — new pictures for Picture books 8th (the book uses photos; these are new drawings).
Question pages show the eggs, answer pages show the parent: sky-blue eggs in a twig nest and a robin
(animals.bird); pearl-round and spiny eggs under a leaf and a butterfly; a silky egg case on a web and a
friendly spider; big eggs on cold rocks and penguins keeping them warm (penguin8 from make8_penny); a
tough golden egg case in the sea and a small shark; frog spawn on a pond and a frog with tadpoles.
Moving parts: eyes blink, wings flap, tails wag, ripples and bubbles bob, the egg case sways."""
import random
from b8lib import *
import animals as A

penguin8 = borrow8("make8_penny.py", ["penguin8", "face", "scarf", "bobblehat"], BODY="#2b2b3b", BELLY="#ffffff", BEAK="#ff9f1c")["penguin8"]

def nest(x, y, s=1, eggs=3):
    r = random.Random(1)
    twigs = "".join(f'<path d="M{r.randint(-150, 100)} {r.randint(-30, 30)} l{r.randint(40, 90)} {r.randint(-20, 20)}" stroke="#8a5a2a" stroke-width="6" stroke-linecap="round"/>' for _ in range(26))
    blue = "".join(f'<ellipse cx="{ex}" cy="{ey}" rx="34" ry="44" fill="#8fd8f0" {O4} transform="rotate({rot} {ex} {ey})"/><ellipse cx="{ex - 10}" cy="{ey - 16}" rx="8" ry="12" fill="#fff" opacity=".6"/>' for ex, ey, rot in ((-50, -40, -20), (10, -50, 10), (60, -36, 25))[:eggs])
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="160" ry="60" fill="#c9a06a" {O}/><ellipse cx="0" cy="-16" rx="130" ry="36" fill="#8a6a3a"/>'
            + blue + f'<path d="M-160 0 Q0 90 160 0 Q0 50 -160 0 Z" fill="#c9a06a" {O}/>' + twigs + "</g>")

def leafunder(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-230 0 Q-100 -150 200 -40 Q240 0 200 40 Q-100 150 -230 0 Z" fill="#8bd46a" {O}/><path d="M-230 0 H210" stroke="#5aa03a" stroke-width="6"/>' + "".join(f'<path d="M{k} 0 l40 {d * 50}" stroke="#5aa03a" stroke-width="4"/>' for k in range(-160, 180, 60) for d in (-1, 1)) + "</g>"

def pearls(x, y):
    return "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="16" fill="#e8f8c8" {O4}/><circle cx="{x + dx - 5}" cy="{y + dy - 5}" r="4" fill="#fff"/>' for dx, dy in ((0, 0), (36, 8), (70, -4), (20, 30), (56, 34)))

def spiny(x, y):
    return "".join(f'<g transform="translate({x + dx} {y + dy})"><circle r="16" fill="#6a5a8a" {O4}/>' + "".join(f'<path d="M0 -16 v-8" stroke="{K}" stroke-width="3" transform="rotate({a})"/>' for a in range(0, 360, 45)) + "</g>" for dx, dy in ((0, 0), (40, 6), (20, 36), (60, 36), (80, 0)))

def butterfly(x, y, s=1):
    wings = (f'<path d="M0 0 Q-120 -140 -150 -40 Q-150 30 0 0 Z M0 0 Q120 -140 150 -40 Q150 30 0 0 Z" fill="#4aa8ff" {O}/>'
             f'<path d="M0 0 Q-90 30 -90 90 Q-30 90 0 0 Z M0 0 Q90 30 90 90 Q30 90 0 0 Z" fill="#2f7de1" {O}/>'
             + "".join(f'<circle cx="{cx}" cy="{cy}" r="10" fill="#ffd23f" {O4}/>' for cx, cy in ((-100, -60), (100, -60), (-60, 60), (60, 60))))
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("flap", wings, "50% 50%")
            + f'<ellipse cx="0" cy="10" rx="12" ry="60" fill="#2b2b2b" {O4}/><path d="M-4 -46 q-20 -40 -40 -44 M4 -46 q20 -40 40 -44" fill="none" stroke="{K}" stroke-width="4"/>'
            + part("blink", f'<circle cx="-5" cy="-40" r="3" fill="#fff"/><circle cx="5" cy="-40" r="3" fill="#fff"/>') + "</g>")

def web(x, y, r=220):
    import math
    spokes = "".join(f'<path d="M{x} {y} L{x + r * math.cos(a):.0f} {y + r * math.sin(a):.0f}" stroke="#fff" stroke-width="3"/>' for a in [k * math.pi / 6 for k in range(12)])
    rings = "".join(f'<polygon points="{" ".join(f"{x + rr * math.cos(k * math.pi / 6):.0f},{y + rr * math.sin(k * math.pi / 6):.0f}" for k in range(12))}" fill="none" stroke="#fff" stroke-width="2"/>' for rr in range(40, r, 40))
    return f'<g opacity=".85">{spokes}{rings}</g>'

def eggcase(x, y, s=1):
    fluff = "".join(f'<circle cx="{dx}" cy="{dy}" r="{rr}" fill="#efe6d8" {O4}/>' for dx, dy, rr in ((0, 0, 50), (-30, 30, 36), (30, 30, 36), (0, 60, 40), (-20, -30, 30), (20, -30, 30)))
    return part("tilt", f'<path d="M{x} {y - 220 * s} V{y - 60 * s}" stroke="#fff" stroke-width="3"/><g transform="translate({x} {y}) scale({s})">{fluff}</g>', "50% 0%")

def spider(x, y, s=1):
    legs = "".join(f'<path d="M0 0 Q{d * 60} {-40 + k * 26} {d * 110} {-10 + k * 30}" fill="none" stroke="{K}" stroke-width="7" stroke-linecap="round"/>' for d in (-1, 1) for k in range(4))
    return (f'<g transform="translate({x} {y}) scale({s})">{legs}<ellipse cx="0" cy="34" rx="44" ry="50" fill="#8a6a3a" {O}/><path d="M-20 20 q20 20 40 0 M-20 44 q20 20 40 0" fill="none" stroke="#ffd23f" stroke-width="5"/>'
            f'<circle cx="0" cy="-20" r="30" fill="#8a6a3a" {O}/>' + part("blink", f'<circle cx="-11" cy="-24" r="8" fill="#fff" {O4}/><circle cx="11" cy="-24" r="8" fill="#fff" {O4}/><circle cx="-10" cy="-23" r="4" fill="{K}"/><circle cx="12" cy="-23" r="4" fill="{K}"/>')
            + f'<path d="M-10 -6 q10 8 20 0" fill="none" stroke="{K}" stroke-width="3"/></g>')

def rocks(seed=2):
    r = random.Random(seed)
    return "".join(f'<ellipse cx="{r.randint(0, 600)}" cy="{r.randint(440, 600)}" rx="{r.randint(30, 60)}" ry="{r.randint(16, 28)}" fill="{c}" {O4}/>' for c in ("#9aa3ad", "#b8c0ca", "#7a838d") * 6)

def bigeggs(x, y):
    return "".join(f'<ellipse cx="{x + dx}" cy="{y}" rx="40" ry="50" fill="#f2ead8" {O}/><ellipse cx="{x + dx - 12}" cy="{y - 18}" rx="9" ry="14" fill="#fff" opacity=".7"/>' for dx in (0, 90))

def feather(x, y, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})"><path d="M0 -50 Q20 -20 0 40 Q-20 -20 0 -50 Z" fill="#fff" {O4}/><path d="M0 -50 V50" stroke="#9aa3ad" stroke-width="3"/></g>'

def seacase(x, y, s=1, baby=False):
    inner = f'<ellipse cx="-10" cy="10" rx="40" ry="24" fill="#d8b850" opacity=".9"/>' if not baby else f'<path d="M-50 10 Q-10 -20 40 6 L60 -10 L58 26 L40 14 Q-10 40 -50 10 Z" fill="#8ab0d8" {O4}/><circle cx="20" cy="4" r="4" fill="{K}"/>'
    return part("tilt", f'<g transform="translate({x} {y}) scale({s})"><path d="M-120 -40 Q-160 -80 -200 -60 M-120 40 Q-160 80 -200 70 M120 -40 Q160 -80 200 -90 M120 40 Q160 80 200 90" fill="none" stroke="#d8c060" stroke-width="7"/>'
                f'<path d="M-120 -40 Q0 -70 120 -40 Q140 0 120 40 Q0 70 -120 40 Q-140 0 -120 -40 Z" fill="#f2e07a" fill-opacity=".85" {O}/>{inner}</g>', "50% 50%")

def shark(x, y, s=1, flip=False):
    return (f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">' + part("wag", f'<path d="M-140 0 L-210 -60 L-190 0 L-210 50 Z" fill="#8aa0b8" {O4}/>', "100% 50%")
            + f'<path d="M-150 0 Q-40 -70 120 -20 Q170 0 120 20 Q-40 60 -150 0 Z" fill="#8aa0b8" {O}/><path d="M-30 -48 L10 -110 L30 -40 Z" fill="#8aa0b8" {O4}/>'
            + f'<path d="M-120 10 Q0 40 120 14" fill="none" stroke="#e8eef4" stroke-width="16"/>' + part("blink", f'<circle cx="80" cy="-12" r="7" fill="{K}"/>')
            + f'<path d="M100 12 q12 6 24 0" fill="none" stroke="{K}" stroke-width="4"/></g>')

def frogspawn(x, y):
    r = random.Random(5)
    jelly = "".join(f'<circle cx="{x + r.randint(-200, 200)}" cy="{y + r.randint(-60, 60)}" r="22" fill="#e8f4f0" fill-opacity=".8" stroke="#a8c8c0" stroke-width="2"/>' for _ in range(40))
    dots = "".join(f'<circle cx="{x + r.randint(-190, 190)}" cy="{y + r.randint(-50, 50)}" r="6" fill="#2b2b2b"/>' for _ in range(34))
    return jelly + dots

def frog(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-40" rx="80" ry="50" fill="#5bbf4a" {O}/><path d="M-80 -10 q-40 10 -50 -10 M80 -10 q40 10 50 -10" fill="none" stroke="{K}" stroke-width="8"/>'
            f'<circle cx="-36" cy="-90" r="22" fill="#5bbf4a" {O}/><circle cx="36" cy="-90" r="22" fill="#5bbf4a" {O}/>'
            + part("blink", f'<circle cx="-36" cy="-92" r="10" fill="#fff" {O4}/><circle cx="36" cy="-92" r="10" fill="#fff" {O4}/><circle cx="-34" cy="-92" r="5" fill="{K}"/><circle cx="38" cy="-92" r="5" fill="{K}"/>')
            + f'<path d="M-40 -40 Q0 -16 40 -40" fill="none" stroke="{K}" stroke-width="5"/><ellipse cx="0" cy="-26" rx="44" ry="16" fill="#c8f0a0"/></g>')

def tadpole(x, y, s=1, rot=0):
    return part("wag", f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M10 0 Q-30 -10 -60 6 Q-30 4 10 10 Z" fill="#3d4651" {O4}/><circle cx="16" cy="4" r="16" fill="#3d4651" {O4}/><circle cx="22" cy="0" r="3" fill="#fff"/></g>', "100% 50%")

def sky(c="#d8f2ff", gy=470, ground="#8bd46a"):
    return (f'<rect width="600" height="600" fill="{c}"/>' + sun(520, 70, 30) + cloud(150, 70, .7)
            + f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="{ground}" {O}/>')

def sea():
    return (f'<rect width="600" height="600" fill="#1f6aa8"/><rect width="600" height="50" fill="#7cc7ff"/>' + "".join(f'<path d="M{x} 600 q-14 -60 0 -120 q14 -60 0 -120" fill="none" stroke="#3fae49" stroke-width="12"/>' for x in (60, 540))
            + part("bob", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#fff" stroke-width="4"/>' for x, y, r in ((400, 200, 12), (420, 150, 9), (410, 110, 7)))))

def pondtop():
    return (f'<rect width="600" height="600" fill="#5aa8c8"/>' + part("bob", "".join(f'<path d="M{x} {y} q20 -10 40 0" fill="none" stroke="#fff" stroke-width="5"/>' for x, y in ((60, 120), (420, 90), (300, 520))))
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="60" ry="30" fill="#5bbf4a" {O4}/><path d="M{x} {y} l50 -10" stroke="#5aa8c8" stroke-width="8"/>' for x, y in ((90, 520), (520, 480))))

P = {}
# cover: sky-blue eggs in a twig nest
P["cover"] = svg("#e8f6d8", f'<rect width="600" height="600" fill="#e8f6d8"/>' + nest(300, 380, 1.5))

# p3 many animals lay eggs; these sky-blue eggs are in a nest of twigs and soft grass. Whose eggs are these?
P["p3"] = svg("#d8f2ff", sky() + f'<path d="M-10 420 L620 360" stroke="{K}" stroke-width="46" stroke-linecap="round"/><path d="M-10 420 L620 360" stroke="#9a6235" stroke-width="34" stroke-linecap="round"/>'
    + nest(300, 360, 1.2) + part("bob", text(510, 200, "?", 90, "#7c4dff")))

# p4 these are robin eggs
P["p4"] = svg("#d8f2ff", sky() + f'<path d="M-10 460 L620 420" stroke="{K}" stroke-width="46" stroke-linecap="round"/><path d="M-10 460 L620 420" stroke="#9a6235" stroke-width="34" stroke-linecap="round"/>'
    + nest(200, 430, .9) + A.bird(420, 330, 1.1, "#6b5a4a", "#ef7a3a", "#4a3a2a", "#ffd23f"))

# p5 tiny eggs on the bottom of a leaf: round like pearls, or spiny.  Whose eggs are these?
P["p5"] = svg("#e8f6d8", f'<rect width="600" height="600" fill="#e8f6d8"/>' + leafunder(300, 300, 1.2) + pearls(150, 280) + spiny(360, 270) + part("bob", text(520, 520, "?", 80, "#7c4dff")))

# p6 they are butterfly eggs
P["p6"] = svg("#e8f6d8", f'<rect width="600" height="600" fill="#e8f6d8"/>' + leafunder(300, 470, .9) + butterfly(300, 260, 1.4))

# p7 many eggs in this tiny case: like light brown cotton candy, but made of silk.  Whose eggs are these?
P["p7"] = svg("#7a9a6a", f'<rect width="600" height="600" fill="#8aaa7a"/>' + web(300, 260, 260) + eggcase(300, 420, 1.3) + part("bob", text(510, 520, "?", 80, "#fff")))

# p8 they are spider eggs; you can find them near spider webs
P["p8"] = svg("#8aaa7a", f'<rect width="600" height="600" fill="#8aaa7a"/>' + web(300, 280, 260) + spider(300, 300, 1.4) + eggcase(500, 480, .6))

# p9 large eggs, not in a nest or case, sit on cold rocks — feathers help keep them warm.  Whose eggs are these?
P["p9"] = svg("#dff3ff", sky("#dff3ff", 420, "#c9ced6") + rocks() + bigeggs(240, 470) + feather(150, 520, -30) + feather(440, 500, 40) + part("bob", text(520, 220, "?", 80, "#7c4dff")))

# p10 these are penguin eggs; penguins keep eggs warm with their feet and feathers
P["p10"] = svg("#dff3ff", sky("#dff3ff", 440, "#f4fbff") + penguin8(220, 560, 1.1, "", "happy", "down") + f'<ellipse cx="220" cy="556" rx="34" ry="24" fill="#f2ead8" {O4}/>'
    + penguin8(440, 560, .9, "", "happy", "down", flip=True) + f'<ellipse cx="440" cy="556" rx="28" ry="20" fill="#f2ead8" {O4}/>')

# p11 this strange egg floats in the ocean inside a small, tough case.  Whose egg could this be?
P["p11"] = svg("#1f6aa8", sea() + seacase(300, 300, 1.2) + part("bob", text(520, 520, "?", 80, "#fff")))

# p12 this is a shark egg (the baby inside, a small shark swimming by)
P["p12"] = svg("#1f6aa8", sea() + seacase(220, 230, .8, baby=True) + shark(360, 450, .9))

# p13 these eggs float on a pond, with tiny fish-shaped things inside.  Whose eggs are these?
P["p13"] = svg("#5aa8c8", pondtop() + frogspawn(300, 300) + part("bob", text(520, 140, "?", 80, "#fff")))

# p14 they are not fish eggs: they are frog eggs, and the fish-shaped things are tadpoles
P["p14"] = svg("#d8f2ff", sky("#d8f2ff", 400, "#5aa8c8") + f'<ellipse cx="420" cy="470" rx="110" ry="40" fill="#5bbf4a" {O}/>' + frog(420, 480, 1.2)
    + tadpole(120, 500, 1.3, 10) + tadpole(200, 560, 1.1, -20) + tadpole(270, 470, 1.0, 30))

save("whose-eggs-are-these", P)

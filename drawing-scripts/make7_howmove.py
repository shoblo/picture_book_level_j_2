"""How Do They Move? — new pictures for Picture books 7th.
Each page shows the animals in framed pictures, like a guessing game: hoppers and jumpers (kangaroo,
grasshopper, frog), runners (giraffe, lion, zebra), crawlers with many legs (beetle, spider, centipede),
two-legged walkers (a girl, a boy, an ostrich), flyers (gull, bat, dragonfly), swimmers (sea turtle, dolphin,
swordfish), swingers (monkey, orangutan, chimpanzee) and the legless ones (worm and snake).
Borrowed: the giraffe from make6_dinner.py, the zebra from make7_gaggle.py, the spider and centipede from
make_howmanylegs.py, the gull from make_coast.py and the sea turtle from make_ocean.py.
Moving parts: eyes blink, wings flap, legs wag, tails wag, water drifts."""
from b7lib import *

giraffe = borrow7("make6_dinner.py", ["giraffe"])["giraffe"]
zebra = borrow7("make7_gaggle.py", ["zebra"])["zebra"]
_h = borrow7("make_howmanylegs.py", ["spider", "centipede"])
spider, centipede = _h["spider"], _h["centipede"]
gull = borrow7("make_coast.py", ["gull"])["gull"]
sea_turtle = borrow7("make_ocean.py", ["sea_turtle"])["sea_turtle"]

def frame(x, y, w, h, bg, inner, cid):
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18"/></clipPath><g clip-path="url(#{cid})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>{inner}</g>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="none" stroke="{K}" stroke-width="7"/>')

def three(a, b, c, bgs, cid):
    """two pictures on top, one wide picture below; a, b, c are drawn in their own frame coordinates"""
    return (f'<rect width="600" height="600" fill="#fff8e8"/>' + frame(12, 12, 282, 282, bgs[0], a, cid + "a") + frame(306, 12, 282, 282, bgs[1], f'<g transform="translate(294 0)">{b}</g>', cid + "b")
            + frame(12, 306, 576, 282, bgs[2], f'<g transform="translate(0 294)">{c}</g>', cid + "c"))

def two(a, b, bgs, cid):
    return f'<rect width="600" height="600" fill="#fff8e8"/>' + frame(12, 12, 576, 282, bgs[0], a, cid + "a") + frame(12, 306, 576, 282, bgs[1], f'<g transform="translate(0 294)">{b}</g>', cid + "b")

def ground(y, c="#9ad66a"):
    return f'<rect x="0" y="{y}" width="600" height="300" fill="{c}"/>'

def grasshopper(x, y, s=1, flip=False):
    f = -1 if flip else 1
    leg = f'<path d="M-10 -40 L50 -110 L90 0" fill="none" stroke="{K}" stroke-width="16" stroke-linejoin="round"/><path d="M-10 -40 L50 -110 L90 0" fill="none" stroke="#6cc04a" stroke-width="8" stroke-linejoin="round"/>'
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">' + part("wag", leg, "0% 100%")
            + f'<path d="M-100 -40 Q-60 -80 60 -70 Q110 -60 120 -40 Q90 -20 -80 -20 Z" fill="#8bd34a" {O}/><path d="M-80 -60 Q0 -96 70 -70" fill="none" stroke="#5aa02a" stroke-width="10"/>'
            f'<ellipse cx="110" cy="-50" rx="30" ry="26" fill="#8bd34a" {O}/>' + part("blink", f'<circle cx="118" cy="-58" r="7" fill="{K}"/>', "50% 50%")
            + f'<path d="M100 -72 Q60 -140 20 -150 M110 -74 Q90 -140 60 -160" fill="none" stroke="{K}" stroke-width="4"/>'
            + "".join(f'<path d="M{dx} -24 l-10 26 M{dx} -24 l10 26" stroke="{K}" stroke-width="5"/>' for dx in (40, 70)) + '</g>')

def ostrich(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><path d="M-20 -200 L-40 -100 L-60 0 M20 -200 L30 -100 L10 0" fill="none" stroke="{K}" stroke-width="18" stroke-linejoin="round"/>'
            f'<path d="M-20 -200 L-40 -100 L-60 0 M20 -200 L30 -100 L10 0" fill="none" stroke="#f2b6a0" stroke-width="10" stroke-linejoin="round"/><path d="M-80 0 h30 M0 0 h30" stroke="{K}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M-150 -260 Q-200 -300 -190 -220 Q-160 -170 -60 -170 H60 Q120 -200 100 -260 Q60 -300 -40 -300 Q-100 -300 -150 -260 Z" fill="#2b2b38" {O}/>'
            + "".join(f'<path d="M{dx} -260 q10 30 0 60" fill="none" stroke="#fff" stroke-width="7"/>' for dx in (-160, -120)) +
            f'<path d="M80 -260 Q100 -380 120 -460" fill="none" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M80 -260 Q100 -380 120 -460" fill="none" stroke="#f2b6a0" stroke-width="20" stroke-linecap="round"/>'
            f'<ellipse cx="130" cy="-470" rx="30" ry="22" fill="#f2b6a0" {O4}/><path d="M156 -472 l30 6 l-30 8 Z" fill="#f2c94c" {O4}/>' + part("blink", f'<circle cx="136" cy="-478" r="6" fill="{K}"/>', "50% 50%") + '</g>')

def swordfish(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">' + part("wag", f'<path d="M-150 0 L-220 -60 L-200 0 L-220 60 Z" fill="#3f6fb5" {O}/>', "100% 50%")
            + f'<path d="M-160 0 Q-80 -60 60 -40 Q120 -30 140 -6 L320 0 L140 8 Q120 30 60 40 Q-80 60 -160 0 Z" fill="#5a8fd9" {O}/><path d="M-120 10 Q0 40 130 8" fill="#cfe3ff"/>'
            f'<path d="M-40 -46 L-10 -120 L40 -44 Z" fill="#3f6fb5" {O4}/>' + part("blink", f'<circle cx="100" cy="-12" r="8" fill="{K}"/>', "50% 50%") + '</g>')

def branch(y, x0=0, x1=600):
    return f'<path d="M{x0} {y} Q{(x0 + x1) / 2} {y + 20} {x1} {y - 10}" stroke="{K}" stroke-width="30" fill="none"/><path d="M{x0} {y} Q{(x0 + x1) / 2} {y + 20} {x1} {y - 10}" stroke="#8a5a33" stroke-width="18" fill="none"/>'

def hanging(fn, x, y, s, reach=204, **kw):
    """an ape or monkey drawn with arms up, hanging under a branch at height y; reach = how far above its feet its raised hands are"""
    return fn(x, y + reach * s, s, **kw)

def sea_bg(c="#5ab8e6"):
    return f'<rect width="600" height="300" fill="{c}"/>' + part("drift", "".join(f'<path d="M{x} {y} q20 -10 40 0 t40 0" fill="none" stroke="#fff" stroke-width="5" opacity=".6"/>' for x, y in ((40, 60), (380, 80), (160, 230), (460, 240))))

def kid_walk(who, x, y, s):
    return person(who, x, y, s, "happy")

P = {}
# cover: a kangaroo hops, a gull flies and a dolphin leaps
P["cover"] = svg("#cfeaff", f'<rect width="600" height="600" fill="#cfeaff"/><rect y="380" width="600" height="220" fill="#5ab8e6"/><path d="M-10 420 Q150 360 300 400 L300 600 H-10 Z" fill="#e8c86a" {O}/>'
    + part("bob", biped(150, 470, .55, "kangaroo", ((-60, -180), (60, -180)), "proud")) + gull(420, 150, .8) + A.dolphin(450, 470, .6, True) + sun(80, 80, 40))

# p3 hopping and jumping: kangaroo, grasshopper, frog
P["p3"] = svg("#fff8e8", three(ground(220, "#e8c86a") + part("bob", biped(150, 270, .6, "kangaroo", ((-60, -180), (60, -180)), "proud")),
    ground(220) + grasshopper(140, 230, .9),
    ground(230, "#7cc7dc") + f'<ellipse cx="300" cy="235" rx="120" ry="24" fill="#5bbf4a" {O}/>' + part("bob", frog(300, 230, .55, "up")),
    ("#ffe9c4", "#e6f7e0", "#dff3ff"), "hm3"))

# p4 strong legs for running: giraffe, lion, zebra
P["p4"] = svg("#fff8e8", three(ground(240, "#e8c86a") + giraffe(110, 270, .35),
    ground(240, "#e8c86a") + A.sitter(140, 270, .6, "lion"),
    ground(230, "#e8c86a") + zebra(280, 270, .5, cid="hmz"),
    ("#ffe9b0", "#ffe9b0", "#ffe9b0"), "hm4"))

# p5 many legs for crawling: beetle, spider, centipede
P["p5"] = svg("#fff8e8", three(ground(230, "#c9a77a") + beetle(140, 160, 1.1, "#5a3a24"),
    ground(230, "#c9a77a") + spider(140, 160, .9, "#3d3d4a"),
    ground(220, "#c9a77a") + centipede(400, 200, .9, "#7c4dff", "#5a2a9a", 10),
    ("#fff1d6", "#eef0f4", "#ffe9c4"), "hm5"))

# p6 two legs for walking and running: a girl, a boy, an ostrich
P["p6"] = svg("#fff8e8", three(ground(250) + kid_walk("nina", 140, 275, .42),
    ground(250) + kid_walk("leo", 140, 275, .42),
    ground(240, "#e8c86a") + ostrich(300, 270, .5),
    ("#e6f7e0", "#ffe9f0", "#ffe9b0"), "hm6"))

# p7 wings for flying: gull, bat, dragonfly
P["p7"] = svg("#fff8e8", three(smallcloud(80, 230, .6) + gull(140, 170, .7),
    part("flap", flybat(140, 150, .7, "#8a6a5a")),
    f'<path d="M0 220 Q300 190 600 220 V300 H0 Z" fill="#7cc7dc"/>' + "".join(f'<path d="M{x} 300 v-90" stroke="#3f8f3a" stroke-width="6"/>' for x in (40, 70, 520, 560)) + dragonfly(300, 130, .8, "#ff8a1f"),
    ("#dff3ff", "#d9d0ea", "#e6f7e0"), "hm7"))

# p8 fins and flippers for swimming: sea turtle, dolphin, swordfish
P["p8"] = svg("#fff8e8", three(sea_bg("#5ab8e6") + sea_turtle(150, 150, .9),
    sea_bg("#4fa3e0") + A.dolphin(150, 160, .5),
    sea_bg("#3f86d0") + swordfish(280, 160, .8),
    ("#5ab8e6", "#4fa3e0", "#3f86d0"), "hm8"))

# p9 long arms for swinging: monkey, orangutan, chimpanzee
P["p9"] = svg("#fff8e8", three(branch(50) + hanging(monkey, 140, 50, .7, arms="up"),
    branch(50) + hanging(gorilla, 140, 50, .45, 476, arms="up", c="#c0601e", face="#f0b48a"),
    branch(50) + hanging(gorilla, 300, 50, .45, 476, arms="up", c="#2b2b38", face="#d9b08a"),
    ("#d7efc8", "#e6f7e0", "#d7efc8"), "hm9"))

# p10 no legs, no arms, no wings and no fins: a worm and a snake
P["p10"] = svg("#fff8e8", two(ground(180, "#8a5a33") + worm(300, 200, 1.6), ground(200, "#c9b07a") + snake(300, 190, .8),
    ("#e8dcc8", "#f2ecd2"), "hm10"))

save("how-do-they-move", P)

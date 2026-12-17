"""Sam's Fourth of July — new pictures for Picture books 9th part 2.
Sam is a golden dog (b3lib.sniffer with make8_dogsatwork's gold coat) dressed for the parade in a new striped
coat and a starry top hat drawn here.  The town: a main street with bunting and flags with plain stars and
stripes, a band (a drummer and a trumpet player from the roster), the parade (kids, a fire truck-free float of
balloons), a hot-dog stand, soldiers in green uniforms and caps saluting (roster grown-ups, no weapons), the
mayor in a sash, fireworks in a night sky, Sam's backyard with his doghouse, apple pie and ice cream.
Moving parts: eyes blink, Sam's tail and legs wag, flags and bunting tilt, notes and fireworks twinkle and drift,
balloons bob.  The sun never moves."""
from b9blib import *

COATS = {"gold": ("#e0a84a", "#b8742a")}
doghouse = borrow9("make_allieollie.py", ["doghouse"])["doghouse"]
hotdog = borrow9("make_picnics.py", ["hotdog"])["hotdog"]
icecream = borrow9("make_summer.py", ["icecream"])["icecream"]
pie = borrow9("make5_clouds.py", ["pie"])["pie"]
drum = borrow9("make_school.py", ["drum"])["drum"]
RED, BLUE_ = "#ef3b2c", "#2f4f9a"

def outfit():
    """Sam's parade clothes, in sniffer coordinates (facing right): a striped coat and a starry top hat"""
    coat = (f'<clipPath id="sc"><ellipse cx="0" cy="-110" rx="112" ry="52"/></clipPath><g clip-path="url(#sc)">'
            + "".join(f'<rect x="-120" y="{-170 + k * 22}" width="240" height="11" fill="{RED}"/>' for k in range(6)) + f'<rect x="-120" y="-170" width="90" height="60" fill="{BLUE_}"/>'
            + "".join(f'<circle cx="{sx}" cy="{sy}" r="5" fill="#fff"/>' for sx, sy in ((-100, -150), (-70, -150), (-45, -150), (-85, -128), (-55, -128))) + '</g>')
    hat = (f'<g transform="translate(116 -196) rotate(-8)"><ellipse cx="0" cy="0" rx="58" ry="12" fill="{BLUE_}" {O4}/><rect x="-36" y="-80" width="72" height="80" fill="#ffffff" {O4}/>'
           f'<rect x="-36" y="-34" width="72" height="18" fill="{RED}"/>' + "".join(f'<path d="M{hx} -66 l5 10 l-10 0 Z" fill="{BLUE_}"/>' for hx in (-18, 0, 18)) + '</g>')
    return coat, hat

def sam(x, y, s=.6, flip=False, head_dy=0, dressed=True, rot=0):
    """Sam, feet at x,y; rot turns him up onto his back legs (dancing)"""
    c, patch = COATS["gold"]
    body = sniffer(0, 0, 1, False, c=c, patch=patch, head_dy=head_dy)
    if dressed:
        coat, hat = outfit()
        body = f'<g>{body}</g>{coat}<g transform="translate(0 {head_dy})">{hat}</g>'
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({s * f} {s}) rotate({rot} -90 0)">{body}</g>'

def flagpole(x, y, h=200, s=1):
    f = (f'<g transform="translate({x} {y - h}) scale({s})">' + part("tilt", f'<rect x="0" y="0" width="110" height="70" fill="#ffffff" {O4}/>' + "".join(f'<rect x="0" y="{k * 14}" width="110" height="7" fill="{RED}"/>' for k in range(5))
         + f'<rect x="0" y="0" width="46" height="36" fill="{BLUE_}"/>' + "".join(f'<circle cx="{sx}" cy="{sy}" r="3" fill="#fff"/>' for sx, sy in ((10, 10), (24, 10), (38, 10), (17, 24), (31, 24))) + f'<rect x="0" y="0" width="110" height="70" fill="none" {O4}/>', "0% 50%") + '</g>')
    return f'<path d="M{x} {y} V{y - h}" stroke="{K}" stroke-width="8"/>' + f

def bunting(y=60, x0=-10, x1=610):
    tri = "".join(f'<path d="M{x} {y} l20 40 l20 -40 Z" fill="{(RED, "#ffffff", BLUE_)[k % 3]}" {O4}/>' for k, x in enumerate(range(x0, x1, 40)))
    return part("tilt", f'<path d="M{x0} {y} Q300 {y + 30} {x1} {y}" fill="none" stroke="{K}" stroke-width="5"/>' + tri, "50% 0%")

def mainstreet(sky="#bfe6ff", gy=440, sun_at=(520, 80)):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + (sun(*sun_at, 34) if sun_at else "") + building(0, gy, 170, 280, "#f2c98a") + building(430, gy, 170, 300, "#c96a4a")
            + bunting(170, 0, 600) + f'<rect y="{gy}" width="600" height="170" fill="#d7dde3" {O}/><rect y="{gy + 40}" width="600" height="130" fill="#9aa3ad" {O}/>')

def bandkid(who, x, y, s, inst, colors=None):
    held = {"drum": f'<g transform="translate(0 -130) scale(.9)">{drum(0, 0, 1)}</g>',
            "trumpet": f'<g transform="translate(60 -280) rotate(-20)"><path d="M0 0 H90 L130 -26 V26 L90 0" fill="#ffd23f" {O4}/><rect x="-10" y="-8" width="40" height="16" fill="#ffd23f" {O4}/></g>'}[inst]
    hat = f'<rect x="-70" y="-150" width="140" height="90" rx="10" fill="{RED}" {O4}/><path d="M-90 -60 H90" stroke="{K}" stroke-width="10"/><circle cx="0" cy="-150" r="16" fill="#ffd23f" {O4}/>'
    return person(who, x, y, s, "happy", hat=hat, over=held, colors=colors or dict(shirt=BLUE_, pants="#ffffff"))

def soldier(who, x, y, s=.55, salute=True):
    cap = f'<path d="M-100 -40 Q-104 -120 0 -124 Q104 -120 100 -40 Z" fill="#4f6a3a" {O}/><path d="M-110 -40 H110" stroke="{K}" stroke-width="10"/>'
    return person(who, x, y, s, "smile", hat=cap, wave=salute, colors=dict(shirt="#5a7a3a", pants="#4f6a3a", shoes="#2b2118"))

def mayor(x, y, s=.62, expr="happy", wave=False):
    sash = f'<path d="M-80 -400 L80 -230 L60 -210 L-96 -380 Z" fill="{RED}" {O4}/>'
    return person("grandpa", x, y, s, expr, over=sash, wave=wave, colors=dict(shirt="#3d4b5c", pants="#3d4b5c"))

def firework(x, y, r, c):
    rays = "".join(f'<path d="M{x + r * .25 * math.cos(a):.0f} {y + r * .25 * math.sin(a):.0f} L{x + r * math.cos(a):.0f} {y + r * math.sin(a):.0f}" stroke="{c}" stroke-width="6" stroke-linecap="round"/>' for a in [i * math.pi / 6 for i in range(12)])
    return part("twinkle", rays + f'<circle cx="{x}" cy="{y}" r="{r * .12:.0f}" fill="{c}"/>')

def night(gy=470):
    return (f'<rect width="600" height="600" fill="#1c1a4a"/>' + firework(150, 130, 90, "#ff5fa2") + firework(430, 100, 80, "#ffd23f") + firework(300, 230, 60, "#7cc7ff"))

def backyard(gy=470):
    fence = "".join(f'<path d="M{fx} {gy} V{gy - 110} l14 -16 l14 16 V{gy}" fill="#ffffff" {O4}/>' for fx in range(0, 600, 34))
    return night() + fence + f'<path d="M-10 {gy} H610 V610 H-10 Z" fill="#3f7a3a" {O}/>'

P = {}
# cover: Sam in his parade clothes with a flag behind him
P["cover"] = svg("#bfe6ff", f'<rect width="600" height="600" fill="#bfe6ff"/>' + sun(510, 80, 36) + bunting(40) + flagpole(120, 470, 300)
    + f'<path d="M-10 470 Q300 450 610 470 V610 H-10 Z" fill="#8bd46a" {O}/>' + sam(330, 560, .95))

# p3 Sam is a dog who loves the Fourth of July; this year the town put him at the front of the big parade
P["p3"] = svg("#bfe6ff", mainstreet() + sam(380, 580, .6) + bandkid("ben", 160, 590, .5, "drum") + flagpole(560, 470, 200, .6))

# p4 they dressed him up in a suit and hat with stars and stripes; he was so happy
P["p4"] = svg("#ffe9f0", f'<rect width="600" height="600" fill="#ffe9f0"/><rect y="470" width="600" height="140" fill="#c98a4b" {O}/>'
    + person("mom", 130, 600, .62, "happy", wave=True) + sam(370, 590, .8) + part("twinkle", stars([(260, 120, .7), (520, 160, .6)], "#ffd23f")))

# p5 everyone came out to see Sam; the town was filled with decorations
P["p5"] = svg("#bfe6ff", mainstreet() + balloons([(150, 200, "#ef3b2c"), (200, 180, "#ffffff"), (430, 190, "#2f9be1")]) + flagpole(300, 440, 230, .7)
    + person("nina", 80, 600, .44, "excited", wave="both") + person("dad", 200, 600, .52, "happy", wave=True) + person("aunt", 520, 600, .5, "excited", wave=True) + sam(360, 600, .5))

# p6 Sam led the big parade; he barked along when the band played
P["p6"] = svg("#bfe6ff", mainstreet() + sam(140, 600, .55) + bandkid("ben", 330, 600, .46, "drum") + bandkid("zoe", 480, 600, .46, "trumpet")
    + notes([(380, 180, .9), (450, 140, .8), (540, 190, .7)]))

# p7 he danced on his back legs; everyone watched and clapped
P["p7"] = svg("#bfe6ff", mainstreet() + sam(330, 600, .55, rot=-62) + person("kai", 90, 600, .44, "excited", wave="both") + person("mom", 520, 600, .5, "excited", wave="both")
    + part("twinkle", stars([(240, 160, .6), (440, 140, .6)], "#ffd23f")))

# p8 Sam ate some yummy hot dogs; he liked them so much that he begged for more
stand_back = f'<rect x="330" y="300" width="250" height="170" fill="#ffe9c8" {O}/>'
stand_front = f'<rect x="330" y="390" width="250" height="80" fill="#ffffff" {O}/><path d="M320 300 H590 L570 250 H340 Z" fill="{RED}" {O}/>' + hotdog(455, 384, .6)
P["p8"] = svg("#bfe6ff", mainstreet() + stand_back + person("uncle", 455, 470, .32, "happy") + stand_front + sam(220, 600, .6, rot=-40) + hotdog(140, 580, .4))

# p9 he waved his paw to thank the soldiers in the army
P["p9"] = svg("#bfe6ff", mainstreet() + soldier("dad", 290, 600, .5) + soldier("aunt", 420, 600, .48) + soldier("uncle", 540, 600, .5) + sam(120, 600, .55, rot=-30))

# p10 the mayor even came out and shook Sam's paw
P["p10"] = svg("#bfe6ff", mainstreet() + mayor(380, 600, .68, "happy") + sam(170, 600, .6, rot=-30))

# p11 "What day in July is the birthday of the United States?" the mayor asked; Sam barked four times
barks = "".join(f'<path d="M{bx} {by} l14 -10 M{bx} {by + 14} l18 0 M{bx} {by + 28} l14 10" stroke="{K}" stroke-width="5" stroke-linecap="round"/>' for bx, by in ((300, 260),))
P["p11"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/>' + flagpole(520, 470, 300, .7) + f'<rect y="470" width="600" height="140" fill="#8bd46a" {O}/>'
    + mayor(430, 600, .66, "happy") + sam(150, 600, .62) + barks + "".join(badge(320 + k * 50, 180, str(k + 1), "#ef3b2c", 22) for k in range(4)))

# p12 the parade followed Sam through the town, almost to the park where it would end
P["p12"] = svg("#c8ecff", f'<rect width="600" height="600" fill="#c8ecff"/>' + sun(520, 80, 34) + tree(530, 420, .6) + f'<path d="M-10 420 Q300 400 610 420 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + f'<path d="M-10 500 Q300 470 610 500 V560 Q300 530 -10 560 Z" fill="#d9c7a0" {O}/>' + sam(420, 540, .45) + bandkid("ben", 260, 540, .36, "drum") + bandkid("zoe", 120, 540, .36, "trumpet"))

# p13 suddenly fireworks went off; Sam didn't like them and ran home
speedlines = part("drift", f'<path d="M420 470 h70 M430 500 h90 M420 530 h70" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>')
P["p13"] = svg("#1c1a4a", night() + f'<rect y="440" width="600" height="170" fill="#5a5f6a" {O}/>' + speedlines + sam(260, 580, .6, flip=True))

# p14 the parade followed Sam all the way to his backyard; the fireworks filled the night sky
P["p14"] = svg("#1c1a4a", backyard() + doghouse(470, 560, .7) + bandkid("ben", 110, 600, .42, "drum") + person("nina", 240, 600, .4, "excited", wave="both") + mayor(340, 600, .48, "lookup"))

# p15 Sam stayed in his doghouse until the fireworks were over, then came out to eat apple pie and ice cream
P["p15"] = svg("#2a2e5e", f'<rect width="600" height="600" fill="#2a2e5e"/>' + moon(500, 90, 34) + part("twinkle", stars([(80, 80, .6), (260, 60, .5), (380, 140, .5)], "#fff36b"))
    + f'<path d="M-10 470 H610 V610 H-10 Z" fill="#3f7a3a" {O}/>' + doghouse(510, 560, .6) + icecream(90, 520, .8) + pie(180, 570, .9) + sam(360, 600, .6, flip=True))

save("sams-fourth-of-july", P)

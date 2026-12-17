"""Animals, Animals — new pictures for Picture books 9th (the book is photos; these are new cartoon drawings).
New here: a bull elk with big antlers, a snow leopard with a long thick tail, a standing polar bear, a shaggy
winter coat for the two-humped camel (b3lib.camel), a fox den.  Borrowed: the giraffe and acacia from
make5_tongues.py, the elephant from make7_india.py, zebras from make7_gaggle.py, the kangaroo (grey, with a
joey) from make6_pouch.py, the hippo from make7_whitehouse.py.  Each animal gets its own place: mountain
meadow, savanna, grassland and forest, snowy peaks, cold steppe, autumn woods, outback, river, sea ice.
Moving parts: eyes blink, tails wag, ears twitch, the joey peeks, water ripples drift, snow twinkles.
The sun never moves."""
import random
from b9lib import *

T = borrow9("make5_tongues.py", ["giraffe", "acacia", "eye", "tongue"])
giraffe, acacia = T["giraffe"], T["acacia"]
elephant = borrow9("make7_india.py", ["elephant"])["elephant"]
zebra = borrow9("make7_gaggle.py", ["zebra"])["zebra"]
K6 = borrow9("make6_pouch.py", ["kangaroo", "pouch"])
kangaroo = K6["kangaroo"]
hippo = borrow9("make7_whitehouse.py", ["hippo"])["hippo"]
GREY_ROO = ("#a8a29a", "#e6e0d8", "#6e6862")

def ground(sky, gy, gc, sun_at=None, hill=None):
    """sky (or None to keep what is already drawn), an optional sun and far hill, and the ground from gy down"""
    g = (f'<rect width="600" height="600" fill="{sky}"/>' if sky else "") + (sun(*sun_at, 38) if sun_at else "")
    if hill:
        g += f'<path d="M-10 {gy} Q150 {gy - 90} 300 {gy - 30} Q450 {gy - 110} 610 {gy - 20} V{gy + 10} H-10 Z" fill="{hill}" {O}/>'
    return g + f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="{gc}" {O}/>'

def mountains(c="#9aa8c9", snow="#ffffff", gy=380):
    peaks = ((-40, 120, 200), (160, 70, 360), (380, 100, 600))
    g = "".join(f'<path d="M{a} {gy} L{(a + b2) / 2} {top} L{b2} {gy} Z" fill="{c}" {O}/>'
                f'<path d="M{(a + b2) / 2 - 46} {top + 70} L{(a + b2) / 2} {top} L{(a + b2) / 2 + 46} {top + 70} L{(a + b2) / 2 + 16} {top + 56} L{(a + b2) / 2 - 10} {top + 76} Z" fill="{snow}" {O4}/>'
                for a, top, b2 in peaks)
    return g

def grass_tufts(pts, c="#5fae5a"):
    return "".join(f'<path d="M{x - 14} {y} l6 -24 l8 18 l6 -28 l6 26 l8 -20 l4 28 Z" fill="{c}" {O4}/>' for x, y in pts)

def elk(x, y, s=1, flip=False):
    """a bull elk, side view facing right, feet at y; dark neck mane, pale rump, big branching antlers"""
    f = -1 if flip else 1
    c, dark, rump = "#b07a4a", "#6e4426", "#f0dcb4"
    legs = "".join(f'<path d="M{lx} -150 L{lx + d} -8" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M{lx} -150 L{lx + d} -8" stroke="{dark}" stroke-width="18" stroke-linecap="round"/>'
                   for lx, d in ((-110, -6), (-70, 10), (70, -4), (110, 12)))
    body = (part("wag", f'<ellipse cx="-160" cy="-200" rx="16" ry="24" fill="{rump}" {O4}/>', "100% 0%")
            + f'<path d="M-160 -230 Q-170 -300 -60 -300 H90 Q150 -296 160 -240 Q160 -160 100 -150 H-120 Q-170 -160 -160 -230 Z" fill="{c}" {O}/>'
            + f'<path d="M-160 -240 Q-150 -170 -110 -156 Q-130 -210 -126 -290 Q-156 -280 -160 -240 Z" fill="{rump}"/>'
            + f'<path d="M100 -290 L170 -400 Q190 -420 210 -400 L200 -330 Q170 -230 120 -170 Z" fill="{dark}" {O}/>')
    head = (f'<path d="M170 -410 Q200 -436 260 -410 L292 -380 Q290 -360 268 -360 L200 -370 Z" fill="{c}" {O}/><ellipse cx="288" cy="-372" rx="10" ry="8" fill="{K}"/>'
            + part("wag", f'<path d="M180 -420 l-30 -26 l40 6 Z" fill="{c}" {O4}/>', "100% 100%")
            + part("blink", f'<circle cx="222" cy="-400" r="7" fill="{K}"/><circle cx="224" cy="-402" r="2.5" fill="#fff"/>'))
    ant = "M200 -424 Q180 -500 120 -560 M180 -486 Q140 -490 120 -500 M160 -530 Q150 -560 160 -590 M140 -546 Q110 -556 96 -580 M215 -428 Q240 -500 300 -540 M236 -490 Q270 -490 290 -480 M262 -516 Q270 -556 260 -586"
    antlers = f'<path d="{ant}" fill="none" stroke="{K}" stroke-width="18" stroke-linecap="round"/><path d="{ant}" fill="none" stroke="#e8d8b8" stroke-width="9" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{legs}{body}{antlers}{head}</g>'

def snowleopard(x, y, s=1, flip=False):
    """a pale grey snow leopard with dark rosettes and a long, thick tail, walking, side view facing right"""
    f = -1 if flip else 1
    c, belly = "#dfe3e6", "#ffffff"
    tail = part("wag", f'<path d="M-130 -150 Q-260 -120 -250 -30 Q-246 10 -200 6" fill="none" stroke="{K}" stroke-width="52" stroke-linecap="round"/>'
                       f'<path d="M-130 -150 Q-260 -120 -250 -30 Q-246 10 -200 6" fill="none" stroke="{c}" stroke-width="38" stroke-linecap="round"/>'
                       + "".join(f'<circle cx="{tx}" cy="{ty}" r="7" fill="#4a4a52"/>' for tx, ty in ((-190, -140), (-236, -100), (-250, -50), (-230, -6))), "100% 0%")
    legs = "".join(f'<rect x="{lx}" y="-110" width="34" height="110" rx="14" fill="{c}" {O}/>' for lx in (-110, -60, 60, 110))
    body = f'<path d="M-140 -150 Q-140 -210 -60 -214 H80 Q150 -210 160 -150 Q150 -100 90 -96 H-100 Q-140 -100 -140 -150 Z" fill="{c}" {O}/><path d="M-90 -110 Q0 -96 90 -110" fill="none" stroke="{belly}" stroke-width="16"/>'
    ros = "".join(f'<circle cx="{rx}" cy="{ry}" r="11" fill="none" stroke="#4a4a52" stroke-width="5"/>' for rx, ry in ((-90, -180), (-50, -150), (-10, -190), (30, -160), (70, -190), (100, -150), (-110, -140)))
    head = (f'<circle cx="190" cy="-200" r="56" fill="{c}" {O}/><path d="M156 -244 l-6 -28 l26 16 Z M214 -248 l10 -26 l12 26 Z" fill="{c}" {O4}/>'
            f'<ellipse cx="226" cy="-180" rx="28" ry="20" fill="{belly}"/><path d="M222 -190 l14 0 l-7 9 Z" fill="#e8a0a8" stroke="{K}" stroke-width="3"/>'
            f'<path d="M229 -180 q-8 12 -18 8 M229 -180 q8 12 18 8" fill="none" stroke="{K}" stroke-width="3"/>'
            + part("blink", f'<ellipse cx="198" cy="-212" rx="7" ry="9" fill="#7ab0a0" stroke="{K}" stroke-width="3"/><ellipse cx="236" cy="-210" rx="6" ry="8" fill="#7ab0a0" stroke="{K}" stroke-width="3"/>')
            + "".join(f'<circle cx="{hx}" cy="{hy}" r="4" fill="#4a4a52"/>' for hx, hy in ((170, -230), (160, -200), (176, -170))))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{tail}{legs}{body}{ros}{head}</g>'

def polarbear(x, y, s=1, flip=False):
    """a standing polar bear on all fours, side view facing right"""
    f = -1 if flip else 1
    c, sh = "#fbfbf6", "#dfe3dc"
    legs = "".join(f'<rect x="{lx}" y="-130" width="52" height="130" rx="22" fill="{c}" {O}/>' for lx in (-150, -90, 70, 130))
    body = f'<path d="M-170 -180 Q-170 -280 -40 -290 H80 Q190 -280 200 -170 Q190 -110 120 -110 H-120 Q-170 -120 -170 -180 Z" fill="{c}" {O}/><path d="M-120 -140 Q0 -120 120 -140" fill="none" stroke="{sh}" stroke-width="14"/>'
    head = (f'<path d="M170 -250 Q230 -270 290 -220 Q310 -200 296 -184 Q250 -170 190 -186 Z" fill="{c}" {O}/><circle cx="296" cy="-200" r="11" fill="{K}"/>'
            + part("wag", f'<circle cx="196" cy="-258" r="16" fill="{c}" {O4}/>', "50% 100%")
            + part("blink", f'<circle cx="240" cy="-232" r="7" fill="{K}"/>') + f'<path d="M270 -190 q10 6 20 0" fill="none" stroke="{K}" stroke-width="4"/>')
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{legs}{body}{head}</g>'

def shaggy(x, y, s=1):
    """the camel's winter coat: long shaggy fur tufts on the humps, neck and legs (camel coordinates of b3lib.camel)"""
    tufts = "".join(f'<path d="M{tx} {ty} q-6 20 2 34 q6 -10 8 -30 q8 14 14 20 q2 -14 -6 -26 Z" fill="#8a5a2a" {O4}/>'
                    for tx, ty in ((-66, -284), (-44, -290), (24, -290), (46, -284), (126, -190), (142, -224), (158, -256)))
    return f'<g transform="translate({x} {y}) scale({s})">{tufts}</g>'

def den(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-140 0 Q-120 -110 0 -120 Q120 -110 140 0 Z" fill="#b08a5a" {O}/><path d="M-70 0 Q-60 -70 0 -74 Q60 -70 70 0 Z" fill="#3d2a1a"/></g>'

def lily_pads(pts):
    return "".join(f'<ellipse cx="{x}" cy="{y}" rx="46" ry="16" fill="#4caa4a" {O4}/><path d="M{x} {y} l40 -6" stroke="#4fa6d8" stroke-width="6"/>' for x, y in pts)

def eggs3(x, y):
    return "".join(f'<ellipse cx="{x + dx}" cy="{y}" rx="16" ry="20" fill="#f6efe2" {O4}/>' for dx in (0, 30, 60))

def snowflakes(seed=1, n=18):
    r = random.Random(seed)
    return part("twinkle", "".join(f'<circle cx="{r.randint(10, 590)}" cy="{r.randint(10, 330)}" r="{r.randint(4, 8)}" fill="#fff" stroke="{K}" stroke-width="2"/>' for _ in range(n)))

def ripples(pts):
    return part("drift", "".join(f'<path d="M{x} {y} q24 -12 48 0 t48 0" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>' for x, y in pts))

def ice(sky="#d8ecff", sea_y=360):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + part("drift", cloud(160, 90, .6) + cloud(440, 140, .5))
            + f'<rect y="{sea_y}" width="600" height="240" fill="#3f8fd0"/>' + ripples([(30, sea_y + 40), (380, sea_y + 70)])
            + f'<path d="M-10 {sea_y + 90} L120 {sea_y + 60} L480 {sea_y + 70} L610 {sea_y + 50} V610 H-10 Z" fill="#f4fbff" {O}/>'
            + f'<path d="M100 {sea_y + 160} l60 20 l40 -14 M380 {sea_y + 140} l50 18" fill="none" stroke="#bfe3ff" stroke-width="6"/>')

P = {}
# cover: a giraffe, an elephant and a zebra together on the savanna under an acacia
P["cover"] = svg("#ffe9b8", ground("#ffe9b8", 440, "#e8c46a", (500, 90)) + acacia(110, 440, .9)
    + giraffe(250, 500, .6, tongue_out=False) + elephant(120, 570, .45, spray=False) + zebra(470, 600, .55, flip=True, run=False, cid="zc"))

# p3 there are many kinds of animals; the elk is in the deer family; males have large antlers; elk swim and run fast
P["p3"] = svg("#cfe8ff", f'<rect width="600" height="600" fill="#cfe8ff"/>' + mountains() + ground(None, 400, "#8bcf6a")
    + grass_tufts([(60, 560), (520, 540), (300, 590)]) + elk(270, 560, .78))

# p4 giraffes are very tall with long necks, spots all over and short horns: one stands, one reaches into the acacia
P["p4"] = svg("#ffefc8", ground("#ffefc8", 470, "#e8c46a", (90, 90)) + acacia(430, 470, 1.15)
    + giraffe(110, 590, .62, tongue_out=False) + giraffe(310, 570, .82, tongue_out=False))

# p5 elephants are the largest land animals, with long trunks; they live in grasslands and forests
trees_ = "".join(tree(tx, 380, .7) for tx in (60, 200, 340, 480, 600))
P["p5"] = svg("#d8f2ff", f'<rect width="600" height="600" fill="#d8f2ff"/>' + trees_ + f'<path d="M-10 380 Q300 360 610 380 V610 H-10 Z" fill="#a8d86a" {O}/>'
    + grass_tufts([(40, 580), (300, 600), (560, 560)], "#7cbf4a") + elephant(230, 560, .8) + elephant(460, 500, .45, spray=False))

# p6 snow leopards live on cold mountains; thick fur keeps them warm
P["p6"] = svg("#c8dcff", f'<rect width="600" height="600" fill="#c8dcff"/>' + mountains("#8a9ac0", gy=420) + snowflakes(6)
    + f'<path d="M-10 420 Q150 380 300 430 Q450 470 610 420 V610 H-10 Z" fill="#f4fbff" {O}/>'
    + f'<path d="M60 610 L120 470 L260 450 L330 520 L340 610 Z" fill="#a8a8b4" {O}/><path d="M120 470 L180 452 L240 470" fill="none" stroke="#fff" stroke-width="14"/>'
    + snowleopard(370, 560, .82))

# p7 this camel has a long winter coat; camels can go a long time without food or water
P["p7"] = svg("#eef2ff", ground("#eef2ff", 430, "#d9c49a", (500, 90), hill="#c9b48a") + grass_tufts([(60, 520), (520, 580)], "#b8a06a")
    + camel(300, 560, .95) + shaggy(300, 560, .95))

# p8 the fox is in the dog family; foxes live in holes in the ground; they eat small animals, insects, fruits and eggs
P["p8"] = svg("#ffe2c8", ground("#ffe2c8", 420, "#c9a05a") + tree(520, 420, .8, "#e8742a") + tree(80, 420, .7, "#ffb627")
    + den(170, 560, 1) + fox(380, 560, .9, flip=True, sit=True) + eggs3(450, 575) + beetle(250, 470, .3, "#3fbf7f", 20)
    + falling_leaves([(120, 120, .7, 20, "#e8742a"), (300, 80, .6, -30, "#ffb627"), (460, 170, .7, 50, "#ef4b3c"), (260, 240, .5, 10, "#ffb627")]))

# p9 the zebra is in the horse family, with white and black stripes; the hair on their necks stands straight up
P["p9"] = svg("#d8f2ff", ground("#d8f2ff", 400, "#c9d86a", (90, 90), hill="#a8c45a") + acacia(520, 400, .7)
    + zebra(140, 500, .6, run=False, cid="z1") + zebra(470, 595, .68, flip=True, run=False, cid="z2"))

# p10 the great gray kangaroo has a pouch; it hops on strong back legs; kangaroos eat grass and plants
joey = part("bob", f'<circle cx="0" cy="-130" r="26" fill="{GREY_ROO[0]}" {O4}/><path d="M-14 -156 l-6 -24 l14 14 Z M14 -156 l6 -24 l-14 14 Z" fill="{GREY_ROO[0]}" {O4}/><circle cx="-8" cy="-134" r="4" fill="{K}"/><circle cx="8" cy="-134" r="4" fill="{K}"/>')
P["p10"] = svg("#ffe8c8", ground("#ffe8c8", 430, "#e0a060", (500, 90), hill="#c97a4a") + grass_tufts([(80, 520), (480, 560), (560, 500)], "#9a8a3a")
    + part("drift", '<path d="M150 560 q40 -50 80 0 M190 600 q30 -40 60 0" fill="none" stroke="#b8743a" stroke-width="6" stroke-linecap="round"/>')
    + kangaroo(320, 560, .95, baby=joey, colors=GREY_ROO))

# p11 the hippopotamus spends most of its time in water; it has almost no hair; it eats grass and water plants
river = f'<path d="M-10 360 Q300 330 610 360 V610 H-10 Z" fill="#4fa6d8" {O}/>' + ripples([(60, 420), (380, 460), (200, 540)])
P["p11"] = svg("#e0f6d8", ground("#e0f6d8", 340, "#8bcf6a", (90, 80)) + river
    + f'<clipPath id="hw"><rect x="0" y="0" width="600" height="470"/></clipPath><g clip-path="url(#hw)">{hippo(270, 520, .9)}</g>'
    + f'<path d="M100 470 Q300 455 520 470" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
    + grass_tufts([(40, 350), (560, 345)], "#5fae5a") + lily_pads([(90, 520), (470, 540)]))

# p12 polar bears live in cold places with thick fur; they eat seals, birds and fish; there are many kinds of animals
P["p12"] = svg("#d8ecff", ice() + polarbear(300, 570, .8) + fish(70, 400, .28, "#9fd0ff", "#dff3ff", flip=True))

save("animals-animals", P)

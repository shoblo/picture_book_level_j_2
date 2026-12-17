"""Animal Skeletons — new pictures for Picture books 11th part 1 (our own drawings, not the book's).
New: cartoon bone strokes (bonestroke) and simple friendly skeletons of a child, an eagle, a frog, a whale,
a horse and a snake, a row of skulls, a "who is it?" question badge.
From the shared library: flyer (as a flying eagle), person, frog, whale, horse, snake,
bigcat, fish, sea, waves, hills, cloud, sun, room.
Moving parts: eyes blink, wings flap, the question badge and stars twinkle, clouds drift.  The sun never moves."""
from b11lib import *

def eagle(x, y, s=1, flip=False):
    """a bald eagle in flight (the library's flying bird with a white head and a hooked yellow beak)"""
    return flyer(x, y, s, "#6a4a2a", "#7a5a3a", "#4a3020", flip=flip, beak="#ffd23f", hook=True, head="#ffffff")
BONE, BONE2 = "#f6efe0", "#e4d6bc"


def bonestroke(d, w=14):
    """a bone along path d: dark outline, cream middle, round knobbly ends"""
    return (f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{w + 8}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{BONE}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def ribs(cx, top, n, w0, dy=22, w=9):
    """n pairs of curved ribs hanging from a spine at x = cx, starting at y = top, w0 = half width"""
    out = ""
    for i in range(n):
        y = top + i * dy
        hw = w0 * (1 - abs(i - n * .45) / (n * 1.3))
        out += bonestroke(f"M{cx} {y} Q{cx - hw} {y + 4} {cx - hw * .8} {y + 26} M{cx} {y} Q{cx + hw} {y + 4} {cx + hw * .8} {y + 26}", w)
    return out


def sideribs(x0, x1, y, h, n, w=8, sag=10):
    """ribs hanging down from a sideways spine between x0 and x1"""
    return "".join(bonestroke(f"M{x0 + (x1 - x0) * i / (n - 1):.0f} {y} q{-sag} {h * .6:.0f} {6} {h}", w) for i in range(n))


def humanskull(x, y, s=1):
    teeth = "".join(f'<path d="M{tx} 34 v10" stroke="{K}" stroke-width="3"/>' for tx in range(-18, 22, 9))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 Q-54 -64 0 -66 Q54 -64 50 0 Q48 22 30 28 V48 H-30 V28 Q-48 22 -50 0 Z" fill="{BONE}" {O}/>'
            + eyes([(-20, -8), (20, -8)], 11) + f'<path d="M0 6 l-7 12 h14 Z" fill="{K}"/><rect x="-28" y="32" width="56" height="16" rx="5" fill="#fff" {O4}/>{teeth}</g>')


def kidskeleton(x, y, s=1, wave=False):
    """a friendly standing skeleton, feet at x,y, about 470 tall at s=1"""
    arms = (bonestroke("M-60 -330 L-110 -240 L-120 -160") if not wave else bonestroke("M-60 -330 L-130 -380 L-150 -460"))
    arms += bonestroke("M60 -330 L110 -240 L120 -160")
    hands = "".join(f'<circle cx="{hx}" cy="{hy}" r="13" fill="{BONE}" {O4}/>' for hx, hy in ((-150 if wave else -120, -462 if wave else -152), (122, -152)))
    legs = bonestroke("M-34 -150 L-44 -70 L-48 -8") + bonestroke("M34 -150 L44 -70 L48 -8")
    feet = f'<ellipse cx="-62" cy="0" rx="30" ry="11" fill="{BONE}" {O4}/><ellipse cx="62" cy="0" rx="30" ry="11" fill="{BONE}" {O4}/>'
    pelvis = f'<path d="M-56 -170 Q0 -210 56 -170 Q48 -132 0 -140 Q-48 -132 -56 -170 Z" fill="{BONE}" {O}/><circle cx="0" cy="-160" r="10" fill="{BONE2}"/>'
    collar = bonestroke("M-66 -332 Q0 -352 66 -332", 12)
    body = (bonestroke("M0 -350 V-160", 16) + ribs(0, -318, 6, 66, 22, 8) + collar + arms + legs + pelvis + feet + hands
            + humanskull(0, -400, .95))
    return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'


def birdskeleton(x, y, s=1):
    """a flying bird skeleton seen from the side, centre x,y, facing right"""
    wing = bonestroke("M-10 -30 L-70 -120 L-160 -170", 11) + bonestroke("M-70 -120 L-130 -110", 8)
    wing2 = bonestroke("M10 -30 L40 -140 L20 -230", 11) + bonestroke("M40 -140 L80 -190", 8)
    legs = bonestroke("M-60 10 L-120 40 L-170 30", 9) + bonestroke("M-50 18 L-100 60 L-150 62", 9)
    head = (f'<path d="M110 -60 Q120 -96 156 -92 Q186 -84 182 -56 L232 -42 L176 -34 Q140 -26 118 -40 Z" fill="{BONE}" {O}/>'
            f'<circle cx="150" cy="-66" r="13" fill="{K}"/>')
    body = (part("flapR", wing, "50% 50%") + legs + bonestroke("M-90 0 Q-20 20 40 -10 Q90 -36 114 -54", 12)
            + sideribs(-50, 30, 0, 40, 5, 7) + part("flap", wing2, "50% 100%") + head)
    return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'


def frogskeleton(x, y, s=1):
    """a crouching frog skeleton, feet at y, facing right"""
    legs = (bonestroke("M-40 -70 L-150 -110 L-60 -20 L-170 -6", 13) + bonestroke("M-30 -60 L-120 -70 L-40 0 L-110 10", 11))
    arms = bonestroke("M80 -80 L100 -30 L130 -4", 10) + bonestroke("M70 -78 L70 -24 L96 0", 9)
    toes = "".join(bonestroke(f"M{tx} {ty} l{dx} {dy}", 5) for tx, ty, dx, dy in ((-170, -6, -30, -10), (-170, -6, -34, 6), (130, -4, 26, -4), (130, -4, 24, 8)))
    head = (f'<path d="M70 -110 Q120 -150 180 -116 Q200 -100 176 -86 Q120 -76 70 -86 Z" fill="{BONE}" {O}/>'
            f'<circle cx="122" cy="-112" r="15" fill="{K}"/>')
    body = legs + bonestroke("M-50 -66 Q10 -120 80 -96", 14) + bonestroke("M-60 -62 L-20 -90", 12) + arms + toes + head
    return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'


def whaleskeleton(x, y, s=1):
    """a whale skeleton: long arched spine, ribs, a huge jaw, small flipper bones; centre x,y, facing right"""
    spine = bonestroke("M-260 -10 Q-150 -40 -40 -70 Q60 -90 140 -70", 14)
    tail = bonestroke("M-260 -10 l-40 -30 M-260 -10 l-40 26", 10)
    rb = sideribs(-80, 120, -72, 90, 7, 8, 14)
    jaw = (f'<path d="M140 -80 Q250 -100 300 -60 Q240 -50 150 -40 Z" fill="{BONE}" {O}/>'
           f'<path d="M150 -36 Q250 -40 296 -52" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M150 -36 Q250 -40 296 -52" fill="none" stroke="{BONE}" stroke-width="14" stroke-linecap="round"/>'
           f'<circle cx="168" cy="-70" r="11" fill="{K}"/>')
    flip = bonestroke("M60 10 L90 60 L80 90", 9) + bonestroke("M76 14 L110 56", 7)
    return f'<g transform="translate({x} {y}) scale({s})">{tail}{spine}{rb}{flip}{jaw}</g>'


def horseskeleton(x, y, s=1):
    """a horse skeleton walking, feet at y, facing right"""
    legs = "".join(bonestroke(d, 12) for d in ("M-120 -190 L-150 -110 L-130 -10", "M-100 -190 L-80 -110 L-110 -40 L-96 -6",
                                               "M70 -190 L90 -110 L70 -10", "M90 -190 L130 -120 L140 -60 L170 -40"))
    hooves = "".join(f'<rect x="{hx - 14}" y="{hy - 10}" width="28" height="14" rx="4" fill="{BONE2}" {O4}/>' for hx, hy in ((-130, -4), (-96, -2), (70, -4), (176, -36)))
    spine = bonestroke("M-210 -150 Q-170 -210 -100 -210 H80 Q130 -220 160 -280", 14)
    neck = bonestroke("M120 -230 L170 -310", 12)
    head = (f'<path d="M150 -330 Q180 -360 210 -330 L270 -250 Q262 -230 240 -236 L170 -290 Z" fill="{BONE}" {O}/>'
            f'<circle cx="190" cy="-326" r="11" fill="{K}"/><path d="M236 -246 l-10 8 M248 -250 l-8 9" stroke="{K}" stroke-width="3"/>')
    return f'<g transform="translate({x} {y}) scale({s})">{legs}{hooves}{spine}{sideribs(-70, 70, -206, 92, 7, 8, 12)}{neck}{head}</g>'


def snakeskeleton(x, y, s=1):
    """a coiled snake skeleton: a wavy backbone full of little ribs, head up on the right"""
    import math
    xs = list(range(-230, 200, 18))
    wave = [(px, 26 * math.sin(px / 46)) for px in xs]
    d = "M" + " L".join(f"{px} {py:.0f}" for px, py in wave) + " Q215 -20 220 -90"
    rb = "".join(f'<path d="M{px} {py - 20:.0f} v40" stroke="{K}" stroke-width="12" stroke-linecap="round"/><path d="M{px} {py - 20:.0f} v40" stroke="{BONE}" stroke-width="6" stroke-linecap="round"/>'
                 for px, py in wave[1:])
    head = (f'<path d="M200 -100 Q220 -140 262 -130 Q296 -118 290 -96 Q260 -80 214 -84 Z" fill="{BONE}" {O}/><circle cx="246" cy="-114" r="10" fill="{K}"/>'
            f'<path d="M262 -90 l4 22 l6 -22" fill="#fff" {O4}/>')
    return f'<g transform="translate({x} {y}) scale({s})">{rb}{bonestroke(d, 12)}{head}</g>'


def wires(*pts):
    """thin museum wires from the ceiling down to the points of a hanging skeleton"""
    return "".join(f'<path d="M{wx} 0 V{wy}" stroke="#6b7a8f" stroke-width="3"/>' for wx, wy in pts)


def plinth(x, y, w=420, h=40):
    """a low display stand, top centre x,y"""
    return f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="{h}" rx="8" fill="#9aa5b1" {O}/>'


def question(x, y, s=1):
    return part("twinkle", f'<g transform="translate({x} {y}) scale({s})"><circle r="48" fill="#ffd23f" {O}/>'
                f'<text x="0" y="22" text-anchor="middle" {FONT} font-size="66" fill="{K}">?</text></g>')


def cluecard(x, y, word):
    """a little clue card with one word on it (the verb in the CLUE)"""
    return (f'<g transform="translate({x} {y}) rotate(-4)"><rect x="-110" y="-34" width="220" height="68" rx="14" fill="#fff" {O}/>'
            f'<text x="0" y="14" text-anchor="middle" {FONT} font-size="38" fill="#ef4b3c">{word}</text></g>')


def museum(wall="#eaf3ff", floor="#d9b98a"):
    return room(wall, floor, 500) + f'<rect x="0" y="470" width="600" height="30" fill="#c9a56f"/>'


def sky(c="#bfe9ff"):
    return f'<rect width="600" height="600" fill="{c}"/>' + part("drift", cloud(120, 90, .7) + cloud(450, 140, .55))


P = {}
# cover: a waving kid skeleton with an eagle skeleton and a frog skeleton
P["cover"] = svg("#9fd8ff", museum("#bfe1ff") + kidskeleton(250, 570, .95, wave=True) + frogskeleton(470, 570, .5) + wires((440, 232), (470, 218)) + birdskeleton(450, 230, .5))

# p3 The bones in your body make up your skeleton ... 206 bones
P["p3"] = svg("#eaf3ff", museum() + kidskeleton(300, 575, 1.05) + text(110, 120, "206", 64, "#2f6fd0"))

# p4 long bones, flat bones, small bones
LONG = bonestroke("M90 120 L150 330", 26) + bonestroke("M180 110 L230 330", 22)
FLAT = (f'<path d="M300 140 Q360 90 420 140 Q440 200 400 240 Q360 260 320 240 Q280 200 300 140 Z" fill="{BONE}" {O}/>'
        f'<path d="M470 120 L560 130 L520 260 Z" fill="{BONE}" {O}/>')
SMALL = "".join(f'<rect x="{bx}" y="{by}" width="22" height="34" rx="9" fill="{BONE}" {O4}/>' for bx, by in ((120, 430), (150, 420), (180, 425), (210, 435), (360, 440), (392, 430), (424, 438), (456, 432), (488, 444)))
P["p4"] = svg("#fff6e0", text(170, 80, "long", 40, "#ef4b3c") + text(420, 80, "flat", 40, "#2f6fd0") + text(300, 400, "small", 40, "#3f9f4a")
              + LONG + FLAT + SMALL + "".join(f'<circle cx="{bx}" cy="{by}" r="10" fill="{BONE}" {O4}/>' for bx, by in ((140, 490), (176, 496), (212, 492), (392, 500), (430, 494))))

# p5 This is what your skeleton looks like (skeleton next to a kid)
P["p5"] = svg("#eaf3ff", museum() + kidskeleton(440, 575, 1.0) + person("kai", 160, 575, .82, "happy", wave=True))

# p6 Other animals have skeletons, too: short, tall, light, strong
P["p6"] = svg("#eaf3ff", museum() + horseskeleton(370, 560, .78) + frogskeleton(110, 575, .42) + wires((160, 172), (186, 160)) + birdskeleton(170, 170, .45))

# p7 Look at this skeleton ... CLUE: This animal flies.
P["p7"] = svg("#eaf3ff", museum() + wires((280, 300), (330, 280)) + birdskeleton(300, 300, 1.05) + question(510, 90) + cluecard(140, 540, "flies"))

# p8 It's an eagle. Hollow, light bones; wing feathers
P["p8"] = svg("#9fd8ff", sky() + hills(470) + eagle(330, 300, 1.0) + eagle(120, 160, .5))

# p9 Look at this skeleton ... CLUE: This animal hops.
P["p9"] = svg("#eaf3ff", museum() + frogskeleton(310, 470, 1.2) + question(510, 90) + cluecard(150, 550, "hops"))

# p10 It's a frog. Long back legs for hopping.
P["p10"] = svg("#bfe9ff", sky() + f'<ellipse cx="300" cy="540" rx="340" ry="110" fill="#7ccbd8" {O}/>'
               + f'<ellipse cx="260" cy="500" rx="170" ry="40" fill="#5bbf4a" {O}/>' + frog(260, 500, 1.0) + f'<ellipse cx="480" cy="450" rx="80" ry="22" fill="#5bbf4a" {O}/>' + frog(480, 450, .45))

# p11 Look at this skeleton ... CLUE: This animal swims.
P["p11"] = svg("#eaf3ff", museum() + wires((120, 252), (360, 232)) + whaleskeleton(280, 300, 1.0) + question(510, 90) + cluecard(150, 550, "swims"))

# p12 It's a blue whale. No leg bones, flipper arms; supported by the water
P["p12"] = svg("#5ab8f0", sea() + whale(300, 330, 1.2, c="#3f6fb5"))

# p13 Look at this skeleton ... CLUE: This animal runs well.
P["p13"] = svg("#eaf3ff", museum() + horseskeleton(250, 500, 1.0) + question(510, 90) + cluecard(140, 555, "runs"))

# p14 It's a horse. Long legs for running; big rib cage, big lungs
P["p14"] = svg("#bfe9ff", sky() + hills(440) + horse(270, 520, 1.0) + part("drift", lines(80, 430, 3, 180, 50)))

# p15 Look at this skeleton ... CLUE: This animal slithers.
P["p15"] = svg("#eaf3ff", museum() + plinth(290, 380, 520) + snakeskeleton(290, 340, 1.0) + question(510, 90) + cluecard(150, 550, "slithers"))

# p16 It's a snake. No arms or legs; one long backbone with ribs
P["p16"] = svg("#ffe9b8", sky("#ffe9b8") + f'<rect y="400" width="600" height="200" fill="#e8c27a"/><path d="M0 400 H600" stroke="{K}" stroke-width="5"/>'
               + rock(90, 420, .8) + snake(320, 490, 1.25))

# p17 Look at these skulls: whale, horse, eagle, snake, frog, you
def whaleskull(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 0 Q-40 -40 110 -16 Q0 0 -100 20 Z" fill="{BONE}" {O}/>'
            f'<path d="M-100 22 Q0 26 112 -4" fill="none" stroke="{K}" stroke-width="20" stroke-linecap="round"/><path d="M-100 22 Q0 26 112 -4" fill="none" stroke="{BONE}" stroke-width="12" stroke-linecap="round"/>'
            f'<circle cx="-70" cy="-2" r="10" fill="{K}"/></g>')


def horseskull(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 -20 Q-50 -56 -10 -40 L80 0 Q80 22 56 20 L-60 16 Z" fill="{BONE}" {O}/>'
            f'<circle cx="-30" cy="-22" r="10" fill="{K}"/><path d="M50 18 v-10 M62 18 v-10 M38 18 v-10" stroke="{K}" stroke-width="3"/></g>')


def birdskull(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 10 Q-50 -40 -6 -40 Q30 -36 30 -6 L84 8 L30 18 Q-10 30 -50 10 Z" fill="{BONE}" {O}/>'
            f'<circle cx="-12" cy="-12" r="12" fill="{K}"/></g>')


def snakeskull(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 4 Q-40 -34 10 -28 Q50 -20 50 4 Q20 22 -40 18 Z" fill="{BONE}" {O}/>'
            f'<circle cx="0" cy="-10" r="9" fill="{K}"/><path d="M24 14 l4 24 l6 -22 M-6 16 l3 18 l5 -17" fill="#fff" {O4}/></g>')


def frogskull(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 10 Q-50 -36 0 -36 Q50 -36 60 10 Q0 24 -60 10 Z" fill="{BONE}" {O}/>'
            f'<circle cx="-24" cy="-10" r="13" fill="{K}"/><circle cx="24" cy="-10" r="13" fill="{K}"/></g>')


def shelf(y):
    return f'<rect x="20" y="{y}" width="560" height="20" rx="6" fill="#a0683a" {O}/>'


SKULLS = (shelf(230) + whaleskull(150, 200, 1.0) + horseskull(440, 200, 1.1)
          + shelf(440) + birdskull(110, 410, .9) + snakeskull(250, 410, 1.0) + frogskull(370, 418, .9) + humanskull(500, 382, .8))
P["p17"] = svg("#eaf3ff", museum("#eaf3ff", "#c9a56f") + SKULLS)

# p18 Each animal's skeleton is perfect for the way it lives (lion, catfish, a child)
P["p18"] = svg("#bfe9ff", sky() + hills(400) + bigcat(170, 450, .55, "cheetah")
               + f'<ellipse cx="250" cy="540" rx="230" ry="60" fill="#5ab8f0" {O}/>' + fish(220, 540, .7, "#7fa7c9", "#dfeaf3")
               + person("zoe", 500, 585, .62, "happy", wave=True))

save("animal-skeletons", P)

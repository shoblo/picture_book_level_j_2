"""At a Touch Tank — new pictures for Picture books 9th (the book is photos; these are new cartoon drawings).
Finn (red hair, blue T-shirt; not the boy in the photos) leans over a low touch tank: he is a bust behind the
tank's front wall, clipped at the rim, with one arm reaching into the water and two fingers out.  New here:
sea stars (an orange one and a red blood star), pale pink anemones with soft tentacles, little shrimp,
red sea urchins with long spines, a brick-coloured bumpy sea cucumber, seaweed, a pebbly floor, and the
aquarium room with a "touch gently" sign.  Close-ups look down into the water.  Moving parts: eyes blink,
tentacles sway, spines twitch, bubbles drift, the water shimmers, fish bob."""
import math, random
from b9lib import *

WATER = "#6fb8c8"

def pebbles(seed=1, y0=0, y1=600, n=70, cols=("#5a6470", "#6e7a86", "#4a525c", "#808a94", "#9a8a78")):
    r = random.Random(seed)
    return "".join(f'<ellipse cx="{r.randint(-10, 610)}" cy="{r.randint(y0, y1)}" rx="{r.randint(14, 34)}" ry="{r.randint(10, 22)}" fill="{cols[r.randrange(len(cols))]}" stroke="{K}" stroke-width="3"/>' for _ in range(n))

def shells(pts):
    return "".join(f'<g transform="translate({x} {y}) rotate({a})"><path d="M-20 10 Q0 -30 20 10 Z" fill="#f6efe2" {O4}/><path d="M-8 6 L0 -14 L8 6" fill="none" stroke="#c9b8a6" stroke-width="3"/></g>' for x, y, a in pts)

def seastar(x, y, s=1, c="#ff7a1a", rot=0, thin=False):
    """a five-armed sea star seen from above"""
    R, r = (120, 22) if thin else (110, 40)
    pts = []
    for k in range(10):
        a = math.radians(rot + k * 36 - 90)
        rad = R if k % 2 == 0 else r
        pts.append(f"{rad * math.cos(a):.0f} {rad * math.sin(a):.0f}")
    d = "M" + " L".join(pts) + " Z"
    dots = "".join(f'<circle cx="{60 * math.cos(math.radians(rot + k * 72 - 90)):.0f}" cy="{60 * math.sin(math.radians(rot + k * 72 - 90)):.0f}" r="7" fill="#fff" opacity=".5"/>' for k in range(5))
    return f'<g transform="translate({x} {y}) scale({s})"><path d="{d}" fill="{c}" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>{dots}<circle r="12" fill="#fff" opacity=".35"/></g>'

def anemone(x, y, s=1, c="#ffc9d6", tip="#ff8fb0", n=18):
    """a pale anemone seen from above: a ring of soft tentacles around a mouth"""
    tent = "".join(f'<path d="M{30 * math.cos(a):.0f} {30 * math.sin(a):.0f} Q{90 * math.cos(a + .25):.0f} {90 * math.sin(a + .25):.0f} {120 * math.cos(a):.0f} {120 * math.sin(a):.0f}" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/>'
                   f'<path d="M{30 * math.cos(a):.0f} {30 * math.sin(a):.0f} Q{90 * math.cos(a + .25):.0f} {90 * math.sin(a + .25):.0f} {120 * math.cos(a):.0f} {120 * math.sin(a):.0f}" fill="none" stroke="{c}" stroke-width="12" stroke-linecap="round"/>'
                   f'<circle cx="{120 * math.cos(a):.0f}" cy="{120 * math.sin(a):.0f}" r="6" fill="{tip}"/>' for a in [k * 2 * math.pi / n for k in range(n)])
    return f'<g transform="translate({x} {y}) scale({s})">' + part("tilt", tent, "50% 50%") + f'<circle r="34" fill="{c}" {O}/><ellipse rx="14" ry="8" fill="#e8708a"/></g>'

def urchin9(x, y, s=1, c="#d9284a", n=28):
    """a red sea urchin with long sharp spines"""
    sp = "".join(f'<path d="M0 0 L{110 * math.cos(a):.0f} {110 * math.sin(a):.0f}" stroke="{K}" stroke-width="11" stroke-linecap="round"/><path d="M0 0 L{110 * math.cos(a):.0f} {110 * math.sin(a):.0f}" stroke="#ff6f8a" stroke-width="5" stroke-linecap="round"/>'
                 for a in [k * 2 * math.pi / n + .1 for k in range(n)])
    return f'<g transform="translate({x} {y}) scale({s})">' + part("wag", sp, "50% 50%") + f'<circle r="52" fill="{c}" {O}/><circle cx="-16" cy="-16" r="12" fill="#ff8fa3" opacity=".7"/></g>'

def cucumber(x, y, s=1, rot=0, c="#c0562a"):
    """a brick-coloured sea cucumber covered with little soft bumps"""
    bumps = "".join(f'<circle cx="{bx}" cy="{by}" r="9" fill="#ff9a5a" stroke="{K}" stroke-width="3"/>' for bx, by in ((-120, -20), (-80, -36), (-40, -40), (0, -42), (40, -40), (80, -34), (120, -20), (-100, 10), (-20, 6), (60, 8), (120, 16)))
    spikes = "".join(f'<path d="M{bx} 40 l-6 16 l12 0 Z" fill="#ffb07a" stroke="{K}" stroke-width="3"/>' for bx in range(-120, 140, 30))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + part("bob", spikes + f'<path d="M-160 0 Q-150 -60 -60 -56 H80 Q170 -54 170 0 Q166 50 80 50 H-80 Q-160 50 -160 0 Z" fill="{c}" {O}/>' + bumps
            + f'<ellipse cx="-160" cy="0" rx="14" ry="22" fill="#8a3414" {O4}/>') + '</g>')

def shrimp(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return part("drift", f'<g transform="translate({x} {y}) scale({s * f} {s})"><path d="M-30 0 Q-20 -30 20 -24 Q40 -16 30 4 Q10 14 -10 10 Z" fill="#ffa8a0" {O4}/>'
                f'<path d="M-30 0 l-16 -10 l4 18 Z" fill="#ffa8a0" {O4}/><path d="M26 -20 q30 -30 40 -10 M28 -16 q34 -10 40 6" fill="none" stroke="{K}" stroke-width="3"/><circle cx="20" cy="-14" r="3" fill="{K}"/></g>')

def seaweed(x, y, s=1, c="#5aa64a"):
    return part("tilt", f'<g transform="translate({x} {y}) scale({s})">' + "".join(
        f'<path d="M{dx} 0 Q{dx - 30} -60 {dx} -120 Q{dx + 30} -180 {dx} -240" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M{dx} 0 Q{dx - 30} -60 {dx} -120 Q{dx + 30} -180 {dx} -240" fill="none" stroke="{c}" stroke-width="12" stroke-linecap="round"/>'
        for dx in (-30, 10, 44)) + '</g>', "50% 100%")

def bubbles9(pts):
    return part("drift", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e8f8ff" fill-opacity=".6" stroke="{K}" stroke-width="3"/>' for x, y, r in pts))

def shimmer():
    return part("drift", "".join(f'<path d="M{x} {y} q24 -10 48 0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".7"/>' for x, y in ((80, 100), (300, 160), (460, 80), (200, 300), (420, 420), (100, 480))))

def closeup(seed, inner):
    """looking straight down into the cold, clear water"""
    return f'<rect width="600" height="600" fill="#4a5a68"/>' + pebbles(seed) + f'<rect width="600" height="600" fill="{WATER}" opacity=".35"/>' + inner + shimmer()

def hall(wall="#3a5a78"):
    """the aquarium room: a dark blue wall with a glowing fish tank, a light floor"""
    fishes = part("bob", fish(110, 150, .25, "#ffd23f", "#fff36b") + fish(200, 110, .2, "#ff7a1a", "#ffd23f", flip=True))
    return (f'<rect width="600" height="600" fill="{wall}"/><rect x="40" y="60" width="220" height="150" rx="12" fill="#8fd0e8" {O}/>{fishes}'
            f'<rect y="520" width="600" height="80" fill="#c9ced6"/><path d="M0 520 H600" stroke="{K}" stroke-width="5"/>')

def tank(inner, top=360, front=470):
    """a low touch tank: water seen from above between top and front, with the front wall below"""
    return (f'<path d="M20 {top} H580 L600 {front} H0 Z" fill="{WATER}" {O}/>'
            f'<clipPath id="tk"><path d="M20 {top} H580 L600 {front} H0 Z"/></clipPath><g clip-path="url(#tk)">{pebbles(9, top, front, 40)}<rect y="{top}" width="600" height="{front - top}" fill="{WATER}" opacity=".45"/>{inner}</g>'
            f'<rect x="0" y="{front}" width="600" height="{600 - front}" fill="#2f4a62" {O}/><rect x="-10" y="{front - 8}" width="620" height="22" rx="8" fill="#1e2f40" {O}/>')

def finn(x, y, s=.62, expr="happy", cut=360):
    """Finn's head and shoulders behind the tank, clipped at the rim y=cut"""
    return f'<clipPath id="fn{x}"><rect x="0" y="0" width="600" height="{cut + 6}"/></clipPath><g clip-path="url(#fn{x})">{bust("finn", x, y, s, expr)}</g>'

def reach(x, y, s, hx, hy, side=1):
    """Finn's arm from his shoulder (bust drawn at x, y, s) down into the water, two fingers out; drawn over the tank.
    hx, hy: the hand in bust coordinates; side=-1 uses the left shoulder"""
    sx = 120 * side
    a = arm("finn", f"M{sx} 170 Q{(sx + hx) / 2 + 60 * side:.0f} {(170 + hy) / 2:.0f} {hx} {hy}", hx, hy)
    fingers = (f'<path d="M{hx - 10} {hy + 10} l-8 40 M{hx + 10} {hy + 10} l4 40" stroke="{K}" stroke-width="22" stroke-linecap="round"/>'
               f'<path d="M{hx - 10} {hy + 10} l-8 40 M{hx + 10} {hy + 10} l4 40" stroke="{SKINS["light"]}" stroke-width="12" stroke-linecap="round"/>')
    return f'<g transform="translate({x} {y}) scale({s})">{a}{fingers}</g>'

def sign(x, y):
    return (f'<rect x="{x}" y="{y}" width="190" height="120" rx="10" fill="#d9284a" {O}/><text x="{x + 95}" y="{y + 44}" text-anchor="middle" {FONT} font-size="26" fill="#fff">TOUCH</text>'
            f'<text x="{x + 95}" y="{y + 76}" text-anchor="middle" {FONT} font-size="26" fill="#fff">GENTLY</text>'
            f'<path d="M{x + 80} {y + 112} v-20 M{x + 104} {y + 112} v-22" stroke="#fff" stroke-width="9" stroke-linecap="round"/>')

P = {}
# cover: Finn reaches into the touch tank; an anemone and a sea star are right under his fingers
P["cover"] = svg("#3a5a78", hall() + finn(300, 210, .62, "excited")
    + tank(anemone(330, 420, .45) + seastar(470, 420, .35, rot=10) + urchin9(140, 420, .35)) + reach(300, 210, .62, 190, 330, 1))

# p3 this touch tank has animals from the coast of Alaska; they live in very cold water
cold = f'<path d="M420 200 L470 110 L520 200 Z" fill="#ffffff" {O4}/><path d="M440 200 L490 140 L560 200 Z" fill="#dff3ff" {O4}/>'
P["p3"] = svg("#2f4a62", hall("#2f4a62") + f'<rect x="380" y="70" width="190" height="150" rx="10" fill="#bfe3ff" {O}/>' + cold
    + finn(300, 210, .62, "happy") + tank(anemone(150, 420, .4) + seastar(320, 420, .3, "#d9284a", 20, True) + cucumber(470, 425, .3)))

# p4 sea stars live in this touch tank (Finn points at one)
P["p4"] = svg("#3a5a78", hall() + finn(260, 210, .62, "lookdown")
    + tank(seastar(380, 420, .45, rot=-8) + seastar(120, 425, .3, "#ffb627", 30) + anemone(520, 410, .3)) + reach(260, 210, .62, 170, 330, 1))

# p5 the blood star is red like blood, with five arms; it feels rough; it eats sponges and tiny ocean animals
P["p5"] = svg("#4a5a68", closeup(5, seastar(300, 300, 2.1, "#d9284a", 12, True) + shells([(120, 480, 20), (500, 120, -30)])
    + f'<circle cx="110" cy="130" r="30" fill="#f2d06a" {O4}/><circle cx="96" cy="120" r="6" fill="#d9b04a"/><circle cx="124" cy="140" r="6" fill="#d9b04a"/>' + bubbles9([(470, 470, 10), (490, 430, 7)])))

# p6 anemones live in this touch tank
P["p6"] = svg("#3a5a78", hall() + finn(360, 210, .62, "smile")
    + tank(anemone(280, 420, .5) + anemone(470, 415, .38, "#ffe0a8", "#ffb627") + anemone(100, 420, .35)) + reach(360, 210, .62, -60, 330, -1))

# p7 the pale pink anemone has many soft tentacles that gently grab Finn's fingers; it eats little shrimp and fish
fingers = (f'<path d="M260 -10 L282 300 M320 -10 L318 296" stroke="{K}" stroke-width="44" stroke-linecap="round"/>'
           f'<path d="M260 -10 L282 300 M320 -10 L318 296" stroke="{SKINS["light"]}" stroke-width="30" stroke-linecap="round"/>')
P["p7"] = svg("#4a5a68", closeup(7, anemone(300, 330, 2.0, n=22) + fingers + shrimp(110, 520, 1.1) + shrimp(500, 110, 1, True) + fish(500, 520, .4, "#c9ced6", "#e6eaef", True)))

# p8 sea urchins live in this touch tank
P["p8"] = svg("#3a5a78", hall() + finn(300, 210, .62, "lookdown")
    + tank(urchin9(400, 420, .45) + urchin9(160, 425, .35, "#7c4dff") + seaweed(530, 470, .4)) + reach(300, 210, .62, 140, 330, 1))

# p9 the red sea urchin has many long, sharp spines that move when touched; it eats seaweed and ocean plants
P["p9"] = svg("#4a5a68", closeup(9, seaweed(90, 600, 1.2, "#4f9a3a") + seaweed(520, 600, 1.0, "#7cbf5a") + urchin9(300, 290, 2.0)))

# p10 sea cucumbers live in this touch tank
P["p10"] = svg("#3a5a78", hall() + finn(250, 210, .62, "happy")
    + tank(cucumber(390, 425, .45, 6) + anemone(110, 415, .32) + seastar(540, 430, .25, "#ffb627")) + reach(250, 210, .62, 190, 330, 1))

# p11 the sea cucumber is the color of a brick, covered with little bumps; they look sharp but feel soft
P["p11"] = svg("#4a5a68", closeup(11, cucumber(300, 300, 1.55, -12) + seaweed(80, 600, .8) + shells([(500, 500, 15)]) + bubbles9([(440, 140, 9), (470, 100, 6)])))

# p12 Finn never pokes, pulls or squeezes; he touches gently with just two fingers so the animals stay safe
P["p12"] = svg("#3a5a78", hall() + sign(370, 80) + finn(260, 210, .62, "smile")
    + tank(anemone(420, 420, .45) + seastar(150, 425, .3, "#d9284a", 0, True) + urchin9(560, 420, .25)) + reach(260, 210, .62, 180, 330, 1))

save("at-a-touch-tank", P)

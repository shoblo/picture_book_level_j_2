"""Is That a Fish? — new pictures for Picture books 10th part 2 (a photo book: every picture is a new drawing).
From the shared library: sea, seabed, fish, littlefish, puffer, clam, urchin, person, think.
New: a leafy sea dragon, a seahorse, a whale shark with its mouth open, a moray eel in its rock, a manta ray,
a stingray (and one hiding under the sand), a mudskipper, a climbing perch, a clownfish, a lionfish, a
trumpetfish, seaweed, a mud flat with a low tide line. Two new roster kids, Ari and Tom, picture fish.
Moving parts: eyes blink, fins and tails wag, rays flap, seaweed drifts, bubbles twinkle. The sun never moves."""
from b10lib import *

ROSTER.update({
    "ari": (KD.P(style="short", hair="#3b2414", shirt="#ef4b3c"), SKINS["light"], dict(shirt="#ef4b3c", pants="#2f6fd0", shoes="#ffd23f")),
    "tom": (KD.P(style="messy", hair="#e0b040", shirt="#3fbf7f"), SKINS["tan"], dict(shirt="#3fbf7f", pants="#3d4b5c", shoes="#ef4b3c")),
})


def eye(x, y, r=8):
    return part("blink", f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" {O4}/><circle cx="{x + r * .2:.1f}" cy="{y}" r="{r * .5:.1f}" fill="{K}"/>')


def weed(x, y, h=200, c="#3fae49", s=1):
    """a waving strand of seaweed, bottom at x, y"""
    d = f'M{x} {y} Q{x - 30 * s} {y - h * .3} {x} {y - h * .55} Q{x + 30 * s} {y - h * .8} {x} {y - h}'
    return part("drift", f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{18 * s:.0f}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{10 * s:.0f}" stroke-linecap="round"/>')


def bubbles(pts):
    return part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e8f6ff" fill-opacity=".7" stroke="#fff" stroke-width="3"/>' for x, y, r in pts))


def seahorse(x, y, s=1, c="#e8a04a", flip=False):
    """a seahorse facing right, tail curled at the bottom; (x, y) = middle of its body"""
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">'
            f'<path d="M-10 -120 Q40 -130 40 -80 Q60 -40 40 10 Q20 60 -10 80 Q-40 100 -20 130 Q0 150 20 130 Q30 116 14 110" fill="none" stroke="{K}" stroke-width="46" stroke-linecap="round"/>'
            f'<path d="M-10 -120 Q40 -130 40 -80 Q60 -40 40 10 Q20 60 -10 80 Q-40 100 -20 130 Q0 150 20 130 Q30 116 14 110" fill="none" stroke="{c}" stroke-width="34" stroke-linecap="round"/>'
            + "".join(f'<path d="M{20 + 14 * math.sin(k)} {-100 + 28 * k} h24" stroke="#b8702a" stroke-width="4"/>' for k in range(6))
            + part("wag", f'<path d="M30 -64 Q-8 -84 -6 -34 Q-2 -12 30 -22 Z" fill="#ffd9a0" {O4}/>', "100% 50%")
            + f'<path d="M-20 -140 Q10 -170 30 -140 L80 -136 Q96 -130 80 -122 L30 -118 Q0 -104 -20 -120 Z" fill="{c}" {O4}/>'
            + f'<path d="M-10 -160 l-10 -20 l16 8 l6 -20 l8 22" fill="{c}" {O4}/>' + eye(10, -138, 9) + '</g>')


def seadragon(x, y, s=1):
    """a leafy sea dragon: a seahorse-like body covered with leafy flaps"""
    leaves = "".join(f'<ellipse cx="{lx}" cy="{ly}" rx="28" ry="12" fill="#b8c94a" {O4} transform="rotate({r} {lx} {ly})"/>'
                     for lx, ly, r in ((-60, -60, -30), (60, -40, 30), (-70, 20, 20), (70, 40, -20), (-40, 90, 40), (50, 110, -40), (-20, -110, -60), (90, -10, 10)))
    return f'<g transform="translate({x} {y}) scale({s})">' + part("drift", leaves) + seahorse(0, 0, .9, "#e8c04a") + '</g>'


def whaleshark(x, y, s=1):
    """a whale shark facing right with its huge mouth wide open, spotted back"""
    spots = "".join(f'<circle cx="{sx}" cy="{sy}" r="6" fill="#fff"/>' for sx in range(-180, 150, 40) for sy in (-60, -30) if (sx + sy) % 80)
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("wag", f'<path d="M-200 0 L-290 -90 L-270 0 L-290 90 Z" fill="#5a6f8a" {O}/>', "100% 50%")
            + f'<path d="M-210 0 Q-150 -100 60 -90 Q190 -84 230 -30 L150 0 L230 40 Q190 80 60 80 Q-150 90 -210 0 Z" fill="#5a6f8a" {O}/>'
            + f'<path d="M-120 -90 L-80 -150 L-40 -92 Z" fill="#5a6f8a" {O4}/><path d="M-20 60 L10 120 L40 64 Z" fill="#5a6f8a" {O4}/>'
            + f'<path d="M150 0 L230 -30 Q240 0 230 40 Z" fill="#7a2030" {O4}/>' + spots
            + f'<path d="M-160 20 Q0 60 150 30" fill="none" stroke="#dfe7f2" stroke-width="20" opacity=".7"/>' + eye(150, -50, 9) + '</g>')


def eel(x, y, s=1, c="#6a8a3a"):
    """a moray eel poking out of a hole in a rock to the left; mouth open, facing right"""
    spots = "".join(f'<circle cx="{sx}" cy="{sy}" r="4" fill="#ffffff" opacity=".7"/>' for sx, sy in ((-40, -6), (0, 10), (40, -4), (80, 8), (120, -2), (-80, 4)))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-260 80 Q-280 -60 -170 -90 Q-60 -110 -40 0 Q-30 100 -150 110 Z" fill="#8a7a6a" {O}/>'
            f'<ellipse cx="-120" cy="10" rx="56" ry="46" fill="#3a2f2a" {O4}/>'
            f'<path d="M-130 30 Q-40 -30 60 10 Q120 30 150 0" fill="none" stroke="{K}" stroke-width="64" stroke-linecap="round"/>'
            f'<path d="M-130 30 Q-40 -30 60 10 Q120 30 150 0" fill="none" stroke="{c}" stroke-width="52" stroke-linecap="round"/>' + spots
            + f'<path d="M150 -14 L210 -30 L200 0 Z" fill="{c}" {O4}/><path d="M150 14 L206 30 L200 4 Z" fill="#ffd9a0" {O4}/>'
            + "".join(f'<path d="M{tx} -18 l4 8 l4 -8" fill="#fff" stroke="{K}" stroke-width="2"/>' for tx in (164, 176, 188)) + eye(138, -20, 9)
            + f'<path d="M100 -16 q10 8 0 16" fill="none" stroke="{K}" stroke-width="4"/></g>')


def ray(x, y, s=1, c="#8a7f9a", rot=0, belly="#e8e0f0", flap=True):
    """a manta / sting ray seen from above, wings spread, tail behind; head towards the top"""
    wings = f'<path d="M0 -90 Q60 -80 180 -10 Q120 10 40 40 Q20 80 0 80 Q-20 80 -40 40 Q-120 10 -180 -10 Q-60 -80 0 -90 Z" fill="{c}" {O}/>'
    body = (f'<path d="M0 80 Q6 160 0 240" fill="none" stroke="{K}" stroke-width="10" stroke-linecap="round"/><path d="M0 80 Q6 160 0 240" fill="none" stroke="{c}" stroke-width="5"/>'
            + (part("wag", wings, "50% 50%") if flap else wings) + eye(-22, -60, 7) + eye(22, -60, 7))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{body}</g>'


def stingray(x, y, s=1, buried=False):
    """a stingray from above with a spine on its tail; buried=True only its eyes and an outline show in the sand"""
    if buried:
        return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-160 0 Q0 -70 160 0 Q0 50 -160 0 Z" fill="#e8cf8a" stroke="#c9a86a" stroke-width="4"/>'
                + eye(-20, -16, 8) + eye(20, -16, 8) + f'<path d="M150 0 Q220 10 260 -10" fill="none" stroke="#c9a86a" stroke-width="6"/></g>')
    return ray(x, y, s, "#7a8f9a", 0, flap=True) + f'<path d="M{x - 6 * s} {y + 170 * s} l{-16 * s} {-20 * s} M{x + 6 * s} {y + 150 * s} l{16 * s} {-20 * s}" stroke="{K}" stroke-width="5"/>'


def mudskipper(x, y, s=1, flip=False):
    """a mudskipper propped on its front fins, big eyes on top, facing right"""
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">' + part("wag", f'<path d="M-120 -20 L-180 -50 L-170 0 Z" fill="#9a7a4a" {O4}/>', "100% 50%")
            + f'<path d="M-130 -20 Q-60 -60 60 -60 Q120 -60 130 -30 Q120 0 60 0 H-110 Z" fill="#a8885a" {O}/>'
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="4" fill="#6ec3ff"/>' for cx, cy in ((-40, -30), (0, -40), (40, -26), (-10, -18)))
            + f'<path d="M-20 -60 Q0 -110 30 -60 Z" fill="#8a6a3a" {O4}/><path d="M40 -10 L20 20 L70 20 Z" fill="#8a6a3a" {O4}/>'
            + f'<circle cx="96" cy="-66" r="16" fill="#a8885a" {O4}/>' + eye(98, -68, 9) + '</g>')


def perch(x, y, s=1, flip=False):
    """a climbing perch walking on land on its fins, facing right"""
    f = -1 if flip else 1
    scales = "".join(f'<path d="M{sx} -60 q10 14 0 28 M{sx} -26 q10 14 0 24" fill="none" stroke="#5a7a5a" stroke-width="3"/>' for sx in range(-80, 100, 24))
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">' + part("wag", f'<path d="M-130 -40 L-200 -90 L-190 -40 L-200 10 Z" fill="#7a9a7a" {O}/>', "100% 50%")
            + f'<path d="M-140 -40 Q-60 -110 80 -80 Q150 -60 160 -36 Q150 -10 80 0 Q-60 20 -140 -40 Z" fill="#8aa88a" {O}/>' + scales
            + f'<path d="M-60 -96 Q20 -130 80 -84" fill="none" stroke="#5a7a5a" stroke-width="8"/>'
            + f'<path d="M30 -10 L10 30 L60 30 Z M-40 -6 L-60 30 L-10 30 Z" fill="#7a9a7a" {O4}/>' + eye(120, -50, 10) + '</g>')


def clownfish(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><path d="M-70 0 L-110 -30 L-110 30 Z" fill="#ff7a1a" {O4}/>'
            f'<ellipse cx="0" cy="0" rx="80" ry="44" fill="#ff7a1a" {O}/>'
            + "".join(f'<path d="M{bx} -42 Q{bx + 14} 0 {bx} 42" fill="none" stroke="#fff" stroke-width="14"/>' for bx in (-40, 10, 50))
            + eye(50, -10, 8) + '</g>')


def lionfish(x, y, s=1):
    spines = "".join(f'<path d="M{20 * k - 60} -30 L{30 * k - 90} -120" stroke="#c0401e" stroke-width="6" stroke-linecap="round"/>' for k in range(7))
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("drift", spines) + f'<path d="M-90 0 L-140 -30 L-140 30 Z" fill="#e8a080" {O4}/>'
            f'<ellipse cx="0" cy="0" rx="100" ry="46" fill="#f2c4a8" {O}/>'
            + "".join(f'<path d="M{bx} -44 Q{bx + 10} 0 {bx} 44" fill="none" stroke="#c0401e" stroke-width="8"/>' for bx in range(-70, 80, 26))
            + f'<path d="M-20 30 L-80 110 M0 36 L-30 120 M20 34 L30 120" stroke="#e8a080" stroke-width="8" stroke-linecap="round"/>' + eye(64, -10, 8) + '</g>')


def trumpetfish(x, y, s=1, c="#ffd23f"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-160 0 L-200 -20 L-200 20 Z" fill="{c}" {O4}/>'
            f'<path d="M-170 0 Q-160 -22 0 -20 L160 -8 L200 -6 V6 L160 8 L0 20 Q-160 22 -170 0 Z" fill="{c}" {O}/>' + eye(110, -6, 6) + '</g>')


def seafloor(y=500):
    return sea() + seabed(y) + weed(60, y + 20, 160) + weed(560, y + 20, 200, "#2f8f3a")


def mudflat():
    return (f'<rect width="600" height="600" fill="#ffe8b8"/>' + sun(520, 80, 40) + f'<rect y="300" width="600" height="60" fill="#7ccbd8" {O}/>'
            + f'<path d="M0 350 Q300 330 600 350 V600 H0 Z" fill="#8a6a4a" {O}/>' + "".join(f'<ellipse cx="{px}" cy="{py}" rx="40" ry="10" fill="#7ccbd8" opacity=".8"/>' for px, py in ((100, 450), (420, 520), (500, 420))))


P = {}

# cover: a leafy sea dragon among the weeds
P["cover"] = svg("#5ab8f0", seafloor(520) + seadragon(300, 300, 1.4) + bubbles([(470, 120, 12), (490, 80, 8), (110, 200, 10)]))

# p3 What Are Fish? What does a fish look like? You might be surprised.
P["p3"] = svg("#5ab8f0", seafloor(520) + fish(150, 140, .8) + puffer(450, 130, .9) + clownfish(140, 330, .8) + ray(450, 340, .55, rot=-20)
    + trumpetfish(300, 230, .7) + seahorse(300, 420, .6) + littlefish(470, 480, 1.4, "#ff5fa2") + clam(120, 540, .7))

# p4 Fish can be very big or very small. This shark is the largest fish in the world ... backbone, gills, fins.
P["p4"] = svg("#5ab8f0", sea() + whaleshark(280, 260, 1) + littlefish(130, 460, 1.4) + littlefish(260, 490, 1.2, "#ff7a1a") + littlefish(420, 450, 1.3, "#ffd23f")
    + littlefish(520, 500, 1, "#8fd3ff") + bubbles([(530, 160, 10), (550, 120, 7)]))

# p5 A Horse or a Fish? ... called a seahorse. The fin on its back beats very fast. This is how the seahorse moves around.
P["p5"] = svg("#5ab8f0", seafloor(520) + seahorse(300, 320, 1.45) + lines(200, 250, 3, 180, 30) + bubbles([(420, 140, 10), (440, 100, 7), (180, 120, 9)]))

# p6 A seahorse uses its tail to grab onto plants ... hide where no hungry fish can find it.
P["p6"] = svg("#5ab8f0", seafloor(520) + weed(250, 540, 420, "#3fae49", 1.4) + weed(320, 540, 380, "#2f8f3a", 1.3) + seahorse(290, 330, 1, "#c9b84a")
    + fish(470, 230, .7, "#9aa3ad", "#cfd8e6", flip=True) + think(470, 80, 90, 60, f'<text x="470" y="92" text-anchor="middle" {FONT} font-size="34" fill="{K}">?</text>', (450, 190)))

# p7 A Snake or a Fish? An eel looks a lot like a snake ... swims forward and backward ... pumps water over its gills.
P["p7"] = svg("#5ab8f0", seafloor(520) + eel(320, 320, 1.1) + bubbles([(500, 220, 10), (520, 180, 7), (540, 150, 5)]))

# p8 Rays. This large, flat fish is called a ray. It has wing-like fins that help it glide through the water.
P["p8"] = svg("#5ab8f0", seafloor(540) + ray(300, 240, 1.3, "#4a5a7a", -10, "#dfe7f2") + littlefish(120, 460, 1.2) + littlefish(480, 470, 1, "#ff7a1a"))

# p9 Some rays have spines on their tails to sting prey. Rays can hide on the bottom of the sea.
P["p9"] = svg("#5ab8f0", sea() + seabed(380) + f'<rect y="430" width="600" height="180" fill="#f2d79a"/>' + stingray(300, 150, .8)
    + stingray(300, 500, 1, buried=True) + weed(60, 560, 140) + littlefish(520, 300, 1.2))

# p10 Fish Out of Water. This fish lives on mud flats ... when the tide goes out it stays on land ... breathes through its skin.
P["p10"] = svg("#ffe8b8", mudflat() + mudskipper(270, 470, 1.3) + mudskipper(500, 560, .6, flip=True))

# p11 This fish sometimes comes onto the land to look for fresh water ... props its body up on its fins ... like it can walk.
P["p11"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(510, 80, 40) + f'<rect y="380" width="600" height="230" fill="#8bd46a" {O}/>'
    + f'<ellipse cx="480" cy="460" rx="110" ry="34" fill="#5aa9e6" {O}/>' + perch(220, 520, 1) + lines(30, 470, 3, 180, 30)
    + "".join(f'<path d="M{gx} 380 l6 -26 l6 26" fill="#5bbf4a" {O4}/>' for gx in (60, 300, 420, 560)))

# p12 Is That a Fish? Fish can be many colors, sizes, and shapes. They can move in different ways.
P["p12"] = svg("#5ab8f0", seafloor(530) + trumpetfish(300, 100, .9) + lionfish(160, 270, .8) + puffer(450, 270, 1) + fish(300, 430, .7, "#7c4dff", "#ff5fa2")
    + clownfish(480, 440, .6, flip=True) + urchin(140, 540, .6))

# p13 What will you see the next time you close your eyes and picture a fish?
P["p13"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/><rect y="420" width="600" height="190" fill="#5ab8f0" {O}/>'
    + person("ari", 170, 600, .42, "sleepy") + person("tom", 430, 600, .45, "sleepy")
    + think(150, 110, 220, 150, lionfish(150, 115, .5), (170, 250)) + think(450, 110, 220, 150, trumpetfish(450, 112, .5), (430, 240)))

save("is-that-a-fish", P)

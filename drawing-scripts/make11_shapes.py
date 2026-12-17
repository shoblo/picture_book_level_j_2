"""Let's Make Shapes! — new pictures for Picture books 11th part 1 (our own drawings, not the book's).
Every page is a sheet of drawing paper on a blue table with crayons beside it.  The plain shape is drawn with a
dashed outline on the left and the thing made from it on the right, in bright flat colours with thick outlines.
New: lines with dots at the ends, a line bending into a loop, a face, a mouse, a half-circle caterpillar, a
half-circle fish, a pumpkin with triangle eyes, a triangle pine tree, a truck made of squares, a square dog,
a rectangle bus, a house, a shape train, crayons.
From the shared library: svg, part, wheel4.
Moving parts: eyes blink, the dog's and fish's tails wag, the caterpillar bobs, truck, bus and train wheels spin."""
from b11lib import *

PAPER = "#fffdf6"


def desk(paper=True):
    cray = "".join(f'<g transform="translate({cx} 560) rotate({r})"><rect x="-60" y="-9" width="120" height="18" rx="4" fill="{c}" {O4}/><path d="M60 -9 L84 0 L60 9 Z" fill="{c}" {O4}/></g>'
                   for cx, r, c in ((110, -8, "#ef4b3c"), (300, 4, "#2f9be1"), (490, -4, "#3fbf7f")))
    sheet = f'<rect x="34" y="34" width="532" height="480" rx="10" fill="{PAPER}" {O}/>' if paper else ""
    return f'<rect width="600" height="600" fill="#7cc7ff"/>{sheet}{cray}'


def dashed(d, c="#2b2118"):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="8" stroke-dasharray="22 14" stroke-linecap="round"/>'


def dashcircle(x, y, r, c="#2b2118"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="8" stroke-dasharray="22 14"/>'


def dot(x, y, c="#ef4b3c"):
    return f'<circle cx="{x}" cy="{y}" r="11" fill="{c}" {O4}/>'


def face(x, y, r, c="#ffd23f"):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {O}/>'
            + part("blink", f'<circle cx="{x - r * .38:.0f}" cy="{y - r * .22:.0f}" r="{r * .12:.0f}" fill="{K}"/><circle cx="{x + r * .38:.0f}" cy="{y - r * .22:.0f}" r="{r * .12:.0f}" fill="{K}"/>')
            + f'<circle cx="{x}" cy="{y + r * .12:.0f}" r="{r * .09:.0f}" fill="#ef7b5c" {O4}/>'
            + f'<path d="M{x - r * .45:.0f} {y + r * .35:.0f} Q{x} {y + r * .75:.0f} {x + r * .45:.0f} {y + r * .35:.0f}" fill="none" stroke="{K}" stroke-width="7" stroke-linecap="round"/>')


def mouse(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><circle cx="-80" cy="-90" r="50" fill="#c9ced6" {O}/><circle cx="80" cy="-90" r="50" fill="#c9ced6" {O}/>'
            f'<circle cx="-80" cy="-90" r="28" fill="#ffb3c7"/><circle cx="80" cy="-90" r="28" fill="#ffb3c7"/>'
            f'<circle cx="0" cy="0" r="100" fill="#c9ced6" {O}/>'
            + part("blink", f'<circle cx="-36" cy="-20" r="13" fill="{K}"/><circle cx="36" cy="-20" r="13" fill="{K}"/>')
            + f'<circle cx="0" cy="22" r="16" fill="#ff7fa0" {O4}/>'
            + "".join(f'<path d="M{sx * 24} {30 + dy} L{sx * 120} {16 + dy * 2.4}" stroke="{K}" stroke-width="4"/>' for sx in (-1, 1) for dy in (-8, 4, 16))
            + '</g>')


def halfcircle(x, y, r, c, outline=True):
    return f'<path d="M{x - r} {y} A{r} {r} 0 0 1 {x + r} {y} Z" fill="{c}" {O if outline else ""}/>'


def caterpillar(x, y, s=1):
    humps = "".join(halfcircle(-150 + 100 * k, 0, 50, ("#3fbf7f", "#8bd34a")[k % 2]) for k in range(4))
    head = (f'<circle cx="250" cy="-30" r="44" fill="#ffd23f" {O}/><circle cx="264" cy="-40" r="8" fill="{K}"/>'
            f'<path d="M244 -6 q14 10 28 0" fill="none" stroke="{K}" stroke-width="5"/><path d="M236 -70 l-10 -30 M262 -72 l8 -30" stroke="{K}" stroke-width="5"/>'
            f'<circle cx="226" cy="-100" r="8" fill="#ef4b3c" {O4}/><circle cx="270" cy="-102" r="8" fill="#ef4b3c" {O4}/>')
    return part("bob", f'<g transform="translate({x} {y}) scale({s})">{humps}{head}</g>')


def fish(x, y, s=1):
    tail = part("wag", f'<path d="M-130 -40 L-210 -100 L-200 -40 L-210 20 Z" fill="#ff8a1f" {O}/>', "100% 50%")
    return (f'<g transform="translate({x} {y}) scale({s})">{tail}{halfcircle(0, 0, 130, "#2f9be1")}'
            f'<path d="M-20 -126 L20 -190 L50 -120 Z" fill="#ff8a1f" {O4}/><path d="M10 0 L-30 60 L50 0 Z" fill="#ff8a1f" {O4}/>'
            + part("blink", f'<circle cx="70" cy="-50" r="16" fill="#fff" {O4}/><circle cx="74" cy="-50" r="8" fill="{K}"/>') + '</g>')


def tri(x, y, w, h, c, outline=True):
    return f'<path d="M{x - w / 2} {y} L{x} {y - h} L{x + w / 2} {y} Z" fill="{c}" {O if outline else ""} stroke-linejoin="round"/>'


def pumpkin(x, y, s=1):
    lobes = "".join(f'<ellipse cx="{lx}" cy="0" rx="{rx}" ry="110" fill="#ff8a1f" {O}/>' for lx, rx in ((-70, 80), (70, 80), (0, 90)))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-14" y="-140" width="28" height="44" rx="6" fill="#3f8f3a" {O}/>{lobes}'
            + tri(-44, -20, 50, 50, K, False) + tri(44, -20, 50, 50, K, False) + tri(0, 24, 34, 34, K, False)
            + f'<path d="M-70 46 L-50 70 L-30 46 L-10 70 L10 46 L30 70 L50 46 L70 70" fill="none" stroke="{K}" stroke-width="10" stroke-linejoin="round"/></g>')


def pinetree(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-22" y="-60" width="44" height="60" fill="#a0683a" {O}/>'
            + tri(0, -50, 230, 150, "#3fae49") + tri(0, -130, 180, 130, "#4fbf5a") + tri(0, -210, 130, 110, "#5fcf6a") + '</g>')


def truck(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-150" y="-200" width="170" height="170" fill="#ffd23f" {O}/>'
            f'<rect x="20" y="-120" width="100" height="90" fill="#ef4b3c" {O}/><rect x="40" y="-104" width="50" height="40" fill="#bfe9ff" {O4}/>'
            + wheel4(-90, -20, 30) + wheel4(70, -20, 30) + '</g>')


def squaredog(x, y, s=1):
    tail = part("wag", f'<path d="M-100 -150 Q-160 -170 -170 -230" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M-100 -150 Q-160 -170 -170 -230" fill="none" stroke="#c98a4b" stroke-width="12" stroke-linecap="round"/>', "100% 100%")
    legs = "".join(f'<rect x="{lx}" y="-60" width="30" height="60" rx="6" fill="#c98a4b" {O4}/>' for lx in (-90, -40, 20, 70))
    return (f'<g transform="translate({x} {y}) scale({s})">{tail}{legs}<rect x="-100" y="-200" width="200" height="150" fill="#f2c46a" {O}/>'
            f'<rect x="40" y="-300" width="120" height="110" rx="10" fill="#f2c46a" {O}/><ellipse cx="54" cy="-240" rx="26" ry="50" fill="#8a5a33" {O4}/>'
            + part("blink", f'<circle cx="110" cy="-262" r="10" fill="{K}"/>') + f'<circle cx="156" cy="-226" r="12" fill="{K}"/>'
            f'<path d="M116 -214 q18 12 34 0" fill="none" stroke="{K}" stroke-width="5"/></g>')


def bus(x, y, s=1):
    wins = "".join(f'<rect x="{wx}" y="-190" width="56" height="50" fill="#bfe9ff" {O4}/>' for wx in (-150, -80, -10, 60))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-180" y="-220" width="360" height="180" rx="10" fill="#ffd23f" {O}/>{wins}'
            f'<rect x="130" y="-190" width="36" height="140" fill="#ff8a1f" {O4}/><path d="M-180 -110 H130" stroke="#ef4b3c" stroke-width="10"/>'
            + wheel4(-110, -40, 34) + wheel4(110, -40, 34) + '</g>')


def house(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + tri(0, -180, 300, 120, "#ef6f6c")
            + f'<rect x="-130" y="-180" width="260" height="180" fill="#7cc7ff" {O}/><rect x="-100" y="-120" width="60" height="120" fill="#ffd23f" {O4}/>'
            f'<rect x="-10" y="-150" width="50" height="60" fill="#fff" {O4}/><rect x="60" y="-150" width="50" height="60" fill="#fff" {O4}/>'
            f'<path d="M15 -150 V-90 M-10 -120 H40 M85 -150 V-90 M60 -120 H110" stroke="{K}" stroke-width="4"/></g>')


def train(x, y, s=1):
    car = lambda cx, c: (f'<rect x="{cx - 80}" y="-170" width="160" height="120" fill="{c}" {O}/><rect x="{cx - 50}" y="-150" width="44" height="44" fill="#fff" {O4}/>'
                         f'<rect x="{cx + 6}" y="-150" width="44" height="44" fill="#fff" {O4}/>' + wheel4(cx - 44, -40, 24) + wheel4(cx + 44, -40, 24))
    engine = (f'<rect x="120" y="-230" width="150" height="180" fill="#ef4b3c" {O}/><rect x="150" y="-210" width="60" height="60" fill="#bfe9ff" {O4}/>'
              f'<rect x="220" y="-280" width="34" height="50" fill="#3d4b5c" {O4}/>' + tri(300, -50, 60, 60, "#ffd23f") + wheel4(160, -40, 30) + wheel4(240, -40, 30)
              + f'<path d="M150 -230 V-300" stroke="{K}" stroke-width="6"/>' + tri(176, -260, 50, 40, "#3fbf7f"))
    return f'<g transform="translate({x} {y}) scale({s})">{car(-220, "#7c4dff")}{car(-40, "#2f9be1")}<path d="M-300 -60 H120" stroke="{K}" stroke-width="8"/>{engine}</g>'


P = {}
# cover: the shapes and a square dog made from them
P["cover"] = svg("#7cc7ff", desk() + f'<circle cx="140" cy="160" r="80" fill="#7cc7ff" {O}/>' + tri(470, 200, 150, 130, "#ff5fa2")
                 + f'<rect x="56" y="300" width="100" height="100" fill="#ffd23f" {O}/>' + squaredog(330, 490, .85))

# p3 A line connects two points. A line is longer than it is wide. Lines can be short, and lines can be long. Lines can be straight, and lines can be curved.
P["p3"] = svg("#7cc7ff", desk() + f'<path d="M100 110 H500" stroke="#ef4b3c" stroke-width="10" stroke-linecap="round"/>' + dot(100, 110) + dot(500, 110)
              + f'<path d="M100 250 H170 M260 250 H500" stroke="#2f9be1" stroke-width="10" stroke-linecap="round"/>'
              + f'<path d="M90 420 H260" stroke="#3fbf7f" stroke-width="10" stroke-linecap="round"/><path d="M330 440 Q420 330 510 440" fill="none" stroke="#7c4dff" stroke-width="10" stroke-linecap="round"/>')

# p4 You can bend lines to make a shape. You can join straight lines ... You can join curved lines together to make a shape.
P["p4"] = svg("#7cc7ff", desk() + f'<path d="M80 200 Q160 60 250 150 Q320 230 230 260 Q150 280 170 200 Q190 140 270 170 H520" fill="none" stroke="#7c4dff" stroke-width="10" stroke-linecap="round"/>'
              + f'<path d="M90 470 L170 330 L250 470 Z" fill="none" stroke="#ef4b3c" stroke-width="10" stroke-linejoin="round"/>'
              + f'<path d="M340 400 Q340 320 420 320 Q500 320 500 400 Q500 480 420 480 Q340 480 340 400" fill="none" stroke="#2f9be1" stroke-width="10"/>')

# p5 There are many kinds of shapes. Circles, squares, rectangles, and triangles are geometric shapes ...
P["p5"] = svg("#7cc7ff", desk() + f'<circle cx="160" cy="160" r="80" fill="#ffd23f" {O}/><rect x="340" y="90" width="150" height="150" fill="#3fbf7f" {O}/>'
              + f'<rect x="80" y="320" width="230" height="140" fill="#2f9be1" {O}/>' + tri(440, 460, 190, 170, "#ff8a1f"))

# p6 When a line goes all the way around, it makes a circle. You can use a circle, three small circles, and a curved line to make a face.
P["p6"] = svg("#7cc7ff", desk() + dashcircle(160, 280, 100) + face(440, 270, 110))

# p7 On another piece of paper, draw a circle. Then make it a mouse with eyes, ears, and whiskers. Use lines and more circles.
P["p7"] = svg("#7cc7ff", desk() + dashcircle(150, 300, 90) + mouse(420, 320, .82))

# p8 If we cut a circle in half, we get two half-circles. You can use four half-circles to draw a caterpillar.
P["p8"] = svg("#7cc7ff", desk() + halfcircle(160, 200, 100, "#c9ced6") + f'<path d="M60 230 A100 100 0 0 0 260 230 Z" fill="#c9ced6" {O}/>'
              + caterpillar(300, 460, .8))

# p9 On another piece of paper, draw a half-circle. Then make it into a fish with eyes, a tail, and fins.
P["p9"] = svg("#7cc7ff", desk() + dashed("M50 360 A90 90 0 0 1 230 360 Z") + fish(440, 380, .85))

# p10 When a line turns a corner three times, it makes a triangle ... You can use triangles to make a face on a pumpkin.
P["p10"] = svg("#7cc7ff", desk() + tri(160, 400, 200, 220, "#ff8fb1") + pumpkin(420, 330, .82))

# p11 On another piece of paper, draw a triangle. Then make it into a tree with leaves and a trunk.
P["p11"] = svg("#7cc7ff", desk() + dashed("M60 430 L170 190 L280 430 Z", "#3f8f3a") + pinetree(430, 460, .95))

# p12 When a line turns a corner four times, it makes a square ... You can use squares and half-circles to make a truck.
P["p12"] = svg("#7cc7ff", desk() + f'<rect x="70" y="160" width="200" height="200" fill="none" stroke="{K}" stroke-width="10"/>' + truck(440, 400, .9))

# p13 On another piece of paper, draw a square. Then make it into a dog by adding ears, a tail, and legs.
P["p13"] = svg("#7cc7ff", desk() + dashed("M70 200 H230 V360 H70 Z", "#8a5a33") + squaredog(400, 440, .85))

# p14 A rectangle has four sides, just like a square ... You can use rectangles, circles, squares and lines to draw a bus.
P["p14"] = svg("#7cc7ff", desk() + f'<rect x="80" y="100" width="300" height="130" fill="none" stroke="{K}" stroke-width="10"/>' + bus(330, 470, .85))

# p15 On another piece of paper, draw a rectangle. Then make it a house with a roof, two windows, and a door.
P["p15"] = svg("#7cc7ff", desk() + dashed("M60 260 H270 V380 H60 Z", "#2f6fd0") + house(430, 440, .78))

# p16 Now, on another piece of paper, make a picture using all of the shapes: circles, squares, triangles, and rectangles.
P["p16"] = svg("#7cc7ff", desk() + f'<circle cx="110" cy="110" r="44" fill="#ffd23f" {O}/>' + train(300, 420, .75))

save("lets-make-shapes", P)

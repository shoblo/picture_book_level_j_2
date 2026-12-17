"""The Food Chain — new pictures for Picture books 7th.
A leafy green plant with the sun, a rain cloud, air swirls and soil; plant eaters (a rabbit, a deer with its
head down, a grasshopper); meat eaters (a hawk, a lion, a frog catching a fly); a meadow where the food
chain starts; grasshopper -> frog -> fish -> bear in a pond and river; and a five-step chain of numbered
circles.  Borrowed: grasshopper (make7_howmove.py), frog (make_upanddown.py), hawk (make6_cityanimals.py);
rabbit, deer, fish, sitter and bigcat come from the shared libs.
Moving parts: eyes blink, the plant sways (tilt), rain and air drift, the sun spins its rays, ripples drift."""
from b7lib import *

grasshopper = borrow7("make7_howmove.py", ["grasshopper"])["grasshopper"]
frog = borrow7("make_upanddown.py", ["frog"])["frog"]
hawk = borrow7("make6_cityanimals.py", ["hawk"])["hawk"]

def greenplant(x, y, s=1):
    leaves = "".join(f'<path d="M0 {-dy} Q{d * 70} {-dy - 60} {d * 120} {-dy - 20} Q{d * 60} {-dy + 10} 0 {-dy} Z" fill="#3fae49" {O4}/>' for dy, d in ((60, -1), (100, 1), (150, -1), (190, 1)))
    return part("tilt", f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-240" stroke="{K}" stroke-width="16"/><path d="M0 0 V-240" stroke="#5bbf4a" stroke-width="9"/>{leaves}'
                f'<path d="M0 -240 Q-30 -290 0 -300 Q30 -290 0 -240 Z" fill="#5bbf4a" {O4}/></g>', f"{x}px {y}px")

def soil(y=480):
    return f'<rect y="{y}" width="600" height="{600 - y}" fill="#8a5a33"/><path d="M0 {y} H600" stroke="{K}" stroke-width="6"/>' + "".join(f'<circle cx="{x}" cy="{y + 40 + (x % 3) * 20}" r="6" fill="#6b4226"/>' for x in range(30, 600, 70))

def raincloud(x, y, s=1):
    return cloud(x, y, s) + part("drift", "".join(f'<path d="M{x + dx * s:.0f} {y + 50 * s:.0f} l-8 26" stroke="#2f9be1" stroke-width="6" stroke-linecap="round"/>' for dx in (-50, -15, 20, 55)))

def air(x, y):
    return part("drift", f'<path d="M{x} {y} q40 -20 80 0 t80 0 q20 0 20 -18 q0 -16 -16 -16 M{x + 20} {y + 40} q40 -20 80 0 t60 0" fill="none" stroke="#9fd4ff" stroke-width="6" stroke-linecap="round"/>')

def fly(x, y, s=1):
    return part("bob", f'<g transform="translate({x} {y}) scale({s})"><ellipse rx="12" ry="8" fill="#3d3d4a" {O4}/><ellipse cx="-4" cy="-12" rx="9" ry="6" fill="#dff3ff" stroke="{K}" stroke-width="2"/><ellipse cx="6" cy="-12" rx="9" ry="6" fill="#dff3ff" stroke="{K}" stroke-width="2"/></g>')

def pond(y=380, c="#5ab8e6"):
    return (f'<rect width="600" height="600" fill="#dff3ff"/><rect y="{y - 40}" width="600" height="40" fill="#8bd46a"/><rect y="{y}" width="600" height="{600 - y}" fill="{c}"/><path d="M0 {y} H600" stroke="{K}" stroke-width="6"/>'
            + part("drift", "".join(f'<path d="M{x} {y + 40 + k * 70} q20 -10 40 0" fill="none" stroke="#fff" stroke-width="5"/>' for k, x in enumerate((60, 420, 200)))))

def reeds(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<path d="M{dx} 0 Q{dx + 6} -80 {dx - 4} -150" fill="none" stroke="#3f8f3a" stroke-width="8"/><ellipse cx="{dx - 4}" cy="-150" rx="8" ry="22" fill="#8a5a33" {O4}/>' for dx in (-20, 0, 22)) + '</g>'

def circ(x, y, n, inner, c):
    return f'<circle cx="{x}" cy="{y}" r="74" fill="{c}" {O}/><g>{inner}</g><circle cx="{x - 54}" cy="{y - 54}" r="20" fill="#fff" {O4}/>' + text(x - 54, y - 45, str(n), 26, K)

def arrow(x0, y0, x1, y1):
    a = math.atan2(y1 - y0, x1 - x0)
    hx, hy = x1 - 18 * math.cos(a - .5), y1 - 18 * math.sin(a - .5)
    jx, jy = x1 - 18 * math.cos(a + .5), y1 - 18 * math.sin(a + .5)
    return f'<path d="M{x0} {y0} L{x1} {y1} M{hx:.0f} {hy:.0f} L{x1} {y1} L{jx:.0f} {jy:.0f}" fill="none" stroke="{K}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'

def chain(cells):
    """five numbered circles in a zigzag joined by arrows; cells: list of (inner, colour)"""
    pos = ((110, 160), (300, 140), (490, 170), (380, 420), (160, 430))
    g = ""
    for (a, b) in zip(pos, pos[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy)
        g += arrow(a[0] + dx / L * 84, a[1] + dy / L * 84, b[0] - dx / L * 84, b[1] - dy / L * 84)
    for k, ((x, y), (inner, c)) in enumerate(zip(pos, cells)):
        g += circ(x, y, k + 1, inner(x, y), c)
    return g

P = {}
FIVE = [(lambda x, y: greenplant(x, y + 60, .4), "#e8f8dc"), (lambda x, y: grasshopper(x, y + 20, .4), "#fff6c2"), (lambda x, y: frog(x, y + 10, .7), "#dff3ff"),
        (lambda x, y: fish(x, y, .45, "#ff8a1f", "#ffd23f"), "#cfeaff"), (lambda x, y: A.sitter(x, y + 56, .36, "bear"), "#ffe9c2")]

# cover: the five-part chain on a sunny background
P["cover"] = svg("#f2fbe8", f'<rect width="600" height="600" fill="#f2fbe8"/>' + sun(300, 300, 40, True) + chain(FIVE))

# p3 green plants make food from air, water and sunlight; most need soil too
P["p3"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + part("spin", sun(110, 100, 50, True), "110px 100px") + raincloud(450, 100, 1) + air(60, 260)
    + soil(480) + greenplant(300, 490, 1.3) + f'<path d="M300 490 l-30 50 M300 490 l30 40 M300 490 v60" stroke="#f2e2cc" stroke-width="6"/>')

# p4 plant eaters: a rabbit, a deer and a grasshopper eat plants
P["p4"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/><rect y="400" width="600" height="200" fill="#8bd46a"/><path d="M0 400 H600" stroke="{K}" stroke-width="6"/>'
    + "".join(f'<path d="M{x} 600 q-6 -40 0 -70 M{x + 10} 600 q8 -30 2 -60" fill="none" stroke="#3f8f3a" stroke-width="8"/>' for x in range(20, 600, 60))
    + deer(120, 470, .75, False, True) + A.rabbit(330, 560, .7) + greenplant(500, 580, .7) + grasshopper(520, 450, .45, True))

# p5 meat eaters: a hawk swoops, a lion stalks, a frog snaps up a fly
P["p5"] = svg("#ffe9c2", f'<rect width="600" height="600" fill="#ffe9c2"/><rect y="430" width="600" height="170" fill="#d9c27a"/><path d="M0 430 H600" stroke="{K}" stroke-width="6"/>'
    + part("flap", hawk(440, 140, .9, True, True), "50% 50%") + bigcat(220, 560, .8, "lion") + frog(480, 540, .6) + fly(400, 440, 1))

# p6 plant eaters and meat eaters are part of a food chain; most chains begin with plants
P["p6"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + sun(520, 80, 40, True) + f'<rect y="430" width="600" height="170" fill="#8bd46a"/><path d="M0 430 H600" stroke="{K}" stroke-width="6"/>'
    + greenplant(140, 590, .8) + arrow(190, 420, 230, 380) + grasshopper(290, 420, .5) + arrow(350, 380, 400, 420) + frog(480, 520, .6) + part("pulse", f'<circle cx="140" cy="460" r="130" fill="none" stroke="#ffd23f" stroke-width="8" stroke-dasharray="16 10"/>'))

# p7 a grasshopper eats a leaf; a frog eats the grasshopper (the frog eyes it from the lily pad)
P["p7"] = svg("#dff3ff", pond(400) + reeds(560, 400, 1) + greenplant(160, 400, 1.0) + grasshopper(250, 270, .55)
    + f'<ellipse cx="420" cy="430" rx="110" ry="28" fill="#3fae49" {O}/>' + frog(420, 440, .8) + text(330, 160, "!", 60, "#ef3b2c"))

# p8 a fish eats the frog: a big fish swims up below the frog's lily pad
P["p8"] = svg("#dff3ff", pond(300) + reeds(60, 300, 1.1) + f'<ellipse cx="360" cy="306" rx="110" ry="24" fill="#3fae49" {O}/>' + frog(360, 310, .7)
    + fish(300, 480, 1.2, "#9fb3c8", "#dfe8f0") + bubbles([(380, 420, 10), (400, 390, 7), (420, 360, 5)]))

# p9 a small bear catches the fish in the river and grows bigger
P["p9"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + "".join(pine(x, 330, .5, "#3f8f3a") for x in (60, 160, 460, 560))
    + f'<rect y="330" width="600" height="270" fill="#5ab8e6"/><path d="M0 330 H600" stroke="{K}" stroke-width="6"/>' + rock(120, 560, 1.4, "#9aa3ad")
    + A.sitter(330, 580, .7, "bear") + fish(330, 450, .5, "#ff8a1f", "#ffd23f") + part("drift", '<path d="M200 520 q30 -14 60 0 M420 520 q30 -14 60 0" fill="none" stroke="#fff" stroke-width="6"/>'))

# p10 this food chain has five parts: plant, grasshopper, ... what are the others?
P["p10"] = svg("#fff8e8", f'<rect width="600" height="600" fill="#fff8e8"/>' + chain(FIVE[:2] + [(lambda x, y: text(x, y + 30, "?", 90, "#7c4dff"), c) for _, c in FIVE[2:]]))

save("the-food-chain", P)

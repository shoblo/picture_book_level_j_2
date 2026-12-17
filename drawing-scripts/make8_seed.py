"""A Seed Grows — new pictures for Picture books 8th.
A cut-away garden: blue sky on top, brown soil below, so we can watch one bean-shaped seed
fall, get buried, drink the rain, push roots down and a stem up, grow leaves, flowers and new seeds.
Our own little watcher is Pip, a snail with a red striped shell and a yellow scarf.
Moving parts: Pip's eyes blink, raindrops and the falling seed drift, leaves sway (tilt),
the bee buzzes (bob), the question mark bobs."""
from b8lib import *

SOIL, SOIL2 = "#c98d55", "#a86e3c"

def garden(sky="#d8f0ff", gy=330, sun_at=None, clouds=()):
    pebbles = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .7:.0f}" fill="{SOIL2}"/>' for x, y, r in
                      ((60, 420, 9), (150, 520, 7), (250, 450, 5), (420, 540, 10), (530, 430, 7), (500, 580, 6), (90, 570, 8), (340, 590, 5)))
    g = f'<rect width="600" height="{gy}" fill="{sky}"/>'
    if sun_at:
        g += sun(sun_at[0], sun_at[1], 46)
    g += "".join(cloud(cx, cy, s) for cx, cy, s in clouds)
    g += (f'<rect y="{gy}" width="600" height="{600 - gy}" fill="{SOIL}"/>' + pebbles
          + "".join(f'<path d="M{x} {gy} q8 -26 16 0 q8 -34 16 0" fill="#5bbf4a" stroke="{K}" stroke-width="3"/>' for x in (20, 470, 555))
          + f'<path d="M0 {gy} H600" stroke="{K}" stroke-width="6"/>')
    return g

def seed(x, y, s=1, rot=-20, fat=False):
    rx, ry = (34, 22) if not fat else (40, 28)
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><ellipse rx="{rx}" ry="{ry}" fill="#f2d27a" {O4}/>'
            f'<path d="M{-rx + 8} 0 Q0 {-ry + 6} {rx - 8} 0" fill="none" stroke="#b8923a" stroke-width="4"/>'
            + (f'<ellipse cx="-12" cy="-8" rx="9" ry="5" fill="#fff" opacity=".7"/>' if fat else "") + '</g>')

def roots(x, y, depth=120, spread=60):
    return "".join(f'<path d="M{x} {y} Q{x + dx * .4:.0f} {y + depth * .5:.0f} {x + dx} {y + depth * f:.0f}" fill="none" stroke="#f4e6c8" stroke-width="{w}" stroke-linecap="round"/>'
                   for dx, f, w in ((-spread, .8, 6), (-spread * .3, 1, 7), (spread * .4, .95, 6), (spread, .7, 5), (0, 1.15, 5)))

def leaf(x, y, rot, s=1, c="#5bbf4a"):
    return f'<path transform="translate({x} {y}) rotate({rot}) scale({s})" d="M0 0 Q30 -34 74 -10 Q34 18 0 0 Z" fill="{c}" {O4}/><path transform="translate({x} {y}) rotate({rot}) scale({s})" d="M4 -1 Q36 -10 66 -10" fill="none" stroke="#3f9a3a" stroke-width="3"/>'

def plant(x, gy, h, leaves, s=1, flowers=0, sway=True):
    """a green stem h tall from the soil line gy, with pairs of leaves (and daisy-like flowers on top)"""
    g = f'<path d="M{x} {gy} Q{x - 10} {gy - h / 2} {x} {gy - h}" fill="none" stroke="{K}" stroke-width="16" stroke-linecap="round"/><path d="M{x} {gy} Q{x - 10} {gy - h / 2} {x} {gy - h}" fill="none" stroke="#5bbf4a" stroke-width="9" stroke-linecap="round"/>'
    for k in range(leaves):
        ly = gy - h * (.3 + .6 * k / max(1, leaves - 1)) if leaves > 1 else gy - h
        g += leaf(x - 4, ly, 200, s) if k % 2 == 0 else leaf(x + 4, ly, -20, s)
    for k in range(flowers):
        fx, fy = x + (-70, 70, 0)[k % 3], gy - h + (40, 60, -20)[k % 3]
        if k < 2:
            g += f'<path d="M{x} {fy + 40} Q{(x + fx) / 2} {fy + 30} {fx} {fy}" fill="none" stroke="#3f9a3a" stroke-width="7"/>'
        petals = "".join(f'<ellipse cx="{fx + 30 * math.cos(a * math.pi / 4):.0f}" cy="{fy + 30 * math.sin(a * math.pi / 4):.0f}" rx="18" ry="11" transform="rotate({a * 45} {fx + 30 * math.cos(a * math.pi / 4):.0f} {fy + 30 * math.sin(a * math.pi / 4):.0f})" fill="{("#ff8fb1", "#ffb627", "#b48cff")[k % 3]}" {O4}/>' for a in range(8))
        g += petals + f'<circle cx="{fx}" cy="{fy}" r="20" fill="#8a5626" {O4}/>' + "".join(f'<circle cx="{fx + dx}" cy="{fy + dy}" r="3" fill="#f2d27a"/>' for dx, dy in ((-7, -6), (6, -7), (0, 4), (-8, 6), (8, 5)))
    return part("tilt", g, f"{x / 6:.0f}% {gy / 6:.0f}%") if sway else g

def pip(x, y, s=1, flip=False, scarf="#ffd23f"):
    """Pip the snail, sitting on the ground line y, facing right"""
    f = -1 if flip else 1
    shell = "".join(f'<path d="M{-40 + k * 14} -70 A{42 - k * 9} {42 - k * 9} 0 0 1 {44 - k * 9} -40" fill="none" stroke="#fff" stroke-width="5" opacity=".8"/>' for k in range(3))
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">'
            f'<path d="M-70 0 Q-80 -24 -40 -26 H60 Q96 -30 100 -70 Q112 -40 100 -6 Q96 0 80 0 Z" fill="#b8e07a" {O}/>'
            f'<circle cx="-10" cy="-64" r="52" fill="#ef4b3c" {O}/>{shell}<circle cx="-10" cy="-64" r="12" fill="#c9302a" {O4}/>'
            f'<path d="M84 -44 L94 -100 M100 -44 L118 -96" stroke="{K}" stroke-width="5"/>'
            + part("blink", f'<circle cx="94" cy="-104" r="11" fill="#fff" {O4}/><circle cx="118" cy="-100" r="11" fill="#fff" {O4}/><circle cx="97" cy="-104" r="5" fill="{K}"/><circle cx="121" cy="-100" r="5" fill="{K}"/>', "50% 50%")
            + f'<path d="M92 -30 Q104 -22 112 -36" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M60 -50 Q84 -40 104 -54 L106 -40 Q84 -26 58 -36 Z" fill="{scarf}" {O4}/><path d="M66 -40 L56 -6 L72 -10 Z" fill="{scarf}" {O4}/></g>')

def drops(n=14, seed_=4, y0=20, y1=320):
    r = random.Random(seed_)
    return part("drift", "".join(f'<path d="M{x} {y} q-10 18 0 24 q10 -6 0 -24 Z" fill="#5aa9e6" stroke="{K}" stroke-width="3"/>'
                                 for x, y in ((r.randint(20, 580), r.randint(y0, y1)) for _ in range(n))))

def rainy_sky():
    return garden("#c9d6e6", clouds=((120, 70, 1.1), (330, 50, 1.2), (520, 80, 1)))

def wet(x, y):
    return "".join(f'<path d="M{x + dx} 336 Q{x + dx + 10} {(336 + y) / 2} {x + dx * .3:.0f} {y - 20}" fill="none" stroke="#6fb6e8" stroke-width="10" stroke-linecap="round" opacity=".8"/>' for dx in (-90, -40, 20, 80))

P = {}
# cover: the grown plant in flower, its seed in the soil below, Pip looking up
P["cover"] = svg("#d8f0ff", garden("#d8f0ff", sun_at=(520, 80)) + plant(300, 330, 230, 4, 1, flowers=3) + roots(300, 334, 130, 90)
    + seed(150, 470, .9, -10) + pip(110, 330, .7))

# p3 a seed falls through the air to the soft soil
P["p3"] = svg("#e6f6ff", garden("#e6f6ff", clouds=((110, 80, .8), (480, 60, .9)))
    + part("drift", seed(300, 220, 1.1, 70) + '<path d="M300 110 V170 M276 120 V160 M324 120 V160" stroke="#7aa0c0" stroke-width="5" stroke-linecap="round"/>')
    + '<path d="M240 330 Q300 300 360 330" fill="#b07a44" stroke="#000" stroke-width="5"/>' + pip(460, 330, .6, flip=True))

# p4 it is buried in the soft soil, and the rain falls; Pip hides under a big leaf
umbrella = f'<path d="M30 260 Q110 180 200 250 Q110 230 30 260 Z" fill="#3fbf7f" {O4}/><path d="M115 225 V320" stroke="{K}" stroke-width="6"/>'
P["p4"] = svg("#c9d6e6", rainy_sky() + drops(16, 4) + umbrella + pip(110, 330, .55) + seed(320, 430, 1.1, -15)
    + '<path d="M260 380 Q320 360 380 380" fill="none" stroke="#a86e3c" stroke-width="5" stroke-dasharray="10 10"/>')

# p5 the rain soaks into the soil that holds the seed: blue trickles reach down to it
puddle_ = f'<ellipse cx="300" cy="334" rx="160" ry="16" fill="#7cc7ff" {O4}/>'
P["p5"] = svg("#c9d6e6", rainy_sky() + drops(10, 9, 160, 300) + puddle_ + wet(300, 470) + seed(300, 480, 1.1, 10) + pip(545, 330, .45, flip=True, scarf="#7cc7ff"))

# p6 the seed soaks up the water and grows fat and shiny; little bubbles of water around it
bubbles_ = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#bfe6ff" {O4}/>' for x, y, r in ((230, 420, 12), (380, 430, 10), (250, 520, 9), (360, 520, 13), (300, 400, 8)))
P["p6"] = svg("#dff3ff", garden("#dff3ff", clouds=((450, 80, 1),)) + part("bob", bubbles_) + part("bob", seed(300, 470, 1.9, -10, fat=True), "50% 78%")
    + pip(130, 330, .65))

# p7 roots grow down deep into the soil; a worm wiggles by
P["p7"] = svg("#e6f6ff", garden("#e6f6ff", clouds=((140, 70, .9),)) + roots(270, 400, 170, 100) + seed(270, 392, 1.3, -25, fat=True)
    + part("wag", worm(470, 540, .8), "50% 90%") + pip(470, 330, .55, flip=True))

# p8 leaves and a stem push up into the sunshine
P["p8"] = svg("#fff7d6", garden("#fff7d6", sun_at=(110, 90)) + plant(320, 330, 110, 2, 1.1) + roots(320, 334, 120, 70)
    + '<path d="M170 130 L270 210 M150 170 L260 240 M200 110 L290 190" stroke="#ffb627" stroke-width="6" stroke-dasharray="14 10"/>' + pip(480, 330, .6, flip=True))

# p9 sunshine, rain and soil all help: arrows from the sun, a raincloud and the soil lead to the plant
arrows = ('<path d="M150 140 Q230 150 270 200" fill="none" stroke="#ffb627" stroke-width="8" marker-end="none"/><path d="M262 186 l12 18 -22 0 Z" fill="#ffb627" stroke="#000" stroke-width="3"/>'
          '<path d="M450 150 Q380 170 360 210" fill="none" stroke="#5aa9e6" stroke-width="8"/><path d="M350 200 l14 16 6 -22 Z" fill="#5aa9e6" stroke="#000" stroke-width="3"/>'
          '<path d="M200 480 Q250 440 290 400" fill="none" stroke="#8a5626" stroke-width="8"/><path d="M280 392 l18 2 -6 20 Z" fill="#8a5626" stroke="#000" stroke-width="3"/>')
P["p9"] = svg("#e6f6ff", garden("#e6f6ff", sun_at=(100, 100)) + cloud(470, 100, .9) + part("drift", '<path d="M450 170 q-8 14 0 20 q8 -6 0 -20 Z M490 180 q-8 14 0 20 q8 -6 0 -20 Z" fill="#5aa9e6" stroke="#000" stroke-width="3"/>')
    + plant(320, 330, 150, 3, 1.1) + roots(320, 334, 130, 80) + arrows + pip(470, 330, .5, flip=True))

# p10 the plant is taller with more leaves; the roots go long and deep; Pip climbs a pebble to look
P["p10"] = svg("#fff3e0", garden("#fff3e0", sun_at=(510, 80)) + plant(260, 330, 270, 6, 1) + roots(260, 334, 250, 130)
    + f'<path d="M380 330 Q420 270 470 330 Z" fill="#b8b0a6" {O4}/>' + pip(430, 290, .5))

# p11 big plant, big flowers, the flower middles full of seeds; a bee visits
P["p11"] = svg("#e9f8ff", garden("#e9f8ff", clouds=((480, 70, .8),)) + plant(260, 330, 240, 4, 1.1, flowers=3) + roots(260, 334, 170, 90)
    + part("bob", bee(480, 160, .7)) + pip(470, 330, .55, flip=True))

# p12 a new seed falls from a flower into the soft soil — what will happen next?
P["p12"] = svg("#e6f6ff", garden("#e6f6ff", sun_at=(90, 80)) + plant(420, 330, 230, 4, 1, flowers=2)
    + part("drift", seed(250, 250, 1, 80) + '<path d="M250 160 V210" stroke="#7aa0c0" stroke-width="5" stroke-linecap="round"/>')
    + pip(130, 330, .6) + part("bob", text(250, 140, "?", 90, "#7c4dff")))

save("a-seed-grows", P)

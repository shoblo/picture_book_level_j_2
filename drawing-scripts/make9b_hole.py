"""What Lives in This Hole? — new pictures for Picture books 9th part 2 (the book is photos; these are new drawings).
The storyteller is roster boy Nico with the roster teacher.  Most pages are a cut-away of the ground (dirt(), with
burrow() holes) so the animal inside can be seen.  Animals: b3lib's tortoise and snake, make8_eggs' spider with a
silk egg bag, puffins made with make9b_beaks' sidebird (black cap, white face, striped beak), new naked mole rats,
a new Japanese giant salamander and a new wombat.  The wombat Wowser page lines up three school buses over the
wombat's long tunnel.
Moving parts: eyes blink, puffin wings flap, the snakes' tongues and tails wag, water waves drift.  The sun never moves."""
from b9blib import *

spider = borrow9("make8_eggs.py", ["spider"])["spider"]
sidebird = borrow9("make9b_beaks.py", ["sidebird"])["sidebird"]
ME = "nico"
DIRT, DIRT2 = "#b07a4a", "#8a5a34"

def dirt(top=300, c=DIRT, grass="#8bd46a", sky="#d8f2ff"):
    """sky above, a strip of grass and a cut-away of brown ground from y=top down"""
    pebbles = "".join(f'<circle cx="{px}" cy="{py}" r="{r}" fill="{DIRT2}"/>' for px, py, r in ((60, top + 220, 8), (190, top + 260, 6), (420, top + 230, 9), (540, top + 280, 7), (300, top + 290, 6)))
    return (f'<rect width="600" height="600" fill="{sky}"/><rect x="-10" y="{top}" width="620" height="{620 - top}" fill="{c}" {O}/>{pebbles}'
            f'<rect x="-10" y="{top - 16}" width="620" height="26" fill="{grass}" {O}/>')

BURROWS = [0]
def burrow(d, fill="#5a3a22", top=None):
    """a dark tunnel: d is the SVG path of its centre line, drawn thick; with top, nothing shows above the ground line top"""
    g = f'<path d="{d}" fill="none" stroke="{K}" stroke-width="130" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{fill}" stroke-width="116" stroke-linecap="round" stroke-linejoin="round"/>'
    if top is None:
        return g
    BURROWS[0] += 1
    cid = f"bur{BURROWS[0]}"
    return f'<clipPath id="{cid}"><rect x="-10" y="{top - 13}" width="620" height="{623 - top}"/></clipPath><g clip-path="url(#{cid})">{g}</g>'

def puffin(x, y, s=1, flip=False):
    cap = '<path d="M-46 0 A46 46 0 0 1 46 -6 Q20 -26 -46 0 Z" fill="#2b2b3b"/><path d="M-50 -4 A50 50 0 0 1 40 -30" fill="none"/>'
    beak = (f'<path d="M34 -24 Q80 -10 84 10 Q70 24 34 22 Z" fill="#ff8a1f" {O4}/><path d="M50 -18 Q60 0 50 20" fill="none" stroke="#ffd23f" stroke-width="6"/>'
            f'<path d="M64 -12 Q72 2 64 18" fill="none" stroke="#ef3b2c" stroke-width="6"/>')
    b = sidebird(0, 0, 1, body="#2b2b3b", belly="#ffffff", wing="#1d1d28", head="#f2f2f2", beak=beak, legs="#ff8a1f", crest=f'<g transform="translate(0 -14)">{cap}</g>')
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{b}</g>'

def molerat(x, y, s=1, flip=False, digging=False):
    """a naked mole rat crawling to the right; (x, y) = its belly on the tunnel floor"""
    paws = "".join(f'<ellipse cx="{px}" cy="0" rx="16" ry="8" fill="#e8a0a0" {O4}/>' for px in (-60, -30, 40, 70))
    teeth = f'<path d="M126 -30 v22 M134 -30 v22" stroke="#fff6c8" stroke-width="8"/><path d="M122 -32 h18" stroke="{K}" stroke-width="4"/>'
    body = (f'<path d="M-100 -30 Q-110 -10 -130 -14" fill="none" stroke="{K}" stroke-width="8" stroke-linecap="round"/>{paws}'
            f'<path d="M-100 -10 Q-110 -80 0 -76 Q110 -80 130 -40 Q140 -6 100 -4 Q0 4 -100 -10 Z" fill="#f4b8b0" {O}/>'
            f'<path d="M-40 -60 q10 6 20 0 M10 -66 q10 6 20 0" fill="none" stroke="#d98a88" stroke-width="4"/>{teeth}'
            + part("blink", f'<circle cx="106" cy="-50" r="5" fill="{K}"/>'))
    dig = part("tilt", f'<g transform="translate(150 -10)">' + "".join(f'<circle cx="{dx}" cy="{dy}" r="8" fill="{DIRT2}"/>' for dx, dy in ((10, -10), (24, 4), (4, 14))) + '</g>') if digging else ""
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{body}{dig}</g>'

def salamander(x, y, s=1, flip=False):
    spots = "".join(f'<circle cx="{sx}" cy="{sy}" r="{r}" fill="#4a3a28"/>' for sx, sy, r in ((-80, -34, 8), (-30, -44, 10), (20, -36, 7), (70, -44, 9), (110, -30, 7), (-130, -20, 6)))
    legs = "".join(f'<path d="M{lx} -10 l{d * 14} 22" stroke="{K}" stroke-width="18" stroke-linecap="round"/><path d="M{lx} -10 l{d * 14} 22" stroke="#7a6a4a" stroke-width="10" stroke-linecap="round"/>' for lx, d in ((-70, -1), (-40, 1), (60, -1), (90, 1)))
    body = (f'{legs}<path d="M-220 -20 Q-150 -50 -60 -50 Q60 -64 140 -46 Q180 -36 180 -18 Q170 0 120 -2 Q0 4 -100 -6 Q-160 -6 -220 -20 Z" fill="#7a6a4a" {O}/>{spots}'
            f'<path d="M140 -18 Q160 -14 176 -20" fill="none" stroke="{K}" stroke-width="4"/>' + part("blink", f'<circle cx="150" cy="-40" r="5" fill="{K}"/>'))
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{body}</g>'

def eggs(x, y, n=9, s=1):
    pts = [((k % 5) * 34 - 70 + (k // 5) * 17, -(k // 5) * 30) for k in range(n)]
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<circle cx="{ex}" cy="{ey}" r="18" fill="#fff6c8" fill-opacity=".9" {O4}/><circle cx="{ex}" cy="{ey}" r="6" fill="#d8c88a"/>' for ex, ey in pts) + '</g>'

def wombat(x, y, s=1, flip=False):
    """a wombat walking to the right, feet at y"""
    legs = "".join(f'<rect x="{lx}" y="-40" width="32" height="44" rx="12" fill="#6b5a4a" {O}/>' for lx in (-90, -50, 40, 80))
    body = (f'{legs}<ellipse cx="0" cy="-80" rx="130" ry="80" fill="#8a7460" {O}/><circle cx="110" cy="-100" r="52" fill="#8a7460" {O}/>'
            f'<path d="M86 -146 l-10 -26 l26 14 Z M126 -146 l6 -26 l14 22 Z" fill="#6b5a4a" {O4}/><ellipse cx="150" cy="-92" rx="24" ry="20" fill="#4a3a2c" {O4}/>'
            + part("blink", f'<circle cx="122" cy="-112" r="7" fill="{K}"/>'))
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{body}</g>'

def bus(x, y, s=1):
    """a school bus, wheels on y"""
    win = "".join(f'<rect x="{wx}" y="-120" width="34" height="34" rx="4" fill="#cfeaff" {O4}/>' for wx in (-110, -66, -22, 22))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-130" y="-140" width="260" height="120" rx="14" fill="#ffc21f" {O}/>{win}'
            f'<rect x="66" y="-120" width="44" height="70" rx="4" fill="#cfeaff" {O4}/><path d="M-130 -60 H130" stroke="{K}" stroke-width="6"/>'
            f'<circle cx="-80" cy="-20" r="24" fill="#2b2b2b" {O}/><circle cx="80" cy="-20" r="24" fill="#2b2b2b" {O}/></g>')

def eggbag(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="0" r="34" fill="#ffffff" {O}/><path d="M-24 -12 Q0 0 24 -14 M-26 10 Q0 20 26 8" fill="none" stroke="#c9ced6" stroke-width="4"/></g>'

def screen(x, y, inner=""):
    """a computer on a table: screen centre (x, y)"""
    return (f'<rect x="{x - 150}" y="{y - 100}" width="300" height="200" rx="14" fill="#5d6670" {O}/><rect x="{x - 134}" y="{y - 86}" width="268" height="172" fill="#d8f2ff"/>'
            f'<rect x="{x - 20}" y="{y + 100}" width="40" height="40" fill="#9aa3ad" {O4}/><rect x="{x - 90}" y="{y + 136}" width="180" height="14" rx="6" fill="#9aa3ad" {O4}/>'
            f'<g transform="translate({x} {y})">{inner}</g>')

def water(top=150):
    return (f'<rect width="600" height="600" fill="#1f5f8a"/>' + part("drift", f'<path d="M-10 {top} q40 -20 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0" fill="none" stroke="#8fdcff" stroke-width="8"/>')
            + f'<path d="M-10 470 Q150 440 300 470 T610 460 V610 H-10 Z" fill="#7a6a4a" {O}/>')

P = {}
# cover: a cut-away of the ground with a tortoise, mole rats and a snake in their burrows
P["cover"] = svg("#d8f2ff", dirt(230) + sun(520, 70, 34) + burrow("M90 230 Q100 330 200 360", top=230) + tortoise(210, 404, .6)
    + burrow("M380 520 H560") + molerat(470, 560, .6) + burrow("M560 230 Q560 300 470 330", top=230) + snake(450, 340, .4, flip=True))

# p3 Animal Burrows: many animals live in holes called burrows; I wanted to know more about them
P["p3"] = svg("#d8f2ff", dirt(420) + sun(80, 80, 34) + burrow("M380 420 Q400 500 500 520", top=420) + person(ME, 220, 600, .62, "excited")
    + think(300, 140, 220, 150, f'<text x="300" y="168" {FONT} font-size="80" text-anchor="middle" fill="#ef4b3c">?</text>', (215, 255)))

# p4 my teacher helped me learn about them; I used the computer to share what I learned
P["p4"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/><rect x="-10" y="430" width="620" height="40" fill="#c98a4b" {O}/>'
    + screen(330, 260, f'<rect x="-134" y="10" width="268" height="76" fill="{DIRT}"/><path d="M-60 10 Q-50 60 20 70" fill="none" stroke="#5a3a22" stroke-width="34" stroke-linecap="round"/>'
             + f'<text x="0" y="-30" {FONT} font-size="34" text-anchor="middle" fill="{K}">Burrows</text>')
    + person("teacher", 520, 600, .66, "happy") + person(ME, 120, 600, .6, "happy", wave=True))

# p5 Staying Cool: a tortoise lives in this hole! It lives in a desert and digs a burrow to get away from the heat
P["p5"] = svg("#ffe6b0", dirt(300, "#d9a35a", "#e8c070", "#ffe6b0") + sun(500, 80, 44) + f'<path d="M40 286 v-60 m0 20 h-20 v-20 m20 30 h20 v-24" fill="none" stroke="#3f9a3a" stroke-width="14" stroke-linecap="round"/>'
    + burrow("M200 300 Q220 400 360 440", "#8a5a34", top=300) + tortoise(370, 490, .7))

# p6 Keeping Eggs Safe: a big spider lives here; it lays eggs in a little bag and takes the bag when it leaves
P["p6"] = svg("#e9f7e0", dirt(260, sky="#e9f7e0") + burrow("M300 260 Q300 400 220 470", top=260) + spider(230, 400, 1.0) + eggbag(330, 500, 1.0) + eggbag(160, 520, .6)
    + tree(500, 260, .7))

# p7 Making a Nest: this is a hole for puffins; they spend most of their time at sea
P["p7"] = svg("#cfeaff", f'<rect width="600" height="600" fill="#cfeaff"/>' + sun(80, 80, 34) + cloud(400, 110, .8) + waves(420, "#2f9be1", "#6fc4f0")
    + part("bob", puffin(210, 470, .7)) + part("bob", puffin(440, 500, .55, flip=True)))

# p8 they dig a burrow on a cliff; the burrow is a nest; both parents take care of the egg
P["p8"] = svg("#cfeaff", f'<rect width="600" height="600" fill="#cfeaff"/>' + waves(500, "#2f9be1", "#6fc4f0")
    + f'<path d="M-10 160 H420 Q470 300 430 610 H-10 Z" fill="{DIRT}" {O}/><rect x="-10" y="144" width="430" height="26" fill="#8bd46a" {O}/>'
    + burrow("M380 260 Q300 300 140 300", "#5a3a22") + eggs(320, 336, 1, 1.3) + puffin(150, 356, .45) + puffin(340, 356, .45, flip=True))

# p9 Wowser! Puffins may have bright colors on their bills; some people call them "clowns of the sea"
P["p9"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/>' + part("twinkle", stars([(470, 120, 1), (520, 220, .8), (420, 60, .6)], "#ffd23f"))
    + f'<rect x="-10" y="520" width="620" height="90" fill="{DIRT}" {O}/>' + puffin(220, 540, 1.25))

# p10 Living in the Dark: naked mole rats live in this hole; they live in the dark
P["p10"] = svg("#2a2e5e", dirt(120, sky="#2a2e5e") + f'<rect x="-10" y="130" width="620" height="490" fill="#000" fill-opacity=".35"/>'
    + burrow("M40 380 H560", "#3a2414") + molerat(300, 430, 1.1))

# p11 they dig tunnels to find food; one animal digs, others move the dirt away
P["p11"] = svg("#d8f2ff", dirt(120) + burrow("M30 300 H420 Q500 300 520 420") + molerat(430, 350, .6, digging=True) + molerat(240, 350, .6) + molerat(80, 350, .6)
    + part("tilt", "".join(f'<circle cx="{dx}" cy="340" r="9" fill="{DIRT2}"/>' for dx in (190, 205, 50, 36))) + f'<ellipse cx="530" cy="440" rx="30" ry="18" fill="#ff9f1c" {O4}/>')

# p12 Hiding and Laying Eggs: a big salamander lives in this underwater hole; it hides all day and hunts at night
P["p12"] = svg("#1f5f8a", water() + moon(520, 70, 30) + f'<path d="M260 470 Q300 340 460 360 Q600 380 610 470 Z" fill="{DIRT2}" {O}/>' + burrow("M400 440 H560", "#2a1a10")
    + salamander(320, 500, .9) + part("drift", "".join(f'<circle cx="{bx}" cy="{by}" r="8" fill="none" stroke="#8fdcff" stroke-width="4"/>' for bx, by in ((120, 300), (140, 250), (110, 210)))))

# p13 the burrow is a safe place for eggs; a female lays many eggs; a male keeps the eggs safe
P["p13"] = svg("#1f5f8a", water() + f'<path d="M-10 200 Q300 140 610 200 V610 H-10 Z" fill="{DIRT2}" {O}/>' + burrow("M80 380 H520", "#2a1a10")
    + eggs(160, 420, 9, 1.0) + salamander(400, 440, .7, flip=True))

# p14 Wowser! A wombat's burrow may be as long as three school buses!
P["p14"] = svg("#d8f2ff", dirt(300) + sun(520, 60, 30) + bus(110, 288, .44) + bus(300, 288, .44) + bus(490, 288, .44)
    + burrow("M60 300 Q40 420 120 460 H540", top=300) + wombat(460, 500, .55))

# p15 More to Come: other animals live in burrows, too; it is so fun to learn about animals!
P["p15"] = svg("#d8f2ff", dirt(380) + sun(80, 70, 34) + burrow("M360 380 Q380 470 520 500", top=380) + snake(470, 500, .5) + person(ME, 190, 600, .62, "excited", wave="both")
    + heart(330, 160, .7))

save("what-lives-in-this-hole", P)

"""Changing Seasons — new pictures for Picture books 7th.
Mia (roster girl) and her white dog with a black patch watch one back-yard tree through the year:
blossom and melting snow in spring (jacket), tall sunflowers and a hot sun in summer (shorts), falling
leaves and a rake in fall (sweater), and a bare tree and a sled in winter (coat, hat and scarf).  Two
chart pages show the order of the seasons and how it gets warmer, then cooler, and the cycle starts again.
Moving parts: eyes blink, the dog's tail wags, leaves and snow fall, the sun and flowers sway."""
from b7lib import *

# falling_leaves() uses the leaf from make_fall.py, which make6_seasons.py borrows in a statement borrow7 does not run
_s = borrow7("make6_seasons.py", ["falling_leaves", "snowflakes", "bare_tree", "quarter"], fleaf=borrow6("make_fall.py", ["leaf"])["leaf"])
falling_leaves, snowflakes, bare_tree, quarter = _s["falling_leaves"], _s["snowflakes"], _s["bare_tree"], _s["quarter"]

DOG = "#2b2118"

def dog(x, y, s=.55, flip=False, head_dy=0):
    return standdog(x, y, s, flip, head_dy, DOG)

def mia(x, y, s=.62, season="spring", expr="happy", wave=False):
    """Mia dressed for the season"""
    if season == "spring":
        return person("mia", x, y, s, expr, wear=("shirt", "pants", "shoes", "jacket"), wave=wave, colors=dict(shirt="#fff", jacket="#ffd23f", pants="#3f6fb5", shoes="#ef4b3c"))
    if season == "summer":
        return person("mia", x, y, s, expr, wear=("shirt", "shorts", "shoes"), wave=wave, colors=dict(shirt="#3fbf7f", shorts="#ff8a1f", shoes="#fff"))
    if season == "fall":
        stripes = "".join(f'<path d="M-66 {yy} H66" stroke="#ffd23f" stroke-width="8"/>' for yy in (-350, -320, -290))
        return person("mia", x, y, s, expr, wear=("shirt", "pants", "shoes"), wave=wave, colors=dict(shirt="#b5452a", pants="#5a4a3a", shoes="#7a4a22"), over=stripes)
    hat = f'<g transform="scale(1.45)">{b_beanie("#2f9be1", "#fff")}</g>'
    return person("mia", x, y, s, expr, hat=hat, wear=("shirt", "pants", "shoes", "jacket"), wave=wave,
                  colors=dict(shirt="#2f9be1", jacket="#7c4dff", pants="#3d4b5c", shoes="#5a3a24"), over=scarf("#ef3b2c"))

def yard_bg(sky, grass, gy=440):
    return (f'<rect width="600" height="600" fill="{sky}"/><rect y="{gy}" width="600" height="{600 - gy}" fill="{grass}"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="6"/>'
            + f'<path d="M0 {gy - 80} H600" stroke="#a0683a" stroke-width="10"/>' + "".join(f'<rect x="{x}" y="{gy - 120}" width="24" height="120" rx="6" fill="#e9d3b0" {O4}/>' for x in range(10, 600, 60)))

def crown_tree(x, y, s=1, crown="#5bbf4a", dots=None, dotc="#ff8fb1"):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-24" y="-200" width="48" height="200" fill="#8a5a33" {O}/>'
    g += "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{crown}" {O}/>' for cx, cy, r in ((-80, -230, 80), (80, -230, 80), (0, -300, 100), (-40, -200, 60), (50, -200, 60)))
    if dots:
        g += part("twinkle", "".join(f'<circle cx="{dx}" cy="{dy}" r="12" fill="{dotc}" stroke="{K}" stroke-width="3"/>' for dx, dy in dots))
    return g + '</g>'

BLOSSOM = [(-100, -240), (-60, -300), (0, -350), (40, -280), (90, -250), (-20, -220), (70, -320), (-120, -200), (110, -200)]

def sunflower(x, y, h=260, s=1):
    petals = "".join(f'<ellipse cx="0" cy="-34" rx="12" ry="26" fill="#ffd23f" stroke="{K}" stroke-width="3" transform="rotate({a})"/>' for a in range(0, 360, 30))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V{-h}" stroke="{K}" stroke-width="14"/><path d="M0 0 V{-h}" stroke="#3f8f3a" stroke-width="8"/>'
            f'<path d="M0 {-h * .4:.0f} q40 -30 60 0 q-30 20 -60 0 Z" fill="#5bbf4a" {O4}/>'
            + part("tilt", f'<g transform="translate(0 {-h})">{petals}<circle r="26" fill="#8a5a33" {O4}/></g>', "50% 100%") + '</g>')

def snowpatches(gy=440):
    return "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx * .25:.0f}" fill="#fff" {O4}/>' for x, y, rx in ((90, gy + 40, 70), (500, gy + 30, 60), (300, gy + 130, 80), (560, gy + 120, 40)))

def crocus(x, y, c="#b06cff"):
    return f'<path d="M{x} {y} v-30" stroke="#3f8f3a" stroke-width="6"/><path d="M{x - 12} {y - 30} Q{x} {y - 70} {x + 12} {y - 30} Z" fill="{c}" {O4}/>'

def leafpile(x, y, s=1):
    cols = ("#ef4b3c", "#ff8a1f", "#ffd23f", "#c9783a")
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 0 Q-90 -80 0 -90 Q90 -80 110 0 Z" fill="#ff8a1f" {O}/>' + "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="18" ry="10" fill="{cols[k % 4]}" stroke="{K}" stroke-width="3" transform="rotate({k * 37} {dx} {dy})"/>' for k, (dx, dy) in enumerate(((-70, -20), (-30, -60), (10, -40), (50, -70), (80, -20), (-10, -14), (30, -12), (-50, -50)))) + '</g>'

def rake(x, y):
    return f'<path d="M{x} {y} L{x + 90} {y - 260}" stroke="{K}" stroke-width="12"/><path d="M{x} {y} L{x + 90} {y - 260}" stroke="#c98a4b" stroke-width="6"/><path d="M{x - 40} {y + 4} L{x + 40} {y + 4}" stroke="{K}" stroke-width="8"/>' + "".join(f'<path d="M{x + dx} {y + 4} v16" stroke="{K}" stroke-width="5"/>' for dx in range(-36, 41, 12))

def sled(x, y):
    return f'<path d="M{x - 90} {y} H{x + 70} Q{x + 100} {y} {x + 100} {y - 26}" fill="none" stroke="{K}" stroke-width="8"/><rect x="{x - 90}" y="{y - 40}" width="160" height="22" rx="6" fill="#ef3b2c" {O4}/><path d="M{x - 70} {y - 18} V{y} M{x + 50} {y - 18} V{y}" stroke="{K}" stroke-width="6"/>'

def icon(kind, x, y, s=1):
    """season icons: spring flower, summer sun, fall leaf, winter flake"""
    if kind == "spring":
        return f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<circle cx="{18 * math.cos(a):.0f}" cy="{18 * math.sin(a):.0f}" r="16" fill="#ff8fb1" stroke="{K}" stroke-width="3"/>' for a in [k * math.pi / 2.5 for k in range(5)]) + f'<circle r="12" fill="#ffd23f" stroke="{K}" stroke-width="3"/></g>'
    if kind == "summer":
        return sun(x, y, 26 * s)
    if kind == "fall":
        return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -36 Q34 -20 30 10 Q20 36 0 40 Q-20 36 -30 10 Q-34 -20 0 -36 Z" fill="#ff8a1f" stroke="{K}" stroke-width="4"/><path d="M0 -30 V46" stroke="{K}" stroke-width="3"/></g>'
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<path d="M0 0 L{34 * math.cos(a):.0f} {34 * math.sin(a):.0f}" stroke="#5ab8e6" stroke-width="8" stroke-linecap="round"/>' for a in [k * math.pi / 3 for k in range(6)]) + '<circle r="8" fill="#fff" stroke="#5ab8e6" stroke-width="3"/></g>'

def thermo(x, y, level, c="#ef3b2c"):
    """a thermometer 160 tall, bottom bulb at x,y; level 0..1"""
    h = 130 * level
    return (f'<rect x="{x - 14}" y="{y - 160}" width="28" height="150" rx="14" fill="#fff" {O4}/><rect x="{x - 7}" y="{y - 14 - h:.0f}" width="14" height="{h + 4:.0f}" fill="{c}"/>'
            f'<circle cx="{x}" cy="{y}" r="22" fill="{c}" {O4}/>')

SEASON_LOOK = {"spring": ("#e0f4ff", "#9ad66a"), "summer": ("#bfe6ff", "#7cc25a"), "fall": ("#ffe9c4", "#c9b45a"), "winter": ("#dbe6f2", "#ffffff")}

P = {}
# cover: one tree with a quarter of its crown for each season; Mia and her dog underneath
def wedge(a0, r=170, cy=-290):
    """one quarter of a round crown, starting at angle a0 (degrees, clockwise from the top)"""
    p0 = (r * math.sin(math.radians(a0)), cy - r * math.cos(math.radians(a0)))
    p1 = (r * math.sin(math.radians(a0 + 90)), cy - r * math.cos(math.radians(a0 + 90)))
    return f'M0 {cy} L{p0[0]:.0f} {p0[1]:.0f} A{r} {r} 0 0 1 {p1[0]:.0f} {p1[1]:.0f} Z'
quarters = [(-90, "#ffb3cf", "spring"), (0, "#5bbf4a", "summer"), (90, "#ff8a1f", "fall"), (180, "#ffffff", "winter")]
cover_tree = (f'<g transform="translate(300 480)"><rect x="-26" y="-200" width="52" height="200" fill="#8a5a33" {O}/>'
              + "".join(f'<path d="{wedge(a0)}" fill="{c}" {O}/>' for a0, c, _ in quarters)
              + "".join(icon(k, 95 * math.sin(math.radians(a0 + 45)), -290 - 95 * math.cos(math.radians(a0 + 45)), 1) for a0, _, k in quarters) + '</g>')
P["cover"] = svg("#e0f4ff", f'<rect width="600" height="600" fill="#e0f4ff"/><rect y="470" width="600" height="130" fill="#9ad66a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + cover_tree + mia(150, 590, .5, "spring", wave=True) + dog(470, 580, .5, flip=True))

# p3 in her room Mia points at four weather pictures on the wall: the weather changes during the year
tiles = "".join(f'<rect x="{x}" y="80" width="110" height="110" rx="8" fill="{SEASON_LOOK[k][0]}" {O4}/>' + icon(k, x + 55, 135, 1.2) for x, k in zip((40, 170, 300, 430), ("spring", "summer", "fall", "winter")))
P["p3"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 460, None) + tiles + "".join(f'<path d="M{x} 80 v-12" stroke="#ef4b3c" stroke-width="8"/>' for x in (95, 225, 355, 485))
    + mia(250, 590, .62, "summer", wave=True) + dog(450, 580, .55, flip=True))

# p4 the order of the seasons: four corners with arrows going round
P["p4"] = svg("#fff", f'<rect width="600" height="600" fill="#fff8e8"/>'
    + quarter(10, 10, "#e0f4ff", crown_tree(152, 270, .5, "#5bbf4a", BLOSSOM) + crocus(60, 270) + crocus(240, 270, "#ffd23f"), "sq1")
    + quarter(305, 10, "#bfe6ff", crown_tree(447, 270, .5, "#3f9f3a") + sun(555, 125, 24), "sq2")
    + quarter(305, 305, "#ffe9c4", crown_tree(447, 565, .5, "#ff8a1f") + falling_leaves([(340, 360, 20), (560, 400, -30), (380, 520, 40)]), "sq3")
    + quarter(10, 305, "#dbe6f2", bare_tree(152, 565, .5) + snowflakes([(50, 350), (240, 380), (90, 470), (250, 500)]), "sq4")
    + arrow(300, 150, 70, 0, "#ffd23f") + arrow(450, 300, 70, 90, "#ffd23f") + arrow(300, 450, 70, 180, "#ffd23f")
    + text(150, 60, "spring", 34) + text(450, 60, "summer", 34) + text(450, 355, "fall", 34) + text(150, 355, "winter", 34))

# p5 spring: the snow melts in patches, flowers come up, the tree blossoms; Mia in her jacket, the dog sniffs a crocus
P["p5"] = svg("#e0f4ff", yard_bg("#e0f4ff", "#9ad66a") + crown_tree(440, 440, .9, "#7cd36a", BLOSSOM) + snowpatches()
    + crocus(120, 520) + crocus(150, 540, "#ffd23f") + crocus(200, 515, "#ff5fa2") + mia(280, 590, .6, "spring", "excited")
    + dog(110, 590, .5, head_dy=20) + smallcloud(120, 90, .8))

# p6 summer: a hot sun, tall sunflowers, the tree thick and green; Mia in shorts, the dog pants in the shade
P["p6"] = svg("#bfe6ff", yard_bg("#bfe6ff", "#7cc25a") + part("tilt", sun(90, 90, 50, True), "50% 50%") + crown_tree(460, 440, 1, "#3f9f3a")
    + sunflower(60, 560, 300) + sunflower(140, 570, 340) + sunflower(560, 570, 260)
    + mia(280, 590, .6, "summer", "happy") + dog(470, 590, .5, flip=True))

# p7 fall: leaves fall from the orange tree; Mia in her sweater rakes a pile and the dog jumps in
P["p7"] = svg("#ffe9c4", yard_bg("#ffe9c4", "#c9b45a") + crown_tree(470, 440, .9, "#ff8a1f")
    + falling_leaves([(120, 120, 10), (260, 80, -30), (380, 200, 40), (520, 130, 70), (200, 260, -50)])
    + rake(170, 580) + mia(240, 590, .58, "fall") + leafpile(440, 590, 1) + dog(430, 520, .45, head_dy=-10))

# p8 winter: snow falls on the bare tree; Mia in coat, hat and scarf pulls her sled; the dog bounds in the snow
P["p8"] = svg("#dbe6f2", yard_bg("#dbe6f2", "#ffffff") + bare_tree(470, 440, 1) + f'<path d="M370 300 q30 -10 60 0 M500 270 q30 -10 60 0" stroke="#fff" stroke-width="12" stroke-linecap="round"/>'
    + snowflakes([(60, 80), (180, 140), (300, 60), (420, 120), (540, 80), (100, 260), (260, 230), (560, 230)])
    + sled(160, 585) + mia(330, 590, .58, "winter") + dog(500, 590, .45, flip=True))

# p9 how the year changes: the season icons over thermometers that rise, then fall, and sun arcs that grow then shrink
P["p9"] = svg("#fff8e8", f'<rect width="600" height="600" fill="#fff8e8"/>'
    + "".join(icon(k, x, 80, 1) + thermo(x, 330, lv) + f'<path d="M{x - 50} 470 Q{x} {470 - 70 * day:.0f} {x + 50} 470" fill="none" stroke="#ffd23f" stroke-width="10"/><path d="M{x - 56} 470 H{x + 56}" stroke="{K}" stroke-width="5"/>' + sun(x, 470 - 70 * day + 10, 12)
              for x, k, lv, day in ((90, "spring", .45, .7), (230, "summer", .9, 1.1), (370, "fall", .45, .7), (510, "winter", .12, .4)))
    + f'<path d="M60 540 Q230 500 300 540 T540 540" fill="none" stroke="#ef4b3c" stroke-width="6" stroke-dasharray="14 10"/>')

# p10 spring again: Mia runs out with her dog; a big circle arrow goes round the sun
P["p10"] = svg("#e0f4ff", yard_bg("#e0f4ff", "#9ad66a") + part("tilt", f'<path d="M420 60 A90 90 0 1 1 340 140" fill="none" stroke="#ff8a1f" stroke-width="12"/><path d="M326 120 L342 162 L362 124 Z" fill="#ff8a1f"/>' + sun(430, 150, 40, True), "50% 50%")
    + crocus(80, 530) + crocus(130, 560, "#ff5fa2") + crocus(520, 540, "#ffd23f") + crocus(560, 520)
    + runkid("mia", 250, 590, .6) + dog(440, 590, .5))

save("changing-seasons", P)

"""Butterfly Café — new pictures for Picture books 9th.
Lola (braids with pink bows, yellow top; this site's own look) and her mother (green top, bun) grow a garden
for butterflies.  New here: a winter yard with a snowy mailbox (from make8_loosetooth2.py) and a seed packet,
a wall calendar with May circled, pots of soil and seeds, the kitchen counter and sink, a sunny windowsill,
the BUTTERFLY CAFÉ sign being painted and then standing in the garden, a caterpillar and a chrysalis in a
thought cloud, monarch eggs on milkweed (b5lib.milkweed), nectar flowers and lots of monarchs (b5lib.monarch).
Moving parts: eyes blink, butterfly wings flap, snow twinkles, sprouts and flowers tilt, water drips drift.
The sun never moves."""
import random
from b9lib import *

mailbox = borrow9("make8_loosetooth2.py", ["mailbox"])["mailbox"]
sink = borrow9("make6_timeforbed.py", ["sink"])["sink"]

COAT = dict(jacket="#7c4dff")

def snowyard():
    r = random.Random(4)
    flakes = part("twinkle", "".join(f'<circle cx="{r.randint(10, 590)}" cy="{r.randint(10, 400)}" r="{r.randint(4, 7)}" fill="#fff" stroke="#9fb0c8" stroke-width="2"/>' for _ in range(22)))
    return (f'<rect width="600" height="600" fill="#cfdcec"/>' + house(380, 400, 190, 170, "#e8d2b0", "#7a5a8a", "#3f6fb5")
            + f'<path d="M-10 420 Q300 400 610 420 V610 H-10 Z" fill="#ffffff" {O}/>' + "".join(f'<path d="M{tx} 420 V300" stroke="{K}" stroke-width="14"/><path d="M{tx} 330 l-30 -40 M{tx} 350 l30 -40" stroke="{K}" stroke-width="8"/>' for tx in (60, 160)) + flakes)

def seedpack(x, y, s=1, rot=0, c="#ff8a1f"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-40" y="-56" width="80" height="112" rx="6" fill="{c}" {O}/>'
            f'<circle cx="0" cy="-10" r="22" fill="#fff36b" {O4}/><path d="M-22 -10 a22 22 0 0 0 44 0" fill="#ff5fa2"/><rect x="-30" y="26" width="60" height="16" rx="4" fill="#fff"/></g>')

def kitchen(wall="#fff1d6"):
    return (f'<rect width="600" height="600" fill="{wall}"/><rect y="400" width="600" height="200" fill="#e0a87a"/><rect y="380" width="600" height="34" fill="#c9ced6" {O}/>'
            + "".join(f'<rect x="{cx}" y="440" width="130" height="150" rx="8" fill="#f0c49a" {O4}/><circle cx="{cx + 110}" cy="470" r="7" fill="{K}"/>' for cx in (20, 170, 320, 470)))

def window(x, y, w=260, h=200, outside="snow"):
    cid = f"bw{x}{y}"
    scene = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#dbe8f6"/><path d="M{x} {y + h * .7:.0f} Q{x + w / 2} {y + h * .6:.0f} {x + w} {y + h * .7:.0f} V{y + h} H{x} Z" fill="#fff"/>'
             if outside == "snow" else f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#bfe9ff"/>' + sun(x + w * .75, y + h * .3, 30)
             + f'<path d="M{x} {y + h * .75:.0f} Q{x + w / 2} {y + h * .65:.0f} {x + w} {y + h * .75:.0f} V{y + h} H{x} Z" fill="#8bd46a"/>')
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{cid})">{scene}</g>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{K}" stroke-width="6"/><path d="M{x + w / 2} {y} V{y + h} M{x} {y + h / 2} H{x + w}" stroke="#fff" stroke-width="10"/>'
            f'<rect x="{x - 14}" y="{y + h}" width="{w + 28}" height="18" rx="6" fill="#fff" {O4}/>')

def pot(x, y, s=1, plant=0, label=""):
    """a clay pot (base at y): plant 0 = soil, 1 = sprout, 2 = leafy young plant"""
    g = f'<path d="M-46 -70 H46 L36 0 H-36 Z" fill="#e0763a" {O}/><rect x="-52" y="-84" width="104" height="20" rx="5" fill="#e0763a" {O}/><ellipse cx="0" cy="-84" rx="46" ry="8" fill="#5a3a24"/>'
    if plant == 1:
        g += part("tilt", f'<path d="M0 -84 V-130" stroke="#3f8f3a" stroke-width="7"/><path d="M0 -122 q-30 -16 -36 4 q20 10 36 -4 Z M0 -126 q30 -18 38 2 q-22 12 -38 -2 Z" fill="#7cd35a" {O4}/>', "50% 100%")
    elif plant == 2:
        g += part("tilt", f'<path d="M0 -84 V-200" stroke="#3f8f3a" stroke-width="8"/>' + "".join(f'<path d="M0 {-110 - k * 30} q{d * 50} {-30} {d * 70} {-6} q{-d * 40} {16} {-d * 70} {6} Z" fill="#5bbf4a" {O4}/>' for k in range(3) for d in (-1, 1)), "50% 100%")
    if label:
        g += f'<rect x="20" y="-150" width="56" height="30" rx="4" fill="#fff" {O4}/><path d="M48 -120 V-84" stroke="{K}" stroke-width="4"/><text x="48" y="-129" text-anchor="middle" {FONT} font-size="14" fill="{K}">{label}</text>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

def soilbag(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 0 L-80 -170 Q0 -190 80 -170 L70 0 Z" fill="#3fbf7f" {O}/><path d="M-80 -170 Q0 -150 80 -170 Q40 -200 0 -196 Q-40 -200 -80 -170 Z" fill="#5a3a24" {O4}/><rect x="-46" y="-110" width="92" height="40" rx="8" fill="#ffd23f" {O4}/></g>'

def calendar(x, y):
    days = "".join(f'<rect x="{x - 130 + c * 38}" y="{y + 60 + r * 34}" width="30" height="26" rx="4" fill="#eef2f6"/>' for c in range(7) for r in range(4))
    return (f'<rect x="{x - 150}" y="{y}" width="300" height="220" rx="12" fill="#fff" {O}/><rect x="{x - 150}" y="{y}" width="300" height="52" rx="12" fill="#ff5fa2" {O}/>'
            f'<text x="{x}" y="{y + 40}" text-anchor="middle" {FONT} font-size="34" fill="#fff">MAY</text>{days}'
            f'<circle cx="{x - 101 + 3 * 38}" cy="{y + 73 + 34}" r="24" fill="none" stroke="#ef3b2c" stroke-width="6"/>'
            f'<path d="M{x - 60} {y} v-20 M{x + 60} {y} v-20" stroke="{K}" stroke-width="10" stroke-linecap="round"/>')

def signboard(x, y, s=1, rot=0, done=True, stake=False):
    """the BUTTERFLY CAFÉ sign: orange and black letters with little dots"""
    letters = (f'<text x="0" y="-18" text-anchor="middle" {FONT} font-size="46" fill="#ff8a1f" stroke="{K}" stroke-width="2">BUTTERFLY</text>'
               f'<text x="0" y="40" text-anchor="middle" {FONT} font-size="46" fill="#ff8a1f" stroke="{K}" stroke-width="2">CAFÉ</text>') if done else (
               f'<text x="0" y="-18" text-anchor="middle" {FONT} font-size="46" fill="#ff8a1f" stroke="{K}" stroke-width="2">BUTTER</text>')
    post = f'<rect x="-14" y="70" width="28" height="200" fill="#a0683a" {O}/>' if stake else ""
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{post}<rect x="-170" y="-80" width="340" height="150" rx="14" fill="#fff6d8" {O}/>{letters}</g>'

def caterpillar9(x, y, s=1):
    segs = "".join(f'<circle cx="{-60 + k * 24}" cy="{-8 * (k % 2)}" r="18" fill="{("#ffffff", "#2b2b2b", "#ffd23f")[k % 3]}" {O4}/>' for k in range(6))
    return f'<g transform="translate({x} {y}) scale({s})">{segs}<circle cx="86" cy="-6" r="20" fill="#2b2b2b" {O4}/><circle cx="92" cy="-12" r="4" fill="#fff"/><path d="M80 -24 l-6 -16 M94 -24 l6 -16" stroke="{K}" stroke-width="4"/></g>'

def chrysalis(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V20" stroke="{K}" stroke-width="4"/><path d="M0 20 Q-26 50 -10 90 Q0 104 10 90 Q26 50 0 20 Z" fill="#7cd35a" {O4}/><path d="M-12 46 H12" stroke="#ffd23f" stroke-width="5"/></g>'

def nectar(x, y, s=1, c="#ff5fa2"):
    """a round cluster of small flowers on a stem (for nectar)"""
    heads = "".join(f'<circle cx="{fx}" cy="{fy}" r="9" fill="{c}" stroke="{K}" stroke-width="3"/>' for fx, fy in ((-18, -4), (0, -14), (18, -4), (-10, 10), (10, 10), (0, -2)))
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V180" stroke="#3f8f3a" stroke-width="8"/><path d="M0 100 q-40 -10 -50 -40 M0 130 q40 -10 50 -40" fill="none" stroke="#5bbf4a" stroke-width="10" stroke-linecap="round"/>' + part("tilt", heads, "50% 100%") + '</g>'

def garden(sky="#bfe9ff", fence=True, sun_at=(520, 80)):
    g = f'<rect width="600" height="600" fill="{sky}"/>' + (sun(*sun_at, 38) if sun_at else "")
    if fence:
        g += "".join(f'<path d="M{fx} 420 V230 L{fx + 22} 210 L{fx + 44} 230 V420 Z" fill="#ffffff" {O4}/>' for fx in range(-10, 610, 52)) + f'<path d="M-10 280 H610 M-10 370 H610" stroke="{K}" stroke-width="5"/>'
    return g + f'<path d="M-10 420 Q300 400 610 420 V610 H-10 Z" fill="#7cc25a" {O}/>'

def butterflies(pts):
    return "".join(monarch(x, y, s, r) for x, y, s, r in pts)

P = {}
# cover: Lola stands by the BUTTERFLY CAFÉ sign in her garden; monarchs fly around
P["cover"] = svg("#bfe9ff", garden() + signboard(440, 330, .62, -3, stake=True) + nectar(110, 430, .9) + nectar(540, 450, .8, "#ffb627") + milkweed(200, 600, 200, .5)
    + person("lola", 220, 590, .72, "excited") + butterflies([(120, 150, .5, -20), (330, 120, .45, 15), (520, 200, .4, 30)]))

# p3 our seeds came in the mail today (a snowy winter yard; Lola in her purple jacket holds the packet)
P["p3"] = svg("#cfdcec", snowyard() + mailbox(420, 590) + person("lolamom", 220, 590, .8, "smile", wear=("shirt", "pants", "shoes", "jacket"), colors=dict(jacket="#3f6fb5"))
    + person("lola", 340, 595, .6, "excited", wave=True, wear=("shirt", "pants", "shoes", "jacket"), colors=COAT, over=seedpack(140, -520, 1.2, 10)))

# p4 we could wait until May and plant outside, but May is three months away!
P["p4"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470) + calendar(290, 40) + person("lola", 90, 590, .7, "sad") + person("lolamom", 510, 590, .8, "smile"))

# p5 so we start our seeds inside: we plant the seeds in pots of soil
P["p5"] = svg("#fff1d6", kitchen() + soilbag(90, 380, .8) + pot(220, 380, 1) + pot(330, 380, 1) + pot(440, 380, 1) + seedpack(530, 340, .6, 20, "#3fbf7f")
    + f'<clipPath id="b5"><rect x="0" y="0" width="600" height="384"/></clipPath><g clip-path="url(#b5)">{bust("lola", 330, 210, .52, "happy")}</g>')

# p6 we water the pots at the kitchen sink
P["p6"] = svg("#fff1d6", kitchen("#e0f0ff") + window(170, 60, 260, 200) + sink(300, 600, .9) + pot(150, 380, .9) + pot(450, 380, .9, 1)
    + part("drift", '<path d="M246 420 v16 M260 430 v18" stroke="#5ab8e6" stroke-width="7" stroke-linecap="round"/>') + person("lolamom", 520, 600, .62, "smile"))

# p7 we place the pots in a sunny window and we wait
P["p7"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470) + window(130, 90, 340, 240) + "".join(pot(px, 342, .7, 0, lb) for px, lb in ((200, "C"), (300, "M"), (400, "C")))
    + person("lola", 470, 600, .6, "smile"))

# p8 some seeds will grow into food, some into shelter, but not for us (Lola thinks of a caterpillar and a chrysalis)
inner = f'<path d="M120 170 Q200 120 300 160" fill="none" stroke="#3f8f3a" stroke-width="10"/><path d="M180 150 q40 -40 80 -10 q-40 30 -80 10 Z" fill="#5bbf4a" {O4}/>' + caterpillar9(170, 190, .5) + chrysalis(330, 140, .6)
P["p8"] = svg("#e8f0ff", room("#e8f0ff", "#c9a77a", 470) + think(240, 170, 280, 170, inner, (300, 330)) + person("lola", 300, 600, .62, "lookup"))

# p9 while we wait, I make a big sign with orange and black paint: Butterfly Café
P["p9"] = svg("#ffe9f0", room("#ffe9f0", "#c9a77a", 470) + signboard(300, 520, .95, 0, done=False)
    + f'<clipPath id="b9"><rect x="0" y="0" width="600" height="440"/></clipPath><g clip-path="url(#b9)">{bust("lola", 300, 300, .55, "smile")}</g>'
    + f'<ellipse cx="90" cy="560" rx="40" ry="14" fill="#ff8a1f" {O4}/><ellipse cx="510" cy="560" rx="40" ry="14" fill="#2b2b2b" {O4}/>')

# p10 in early spring, the sprouts grow into plants
P["p10"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470) + window(130, 90, 340, 240, outside="spring") + "".join(pot(px, 342, .7, 2) for px in (200, 300, 400))
    + person("lola", 500, 600, .6, "excited"))

# p11 in late spring, we move the plants outside
P["p11"] = svg("#bfe9ff", garden() + soilbed(300, 470, 460, 50) + pot(470, 560, .8, 2) + person("lolamom", 160, 590, .78, "happy")
    + person("lola", 340, 590, .62, "happy", over=pot(0, -130, .65, 2)))

# p12 I place my sign beside the plants: Butterfly Café is open
P["p12"] = svg("#bfe9ff", garden() + signboard(130, 300, .55, -4, stake=True) + milkweed(400, 600, 260, .55) + nectar(530, 440, .8)
    + person("lola", 330, 590, .66, "excited", wave="both"))

# p13 I hope our customers lay their eggs on the milkweed and eat the nectar from the food plants
eggs = "".join(f'<ellipse cx="{ex}" cy="{ey}" rx="6" ry="9" fill="#fff6d8" stroke="{K}" stroke-width="2"/>' for ex, ey in ((320, 420), (250, 350), (330, 300)))
P["p13"] = svg("#d8f2ff", f'<rect width="600" height="600" fill="#d8f2ff"/>' + milkweed(300, 620, 520, .8) + eggs + nectar(500, 300, 1.2) + nectar(100, 360, 1.1, "#ffb627"))

# p14 our first customer arrives: orange and black with white spots, a monarch butterfly
P["p14"] = svg("#c8ecff", f'<rect width="600" height="600" fill="#c8ecff"/>' + nectar(160, 420, 1.3) + nectar(440, 450, 1.2, "#c77ee0") + monarch(300, 280, 1.6, 8))

# p15 soon our plants are full of butterflies: our café is a hit!
P["p15"] = svg("#bfe9ff", garden() + milkweed(80, 600, 300, .5) + nectar(520, 420, .9) + nectar(440, 460, .8, "#ffb627")
    + person("lolamom", 220, 590, .78, "happy", wave=True) + person("lola", 360, 595, .64, "excited", wave=True)
    + butterflies([(90, 120, .4, -20), (200, 70, .35, 10), (420, 110, .4, 25), (520, 220, .35, -15), (80, 300, .35, 30), (490, 330, .3, 0)]))

save("butterfly-cafe", P)

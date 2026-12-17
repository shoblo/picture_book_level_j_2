"""The Owl and the Pussycat — new pictures for Picture books 9th part 2.
The Owl is make_birdcolors' owl and the Pussycat is make_iwonder's ginger cat (both borrowed by borrow9).
New props: a pea-green boat on the sea, a small guitar, a honey pot with a five-dollar note, a ring,
a Pong-tree island, a pink piggy-wig (make9b_smaller's pig) with a ring on her nose, a wig, a live turkey
wearing a top hat, a picnic of peas and cheese with a funny-shaped spoon, a sandy beach under the moon.
Moving parts: the boat bobs, stars twinkle, notes twinkle, leaves drift.  The moon and sun never move."""
from b9blib import *

g = {}
for f, names in (("make_birdcolors.py", ["owl"]), ("make_iwonder.py", ["cat"]), ("make9b_smaller.py", ["pig"])):
    g.update(borrow9(f, names))
owl, kitty, piggy = g["owl"], g["cat"], g["pig"]
honey = borrow9("make_wherebear.py", ["honey"])["honey"]
NIGHT, DAY = "#2a2e5e", "#bfe8ff"

def boat(x, y, s=1, riders=""):
    """the pea-green boat (waterline at y); riders sit 40 lower so the hull hides their feet"""
    hull = f'<path d="M-200 -70 H200 Q180 10 120 20 H-120 Q-180 10 -200 -70 Z" fill="#9fd65a" {O}/><path d="M-196 -50 H196" stroke="#6fae3a" stroke-width="10"/>'
    return part("bob", f'<g transform="translate({x} {y}) scale({s})"><g transform="translate(0 40)">{riders}</g>{hull}</g>')

def sea(y=470, c="#3aa0dc", c2="#6fc4f0"):
    return waves(y, c, c2)

def guitar(x, y, s=1, rot=-30):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-8" y="-130" width="16" height="110" fill="#8a5a34" {O4}/>'
            f'<ellipse cx="0" cy="0" rx="40" ry="34" fill="#ff8a1f" {O}/><ellipse cx="0" cy="-30" rx="30" ry="26" fill="#ff8a1f" {O}/><circle cx="0" cy="-6" r="12" fill="{K}"/></g>')

def note5(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-80" y="-40" width="160" height="80" rx="8" fill="#9fdc8a" {O}/>'
            f'<circle cx="0" cy="0" r="24" fill="#d8f2c8" {O4}/><text x="0" y="12" {FONT} font-size="34" text-anchor="middle" fill="{K}">5</text>'
            f'<text x="-56" y="-12" {FONT} font-size="22" fill="{K}">5</text></g>')

def ring(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="0" r="30" fill="none" stroke="{K}" stroke-width="16"/><circle cx="0" cy="0" r="30" fill="none" stroke="#ffd23f" stroke-width="8"/><path d="M-12 -44 L0 -60 L12 -44 L0 -30 Z" fill="#8fdcff" {O4}/></g>'

def nosering(x, y, s=1):
    return f'<circle cx="{x}" cy="{y}" r="{16 * s:.0f}" fill="none" stroke="{K}" stroke-width="{10 * s:.0f}"/><circle cx="{x}" cy="{y}" r="{16 * s:.0f}" fill="none" stroke="#ffd23f" stroke-width="{5 * s:.0f}"/>'

def pongtree(x, y, s=1):
    leaves = blob([(-70, -240, 70), (40, -280, 80), (100, -210, 60), (-10, -200, 70)], "#3fbf7f")
    fruit = "".join(f'<circle cx="{fx}" cy="{fy}" r="16" fill="#ff5fa2" {O4}/>' for fx, fy in ((-60, -230), (30, -260), (90, -200), (0, -190)))
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-20 0 Q-10 -120 -30 -200 H20 Q10 -120 30 0 Z" fill="#8a5a34" {O}/>{leaves}{fruit}</g>'

def island(x, y, w=260):
    return f'<path d="M{x - w / 2} {y} Q{x} {y - 70} {x + w / 2} {y} Z" fill="#f2d98a" {O}/>'

def wig(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + blob([(-30, 0, 30), (0, -20, 32), (30, 0, 30), (-40, 30, 22), (40, 30, 22)], "#ffd23f") + '</g>'

def tophat(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-40" y="-8" width="80" height="14" rx="6" fill="{K}"/><rect x="-26" y="-64" width="52" height="60" fill="{K}"/><rect x="-26" y="-22" width="52" height="10" fill="#ef3b2c"/></g>'

def liveturkey(x, y, s=1):
    fan = "".join(f'<ellipse cx="0" cy="-150" rx="26" ry="90" fill="{c}" {O4} transform="rotate({a} 0 -60)"/>' for a, c in ((-60, "#ef4b3c"), (-30, "#ff8a1f"), (0, "#ffd23f"), (30, "#ff8a1f"), (60, "#ef4b3c")))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-20 0 V-40 M20 0 V-40" stroke="#ff9f1c" stroke-width="10"/>{fan}'
            f'<ellipse cx="0" cy="-80" rx="70" ry="60" fill="#8a5a34" {O}/><circle cx="20" cy="-170" r="30" fill="#c98a5a" {O}/><path d="M40 -170 l26 8 l-26 8 Z" fill="#ffb627" {O4}/>'
            f'<path d="M40 -150 q10 24 -4 36" fill="none" stroke="#ef3b2c" stroke-width="10" stroke-linecap="round"/>' + part("blink", f'<circle cx="26" cy="-176" r="6" fill="{K}"/>') + tophat(14, -196, .7) + '</g>')

def peas(x, y, s=1):
    p = "".join(f'<circle cx="{px}" cy="{py}" r="11" fill="#7ccf4a" {O4}/>' for px, py in ((-30, -14), (-8, -20), (14, -14), (34, -18), (-18, -2), (4, -4), (24, -2)))
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="70" ry="22" fill="#ffffff" {O}/>{p}</g>'

def cheese(x, y, s=1):
    holes = "".join(f'<circle cx="{hx}" cy="{hy}" r="7" fill="#e0b020"/>' for hx, hy in ((-20, -20), (10, -34), (24, -14)))
    stink = part("drift", f'<path d="M-10 -70 q-12 -16 0 -32 q12 -16 0 -32 M20 -70 q-12 -16 0 -32 q12 -16 0 -32" fill="none" stroke="#9ccf5a" stroke-width="5" stroke-linecap="round"/>')
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 L50 0 L50 -50 L-50 -10 Z" fill="#ffd23f" {O}/>{holes}{stink}</g>'

def funnyspoon(x, y, s=1, rot=-20):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 C40 -40 -40 -80 0 -120" fill="none" stroke="{K}" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M0 0 C40 -40 -40 -80 0 -120" fill="none" stroke="#c9ced6" stroke-width="8" stroke-linecap="round"/><ellipse cx="0" cy="-140" rx="22" ry="28" fill="#c9ced6" {O4}/></g>')

def sky(c=NIGHT, starry=True):
    g = f'<rect width="600" height="600" fill="{c}"/>'
    if starry:
        g += stars([(60, 60, .8), (170, 120, .6), (300, 50, .7), (420, 110, .6), (540, 60, .8)], "#fff36b")
    return g

P = {}
# cover: the Owl and the Pussycat in the pea-green boat under the stars
P["cover"] = svg(NIGHT, sky() + moon(500, 110, 40) + sea(470) + boat(300, 520, .95, owl(-80, -150, .6) + kitty(90, -60, .55)))

# p3 the Owl and the Pussycat went to sea in a beautiful pea-green boat
P["p3"] = svg(DAY, sky(DAY, False) + sun(500, 90, 40) + cloud(150, 110, .8) + sea(440) + boat(290, 500, 1, owl(-80, -150, .62) + kitty(90, -60, .56)))

# p4 they took some honey and plenty of money, wrapped in a five-dollar note
P["p4"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/><rect y="440" width="600" height="170" fill="#c98a4b" {O}/>'
    + note5(180, 470, 1.2, -8) + note5(200, 430, 1.2, 6) + note5(430, 470, 1.1, 10) + honey(300, 470, 1.6) + f'<path d="M190 300 Q300 340 410 300" fill="none" stroke="#ef3b2c" stroke-width="12"/>')

# p5 the Owl looked up at the stars above; he sang with a small guitar
P["p5"] = svg(NIGHT, sky() + moon(80, 90, 34) + sea(470) + boat(300, 520, .95, owl(-60, -150, .62) + guitar(-20, -140, .7, 30) + kitty(110, -60, .52))
    + notes([(380, 220, .9), (450, 180, .8), (520, 230, .9)], "#ffd23f"))

# p6 "Oh, lovely Kitty, oh Kitty, my love. What a beautiful Kitty you are."
P["p6"] = svg(NIGHT, sky() + sea(470) + boat(300, 520, .95, owl(-70, -150, .62) + guitar(-30, -140, .7, 30) + kitty(100, -60, .54))
    + part("bob", heart(150, 160, .7) + heart(260, 110, .5) + heart(380, 150, .6)) + notes([(480, 220, .8), (540, 170, .7)], "#ffd23f"))

# p7 Kitty said to the Owl, "You're such a nice fowl. And how wonderfully sweet you sing."
P["p7"] = svg("#ffe6f0", f'<rect width="600" height="600" fill="#ffe6f0"/>' + sea(500, "#3aa0dc", "#6fc4f0") + boat(300, 560, 1.05, owl(110, -150, .7) + kitty(-100, -60, .64))
    + notes([(120, 180, .8), (500, 120, .8)], "#7c4dff") + heart(300, 120, .6))

# p8 Then the lovely Kitty said, "I think we should wed. But what shall we do for a ring?"
P["p8"] = svg("#ffe6f0", f'<rect width="600" height="600" fill="#ffe6f0"/>' + sea(500) + boat(260, 560, 1.05, owl(100, -150, .66) + kitty(-110, -60, .64))
    + think(200, 130, 230, 170, ring(200, 140, 1.4), (150, 360)))

# p9 they then sailed away for a year and a day to the land where the Pong-tree grows
P["p9"] = svg(DAY, sky(DAY, False) + sun(80, 80, 36) + f'<path d="M300 420 L380 300 L440 380 L500 280 L600 420 Z" fill="#9aa9c8" {O}/>' + island(440, 440, 360) + pongtree(460, 420, .9)
    + sea(440) + boat(170, 520, .7, owl(-80, -150, .62) + kitty(90, -60, .56)))

# p10 there in the wood a piggy-wig stood; she had a ring at the end of her nose
P["p10"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/>' + tree(90, 470, .8) + tree(510, 460, .7) + f'<rect y="470" width="600" height="140" fill="#8bd46a" {O}/>'
    + piggy(170, 580, 1.0) + nosering(345, 466, 1.1) + owl(490, 430, .5) + kitty(560, 600, .42))

# p11 "Will you trade the ring for a wig?" Said the fat piggy, "I will."
P["p11"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/>' + f'<rect y="470" width="600" height="140" fill="#8bd46a" {O}/>'
    + piggy(150, 580, .9) + nosering(305, 478, 1) + owl(480, 430, .5) + wig(425, 400, .55) + kitty(565, 600, .4))

# p12 they got married the next day by the turkey who lived on the hill
P["p12"] = svg("#d8f2ff", f'<rect width="600" height="600" fill="#d8f2ff"/>' + sun(520, 80, 34) + f'<path d="M-10 470 Q300 320 610 470 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + liveturkey(300, 470, .9) + owl(130, 470, .6) + tophat(130, 376, .7) + kitty(480, 590, .55) + part("twinkle", heart(300, 110, .6)) + flower(560, 600, .8, "#ff5fa2", 60) + flower(40, 600, .8, "#ffd23f", 60))

# p13 they dined on sweet peas and sharp, smelly cheese, with a funny-shaped spoon
P["p13"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/><rect y="460" width="600" height="150" fill="#8bd46a" {O}/>'
    + owl(120, 420, .6) + kitty(480, 560, .55) + f'<path d="M150 520 H450 L470 580 H130 Z" fill="#ef4b3c" {O}/>' + peas(230, 540, 1) + cheese(370, 556, .9) + funnyspoon(300, 566, .6, 90))

# p14 hand in hand they danced in the sand by the light of the moon
P["p14"] = svg(NIGHT, sky() + moon(300, 100, 50) + sea(380) + f'<path d="M-10 430 Q300 400 610 430 V610 H-10 Z" fill="#f2d98a" {O}/>'
    + part("tilt", owl(250, 460, .62)) + part("tilt", kitty(360, 580, .6)) + notes([(80, 240, .8), (520, 240, .8)], "#ffd23f"))

save("the-owl-and-the-pussycat", P)

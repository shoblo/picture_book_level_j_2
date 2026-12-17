"""Ants, Ants, and More Ants — new pictures for Picture books 8th.
Friendly cartoon ants (our own: round head, thorax, abdomen, six bent legs, two elbowed antennae):
a trail through a yard, a labelled ant, ants in five colours, a big ant beside a paper clip and a tiny one in a
magnifier, a jaws close-up, a cut-away nest, the queen with her eggs, nurses, food-carriers and a soldier, and
two kids watching an ant farm.  Moving parts: antennae wiggle (wag), legs/trails march (bob), eyes blink."""
from b8lib import *

def ant8(x, y, s=1, c="#2b2b2b", rot=0, jaws=False, carry="", big_head=False, crown=False):
    """an ant from the side, facing right, legs on y; carry: svg drawn above its head (in ant coords)"""
    hr = 34 if big_head else 26
    legs = "".join(f'<path d="M{lx} -40 L{lx + dx} -60 L{lx + dx * 2} 0" fill="none" stroke="{K}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>' for lx, dx in ((-6, -22), (4, 0), (14, 24)))
    far = "".join(f'<path d="M{lx + 10} -42 L{lx + 10 + dx} -64 L{lx + 10 + dx * 2} -4" fill="none" stroke="#6b6b6b" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>' for lx, dx in ((-6, -22), (4, 0), (14, 24)))
    g = (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + part("bob", far, "50% 100%") + part("bob", legs, "50% 100%")
         + f'<ellipse cx="-70" cy="-48" rx="44" ry="32" fill="{c}" {O4}/><ellipse cx="-80" cy="-58" rx="14" ry="7" fill="#fff" opacity=".45"/>'
         + f'<circle cx="-24" cy="-44" r="8" fill="{c}" {O4}/><ellipse cx="6" cy="-46" rx="26" ry="16" fill="{c}" {O4}/>'
         + f'<circle cx="{40 + hr - 26}" cy="{-56 - (hr - 26)}" r="{hr}" fill="{c}" {O4}/>'
         + part("wag", f'<path d="M{48 + hr - 26} {-78 - hr + 26} L60 -116 L92 -126 M{56 + hr - 26} {-74 - hr + 26} L80 -104 L110 -104" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>', "30% 90%")
         + part("blink", f'<circle cx="{50 + hr - 26}" cy="{-62 - (hr - 26)}" r="9" fill="#fff" {O4}/><circle cx="{53 + hr - 26}" cy="{-62 - (hr - 26)}" r="4.5" fill="{K}"/>', "50% 50%")
         + f'<path d="M{48 + hr - 26} {-44 - (hr - 26) * .5:.0f} q8 6 16 0" fill="none" stroke="{K}" stroke-width="3"/>')
    if jaws:
        g += f'<path d="M{60 + hr} -48 q22 -6 26 10 q-12 -4 -20 6 Z M{58 + hr} -34 q24 4 22 22 q-10 -8 -22 -4 Z" fill="#8a5626" {O4}/>'
    if crown:
        g += f'<path d="M30 -82 L32 -108 L44 -94 L54 -112 L64 -94 L76 -106 L76 -80 Z" fill="#ffd23f" {O4}/>'
    return g + carry + '</g>'

def crumb(c="#f2c46a", w=1):
    return f'<path d="M24 -78 Q30 -124 80 -118 Q112 -100 92 -80 Q60 -70 24 -78 Z" transform="scale({w})" fill="{c}" {O4}/>'

def leafbit():
    return f'<path d="M30 -80 Q50 -160 120 -140 Q110 -90 30 -80 Z" fill="#5bbf4a" {O4}/><path d="M36 -84 Q70 -116 110 -136" stroke="#3f9a3a" stroke-width="3" fill="none"/>'

def egg(x, y, rot=0, s=1):
    return f'<ellipse transform="translate({x} {y}) rotate({rot}) scale({s})" rx="16" ry="10" fill="#fffbe8" {O4}/>'

def yard(sky="#dff3ff"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + cloud(470, 80, .8)
            + f'<rect x="300" y="60" width="300" height="300" fill="#ffe2b0" {O}/><rect x="340" y="110" width="140" height="120" rx="8" fill="#cfeaff" {O}/><path d="M410 110 V230 M340 170 H480" stroke="{K}" stroke-width="6"/>'
            + tree(120, 380, .9) + f'<path d="M-10 360 Q300 340 610 360 V610 H-10 Z" fill="#8bd46a" {O}/>'
            + "".join(f'<path d="M{gx} 600 q6 -40 12 0 q6 -30 12 0" fill="#5bbf4a" stroke="{K}" stroke-width="3"/>' for gx in range(10, 600, 70)))

def nest_bg(gy=230):
    return (f'<rect width="600" height="{gy}" fill="#dff3ff"/>' + cloud(480, 60, .7)
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#c98d55"/><path d="M190 {gy} Q300 {gy - 130} 410 {gy} Z" fill="#d9a066" {O}/>'
            + f'<path d="M0 {gy} H600" stroke="{K}" stroke-width="6"/><ellipse cx="300" cy="{gy - 100}" rx="16" ry="10" fill="#5a3a1a"/>')

def tunnel(d, w=46):
    return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{w + 10}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#7a4e2a" stroke-width="{w}" stroke-linecap="round"/>'

def room_(cx, cy, rx=80, ry=46):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx + 5}" ry="{ry + 5}" fill="{K}"/><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#7a4e2a"/>'

def paperclip(x, y, s=1):
    d = "M0 0 H200 A30 30 0 0 1 200 60 H20 A18 18 0 0 1 20 24 H180"
    return f'<path transform="translate({x} {y}) scale({s})" d="{d}" fill="none" stroke="{K}" stroke-width="14" stroke-linecap="round"/><path transform="translate({x} {y}) scale({s})" d="{d}" fill="none" stroke="#c8d0da" stroke-width="7" stroke-linecap="round"/>'

def magnifier(x, y, r, inner, cid, handle=(1, 1)):
    hx, hy = handle
    return (f'<path d="M{x + hx * r * .7:.0f} {y + hy * r * .7:.0f} l{hx * r * .8:.0f} {hy * r * .8:.0f}" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M{x + hx * r * .7:.0f} {y + hy * r * .7:.0f} l{hx * r * .8:.0f} {hy * r * .8:.0f}" stroke="#ef4b3c" stroke-width="18" stroke-linecap="round"/>'
            f'<clipPath id="{cid}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><circle cx="{x}" cy="{y}" r="{r}" fill="#f4fbff"/><g clip-path="url(#{cid})">{inner}</g>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{K}" stroke-width="10"/><path d="M{x - r * .6:.0f} {y - r * .3:.0f} q{r * .2:.0f} {-r * .35:.0f} {r * .55:.0f} {-r * .4:.0f}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>')

def label(x, y, word, tx, ty):
    return f'<path d="M{x} {y} L{tx} {ty}" stroke="{K}" stroke-width="4"/><circle cx="{tx}" cy="{ty}" r="6" fill="{K}"/>' + text(x, y - 8 if y < ty else y + 30, word, 34, "#7c4dff")

P = {}
# cover: an ant hill with a busy line of ants carrying crumbs and a leaf
P["cover"] = svg("#dff3ff", nest_bg(330) + ant8(100, 410, .65, carry=crumb()) + ant8(470, 410, .65, "#c0582b", carry=leafbit())
    + ant8(290, 480, .7, carry=crumb("#ff8fb1")) + ant8(110, 570, .65, "#c0582b") + ant8(460, 575, .65, carry=crumb()))

# p3 Ants everywhere: a trail across the grass, up the tree trunk and through the window of the house
trail = (ant8(40, 560, .45) + ant8(130, 540, .45) + ant8(220, 520, .45, carry=crumb()) + ant8(320, 500, .45) + ant8(420, 480, .45, carry=crumb("#ff8fb1"))
         + ant8(128, 330, .4, rot=-90) + ant8(128, 250, .4, rot=-90) + ant8(400, 330, .38, rot=-20) + ant8(450, 305, .38, rot=-20))
P["p3"] = svg("#dff3ff", yard() + trail)

# p4 What do ants look like?  one big ant with its three body parts and six legs labelled
P["p4"] = svg("#fffbe8", f'<rect width="600" height="600" fill="#fffbe8"/><rect y="470" width="600" height="130" fill="#e8d6a8"/>' + ant8(310, 470, 2.25)
    + label(120, 160, "abdomen", 150, 340) + label(320, 120, "thorax", 322, 360) + label(500, 150, "head", 430, 320) + text(300, 560, "6 legs", 40, "#ef4b3c"))

# p5 ants can be black, brown, red, green or yellow
P["p5"] = svg("#f4f0ff", f'<rect width="600" height="600" fill="#f4f0ff"/>' + "".join(f'<rect x="0" y="{y}" width="600" height="8" fill="#e2d8ff"/>' for y in (200, 380, 560))
    + ant8(120, 200, .85) + ant8(360, 200, .85, "#8a5626") + ant8(90, 380, .85, "#ef3b2c") + ant8(330, 380, .85, "#3fbf7f") + ant8(220, 560, .85, "#ffd23f"))

# p6 tiny or large: a big ant beside a paper clip; a tiny ant in a magnifier; a strong ant lifts a big crumb
P["p6"] = svg("#fff4e6", f'<rect width="600" height="600" fill="#fff4e6"/><rect y="430" width="600" height="170" fill="#e0b48a"/><path d="M0 430 H600" stroke="#000" stroke-width="5"/>'
    + paperclip(40, 120, 1) + ant8(170, 300, 1.05) + '<path d="M40 210 V300 M300 210 V300" stroke="#7c4dff" stroke-width="4" stroke-dasharray="8 8"/>'
    + magnifier(470, 230, 90, ant8(480, 250, .22), "tinyant") + ant8(300, 540, .8, carry=crumb("#f2c46a", 1.5)))

# p7 big, strong jaws cut a leaf
bigleaf = f'<path d="M260 560 Q300 300 560 260 Q600 460 400 560 Z" fill="#5bbf4a" {O}/><path d="M300 540 Q420 400 550 280" fill="none" stroke="#3f9a3a" stroke-width="6"/><path d="M300 360 q30 -20 30 20 q-20 30 -30 -20" fill="#e8ffe0" {O4}/>'
P["p7"] = svg("#eef9ff", f'<rect width="600" height="600" fill="#eef9ff"/>' + bigleaf + ant8(200, 500, 1.9, jaws=True, big_head=True)
    + part("bob", f'<path d="M330 300 l10 -16 M346 316 l18 -8" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'))

# p8 Groups of ants: a cut-away nest, a hill on top and tunnels and rooms under the ground
tun = tunnel("M300 230 Q300 300 220 340 Q150 380 160 450") + tunnel("M300 260 Q380 320 420 380 Q450 450 400 520") + room_(170, 470) + room_(410, 520) + room_(470, 360, 70, 40)
P["p8"] = svg("#dff3ff", nest_bg() + tun + ant8(260, 330, .4, rot=30) + ant8(380, 350, .4, rot=50) + ant8(150, 495, .4) + ant8(420, 545, .4, "#2b2b2b") + ant8(380, 130, .5, carry=crumb()))

# p9 the queen ant (big, with a little crown) lays all the eggs in her room
P["p9"] = svg("#5a3a1e", f'<rect width="600" height="600" fill="#8a5a32"/>' + room_(300, 330, 270, 200)
    + ant8(330, 380, 1.7, "#3a2a20", crown=True) + "".join(egg(x, y, r) for x, y, r in ((60, 420, 10), (95, 440, -20), (80, 400, 30), (520, 440, 0), (490, 460, 20), (540, 410, -30), (120, 470, 0)))
    + ant8(130, 300, .5, "#8a5626") + ant8(400, 520, .5, "#8a5626"))

# p10 workers carry the eggs and babies, others bring food; a soldier with a big head guards the door
nurse = ant8(120, 330, .7, "#8a5626", carry=f'<ellipse cx="80" cy="-110" rx="26" ry="16" fill="#fffbe8" {O4}/>')
food = ant8(320, 560, .7, "#8a5626", carry=crumb())
babies = "".join(egg(x, y, r, 1.2) for x, y, r in ((300, 300, 10), (340, 310, -10), (320, 280, 0)))
P["p10"] = svg("#dff3ff", nest_bg(200) + tunnel("M300 200 Q320 260 360 300 Q420 360 400 440") + room_(140, 320, 120, 60) + room_(360, 330, 90, 50) + room_(330, 540, 180, 50)
    + nurse + babies + food + ant8(230, 190, .8, "#ef3b2c", jaws=True, big_head=True) + text(470, 120, "Guard!", 40, "#ef3b2c"))

# p11 Watching Ants: Mia and Leo watch an ant farm through a magnifying glass
farm = (f'<rect x="170" y="250" width="290" height="240" rx="10" fill="#bfe6ff" {O}/><rect x="186" y="320" width="258" height="156" fill="#d9a066"/>'
        + tunnel("M230 320 Q240 380 300 400 Q360 420 380 460", 22) + tunnel("M380 320 Q370 360 330 380", 22)
        + f'<rect x="150" y="480" width="330" height="30" rx="8" fill="#3fbf7f" {O}/><rect x="170" y="236" width="290" height="20" rx="6" fill="#ef4b3c" {O4}/>'
        + ant8(260, 388, .18) + ant8(350, 430, .18) + ant8(360, 350, .18))
P["p11"] = svg("#fff1f6", room("#fff1f6", "#e0b48a", 470) + bust("mia", 78, 400, .72, expr="happy") + bust("leo", 528, 400, .72, expr="happy")
    + f'<rect x="-10" y="500" width="620" height="110" fill="#c9a77a" {O}/>' + farm + magnifier(320, 160, 60, ant8(345, 190, .35), "watchmag", (-1, 1)))

save("ants-ants-and-more-ants", P)

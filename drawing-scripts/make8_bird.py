"""This Is a Bird — new pictures for Picture books 8th (the book uses photos; these are new drawings).
Each page shows one bird in its own place, plus a small height card in the corner: the bird's black shape
next to a gray emperor-penguin shape, as the book does, so children can compare sizes.
Birds: a red-headed finch (animals.bird), an emperor penguin (penguin8 from make8_penny, no scarf or hat, with
a yellow neck patch), a pelican and a turkey vulture and a hummingbird (drawn here), a white chicken (b3lib
hen), a brown mallard hen (b5lib duck recoloured), a long-tailed brown thrasher and a red crested cardinal
(animals.bird).  Moving parts: eyes blink, wings flap, tails wag, ripples bob, flowers sway."""
from b8lib import *
import animals as A

penguin8 = borrow8("make8_penny.py", ["penguin8", "face", "scarf", "bobblehat"], BODY="#2b2b3b", BELLY="#ffffff", BEAK="#ff9f1c")["penguin8"]

def card(sil, frac):
    """the corner size card: gray penguin shape and the bird's black shape scaled to frac of the penguin"""
    peng = f'<path d="M0 -150 Q-36 -150 -40 -110 Q-54 -60 -40 -10 H40 Q54 -60 40 -110 Q36 -150 0 -150 Z" fill="#d0d4d8"/>'
    return (f'<g transform="translate(470 440)"><rect x="-10" y="-170" width="130" height="180" rx="14" fill="#fff" {O}/>'
            f'<g transform="translate(50 0)">{peng}<g transform="scale({frac})">{sil}</g></g>'
            + "".join(f'<path d="M110 {-10 - k * 36} h-12" stroke="{K}" stroke-width="3"/>' for k in range(5)) + "</g>")

def sil_bird():
    return f'<path d="M-40 -10 Q-40 -60 0 -70 Q30 -110 50 -80 L70 -76 L50 -66 Q50 -20 10 -10 Z" fill="{K}"/>'

def scene(sky="#d8f2ff", ground="#8bd46a", gy=470):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + sun(520, 70, 30) + cloud(150, 70, .7)
            + f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="{ground}" {O}/>')

def branch(x0, y0, x1, y1, w=30):
    return f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{K}" stroke-width="{w + 10}" stroke-linecap="round"/><path d="M{x0} {y0} L{x1} {y1}" stroke="#9a6235" stroke-width="{w}" stroke-linecap="round"/>'

def pelican(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-20 0 V-60 M20 0 V-60" stroke="#ff9f1c" stroke-width="10"/><path d="M-40 0 h30 M10 0 h30" stroke="#ff9f1c" stroke-width="10"/>'
            f'<ellipse cx="0" cy="-120" rx="90" ry="70" fill="#fff" {O}/>' + part("wag", f'<path d="M-80 -140 Q-10 -170 40 -110 Q-20 -80 -90 -100 Z" fill="#e6ecf2" {O4}/>', "100% 50%")
            + f'<path d="M50 -150 Q60 -230 40 -270" fill="none" stroke="{K}" stroke-width="44" stroke-linecap="round"/><path d="M50 -150 Q60 -230 40 -270" fill="none" stroke="#fff" stroke-width="32" stroke-linecap="round"/>'
            f'<circle cx="44" cy="-286" r="34" fill="#fff" {O}/><path d="M70 -296 L210 -250 L200 -236 L70 -280 Z" fill="#ffb627" {O4}/><path d="M76 -276 Q140 -200 200 -238 L72 -270 Z" fill="#ffd27a" {O4}/>'
            + part("blink", f'<circle cx="56" cy="-296" r="6" fill="{K}"/>') + "</g>")

def vulture(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 0 V-40 M14 0 V-40" stroke="#e8c8b0" stroke-width="10"/>'
            f'<path d="M-70 -60 Q-90 -220 0 -240 Q90 -220 70 -60 Q0 -30 -70 -60 Z" fill="#2b2626" {O}/>' + part("flap", f'<path d="M-60 -200 Q-120 -120 -70 -40 Q-50 -120 -40 -190 Z" fill="#3d3636" {O4}/>', "100% 0%")
            + f'<path d="M-30 -230 Q0 -250 30 -230" fill="none" stroke="#3d3636" stroke-width="18"/><circle cx="6" cy="-266" r="30" fill="#d04a3a" {O}/>'
            f'<path d="M30 -276 Q60 -276 56 -246 Q50 -256 32 -254 Z" fill="#f2ead8" {O4}/>' + part("blink", f'<circle cx="16" cy="-274" r="5" fill="{K}"/>') + "</g>")

def hummingbird(x, y, s=1):
    wings = part("flap", f'<ellipse cx="-20" cy="-70" rx="22" ry="60" fill="#d8eef8" fill-opacity=".8" {O4} transform="rotate(-30 -20 -70)"/>', "50% 100%")
    return (f'<g transform="translate({x} {y}) scale({s})">{wings}<ellipse cx="0" cy="0" rx="44" ry="30" fill="#7aa86a" {O}/><ellipse cx="10" cy="10" rx="26" ry="16" fill="#e6ecef"/>'
            f'<path d="M-40 6 L-90 20 L-80 34 Z" fill="#5a6a5a" {O4}/><circle cx="36" cy="-24" r="22" fill="#5a6a5a" {O}/><path d="M24 -10 Q40 30 70 6 Q50 -10 40 -6 Z" fill="#a04ad0" {O4}/>'
            f'<path d="M56 -28 L130 -20" stroke="{K}" stroke-width="5" stroke-linecap="round"/>' + part("blink", f'<circle cx="44" cy="-30" r="4" fill="{K}"/>') + "</g>")

def flower(x, y, c="#c07ae0", s=1):
    petals = "".join(f'<ellipse cx="0" cy="-16" rx="9" ry="16" fill="{c}" {O4} transform="rotate({a})"/>' for a in range(0, 360, 60))
    return f'<path d="M{x} {y} v{120 * s}" stroke="#3fae49" stroke-width="7"/><g transform="translate({x} {y}) scale({s})">{petals}<circle r="8" fill="#ffd23f" {O4}/></g>'

def thrasher(x, y, s=1):
    spots = "".join(f'<path d="M{dx} {dy} l4 -8 l4 8 Z" fill="#5a3a24"/>' for dx, dy in ((10, 0), (30, 10), (20, 26), (40, 30), (4, 20)))
    return A.bird(x, y, s, "#b0622a", "#f2e2c4", "#8a4a1a", "#3d2a1a", tail="long") + f'<g transform="translate({x} {y}) scale({s})">{spots}<path d="M86 -74 L150 -58 L86 -50 Z" fill="#3d2a1a" stroke="{K}" stroke-width="4"/><circle cx="58" cy="-72" r="4" fill="#ffd23f"/></g>'

P = {}
# cover: a robin-like bird on a branch with the big title idea: all birds have feathers and beaks
P["cover"] = svg("#e8f6d8", f'<rect width="600" height="600" fill="#e8f6d8"/>' + branch(40, 520, 560, 440) + A.bird(300, 390, 1.5, "#8a6a4a", "#ff8a3a", "#6a4a2a", "#3d2a1a"))

# p3 this is a bird: all birds have feathers and beaks, but all birds are different, too (a red-headed finch)
P["p3"] = svg("#e8f0e0", f'<rect width="600" height="600" fill="#e8f0e0"/>' + branch(60, 600, 420, 160, 40) + A.bird(330, 300, 1.2, "#a07a5a", "#ef6a4a", "#7a5a3a", "#5a4a3a", head="#e0503a"))

# p4 emperor penguin: long sharp beak, black and white feathers
ice = scene("#dff3ff", "#f4fbff", 480)
patch = f'<g transform="translate(260 570) scale(1.3)"><path d="M-40 -230 Q-56 -210 -50 -190 Q-30 -200 -26 -224 Z M40 -230 Q56 -210 50 -190 Q30 -200 26 -224 Z" fill="#ffd23f"/></g>'
P["p4"] = svg("#dff3ff", ice + penguin8(260, 570, 1.3, "", "happy", "down") + patch + card(f'<path d="M0 -150 Q-36 -150 -40 -110 Q-54 -60 -40 -10 H40 Q54 -60 40 -110 Q36 -150 0 -150 Z" fill="{K}"/>', 1.0))

# p5 pelican: long hooked beak, white feathers
water = scene("#d8f2ff", "#5ab8e6", 430) + part("bob", "".join(f'<path d="M{x} {y} q20 -10 40 0" fill="none" stroke="#fff" stroke-width="5"/>' for x, y in ((40, 500), (300, 560), (380, 470))))
P["p5"] = svg("#d8f2ff", water + f'<ellipse cx="200" cy="560" rx="140" ry="30" fill="#a89f94" {O}/>' + pelican(180, 550, .9) + card(sil_bird(), .62))

# p6 turkey vulture: sharp hooked beak, black feathers
P["p6"] = svg("#d8eaff", f'<rect width="600" height="600" fill="#d8eaff"/>' + cloud(450, 90, .8) + branch(20, 520, 380, 480, 36) + vulture(200, 490, 1.0) + card(sil_bird(), .55))

# p7 chicken: short sharp beak, white feathers
P["p7"] = svg("#e8f6d8", scene("#e8f6d8", "#b8a070") + hen(230, 560, 1.8, c="#ffffff") + card(sil_bird(), .3))

# p8 mallard duck: long flat beak, brown feathers (by the pond)
pond = scene() + f'<ellipse cx="420" cy="560" rx="200" ry="50" fill="#5ab8e6" {O}/>'
P["p8"] = svg("#d8f2ff", pond + duck(220, 560, 1.6, c="#a07040", head="#8a6a4a") + card(sil_bird(), .3))

# p9 thrasher: long curved beak, brown feathers
P["p9"] = svg("#e8f0e0", f'<rect width="600" height="600" fill="#e8f0e0"/>' + tree(470, 600, 1.1) + branch(-10, 470, 360, 420, 36) + thrasher(190, 360, 1.1) + card(sil_bird(), .2))

# p10 cardinal: short sharp beak, red feathers
snowy = f'<rect width="600" height="600" fill="#eef4f8"/>' + branch(40, 560, 520, 300, 34) + branch(300, 430, 560, 520, 22)
P["p10"] = svg("#eef4f8", snowy + A.bird(300, 330, 1.2, "#e03a2a", "#ef5a3a", "#b8281a", "#ffb627", crest="#e03a2a", mask=True) + card(sil_bird(), .18))

# p11 Costa's hummingbird: long thin beak; purple, green and gray feathers (at a flower)
P["p11"] = svg("#cfe8ff", f'<rect width="600" height="600" fill="#cfe8ff"/>' + flower(420, 330, "#c07ae0", 1.6) + flower(500, 400, "#ff8fb1", 1.2) + hummingbird(240, 300, 1.5) + card(sil_bird(), .1))

# p12 in some ways all birds are the same — beaks and feathers — but all birds are different, too
P["p12"] = svg("#fff4d6", f'<rect width="600" height="600" fill="#fff4d6"/>' + branch(-10, 260, 610, 220, 26)
    + A.bird(120, 170, .6, "#e03a2a", "#ef5a3a", "#b8281a", "#ffb627", crest="#e03a2a", mask=True) + A.bird(300, 160, .6, "#2f9be1", "#cfeaff", "#1f6ab0") + thrasher(470, 150, .55)
    + f'<path d="M-10 520 H610 V610 H-10 Z" fill="#8bd46a" {O}/>' + penguin8(120, 560, .8, "", "happy", "down") + pelican(300, 560, .62) + hen(470, 560, 1.1, c="#ffffff"))

save("this-is-a-bird", P)

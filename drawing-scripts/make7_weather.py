"""How Is the Weather Today? — new pictures for Picture books 7th.
Zoe (roster girl with red hair) watches the weather forecaster on TV with her little white dog, then dresses
for each season: a yellow raincoat to fish with Dad in a spring shower, playing indoors in a summer storm,
a hot day at the beach, a cool windy fall day with a kite, a cold icy winter day in hat and coat, and a snowy
day making a snowman.  The last page shows her in all four seasons.  Leaf and snow helpers are borrowed from
make6_seasons.py, the round tree from make7_seasons.py, the rod from make6_grandpa.py and the beach ball from make6_bearkangaroo.py.
Moving parts: eyes blink, rain and snow fall (drift), leaves and the kite sway, the TV sun twinkles."""
from b7lib import *

_s = borrow7("make6_seasons.py", ["falling_leaves", "snowflakes", "bare_tree"], fleaf=borrow6("make_fall.py", ["leaf"])["leaf"])
falling_leaves, snowflakes, bare_tree = (_s[k] for k in ("falling_leaves", "snowflakes", "bare_tree"))
crown_tree = borrow7("make7_seasons.py", ["crown_tree"])["crown_tree"]
rod = borrow7("make6_grandpa.py", ["rod"])["rod"]
beachball = borrow7("make6_bearkangaroo.py", ["ball"])["ball"]

def zoe(x, y, s=.6, look="spring", expr="happy", wave=False):
    """Zoe dressed for the weather"""
    if look == "rain":
        return person("zoe", x, y, s, expr, wave=wave, hat=f'<path d="M-110 -30 Q-100 -130 0 -132 Q100 -130 110 -30 Q140 -20 150 0 H-150 Q-140 -20 -110 -30 Z" fill="#ffd23f" {O}/>',
                      wear=("shirt", "pants", "shoes", "jacket"), colors=dict(jacket="#ffd23f", shirt="#ffd23f", pants="#2f5bd9", shoes="#3fbf7f"))
    if look == "home":
        return person("zoe", x, y, s, expr, wave=wave, colors=dict(shirt="#b06cff", pants="#ff8fb1", shoes="#fff"))
    if look == "beach":
        return person("zoe", x, y, s, expr, wave=wave, wear=("shirt", "shorts"), colors=dict(shirt="#2ec4b6", shorts="#2ec4b6"))
    if look == "fall":
        return person("zoe", x, y, s, expr, wave=wave, wear=("shirt", "pants", "shoes", "jacket"), colors=dict(jacket="#ef8a1f", shirt="#fff", pants="#3d4b5c", shoes="#7a4a22"))
    if look == "winter":
        hat = f'<g transform="scale(1.45)">{b_beanie("#ef3b2c", "#fff")}</g>'
        return person("zoe", x, y, s, expr, wave=wave, hat=hat, wear=("shirt", "pants", "shoes", "jacket"), over=scarf("#2f9be1"),
                      colors=dict(jacket="#3fbf7f", shirt="#3fbf7f", pants="#3d4b5c", shoes="#5a3a24"))
    return person("zoe", x, y, s, expr, wave=wave, wear=("shirt", "shorts", "shoes"), colors=dict(shirt="#ffd23f", shorts="#3f6fb5", shoes="#ef4b3c"))

def pup(x, y, s=.4, flip=False):
    return standdog(x, y, s, flip, 0, "#c9783a")

def tv(x, y, s=1, inner=""):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-150" y="-230" width="300" height="200" rx="20" fill="#3d4b5c" {O}/><rect x="-130" y="-212" width="260" height="164" rx="10" fill="#bfe6ff" {O4}/>'
            f'<clipPath id="tvscr"><rect x="-130" y="-212" width="260" height="164" rx="10"/></clipPath><g clip-path="url(#tvscr)">{inner}</g>'
            f'<rect x="-120" y="-30" width="240" height="30" fill="#7a4a22" {O4}/></g>')

def rain(x0=0, x1=600, y0=60, y1=440, n=26, seed=3):
    r = random.Random(seed)
    drops = [(r.randint(x0, x1), r.randint(y0, y1)) for _ in range(n)]
    return part("drift", "".join(f'<path d="M{x} {y} l-8 22" stroke="#5ab8e6" stroke-width="5" stroke-linecap="round"/>' for x, y in drops))

def cloud(x, y, s=1, c="#9aa8b8"):
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="{c}" {O}/>' for dx, dy, r in ((-70, 10, 50), (0, -20, 64), (70, 10, 50))) + f'<rect x="-120" y="10" width="240" height="50" rx="25" fill="{c}"/><path d="M-118 58 H118" stroke="{K}" stroke-width="6"/></g>'

def bolt(x, y, s=1):
    return part("twinkle", f'<path d="M{x} {y} l-30 70 h30 l-24 70 l70 -96 h-32 l26 -44 Z" fill="#ffd23f" stroke="{K}" stroke-width="5" stroke-linejoin="round" transform="scale({s})"/>')

def windgust(x, y, s=1):
    return part("drift", f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 H140 Q180 0 170 -30 Q160 -50 140 -36" fill="none" stroke="#7c9cf0" stroke-width="10" stroke-linecap="round"/>'
                f'<path d="M30 40 H190 Q230 40 220 70" fill="none" stroke="#7c9cf0" stroke-width="10" stroke-linecap="round"/></g>')

def kite(x, y, s=1):
    return part("tilt", f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -70 L50 0 L0 80 L-50 0 Z" fill="#ef4b3c" {O}/><path d="M0 -70 V80 M-50 0 H50" stroke="{K}" stroke-width="4"/>'
                f'<path d="M0 80 q20 30 0 60 q-20 30 0 60" fill="none" stroke="{K}" stroke-width="3"/>' + "".join(f'<path d="M{-10 + 20 * (k % 2)} {110 + k * 30} l10 -8 l10 8 Z" fill="#ffd23f" {O4}/>' for k in range(3)) + '</g>', "50% 100%")

def snowman(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-90" r="90" fill="#fff" {O}/><circle cx="0" cy="-230" r="66" fill="#fff" {O}/><circle cx="0" cy="-340" r="50" fill="#fff" {O}/>'
            f'<circle cx="-16" cy="-350" r="6" fill="{K}"/><circle cx="16" cy="-350" r="6" fill="{K}"/><path d="M0 -338 L40 -330 L0 -326 Z" fill="#ff8a1f" {O4}/>'
            f'<path d="M-50 -380 H50 V-400 H-50 Z" fill="#7c4dff" {O4}/><path d="M-30 -400 Q0 -460 30 -400 Z" fill="#7c4dff" {O4}/><path d="M-62 -230 L-130 -280 M62 -230 L130 -280" stroke="#7a4a22" stroke-width="8"/>'
            + "".join(f'<circle cx="0" cy="{cy}" r="7" fill="{K}"/>' for cy in (-250, -220, -190)) + '</g>')

def quarter(x, y, bg, inner, cid):
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="285" height="285" rx="18"/></clipPath><g clip-path="url(#{cid})"><rect x="{x}" y="{y}" width="285" height="285" fill="{bg}"/>{inner}</g>'
            f'<rect x="{x}" y="{y}" width="285" height="285" rx="18" fill="none" {O}/>')

def window_room(wall="#fff1d6", floor="#e0b46a", outside=""):
    return (f'<rect width="600" height="600" fill="{wall}"/><rect x="330" y="60" width="220" height="200" rx="8" fill="#bfe6ff" {O}/>'
            f'<clipPath id="wroom"><rect x="334" y="64" width="212" height="192"/></clipPath><g clip-path="url(#wroom)">{outside}</g><path d="M440 60 V260 M330 160 H550" stroke="{K}" stroke-width="6"/>'
            f'<rect y="440" width="600" height="160" fill="{floor}"/><path d="M0 440 H600" stroke="{K}" stroke-width="6"/>')

# the forecaster stands in the TV screen; the screen clip hides his legs
FORECASTER = person("ben", 0, 40, .4, "happy", wave=True, wear=("shirt", "pants", "shoes", "jacket"), colors=dict(jacket="#2f5bd9", shirt="#fff"))

P = {}
# cover: Zoe in the four seasons, one in each corner
P["cover"] = svg("#fff8e8", f'<rect width="600" height="600" fill="#fff8e8"/>'
    + quarter(10, 10, "#e0f4ff", f'<rect x="10" y="240" width="285" height="60" fill="#9ad66a"/>' + rain(20, 290, 30, 220, 12, 1) + zoe(150, 285, .38, "rain"), "wq1")
    + quarter(305, 10, "#bfe6ff", f'<rect x="305" y="240" width="285" height="60" fill="#f2d88a"/>' + sun(540, 60, 26) + zoe(445, 285, .38, "beach"), "wq2")
    + quarter(10, 305, "#ffe9c4", f'<rect x="10" y="540" width="285" height="60" fill="#c9b45a"/>' + falling_leaves([(60, 360, 10), (240, 400, 50)]) + zoe(150, 580, .38, "fall"), "wq3")
    + quarter(305, 305, "#dbe6f2", f'<rect x="305" y="540" width="285" height="60" fill="#fff"/>' + snowflakes([(340, 350), (560, 380), (520, 460)]) + zoe(445, 580, .38, "winter"), "wq4"))

# p3 every day Zoe watches the weather forecaster on TV, her dog beside her
P["p3"] = svg("#fff1d6", window_room(outside=sun(500, 120, 34)) + tv(170, 430, 1.0, f'<rect x="-130" y="-212" width="260" height="164" fill="#bfe6ff"/>' + f'<g transform="translate(-40 0)">{FORECASTER}</g>' + part("twinkle", sun(80, -150, 22)))
    + rug(380, 560, 200, 30, "#7c9cf0", "#fff") + zoe(400, 590, .5, "home", "lookup") + pup(520, 590, .38, True))

# p4 what will the weather be?  wind, rain and snow
P["p4"] = svg("#eef4ff", f'<rect width="600" height="600" fill="#eef4ff"/>' + windgust(40, 120, 1.1) + cloud(440, 120, .9) + rain(330, 560, 200, 380, 14, 2)
    + snowflakes([(80, 340), (160, 420), (240, 360), (120, 500)]) + zoe(400, 590, .5, "home", "lookup") + part("bob", text(520, 420, "?", 70, "#7c4dff")))

# p5 spring: warm showers, a yellow raincoat, fishing with Dad at the pond
pond = f'<ellipse cx="200" cy="500" rx="200" ry="60" fill="#5ab8e6" {O}/>'
P["p5"] = svg("#e0f4ff", f'<rect width="600" height="600" fill="#e0f4ff"/><rect y="420" width="600" height="180" fill="#9ad66a"/><path d="M0 420 H600" stroke="{K}" stroke-width="6"/>' + cloud(150, 80, .8) + cloud(450, 60, .7)
    + rain(0, 600, 160, 420, 24, 5) + pond + person("dad", 450, 590, .55, "happy", hat=f'<path d="M-110 -30 Q-100 -130 0 -132 Q100 -130 110 -30 Q140 -20 150 0 H-150 Q-140 -20 -110 -30 Z" fill="#3fbf7f" {O}/>')
    + zoe(330, 590, .45, "rain") + rod(320, 490, 180, 330) + f'<path d="M180 330 Q170 420 170 480" fill="none" stroke="{K}" stroke-width="3"/>')

# p6 summer: stormy outside, so Zoe plays in the house with her dog
P["p6"] = svg("#fff1d6", window_room("#ffe9a8", "#c98a4b", f'<rect x="330" y="60" width="220" height="200" fill="#6b7a99"/>' + cloud(440, 110, .5, "#4a5468") + bolt(470, 140, 1) + rain(340, 540, 140, 250, 10, 7))
    + rug(240, 560, 230, 34, "#ef4b3c", "#ffd23f") + zoe(200, 590, .5, "home", "happy") + pup(340, 585, .38, True)
    + f'<rect x="80" y="520" width="70" height="50" fill="#2f9be1" {O4}/><rect x="90" y="480" width="50" height="40" fill="#ffd23f" {O4}/>')

# p7 hot: Zoe builds a sandcastle at the beach
castle = f'<rect x="380" y="470" width="140" height="90" fill="#f2c96a" {O}/>' + "".join(f'<rect x="{x}" y="440" width="30" height="34" fill="#f2c96a" {O4}/>' for x in (380, 435, 490)) + f'<path d="M450 440 V400 L480 412 L450 424" fill="#ef4b3c" stroke="{K}" stroke-width="4"/>'
P["p7"] = svg("#bfe6ff", f'<rect width="600" height="600" fill="#bfe6ff"/>' + sun(520, 80, 46, True) + f'<rect y="300" width="600" height="120" fill="#3f86d0"/><rect y="400" width="600" height="200" fill="#f2d88a"/><path d="M0 400 H600" stroke="{K}" stroke-width="6"/>'
    + castle + zoe(220, 590, .52, "beach", "excited") + beachball(90, 540, 34) + f'<path d="M290 560 l30 -60" stroke="#ef4b3c" stroke-width="8"/>')

# p8 fall: cool and windy - leaves blow across the sky past an orange tree
P["p8"] = svg("#ffe9c4", f'<rect width="600" height="600" fill="#ffe9c4"/><rect y="460" width="600" height="140" fill="#c9b45a"/><path d="M0 460 H600" stroke="{K}" stroke-width="6"/>'
    + crown_tree(130, 460, .9, "#ff8a1f") + windgust(300, 160, 1) + falling_leaves([(260, 100, 10), (360, 260, -40), (480, 120, 60), (540, 320, 20), (300, 380, -20), (430, 420, 80), (200, 300, 30)]))

# p9 Zoe in her jacket flies her kite on a windy hill
P["p9"] = svg("#cfe6ff", f'<rect width="600" height="600" fill="#cfe6ff"/>' + smallcloud(150, 220, .9) + f'<path d="M-10 500 Q300 380 610 470 V610 H-10 Z" fill="#9ad66a" {O}/>'
    + kite(150, 130, .9) + f'<path d="M150 210 Q300 330 455 340" fill="none" stroke="{K}" stroke-width="3"/>' + zoe(430, 590, .55, "fall", "excited", wave=True) + windgust(30, 330, .7))

# p10 winter: cold and icy - Zoe in her hat, scarf and coat beside a frozen birdhouse
P["p10"] = svg("#dbe6f2", f'<rect width="600" height="600" fill="#dbe6f2"/>' + bare_tree(110, 450, .9) + f'<path d="M-10 450 Q300 420 610 450 V610 H-10 Z" fill="#fff" {O}/>'
    + f'<rect x="470" y="300" width="14" height="200" fill="#8a5a33" {O4}/><path d="M420 300 L477 240 L534 300 Z" fill="#ef6f6c" {O4}/><rect x="430" y="300" width="94" height="80" fill="#ffd27a" {O4}/><circle cx="477" cy="335" r="14" fill="{K}"/>'
    + "".join(f'<path d="M{x} 380 l6 26 l6 -26" fill="#cfeaff" stroke="{K}" stroke-width="3"/>' for x in (434, 460, 494, 512)) + zoe(300, 590, .58, "winter", "happy"))

# p11 snow! Zoe makes a snowman
P["p11"] = svg("#dbe6f2", f'<rect width="600" height="600" fill="#dbe6f2"/>' + "".join(pine(x, 450, .45, "#3f7f5a") for x in (40, 560)) + f'<path d="M-10 450 Q300 420 610 450 V610 H-10 Z" fill="#fff" {O}/>'
    + snowflakes([(60, 80), (200, 60), (340, 120), (480, 70), (560, 200), (130, 220), (420, 260)]) + snowman(220, 580, .85) + zoe(420, 590, .55, "winter", "excited", wave=True))

# p12 the weather changes with the seasons: four little pictures of Zoe in a row of seasons
strip = lambda k, x, bg, ground, look, extra: (f'<clipPath id="ws{k}"><rect x="{x}" y="60" width="140" height="480" rx="14"/></clipPath><g clip-path="url(#ws{k})"><rect x="{x}" y="60" width="140" height="480" fill="{bg}"/>'
                                                f'<rect x="{x}" y="440" width="140" height="100" fill="{ground}"/>{extra}{zoe(x + 70, 530, .4, look)}</g><rect x="{x}" y="60" width="140" height="480" rx="14" fill="none" {O}/>')
P["p12"] = svg("#fff8e8", f'<rect width="600" height="600" fill="#fff8e8"/>' + strip(1, 8, "#e0f4ff", "#9ad66a", "rain", rain(10, 140, 80, 300, 8, 9))
    + strip(2, 156, "#bfe6ff", "#f2d88a", "beach", sun(260, 110, 22)) + strip(3, 304, "#ffe9c4", "#c9b45a", "fall", falling_leaves([(330, 120, 10), (420, 200, 60)]))
    + strip(4, 452, "#dbe6f2", "#ffffff", "winter", snowflakes([(480, 110), (560, 180), (500, 260)])))

save("how-is-the-weather-today", P)

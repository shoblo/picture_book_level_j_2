"""The Three Little Pigs — new pictures for Picture books 7th.
Three standing pigs built on biped(): the straw pig wears a yellow T-shirt and a sun hat, the stick pig an
orange hoodie, the brick pig a teal builder's shirt and a red hard hat.  The wolf is a grey biped with pointy
ears, a long pale muzzle and a purple neckerchief (no coat).  Houses: a straw hut, a stick cabin and a red
brick house with a chimney.  Wind is drawn as curly lines with flying straws or sticks.
Moving parts: eyes blink, wind drifts, flying straws and sticks twinkle, the pigs' hands wave (bob)."""
from b7lib import *

PIG = ("#ffb3c1", "#ffd6de", "#e07a92")
WOLF = ("#8f9aa8", "#e6ebf0", "#5a6470")

def pighead(hat=""):
    ears = f'<path d="M-62 -40 L-58 -96 L-18 -64 Z M62 -40 L58 -96 L18 -64 Z" fill="{PIG[0]}" {O4}/><path d="M-52 -50 L-52 -82 L-30 -64 Z M52 -50 L52 -82 L30 -64 Z" fill="{PIG[2]}"/>'
    snout = f'<ellipse cx="0" cy="18" rx="30" ry="20" fill="#ff9fb3" {O4}/><ellipse cx="-10" cy="18" rx="5" ry="7" fill="{K}"/><ellipse cx="10" cy="18" rx="5" ry="7" fill="{K}"/>'
    return ears + snout + hat

def wolfhead():
    ears = f'<path d="M-66 -30 L-60 -110 L-20 -62 Z M66 -30 L60 -110 L20 -62 Z" fill="{WOLF[0]}" {O4}/><path d="M-56 -44 L-54 -90 L-30 -62 Z M56 -44 L54 -90 L30 -62 Z" fill="{WOLF[2]}"/>'
    brows = f'<path d="M-44 -30 L-12 -20 M44 -30 L12 -20" stroke="{K}" stroke-width="7" stroke-linecap="round"/>'
    muzzle = f'<ellipse cx="0" cy="22" rx="40" ry="30" fill="{WOLF[1]}" {O4}/><ellipse cx="0" cy="6" rx="16" ry="11" fill="{K}"/><path d="M-20 34 Q0 46 20 34" fill="none" stroke="{K}" stroke-width="5"/>'
    return ears + brows + muzzle

SUNHAT = f'<ellipse cx="0" cy="-60" rx="96" ry="20" fill="#f2cf5a" {O4}/><path d="M-50 -64 Q-46 -120 0 -122 Q46 -120 50 -64 Z" fill="#f2cf5a" {O4}/><path d="M-48 -70 H48" stroke="#ff5fa2" stroke-width="10"/>'
HARDHAT = f'<path d="M-62 -48 Q-64 -118 0 -120 Q64 -118 62 -48 Z" fill="#ef3b2c" {O4}/><rect x="-80" y="-58" width="160" height="18" rx="8" fill="#ef3b2c" {O4}/>'
BEANIE = f'<path d="M-60 -44 Q-60 -116 0 -118 Q60 -116 60 -44 Z" fill="#7c4dff" {O4}/><circle cx="0" cy="-122" r="14" fill="#ffd23f" {O4}/>'

def pig(x, y, s=.8, which=1, expr="happy", hands=((-80, -100), (80, -100)), held="", flip=False):
    shirt = {1: "#ffd23f", 2: "#ff8a1f", 3: "#2ec4b6"}[which]
    hat = {1: SUNHAT, 2: BEANIE, 3: HARDHAT}[which]
    over = f'<path d="M-76 -190 Q0 -214 76 -190 L80 -70 Q0 -50 -80 -70 Z" fill="{shirt}" {O4}/>'
    if which == 2:
        over += f'<path d="M-30 -120 H30 V-90 H-30 Z" fill="none" stroke="#c9661a" stroke-width="5"/>'
    return biped(x, y, s, "bear", hands, expr, hat=pighead(hat), over=over, held=held, flip=flip, colors=PIG)

def wolf(x, y, s=.9, expr="mean", hands=((-80, -100), (80, -100)), held="", flip=False, puff=False):
    over = f'<path d="M-60 -196 L0 -150 L60 -196 Z" fill="#7c2a8a" {O4}/>'
    hat = wolfhead() + (f'<circle cx="0" cy="40" r="16" fill="{K}"/>' if puff else "")
    return biped(x, y, s, "bear", hands, expr, hat=hat, over=over, held=held, flip=flip, colors=WOLF)

def strawhut(x, y, s=1, door=True):
    lines = "".join(f'<path d="M{dx} -10 L{dx * .6:.0f} -150" stroke="#c9a03a" stroke-width="4"/>' for dx in range(-120, 121, 24))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-130 0 V-150 H130 V0 Z" fill="#f2cf5a" {O}/>{lines}'
            f'<path d="M-160 -140 L0 -280 L160 -140 Z" fill="#e8b84a" {O}/>' + "".join(f'<path d="M{dx} -150 L{dx * .3:.0f} -260" stroke="#c9a03a" stroke-width="4"/>' for dx in range(-140, 141, 28))
            + (f'<path d="M-40 0 V-90 Q0 -120 40 -90 V0 Z" fill="#8a5a33" {O4}/>' if door else "") + '</g>')

def stickhouse(x, y, s=1, door=True):
    sticks = "".join(f'<rect x="{dx}" y="-150" width="20" height="150" rx="6" fill="#a8692f" {O4}/>' for dx in range(-130, 120, 22))
    return (f'<g transform="translate({x} {y}) scale({s})">{sticks}<path d="M-150 -140 L0 -260 L150 -140 Z" fill="#7a4a22" {O}/>'
            + "".join(f'<path d="M{-150 + k * 30} -140 L{-150 + k * 30 + 40} -180" stroke="#a8692f" stroke-width="10" stroke-linecap="round"/>' for k in range(9))
            + (f'<rect x="-36" y="-100" width="72" height="100" fill="#5a3a24" {O4}/>' if door else "") + '</g>')

def brickhouse(x, y, s=1, door=True, win=""):
    rows = "".join(f'<path d="M-150 {-yy} H150" stroke="#a8322a" stroke-width="4"/>' + "".join(f'<path d="M{dx + (yy // 24 % 2) * 20} {-yy} v-24" stroke="#a8322a" stroke-width="4"/>' for dx in range(-140, 130, 40)) for yy in range(24, 200, 24))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="80" y="-300" width="44" height="90" fill="#c94a3a" {O}/>'
            f'<rect x="-150" y="-200" width="300" height="200" fill="#d9553f" {O}/>{rows}<path d="M-180 -190 L0 -310 L180 -190 Z" fill="#5a6470" {O}/>'
            f'<rect x="-110" y="-160" width="80" height="70" fill="#cfeaff" {O4}/>{win}'
            + (f'<rect x="30" y="-120" width="70" height="120" fill="#2f6fb5" {O4}/><circle cx="88" cy="-60" r="6" fill="#ffd23f"/>' if door else "") + '</g>')

def gust(x, y, s=1, bits="straw"):
    c = "#e8b84a" if bits == "straw" else "#a8692f"
    lines = f'<path d="M0 0 q60 -24 120 0 t120 0 M20 50 q60 -24 120 0 t100 0 M0 -50 q60 -24 120 0 t80 0" fill="none" stroke="#cfe8ff" stroke-width="10" stroke-linecap="round"/>'
    flying = "".join(f'<path d="M{dx} {dy} l{30} {-12}" stroke="{c}" stroke-width="{6 if bits == "straw" else 12}" stroke-linecap="round"/>' for dx, dy in ((80, -30), (160, 20), (220, -60), (260, 40), (120, 70)))
    return f'<g transform="translate({x} {y}) scale({s})">' + part("drift", lines) + part("twinkle", flying) + '</g>'

def field(sky="#cfeaff", gy=470):
    return f'<rect width="600" height="600" fill="{sky}"/><rect y="{gy}" width="600" height="{600 - gy}" fill="#8bd46a"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="6"/>' + cloud(470, 80, .7)

P = {}
# cover: three pigs wave in front of the brick house
P["cover"] = svg("#cfeaff", field() + brickhouse(300, 470, .9) + pig(130, 590, .62, 1, hands=((-80, -100), (100, -340))) + pig(300, 590, .62, 2) + pig(470, 590, .62, 3, hands=((-100, -340), (80, -100))))

# p3 once upon a time: the first pig builds a straw house, carrying a bundle of straw
P["p3"] = svg("#cfeaff", field() + strawhut(380, 480, .9) + pig(150, 590, .8, 1, "happy", ((-34, -160), (34, -160)),
    held=f'<g transform="translate(0 -170)">' + "".join(f'<path d="M-60 {dy} L60 {-dy}" stroke="#c9a03a" stroke-width="6"/>' for dy in (-14, -6, 2, 10)) + f'<path d="M-6 -24 v44" stroke="#ef3b2c" stroke-width="8"/></g>'))

# p4 a wolf knocks: "Let me come in!"  "No!"  the pig peeks out of the window
P["p4"] = svg("#cfeaff", field() + strawhut(400, 480, 1.0, False) + f'<rect x="350" y="370" width="100" height="70" fill="#5a3a24" {O4}/>'
    + cut_below(pig(400, 560, .5, 1, "upset"), 440, "pw4") + f'<path d="M350 440 H450" stroke="{K}" stroke-width="8"/>'
    + wolf(150, 590, .85, "mean", ((-80, -100), (150, -230))) + bubble(140, 90, "Let me come in!", 28, "left") + bubble(460, 160, "No!", 34, "right"))

# p5 the wolf blew the straw house in; the pig runs away
P["p5"] = svg("#cfeaff", field() + wolf(100, 590, .8, "mean", puff=True) + gust(190, 330, 1.1)
    + "".join(f'<path d="M{x} {y} l40 -16" stroke="#e8b84a" stroke-width="7" stroke-linecap="round"/>' for x, y in ((330, 560), (380, 520), (420, 580), (300, 600), (460, 540)))
    + pig(500, 590, .62, 1, "scared", ((-120, -260), (120, -260)), flip=True))

# p6 the second pig built a house of sticks; he is not afraid
P["p6"] = svg("#dff3ff", field("#dff3ff") + "".join(pine(x, 470, .5, "#3f8f3a") for x in (40, 560)) + stickhouse(370, 480, .95)
    + pig(140, 590, .72, 2, "happy", ((-80, -100), (100, -340))) + pig(250, 590, .62, 1, "scared"))

# p7 "Let me come in," said the wolf. "No!" yelled the pigs (inside the stick house, door rattling)
P["p7"] = svg("#e8d2a8", f'<rect width="600" height="600" fill="#e8d2a8"/>' + "".join(f'<rect x="{x}" y="0" width="30" height="470" fill="#c98a4b" {O4}/>' for x in range(0, 600, 34))
    + f'<rect y="470" width="600" height="130" fill="#a8692f"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>' + part("buzz", f'<rect x="220" y="200" width="160" height="270" fill="#7a4a22" {O}/>')
    + soundword(300, 120, "BANG!", 50, "#fff") + pig(110, 590, .7, 2, "scared", ((-110, -300), (110, -300))) + pig(490, 590, .65, 1, "scared", ((-110, -300), (110, -300)))
    + bubble(300, 330, "No!", 40, "left"))

# p8 the wolf blew the stick house in; both pigs run to their brother's house
P["p8"] = svg("#dff3ff", field("#dff3ff") + wolf(90, 590, .75, "mean", puff=True) + gust(170, 300, 1.0, "sticks")
    + "".join(f'<rect x="{x}" y="{y}" width="60" height="14" rx="6" fill="#a8692f" {O4} transform="rotate(25 {x} {y})"/>' for x, y in ((300, 560), (360, 500), (420, 590), (250, 600), (330, 440)))
    + pig(430, 590, .58, 2, "scared", ((-120, -260), (120, -260)), flip=True) + pig(540, 590, .55, 1, "scared", ((-120, -260), (120, -260)), flip=True))

# p9 the third pig built a brick house; his brothers warn him about the wolf
P["p9"] = svg("#cfeaff", field() + brickhouse(430, 480, .8) + pig(110, 590, .62, 2, "scared", ((-80, -100), (140, -250))) + pig(230, 590, .6, 1, "scared")
    + pig(380, 590, .66, 3, "happy", held=f'<rect x="40" y="-120" width="60" height="30" fill="#d9553f" {O4}/>') + thought(150, 120, 180, 110, wolf(150, 220, .25, "mean"), (180, 250)))

# p10 "Let me come in," yelled the wolf. "No!" shouted the pigs (from behind the brick window)
P["p10"] = svg("#cfeaff", field() + brickhouse(330, 480, 1.0, True) + f'<g transform="translate(330 480)"><clipPath id="wclip"><rect x="-110" y="-160" width="80" height="70"/></clipPath><g clip-path="url(#wclip)">'
    + pig(-90, -40, .3, 1, "mad") + pig(-50, -40, .3, 3, "mad") + '</g></g>'
    + wolf(100, 590, .75, "mean", ((-80, -100), (150, -230))) + bubble(140, 90, "Let me come in!", 28, "left") + bubble(330, 260, "No!", 34, "left"))

# p11 the wolf huffed and puffed (cheeks full, the brick house stands)
P["p11"] = svg("#cfeaff", field() + brickhouse(470, 480, .7) + wolf(170, 590, 1.0, "mean", ((-150, -210), (150, -210)), puff=True)
    + part("pulse", f'<circle cx="130" cy="320" r="18" fill="{WOLF[0]}" {O4}/><circle cx="210" cy="320" r="18" fill="{WOLF[0]}" {O4}/>') + gust(250, 400, .5))

# p12 the wolf could not blow it down; the pigs live happily ever after (the wolf runs off, tired)
P["p12"] = svg("#fff4d6", field("#fff4d6") + sun(90, 90, 40, True) + brickhouse(300, 470, .85) + wolf(560, 600, .38, "sad", flip=True)
    + pig(110, 590, .55, 1, "excited", ((-100, -340), (100, -340))) + pig(250, 590, .55, 2, "excited", ((-100, -340), (100, -340))) + pig(390, 590, .55, 3, "excited", ((-100, -340), (100, -340)))
    + heart(300, 80, .6))

save("the-three-little-pigs", P)

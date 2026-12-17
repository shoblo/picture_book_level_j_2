"""Are You From India? — new pictures for Picture books 7th.
Kai (roster boy in a red T-shirt) shows India on a globe, then the animals of India introduce themselves:
a peacock fanning his green tail, a grey langur monkey with a dark face leaping between trees, a hooded
king cobra, an elephant spraying water in a river, a tiger slipping through the forest, a gharial with
its long thin snout and knob, a brave little mongoose, and a shaggy yak in the snowy mountains.
Moving parts: eyes blink, the peacock's fan and the tiger's tail wag, water spray and leaves drift."""
from b7lib import *

def jungle(sky="#dff3d8", ground="#7cc25a", gy=470):
    g = f'<rect width="600" height="600" fill="{sky}"/>'
    g += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {O4}/>' for x, y, r, c in ((40, 120, 90, "#4fae4a"), (160, 70, 80, "#5bbf4a"), (460, 80, 90, "#4fae4a"), (580, 150, 90, "#5bbf4a")))
    g += f'<rect y="{gy}" width="600" height="{600 - gy}" fill="{ground}"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="6"/>'
    return g

def trunk(x, top, bottom, w=40, c="#8a5a33"):
    return f'<rect x="{x - w / 2}" y="{top}" width="{w}" height="{bottom - top}" fill="{c}" {O}/>'

def river(y=420, c="#5ab8e6"):
    return f'<rect y="{y}" width="600" height="{600 - y}" fill="{c}"/><path d="M0 {y} H600" stroke="{K}" stroke-width="6"/>' + part("drift", "".join(f'<path d="M{x} {yy} q20 -10 40 0 t40 0" fill="none" stroke="#fff" stroke-width="5" opacity=".7"/>' for x, yy in ((40, y + 60), (300, y + 110), (460, y + 50), (120, y + 150))))

def india_globe(x, y, r=90):
    """a globe with a bright orange India and a little arrow pointing at it"""
    land = (f'<path d="M{-r * .9:.0f} {-r * .3:.0f} Q{-r * .5:.0f} {-r * .7:.0f} {-r * .1:.0f} {-r * .55:.0f} Q{r * .2:.0f} {-r * .7:.0f} {r * .6:.0f} {-r * .5:.0f} Q{r * .9:.0f} {-r * .2:.0f} {r * .7:.0f} {r * .1:.0f} '
            f'Q{r * .4:.0f} {r * .1:.0f} {r * .3:.0f} {r * .3:.0f} Q{r * .1:.0f} {r * .1:.0f} {-r * .2:.0f} {r * .1:.0f} Q{-r * .6:.0f} {r * .2:.0f} {-r * .9:.0f} {-r * .3:.0f} Z" fill="#8bd46a" stroke="{K}" stroke-width="3"/>')
    india = f'<path d="M{-r * .2:.0f} {-r * .05:.0f} L{r * .22:.0f} {-r * .08:.0f} L{r * .08:.0f} {r * .45:.0f} Z" fill="#ff8a1f" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>'
    return (f'<g transform="translate({x} {y})"><circle r="{r}" fill="#5ab8e6" {O}/><clipPath id="indiaglobe"><circle r="{r - 3}"/></clipPath><g clip-path="url(#indiaglobe)">{land}</g>{india}'
            f'<path d="M{-r} 0 Q0 {r * .3:.0f} {r} 0" fill="none" stroke="#fff" stroke-width="2" opacity=".6"/></g>'
            + part("bob", arrow(x + r * .5, y - r * .7, 70, 135, "#ffd23f")))

def langur(x, y, s=1, flip=False, leap=False):
    """grey langur monkey with a black face and a very long tail, feet at x,y (crouched) or flying (leap)"""
    f = -1 if flip else 1
    c, belly = "#c9ccd1", "#e9ebee"
    if leap:
        body = (f'<path d="M-40 -60 Q-160 -40 -200 40" fill="none" stroke="{K}" stroke-width="20"/><path d="M-40 -60 Q-160 -40 -200 40" fill="none" stroke="{c}" stroke-width="10"/>'
                f'<path d="M-40 -60 L-100 0 M-30 -50 L-80 10" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M-40 -60 L-100 0 M-30 -50 L-80 10" stroke="{c}" stroke-width="12" stroke-linecap="round"/>'
                f'<ellipse cx="0" cy="-70" rx="70" ry="38" fill="{c}" {O}/><path d="M40 -90 L110 -150 M40 -80 L120 -120" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M40 -90 L110 -150 M40 -80 L120 -120" stroke="{c}" stroke-width="12" stroke-linecap="round"/>'
                f'<circle cx="74" cy="-96" r="40" fill="{belly}" {O}/><ellipse cx="86" cy="-92" rx="24" ry="26" fill="#2b2118"/>'
                + part("blink", f'<circle cx="80" cy="-98" r="5" fill="#fff"/><circle cx="96" cy="-98" r="5" fill="#fff"/>', "50% 50%") + f'<path d="M82 -80 q6 4 12 0" stroke="#fff" stroke-width="3" fill="none"/>')
    else:
        body = (part("wag", f'<path d="M-30 -30 Q-120 0 -110 100" fill="none" stroke="{K}" stroke-width="20"/><path d="M-30 -30 Q-120 0 -110 100" fill="none" stroke="{c}" stroke-width="10"/>', "100% 0%")
                + f'<ellipse cx="0" cy="-60" rx="48" ry="64" fill="{c}" {O}/><ellipse cx="6" cy="-50" rx="26" ry="40" fill="{belly}"/>'
                f'<path d="M-30 -10 Q-50 0 -40 0 M30 -10 Q50 0 40 0" stroke="{K}" stroke-width="20" stroke-linecap="round"/><path d="M-30 -10 Q-50 0 -40 0 M30 -10 Q50 0 40 0" stroke="{c}" stroke-width="10" stroke-linecap="round"/>'
                f'<circle cx="10" cy="-140" r="44" fill="{belly}" {O}/><ellipse cx="14" cy="-134" rx="27" ry="30" fill="#2b2118"/><path d="M-20 -176 Q10 -196 40 -176" fill="none" stroke="#9aa0a8" stroke-width="10"/>'
                + part("blink", f'<circle cx="4" cy="-142" r="5" fill="#fff"/><circle cx="24" cy="-142" r="5" fill="#fff"/>', "50% 50%") + f'<path d="M8 -122 q6 4 12 0" stroke="#fff" stroke-width="3" fill="none"/>')
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{body}</g>'

def cobra(x, y, s=1):
    """a coiled king cobra rearing up with its hood spread, coil centre x,y"""
    c, belly, dark = "#5a6b3a", "#e8d68a", "#2f3a1f"
    coil = "".join(f'<ellipse cx="0" cy="{-k * 26}" rx="{130 - k * 22}" ry="{40 - k * 4}" fill="{c}" {O}/>' for k in range(3))
    bands = "".join(f'<path d="M{dx} {dy - 14} v28" stroke="{belly}" stroke-width="8"/>' for dx, dy in ((-90, 0), (-40, 10), (20, 10), (80, 2), (-60, -30), (0, -24), (50, -32)))
    neck = f'<path d="M0 -60 Q20 -140 0 -220" fill="none" stroke="{K}" stroke-width="64"/><path d="M0 -60 Q20 -140 0 -220" fill="none" stroke="{c}" stroke-width="52"/><path d="M4 -80 Q22 -140 6 -200" fill="none" stroke="{belly}" stroke-width="24"/>'
    hood = (f'<path d="M0 -330 Q-90 -300 -80 -220 Q-60 -170 0 -160 Q60 -170 80 -220 Q90 -300 0 -330 Z" fill="{c}" {O}/><path d="M0 -310 Q-40 -280 -36 -220 Q-20 -180 0 -176 Q20 -180 36 -220 Q40 -280 0 -310 Z" fill="{belly}"/>'
            + "".join(f'<path d="M{-30} {yy} Q0 {yy + 10} 30 {yy}" fill="none" stroke="{dark}" stroke-width="4"/>' for yy in (-280, -250, -220, -195)))
    head = (f'<ellipse cx="0" cy="-350" rx="42" ry="34" fill="{c}" {O}/>' + part("blink", f'<circle cx="-18" cy="-356" r="7" fill="#ffd23f" stroke="{K}" stroke-width="3"/><circle cx="18" cy="-356" r="7" fill="#ffd23f" stroke="{K}" stroke-width="3"/><circle cx="-18" cy="-356" r="3" fill="{K}"/><circle cx="18" cy="-356" r="3" fill="{K}"/>', "50% 50%")
            + part("wag", f'<path d="M0 -318 V-296 M0 -296 l-8 10 M0 -296 l8 10" stroke="#ef3b2c" stroke-width="4" fill="none"/>', "50% 0%"))
    return f'<g transform="translate({x} {y}) scale({s})">{coil}{bands}{neck}{hood}{head}</g>'

def elephant(x, y, s=1, spray=True):
    """an elephant standing in water, side view facing right, trunk up spraying; feet line at x,y (hidden by water)"""
    c, dark = "#9aa3b8", "#6f7891"
    g = (part("wag", f'<path d="M-170 -150 Q-200 -110 -190 -70" fill="none" stroke="{K}" stroke-width="12"/><path d="M-170 -150 Q-200 -110 -190 -70" fill="none" stroke="{c}" stroke-width="6"/>', "0% 0%")
         + "".join(f'<rect x="{lx}" y="-120" width="62" height="130" rx="20" fill="{c}" {O}/>' for lx in (-150, -70, 30, 100))
         + f'<ellipse cx="-20" cy="-170" rx="180" ry="120" fill="{c}" {O}/>'
         + f'<path d="M150 -220 Q230 -260 240 -340 Q250 -400 220 -440" fill="none" stroke="{K}" stroke-width="58" stroke-linecap="round"/><path d="M150 -220 Q230 -260 240 -340 Q250 -400 220 -440" fill="none" stroke="{c}" stroke-width="46" stroke-linecap="round"/>'
         + "".join(f'<path d="M{216 + k * 4} {-300 - k * 30} h24" stroke="{dark}" stroke-width="4"/>' for k in range(4))
         + f'<circle cx="140" cy="-250" r="90" fill="{c}" {O}/><path d="M80 -300 Q20 -280 30 -200 Q50 -150 110 -170 Z" fill="{dark}" {O4}/>'
         + part("blink", f'<circle cx="170" cy="-272" r="9" fill="{K}"/><circle cx="173" cy="-276" r="3" fill="#fff"/>', "50% 50%")
         + f'<path d="M180 -200 Q200 -180 190 -170" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/>')
    if spray:
        g += part("drift", "".join(f'<circle cx="{220 + dx}" cy="{-470 - dy}" r="{r}" fill="#bfe6ff" stroke="#5ab8e6" stroke-width="3"/>' for dx, dy, r in
                                   ((-40, 20, 12), (-10, 40, 14), (20, 30, 12), (40, 60, 10), (-60, 50, 10), (0, 70, 9), (60, 20, 9), (-80, 10, 8), (80, 50, 8))))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

def gharial(x, y, s=1, flip=False):
    """a gharial lying in shallow water, side view facing right: a long thin snout with a round knob on the end"""
    f = -1 if flip else 1
    c, belly = "#6f8f5a", "#c9d79a"
    g = (part("wag", f'<path d="M-160 0 Q-260 10 -330 -10 Q-260 -30 -160 -40 Z" fill="{c}" {O}/>', "100% 50%")
         + f'<ellipse cx="-40" cy="-20" rx="150" ry="42" fill="{c}" {O}/>' + "".join(f'<path d="M{dx} -58 l10 -16 l10 16" fill="{c}" {O4}/>' for dx in range(-160, 60, 30))
         + f'<rect x="-120" y="4" width="34" height="34" rx="10" fill="{c}" {O4}/><rect x="40" y="4" width="34" height="34" rx="10" fill="{c}" {O4}/>'
         + f'<path d="M80 -40 Q130 -60 150 -30 Q140 0 90 0 Z" fill="{c}" {O}/>'
         + f'<path d="M140 -30 H330 Q342 -26 340 -18 H140 Z M140 -14 H336 Q342 -10 336 -6 H140 Z" fill="{c}" {O4}/>'
         + "".join(f'<path d="M{tx} -18 v6" stroke="#fff" stroke-width="3"/>' for tx in range(160, 330, 14))
         + f'<ellipse cx="338" cy="-22" rx="24" ry="18" fill="#8a9f6a" {O4}/>'
         + part("blink", f'<circle cx="120" cy="-46" r="12" fill="#ffd23f" stroke="{K}" stroke-width="4"/><circle cx="122" cy="-46" r="5" fill="{K}"/>', "50% 50%"))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def mongoose(x, y, s=1, flip=False):
    """a slim brown mongoose standing up on its back legs, feet at x,y"""
    f = -1 if flip else 1
    c, belly = "#b98a5a", "#e8cfa8"
    g = (part("wag", f'<path d="M-20 -20 Q-120 0 -150 -60" fill="none" stroke="{K}" stroke-width="40" stroke-linecap="round"/><path d="M-20 -20 Q-120 0 -150 -60" fill="none" stroke="{c}" stroke-width="28" stroke-linecap="round"/>', "100% 50%")
         + f'<ellipse cx="-20" cy="-10" rx="40" ry="14" fill="{c}" {O4}/><ellipse cx="24" cy="-10" rx="40" ry="14" fill="{c}" {O4}/>'
         + f'<path d="M-40 -20 Q-60 -150 0 -220 Q50 -150 40 -20 Z" fill="{c}" {O}/><path d="M-20 -30 Q-30 -140 6 -190 Q30 -140 22 -30 Z" fill="{belly}"/>'
         + f'<path d="M-10 -150 L40 -120 M10 -150 L50 -130" stroke="{K}" stroke-width="16" stroke-linecap="round"/><path d="M-10 -150 L40 -120 M10 -150 L50 -130" stroke="{c}" stroke-width="8" stroke-linecap="round"/>'
         + f'<path d="M-30 -240 Q0 -290 40 -260 L90 -238 Q60 -214 20 -210 Q-30 -206 -30 -240 Z" fill="{c}" {O}/><circle cx="-14" cy="-268" r="14" fill="{c}" {O4}/>'
         + f'<circle cx="90" cy="-238" r="7" fill="{K}"/>' + part("blink", f'<circle cx="34" cy="-248" r="8" fill="{K}"/><circle cx="36" cy="-251" r="3" fill="#fff"/>', "50% 50%"))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def yak(x, y, s=1, flip=False):
    """a shaggy dark yak with curved horns, side view facing right, feet at x,y"""
    f = -1 if flip else 1
    c, light = "#3d3330", "#5a4a44"
    fringe = "".join(f'<path d="M{dx} -150 l14 {60 + (dx % 3) * 8} l14 {-60 - (dx % 3) * 8}" fill="{c}" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>' for dx in range(-180, 140, 26))
    g = (part("wag", f'<path d="M-180 -200 Q-230 -170 -220 -110" fill="none" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M-180 -200 Q-230 -170 -220 -110" fill="none" stroke="{light}" stroke-width="18" stroke-linecap="round"/>', "0% 0%")
         + "".join(f'<rect x="{lx}" y="-110" width="40" height="110" rx="10" fill="{c}" {O}/><rect x="{lx - 4}" y="-14" width="48" height="16" rx="6" fill="#8a7a6a" {O4}/>' for lx in (-160, -100, 40, 100))
         + f'<path d="M-200 -200 Q-200 -280 -60 -300 Q60 -320 130 -260 Q170 -200 150 -140 H-190 Z" fill="{c}" {O}/>' + fringe
         + f'<path d="M-140 -260 Q-40 -300 60 -270" fill="none" stroke="{light}" stroke-width="10"/>'
         + f'<ellipse cx="190" cy="-200" rx="66" ry="56" fill="{c}" {O}/><ellipse cx="236" cy="-180" rx="28" ry="24" fill="{light}" {O4}/>'
         + f'<path d="M160 -246 Q120 -300 160 -320" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M160 -246 Q120 -300 160 -320" fill="none" stroke="#f2ead8" stroke-width="12" stroke-linecap="round"/>'
         + f'<path d="M210 -250 Q250 -300 220 -330" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M210 -250 Q250 -300 220 -330" fill="none" stroke="#f2ead8" stroke-width="12" stroke-linecap="round"/>'
         + part("blink", f'<circle cx="200" cy="-210" r="8" fill="#fff"/><circle cx="202" cy="-210" r="4" fill="{K}"/>', "50% 50%"))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def snowpeaks(sky="#cfe9ff"):
    return (f'<rect width="600" height="600" fill="{sky}"/><path d="M-20 420 L130 150 L250 330 L360 110 L520 360 L620 250 V600 H-20 Z" fill="#8d9bb3" {O}/>'
            f'<path d="M95 213 L130 150 L170 222 L150 210 L130 230 L112 208 Z M318 186 L360 110 L404 190 L380 178 L360 200 L340 178 Z" fill="#fff" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M-20 460 Q300 410 620 460 V620 H-20 Z" fill="#fff" {O}/>' + part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" stroke="{K}" stroke-width="2"/>' for x, y in ((60, 80), (220, 60), (470, 70), (560, 150), (280, 200)))))

def frame(x, y, w, h, inner, bg, cid):
    return (f'<g transform="translate({x} {y})"><rect x="-6" y="-6" width="{w + 12}" height="{h + 12}" rx="10" fill="#fff" {O}/><clipPath id="{cid}"><rect width="{w}" height="{h}" rx="6"/></clipPath>'
            f'<g clip-path="url(#{cid})"><rect width="{w}" height="{h}" fill="{bg}"/>{inner}</g></g>')

def kai(x, y, s=.62, expr="happy", wave=False):
    return person("kai", x, y, s, expr=expr, wave=wave)

P = {}
# cover: Kai waves beside a peacock and an elephant under a big sun
P["cover"] = svg("#ffe3a8", f'<rect width="600" height="600" fill="#ffe3a8"/>' + sun(500, 100, 50, True) + f'<rect y="470" width="600" height="130" fill="#e0b46a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + elephant(120, 560, .62, spray=False) + peafowl(490, 560, .6) + kai(330, 590, .55, wave=True))

# p3 Kai beside a globe with India shown in orange: are you from India?
P["p3"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + smallcloud(110, 90) + smallcloud(480, 70, .8)
    + f'<rect y="480" width="600" height="120" fill="#ffd27a"/><path d="M0 480 H600" stroke="{K}" stroke-width="6"/>'
    + f'<rect x="138" y="400" width="24" height="90" fill="#a8692f" {O4}/><rect x="100" y="480" width="100" height="20" rx="6" fill="#a8692f" {O4}/>' + india_globe(150, 300, 100)
    + kai(400, 590, .66, wave=True))

# p4 the peacock fans his tail in a garden
P["p4"] = svg("#e6f7e0", jungle("#e6f7e0", "#9ad66a") + bush(80, 480, .7, "#4fae4a") + bush(530, 490, .6, "#4fae4a")
    + part("tilt", peafowl(300, 560, 1.1), "50% 100%"))

# p5 the langur leaps from one tree to another
P["p5"] = svg("#dff3d8", jungle() + trunk(80, 150, 480, 60) + trunk(520, 150, 480, 60)
    + f'<path d="M80 260 Q160 250 220 280" fill="none" stroke="#8a5a33" stroke-width="22" stroke-linecap="round"/><path d="M520 240 Q440 230 380 260" fill="none" stroke="#8a5a33" stroke-width="22" stroke-linecap="round"/>'
    + langur(300, 300, .95, leap=True) + langur(500, 240, .6, flip=True))

# p6 the king cobra rears up with its hood spread on sandy ground
P["p6"] = svg("#ffe9c4", f'<rect width="600" height="600" fill="#ffe9c4"/>' + sun(90, 90, 40) + f'<path d="M-10 430 Q300 400 610 430 V610 H-10 Z" fill="#e0b46a" {O}/>'
    + rock(500, 470, .8) + rock(90, 500, .6) + cobra(300, 540, 1.1))

# p7 the elephant plays in the river and sprays water high over its head
P["p7"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + "".join(f'<circle cx="{x}" cy="420" r="{r}" fill="#5bbf4a" {O4}/>' for x, r in ((60, 70), (180, 50), (540, 80)))
    + elephant(230, 560, .9) + river(470))

# p8 the tiger slips through the forest grass
P["p8"] = svg("#d7efc8", jungle("#d7efc8", "#6aae4a") + trunk(60, 0, 480, 70) + trunk(540, 0, 480, 60, "#7a4a2a")
    + bigcat(300, 520, .9, "tiger") + "".join(f'<path d="M{x} 600 Q{x + 6} 520 {x + 20} 480 M{x + 14} 600 Q{x + 16} 530 {x + 34} 500" fill="none" stroke="#3f8f3a" stroke-width="8"/>' for x in (20, 120, 420, 520)))

# p9 the gharial rests in the shallows: a long thin snout with a bump on the end
P["p9"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/><path d="M-10 300 Q300 270 610 300 V340 H-10 Z" fill="#c9a77a" {O}/>' + river(330, "#7cc7dc")
    + gharial(240, 440, .82) + "".join(f'<path d="M{x} 330 v-60 M{x + 10} 330 v-40" stroke="#5a8f3a" stroke-width="6"/>' for x in (40, 80, 540)))

# p10 the mongoose stands up tall on a rock, brave and alert, while a little snake slides away
P["p10"] = svg("#f2ecd2", f'<rect width="600" height="600" fill="#f2ecd2"/>' + f'<path d="M-10 460 Q300 430 610 460 V610 H-10 Z" fill="#c9b07a" {O}/>'
    + "".join(f'<path d="M{x} 460 q4 -40 14 -60 M{x + 10} 460 q-2 -30 -10 -50" fill="none" stroke="#7a9a3a" stroke-width="6"/>' for x in (60, 120, 500))
    + rock(260, 520, 1.3, "#a9a29a") + mongoose(260, 470, .95) + snake(500, 560, .4, flip=True))

# p11 the yak in its thick, shaggy coat walks through the snowy mountains
P["p11"] = svg("#cfe9ff", snowpeaks() + yak(260, 560, .85))

# p12 all the animals in frames around Kai
pics = [(peafowl(80, 150, .5), "#e6f7e0"), (langur(90, 150, .55), "#dff3d8"), (cobra(80, 150, .4), "#ffe9c4"), (elephant(50, 150, .3, False), "#cfeeff"),
        (bigcat(80, 130, .4, "tiger"), "#d7efc8"), (gharial(40, 110, .35), "#7cc7dc"), (mongoose(80, 150, .45), "#f2ecd2"), (yak(60, 150, .32), "#cfe9ff")]
spots = [(20, 20), (215, 20), (410, 20), (20, 215), (410, 215), (20, 410), (215, 410), (410, 410)]
P["p12"] = svg("#fff4c9", f'<rect width="600" height="600" fill="#fff4c9"/>' + "".join(frame(x, y, 170, 170, inner, bg, f"ind{k}") for k, ((inner, bg), (x, y)) in enumerate(zip(pics, spots)))
    + frame(215, 215, 170, 170, cut_below(bust("kai", 85, 90, .62, expr="excited"), 170, "kaicut"), "#ffd27a", "indkai"))

save("are-you-from-india", P)

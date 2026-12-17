"""Hibernation — new pictures for Picture books 10th part 1 (a photo book: every picture is a new drawing).
From the shared library: hedgehog, frog, tortoise, burrower (woodchuck and prairie dog), snake, deer, squirrel,
flybat, bee, mouse, birdie, pine, tree, acorn, leaf, flower, sun, cloud, zzz, heart.
New: a bear curled up asleep, a bear standing up to stretch, bats hanging upside down, a coiled sleeping snake,
a snail, a chipmunk, a hamster, a den dug under the snow, berry bushes, a fish, a mud layer at the pond bottom,
and the underground rooms of the "hibernating animals" page.
Moving parts: eyes blink, tails wag, wings flap, the zzz and leaves drift, hearts bob. The sun never moves."""
from b10lib import *

SNOW = "#f4f8ff"


def snowground(y=440, c=SNOW):
    """a wavy snow field from y down"""
    return f'<path d="M0 {y} Q150 {y - 30} 300 {y} T600 {y} V600 H0 Z" fill="{c}" {O}/>'


def flakes(pts, s=1):
    """little snowflakes that twinkle"""
    return "".join(part("twinkle", f'<g transform="translate({x} {y}) scale({s})"><path d="M-10 0 H10 M0 -10 V10 M-7 -7 L7 7 M-7 7 L7 -7" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/></g>') for x, y in pts)


def sleepbear(x, y, s=1, c="#6b4a33", light="#a8805a", flip=False):
    """a bear curled up asleep, side view, head resting on its paws at the right, belly on the ground at y"""
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">'
            f'<path d="M-200 0 Q-230 -150 -60 -170 Q100 -180 150 -90 Q170 -30 150 0 Z" fill="{c}" {O}/>'
            f'<circle cx="-196" cy="-70" r="20" fill="{c}" {O4}/>'
            f'<ellipse cx="-90" cy="-8" rx="70" ry="22" fill="{c}" {O}/>'
            f'<ellipse cx="150" cy="-60" rx="80" ry="62" fill="{c}" {O}/>'
            f'<circle cx="112" cy="-118" r="22" fill="{c}" {O4}/><circle cx="112" cy="-118" r="10" fill="{light}"/>'
            f'<ellipse cx="214" cy="-44" rx="40" ry="28" fill="{light}" {O4}/><ellipse cx="240" cy="-54" rx="12" ry="9" fill="{K}"/>'
            f'<path d="M140 -70 Q156 -58 172 -70" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/>'
            f'<ellipse cx="170" cy="-6" rx="74" ry="22" fill="{c}" {O}/>'
            f'<path d="M216 -10 v12 M232 -10 v12" stroke="{K}" stroke-width="4"/></g>')


def bigbear(x, y, s=1, arms="stretch", c="#6b4a33"):
    """a bear standing up on its back legs (biped), arms up in a stretch or holding food in front"""
    hands = ((-110, -380), (110, -380)) if arms == "stretch" else ((-34, -170), (34, -170))
    return biped(x, y, s, "bear", hands, "happy", colors=(c, "#a8805a", "#4a3020"))


def hangbat(x, y, s=1, c="#6a5a8a", asleep=True):
    """a bat hanging upside down by its feet from (x, y), wings wrapped round it"""
    eye = (f'<path d="M-16 56 Q-10 62 -4 56 M4 56 Q10 62 16 56" fill="none" stroke="{K}" stroke-width="4"/>' if asleep
           else part("blink", f'<circle cx="-10" cy="58" r="4" fill="{K}"/><circle cx="10" cy="58" r="4" fill="{K}"/>'))
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-6 0 V10 M6 0 V10" stroke="{K}" stroke-width="4"/>'
            f'<path d="M0 8 Q-36 12 -34 50 Q-30 80 0 86 Q30 80 34 50 Q36 12 0 8 Z" fill="{c}" {O4}/>'
            f'<path d="M-18 18 Q0 60 -6 84 M18 18 Q0 60 6 84" fill="none" stroke="#4a3f66" stroke-width="3"/>'
            f'<circle cx="0" cy="60" r="20" fill="{c}" {O4}/>'
            f'<path d="M-14 74 L-22 92 L-4 78 Z M14 74 L22 92 L4 78 Z" fill="{c}" {O4}/>'
            + eye + '</g>')


def coilsnake(x, y, s=1, c="#7a9a3a", c2="#d9c45a"):
    """a snake curled into a coil, asleep, head resting on top; (x, y) = bottom middle"""
    rings = "".join(f'<ellipse cx="0" cy="{-14 - 22 * k}" rx="{70 - 12 * k}" ry="20" fill="{c}" {O4}/>'
                    f'<path d="M{-50 + 12 * k} {-14 - 22 * k} H{50 - 12 * k}" stroke="{c2}" stroke-width="5" stroke-dasharray="10 12"/>' for k in range(4))
    return (f'<g transform="translate({x} {y}) scale({s})">' + rings
            + f'<ellipse cx="14" cy="-98" rx="30" ry="16" fill="{c}" {O4}/>'
            f'<path d="M18 -102 Q24 -96 30 -102" fill="none" stroke="{K}" stroke-width="4"/></g>')


def snail(x, y, s=1, shell="#e8a33a", body="#c9b38a"):
    """a snail, side view facing right, foot on the ground at y"""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-70 0 Q-80 -14 -50 -16 H60 Q84 -20 90 -50 Q96 -70 106 -60 Q110 -30 90 -6 Q80 0 60 0 Z" fill="{body}" {O4}/>'
            f'<path d="M96 -62 L90 -96 M104 -60 L112 -94" stroke="{K}" stroke-width="4"/><circle cx="90" cy="-98" r="6" fill="{K}"/><circle cx="112" cy="-96" r="6" fill="{K}"/>'
            f'<circle cx="0" cy="-60" r="52" fill="{shell}" {O}/>'
            f'<path d="M0 -60 m-30 0 a30 30 0 1 0 30 -30 M0 -60 m-12 0 a12 12 0 1 1 12 12" fill="none" stroke="{K}" stroke-width="5"/></g>')


def chipmunk(x, y, s=1, asleep=False, flip=False):
    """a small striped chipmunk sitting up, feet at y"""
    f = -1 if flip else 1
    c, light = "#c98a4b", "#f3d9b0"
    eyes_ = (f'<path d="M-22 -112 Q-14 -104 -6 -112 M6 -112 Q14 -104 22 -112" fill="none" stroke="{K}" stroke-width="4"/>' if asleep
             else part("blink", f'<circle cx="-14" cy="-112" r="6" fill="{K}"/><circle cx="14" cy="-112" r="6" fill="{K}"/>'))
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">'
            + part("wag", f'<path d="M30 -20 Q90 -20 80 -110" fill="none" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M30 -20 Q90 -20 80 -110" fill="none" stroke="{c}" stroke-width="18" stroke-linecap="round"/>', "10% 90%")
            + f'<ellipse cx="0" cy="-50" rx="44" ry="52" fill="{c}" {O4}/><ellipse cx="0" cy="-42" rx="26" ry="34" fill="{light}"/>'
            f'<path d="M-30 -80 Q-36 -50 -30 -20 M30 -80 Q36 -50 30 -20" fill="none" stroke="#5a3a20" stroke-width="6"/>'
            f'<circle cx="-24" cy="-140" r="12" fill="{c}" {O4}/><circle cx="24" cy="-140" r="12" fill="{c}" {O4}/>'
            f'<circle cx="0" cy="-110" r="36" fill="{c}" {O4}/><path d="M-26 -118 H-8 M8 -118 H26" stroke="#5a3a20" stroke-width="5"/>'
            f'<ellipse cx="0" cy="-96" rx="18" ry="12" fill="{light}"/><circle cx="0" cy="-102" r="5" fill="{K}"/>' + eyes_
            + f'<ellipse cx="-20" cy="-4" rx="16" ry="8" fill="{c}" {O4}/><ellipse cx="20" cy="-4" rx="16" ry="8" fill="{c}" {O4}/></g>')


def hamster(x, y, s=1, asleep=True):
    """a round golden hamster curled asleep, bottom at y"""
    c, light = "#e8a860", "#fff1dc"
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-40" rx="62" ry="42" fill="{c}" {O4}/>'
            f'<ellipse cx="22" cy="-28" rx="34" ry="22" fill="{light}"/><circle cx="-30" cy="-76" r="12" fill="{c}" {O4}/><circle cx="4" cy="-80" r="12" fill="{c}" {O4}/>'
            f'<path d="M-6 -52 Q2 -46 10 -52" fill="none" stroke="{K}" stroke-width="4"/><circle cx="40" cy="-44" r="5" fill="#e86a8a"/></g>')


def sleepy_hedgehog(x, y, s=1):
    """the library hedgehog with its eye closed (a face-coloured lid with a sleepy curve over the open eye)"""
    lid = (f'<g transform="translate({x} {y}) scale({s})"><circle cx="74" cy="-36" r="10" fill="#f2d6aa"/>'
           f'<path d="M66 -36 Q74 -29 82 -36" fill="none" stroke="{K}" stroke-width="3"/></g>')
    return hedgehog(x, y, s) + lid


def fish(x, y, s=1, c="#8ab4d9"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 Q0 -26 40 0 Q0 26 -40 0 Z" fill="{c}" {O4}/>'
            f'<path d="M-36 0 L-62 -18 L-62 18 Z" fill="{c}" {O4}/><circle cx="24" cy="-4" r="4" fill="{K}"/></g>')


def berrybush(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 0 Q-130 -90 -50 -110 Q0 -160 60 -110 Q130 -90 110 0 Z" fill="#3f8f3a" {O}/>'
            + "".join(f'<circle cx="{bx}" cy="{by}" r="11" fill="#5a3ab0" {O4}/>' for bx, by in ((-70, -60), (-40, -96), (-10, -50), (30, -90), (60, -54), (80, -20), (-80, -20), (10, -20)))
            + '</g>')


def den(cx, cy, rx, ry, inside="#5a3a24"):
    """a dark rounded room dug into the earth"""
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{inside}" {O}/>'


def earth(y, c="#a0683a"):
    return f'<rect y="{y}" width="600" height="{600 - y}" fill="{c}" {O}/>'


def leafbed(x, y, w):
    """a pile of brown leaves for a nest"""
    return "".join(leaf(x + dx, y + dy, .8, rot, c, 4) for dx, dy, rot, c in
                   ((-w * .4, 0, -20, "#c0601e"), (-w * .2, 6, 30, "#d9902a"), (0, -2, -50, "#a0522d"), (w * .2, 6, 10, "#e0a030"), (w * .4, 0, 60, "#c0601e")))


def winterday(y=440):
    """a grey winter sky over a snowy field with bare trees"""
    return (f'<rect width="600" height="600" fill="#cfd8e6"/>' + greycloud(150, 90, 1.1) + greycloud(450, 70, .9)
            + f'<path d="M80 {y} V{y - 220} M80 {y - 150} L40 {y - 200} M80 {y - 120} L124 {y - 170}" stroke="#6b4a33" stroke-width="16" stroke-linecap="round"/>'
            + snowground(y) + pine(520, y + 10, .8, "#3f7f4a"))


P = {}

# cover: a bear sleeps through the winter in its den under the snow
P["cover"] = svg("#2b3a66", f'<rect width="600" height="600" fill="#2b3a66"/>' + moon(470, 100, 44) + stars([(80, 80, 1), (200, 50, .8), (330, 110, .9), (560, 210, .7)])
    + earth(230, "#8a5a34") + f'<path d="M0 230 Q150 190 300 230 T600 230 V270 Q300 250 0 270 Z" fill="{SNOW}" {O}/>'
    + den(300, 420, 250, 140) + leafbed(300, 520, 360) + sleepbear(250, 540, 1) + zzz(430, 330, .9)
    + flakes([(60, 170), (180, 150), (400, 170), (540, 140)]))

# p3 No Food in Winter. Many places have cold winters ... trouble finding food ... move to warmer places ... or hibernate.
P["p3"] = svg("#cfd8e6", winterday() + deer(300, 520, 1, flip=True, head_down=True)
    + birdie(400, 150, .45, fly=True, flip=False) + birdie(470, 120, .4, fly=True) + birdie(530, 170, .38, fly=True)
    + flakes([(60, 260), (200, 200), (300, 300), (420, 260), (560, 300)]))

# p4 What Is Hibernating? Like a very sound sleep ... sleep for days or weeks ... breathe slowly, hearts beat slower, do not need to eat.
P["p4"] = svg("#8a5a34", earth(0, "#8a5a34") + den(300, 340, 250, 170) + leafbed(300, 460, 380)
    + sleepy_hedgehog(300, 470, 1.9)
    + zzz(440, 230, 1) + heart(190, 230, .7))

# p5 How Do They Stay Alive? Eat lots of food before winter ... store it as fat ... live off this fat while they sleep.
P["p5"] = svg("#ffe8b8", f'<rect width="600" height="600" fill="#ffe8b8"/>' + tree(90, 470, .9, top="#e0902a") + berrybush(480, 470, 1)
    + f'<rect y="460" width="600" height="150" fill="#c9b06a" {O}/>'
    + bigbear(300, 560, 1.15, "eat") + f'<g transform="translate(300 560) scale(1.15)">{fish(0, -170, 1)}</g>'
    + chipmunk(470, 560, .9, flip=True) + acorn(400, 556, .3) + acorn(560, 560, .28, 20)
    + falling_leaves([(150, 140, .8, -20, "#e0902a"), (380, 90, .7, 30, "#c0601e"), (540, 220, .8, 60, "#d9b02a")]))

# p6 They also need a safe place to sleep ... safe from the cold ... safe from predators.
P["p6"] = svg("#cfd8e6", f'<rect width="600" height="600" fill="#cfd8e6"/>' + greycloud(460, 80, 1) + earth(250, "#8a5a34")
    + f'<path d="M0 250 Q150 220 300 250 T600 250 V286 Q300 266 0 286 Z" fill="{SNOW}" {O}/>'
    + pine(520, 260, .7, "#3f7f4a") + pine(80, 260, .55, "#3f7f4a")
    + den(300, 450, 240, 120) + leafbed(300, 545, 340) + sleepbear(260, 555, .95) + zzz(440, 370, .7)
    + flakes([(120, 120), (260, 80), (360, 160), (560, 190)]))

# p7 Bats hibernate in caves. Snakes sleep underground in burrows. Frogs and turtles sleep in mud at the bottom of ponds.
P["p7"] = svg("#5a4a6a", f'<rect width="600" height="600" fill="#a0683a"/>'
    + f'<path d="M0 0 H300 V230 Q240 250 200 230 Q150 260 100 230 Q50 250 0 230 Z" fill="#4a3f5a" {O}/>'
    + "".join(hangbat(bx, 8, .9) for bx in (60, 130, 200, 260))
    + f'<rect x="300" y="0" width="300" height="300" fill="#7ccbd8" {O}/><rect x="300" y="0" width="300" height="40" fill="#cfeaff" {O4}/>'
    + f'<path d="M300 220 Q450 200 600 230 V300 H300 Z" fill="#6b5a3a" {O}/>'
    + frog(390, 262, .55) + tortoise(510, 270, .6, flip=True)
    + f'<rect x="0" y="300" width="600" height="6" fill="{K}"/>'
    + den(170, 450, 140, 80, "#5a3a24") + coilsnake(130, 520, .8) + coilsnake(230, 515, .65, "#3f8f5a", "#ffd23f")
    + rock(470, 470, .9) + rock(520, 560, .6))

# p8 Hibernating Animals: groundhogs, chipmunks, snakes, frogs, turtles, prairie dogs, hamsters, hedgehogs, bees and snails.
P["p8"] = svg("#a0683a", f'<rect width="600" height="600" fill="#a0683a"/><rect width="600" height="70" fill="#cfd8e6"/>'
    + f'<path d="M0 70 Q150 50 300 70 T600 70 V96 Q300 80 0 96 Z" fill="{SNOW}" {O}/>'
    + den(110, 190, 90, 62) + burrower(110, 236, .6, "woodchuck")
    + den(300, 190, 90, 62) + chipmunk(300, 236, .7, asleep=True)
    + den(490, 190, 90, 62) + coilsnake(490, 238, .62)
    + den(110, 340, 90, 62) + frog(110, 384, .5)
    + den(300, 340, 90, 62) + tortoise(300, 384, .5)
    + den(490, 340, 90, 62) + burrower(490, 388, .45, "prairie")
    + den(110, 490, 90, 62) + hamster(110, 536, .9)
    + den(300, 490, 90, 62) + sleepy_hedgehog(300, 534, .75)
    + den(490, 490, 90, 62) + snail(470, 536, .6) + bee(548, 470, .7, 30))

# p9 Some sleep all winter long. Bears, badgers and skunks might wake on a warm day ... In the spring, all wake up.
P["p9"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(520, 90, 46) + cloud(160, 90, .9)
    + hills(420) + f'<path d="M20 520 Q60 400 180 410 Q260 420 270 520 Z" fill="#8a7a6a" {O}/>' + den(150, 500, 70, 50, "#3a2a20")
    + bigbear(150, 560, .75) + burrower(430, 520, .7, "prairie") + f'<ellipse cx="430" cy="520" rx="60" ry="16" fill="#5a3a24" {O4}/>'
    + flower(330, 560, .8, "#ff5fa2") + flower(540, 570, .7, "#ffd23f") + flower(380, 590, .6, "#7c4dff") + squirrel(520, 470, .55, flip=True))

save("hibernation", P)

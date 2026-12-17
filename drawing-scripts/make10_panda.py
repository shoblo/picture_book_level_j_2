"""Tian Tian, a Giant Panda — new pictures for Picture books 10th part 2 (a photo book: every picture is a new
drawing). Borrowed, unchanged: raccoon from make_woodsyband.py, plane from vehicles.py.
From the shared library: sitcat, standdog, rock, pine, sun, cloud, hills, sparkle, heart, ballz.
New: a giant panda (sitting, eating, or on all fours) with black legs, ears and eye patches, a panda cub,
bamboo stalks and a bamboo forest, tree stumps, misty mountains, a zoo sign and fence, a biscuit, a fruit
popsicle, a weight chart with bars, a hanging tyre toy.
Moving parts: eyes blink, bamboo leaves drift, the cub's head tilts, hearts bob. The sun never moves."""
from b10lib import *

raccoon = borrow10("make_woodsyband.py", ["raccoon"])["raccoon"]
BLACK, WHITE = "#2b2b2b", "#fbfbf6"


def panda(x, y, s=1, pose="sit", held="", flip=False, mouth="smile"):
    """a giant panda, bottom at y. pose: sit (front, paws up) | walk (side view on all fours, facing right)"""
    f = -1 if flip else 1
    mouth_d = {"smile": f'<path d="M-12 -196 Q0 -186 12 -196" fill="none" stroke="{K}" stroke-width="4"/>',
               "chew": part("talk", f'<ellipse cx="0" cy="-192" rx="10" ry="7" fill="#8a2a3a" {O4}/>', "50% 0%")}[mouth]
    if pose == "walk":
        legs = "".join(f'<rect x="{lx}" y="-90" width="50" height="90" rx="20" fill="{BLACK}" {O}/>' for lx in (-150, -90, 60, 110))
        return (f'<g transform="translate({x} {y}) scale({s * f} {s})">' + legs
                + f'<ellipse cx="0" cy="-130" rx="170" ry="90" fill="{WHITE}" {O}/><path d="M-60 -210 Q-20 -130 -70 -60 Q-110 -100 -100 -180 Z" fill="{BLACK}"/>'
                + f'<circle cx="170" cy="-170" r="62" fill="{WHITE}" {O}/><circle cx="140" cy="-226" r="20" fill="{BLACK}" {O4}/><circle cx="196" cy="-226" r="20" fill="{BLACK}" {O4}/>'
                + f'<ellipse cx="186" cy="-176" rx="16" ry="20" fill="{BLACK}" transform="rotate(20 186 -176)"/>' + part("blink", f'<circle cx="188" cy="-176" r="6" fill="#fff"/>')
                + f'<ellipse cx="228" cy="-152" rx="10" ry="7" fill="{K}"/></g>')
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">'
            f'<ellipse cx="-60" cy="-20" rx="46" ry="30" fill="{BLACK}" {O}/><ellipse cx="60" cy="-20" rx="46" ry="30" fill="{BLACK}" {O}/>'
            f'<ellipse cx="0" cy="-90" rx="100" ry="96" fill="{WHITE}" {O}/><path d="M-96 -130 Q0 -110 96 -130 Q90 -160 0 -150 Q-90 -160 -96 -130 Z" fill="{BLACK}"/>'
            f'<path d="M-80 -140 Q-120 -90 -60 -60 M80 -140 Q120 -90 60 -60" fill="none" stroke="{K}" stroke-width="44" stroke-linecap="round"/>'
            f'<path d="M-80 -140 Q-120 -90 -60 -60 M80 -140 Q120 -90 60 -60" fill="none" stroke="{BLACK}" stroke-width="32" stroke-linecap="round"/>'
            f'<circle cx="-50" cy="-262" r="24" fill="{BLACK}" {O4}/><circle cx="50" cy="-262" r="24" fill="{BLACK}" {O4}/>'
            f'<circle cx="0" cy="-210" r="66" fill="{WHITE}" {O}/>'
            f'<ellipse cx="-26" cy="-218" rx="16" ry="22" fill="{BLACK}" transform="rotate(30 -26 -218)"/><ellipse cx="26" cy="-218" rx="16" ry="22" fill="{BLACK}" transform="rotate(-30 26 -218)"/>'
            + part("blink", f'<circle cx="-24" cy="-216" r="6" fill="#fff"/><circle cx="24" cy="-216" r="6" fill="#fff"/>')
            + f'<ellipse cx="0" cy="-200" rx="10" ry="7" fill="{K}"/>' + mouth_d + held + '</g>')


def cub(x, y, s=1, flip=False):
    return part("tilt", panda(x, y, s, flip=flip), "50% 100%")


def bamboo(x, y, h=400, s=1, leaves=True):
    seg = "".join(f'<path d="M{x - 10 * s} {y - k} H{x + 10 * s}" stroke="#5a8a2a" stroke-width="4"/>' for k in range(60, int(h), 60))
    lv = part("drift", "".join(f'<path d="M{x} {y - k} q{30 * d} -20 {60 * d} -10 q-30 16 {-60 * d} 10 Z" fill="#6cc04a" {O4}/>' for k, d in ((h * .6, 1), (h * .75, -1), (h * .9, 1)))) if leaves else ""
    return f'<rect x="{x - 10 * s}" y="{y - h}" width="{20 * s}" height="{h}" rx="8" fill="#a8c84a" {O4}/>' + seg + lv


def stalk(x, y, s=1, rot=0):
    """a short bamboo stick held in a paw"""
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-8" y="-90" width="16" height="140" rx="6" fill="#a8c84a" {O4}/><path d="M0 -90 q30 -30 50 -20 q-20 20 -50 20 Z" fill="#6cc04a" {O4}/></g>'


def forest(gy=470, n=9):
    return (f'<rect width="600" height="600" fill="#e3f2d0"/>' + "".join(bamboo(30 + k * 66, gy, 380 + (k % 3) * 40) for k in range(n))
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#7cc95a" {O}/>')


def mountains():
    return (f'<rect width="600" height="600" fill="#dff0f8"/><path d="M0 400 L120 180 L240 360 L360 140 L480 330 L600 200 V600 H0 Z" fill="#9ac0a0" {O}/>'
            f'<path d="M0 470 Q300 430 600 470 V600 H0 Z" fill="#6cb05a" {O}/>' + "".join(bamboo(x, 480, 160, .8) for x in (60, 120, 500, 560)))


def zoo(gy=470):
    return (f'<rect width="600" height="600" fill="#cfeaff"/>' + sun(520, 80, 38) + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#9cd06a" {O}/>'
            + rock(470, gy + 20, 1.2) + "".join(f'<path d="M{x} {gy + 40} V{gy - 60}" stroke="#8a6a4a" stroke-width="8"/>' for x in range(20, 600, 60))
            + f'<path d="M0 {gy - 40} H600 M0 {gy} H600" stroke="#8a6a4a" stroke-width="6"/>')


def biscuit(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-26" y="-18" width="52" height="36" rx="8" fill="#d9a060" {O4}/><circle cx="-8" cy="0" r="3" fill="#8a5a34"/><circle cx="10" cy="-4" r="3" fill="#8a5a34"/></g>'


def popsicle(x, y, s=1, c="#ff5fa2"):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-6" y="0" width="12" height="40" fill="#e8c38a" {O4}/><rect x="-26" y="-80" width="52" height="84" rx="24" fill="{c}" {O4}/></g>'


def chart():
    """a weight chart: cat, dog and panda on bars of 8, 75 and 275"""
    t = lambda x, y, s, sz=26: f'<text x="{x}" y="{y}" text-anchor="middle" {FONT} font-size="{sz}" fill="{K}">{s}</text>'
    return (f'<rect width="600" height="600" fill="#ffffff"/>' + t(150, 70, "Weight Chart", 36)
            + f'<rect x="80" y="540" width="100" height="20" fill="#9aa3ad" {O4}/><rect x="240" y="420" width="100" height="140" fill="#9aa3ad" {O4}/><rect x="410" y="220" width="120" height="340" fill="#9aa3ad" {O4}/>'
            + sitcat(130, 540, .3) + standdog(290, 420, .4) + panda(470, 220, .45)
            + t(130, 590, "8 pounds", 22) + t(290, 590, "75 pounds", 22) + t(470, 590, "275 pounds", 22))


def tyre(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -200 V-60" stroke="#8a6a4a" stroke-width="8"/>'
            f'<circle cx="0" cy="0" r="60" fill="none" stroke="{K}" stroke-width="30"/><circle cx="0" cy="0" r="60" fill="none" stroke="#3d3d3d" stroke-width="20"/></g>')


P = {}

# cover: Tian Tian sits on a rock
P["cover"] = svg("#cfeaff", zoo() + panda(300, 560, 1.1, held=stalk(70, -150, 1, 20), mouth="chew"))

# p3 This is Tian Tian. He is a giant panda. Most giant pandas have black and white fur like Tian Tian.
P["p3"] = svg("#e3f2d0", forest() + panda(300, 580, 1.2, held=stalk(70, -150, 1, 20), mouth="chew"))

# p4 Tian Tian has black fur around his eyes. Raccoons do too. But Tian Tian is not a raccoon. He is a bear.
P["p4"] = svg("#e3f2d0", f'<rect width="600" height="600" fill="#e3f2d0"/><rect y="460" width="600" height="150" fill="#9cd06a" {O}/>'
    + panda(180, 590, .95) + f'<g transform="translate(460 600) scale(.9)">{raccoon(0, 0, 1)}</g>')

# p5 Tian Tian was born in China. He now lives at a zoo in the United States ... came when he was three ... a special place for pandas.
P["p5"] = svg("#cfeaff", zoo() + f'<rect x="60" y="300" width="170" height="80" rx="8" fill="#fff" {O}/>'
    + f'<text x="145" y="352" text-anchor="middle" {FONT} font-size="34" fill="{K}">ZOO</text>' + f'<path d="M145 380 V470" stroke="#8a6a4a" stroke-width="10"/>'
    + panda(380, 600, .8, pose="walk") + cub(140, 590, .4))

# p6 China is the only place where wild giant pandas live. They live in mountain forests. Only about 1,600 wild giant pandas.
P["p6"] = svg("#dff0f8", mountains() + panda(260, 590, .65, pose="walk") + cub(470, 590, .35))

# p7 All giant pandas eat bamboo. Bamboo grows in mountain forests ... people are cutting down the forests ... pandas cannot survive.
P["p7"] = svg("#e3f2d0", forest(470, 5) + "".join(f'<path d="M{x - 22} 480 L{x - 18} 440 H{x + 18} L{x + 22} 480 Z" fill="#a8c84a" {O4}/><ellipse cx="{x}" cy="440" rx="18" ry="7" fill="#e8e0a0" {O4}/>' for x in (380, 450, 520))
    + panda(470, 600, .55, mouth="smile"))

# p8 Tian Tian eats bamboo, 40 pounds every day. He also eats biscuits ... special fruit popsicles, too.
P["p8"] = svg("#cfeaff", zoo() + panda(260, 590, 1, held=stalk(70, -150, 1, 20), mouth="chew") + biscuit(460, 560, 1.2) + biscuit(520, 580, 1.2) + popsicle(420, 520, 1.1))

# p9 Tian Tian is very big and strong. He weighs 275 pounds. That's as much as 34 cats.
P["p9"] = svg("#ffffff", chart())

# p10 Tian Tian turned eight in 2005. He became a father ... his baby was born at the zoo ... growing strong like Tian Tian.
P["p10"] = svg("#cfeaff", zoo() + panda(220, 590, 1) + cub(430, 590, .45, flip=True) + heart(330, 260, .7))

# p11 Tian Tian stays strong by playing. He plays with toys. He also plays in trees. Do you like to play? How is Tian Tian like you?
P["p11"] = svg("#cfeaff", zoo() + f'<path d="M80 480 V180 L300 120" fill="none" stroke="#8a6a4a" stroke-width="30" stroke-linecap="round"/>' + tyre(260, 330, .8)
    + panda(430, 590, .85) + ballz(150, 560, 36, "#ef4b3c", "#ffd23f"))

save("tian-tian-a-giant-panda", P)

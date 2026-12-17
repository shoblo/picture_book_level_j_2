"""Scaredy Crow — new pictures for Picture books 7th.
Two crows: Spike (a little red cap) and Billy (a yellow scarf).  The scarecrow wears blue overalls, a green
shirt and a yellow straw hat on a burlap face with a stitched smile; it stands on a pole in a cornfield.
Evening and night skies, wind lines while the wind blows, a green tractor (make5_country.py) to hide under.
The crow body comes from make7_gaggle.py; this script adds the cap, scarf, eye shapes and wings that point.
Moving parts: scarecrow arms and corn sway (tilt), wind drifts, eyes blink, the crows' wings flap."""
from b7lib import *

_g = borrow7("make7_gaggle.py", ["crow"])
gcrow = _g["crow"]
tractor = borrow7("make5_country.py", ["tractor"])["tractor"]

def crowbird(x, y, s=1, who="spike", flip=False, eyes="look", fly=False, wing_up=False, sweat=False, talk=False):
    """a crow from make7_gaggle with Spike's red cap or Billy's yellow scarf; eyes: look, wide, shut, happy"""
    f = -1 if flip else 1
    acc = (f'<path d="M24 -72 Q44 -96 66 -72 Z" fill="#ef3b2c" {O4}/><path d="M58 -74 l22 4" stroke="{K}" stroke-width="6" stroke-linecap="round"/>' if who == "spike"
           else f'<path d="M24 -44 Q44 -30 62 -46 L64 -36 Q44 -20 22 -34 Z" fill="#ffd23f" {O4}/><path d="M30 -36 l-10 26 l12 -4 Z" fill="#ffd23f" {O4}/>')
    eye = {"look": f'<circle cx="50" cy="-60" r="6" fill="#fff" stroke="{K}" stroke-width="2"/><circle cx="52" cy="-60" r="3" fill="{K}"/>',
           "wide": f'<circle cx="50" cy="-60" r="10" fill="#fff" stroke="{K}" stroke-width="3"/><circle cx="52" cy="-60" r="3" fill="{K}"/>',
           "shut": f'<path d="M42 -60 q8 6 16 0" fill="none" stroke="#fff" stroke-width="3"/>',
           "happy": f'<path d="M42 -58 q8 -8 16 0" fill="none" stroke="#fff" stroke-width="3"/>'}[eyes]
    extra = ""
    if wing_up:
        extra += part("flap", f'<path d="M-10 -44 Q20 -120 40 -100 Q20 -70 10 -30 Z" fill="#3d3d4a" {O4}/>', "0% 100%")
    if sweat:
        extra += part("bob", f'<path d="M80 -90 q-8 12 0 16 q8 -4 0 -16 Z" fill="#7cc7ff" stroke="{K}" stroke-width="2"/>')
    if talk:
        extra += part("talk", f'<path d="M62 -54 l16 6 l-14 2 Z" fill="#ff8fb1" {O4}/>', "60px -54px")
    return gcrow(x, y, s, flip, fly) + f'<g transform="translate({x} {y}) scale({s * f} {s})">' + part("blink", eye, "50px -60px") + acc + extra + '</g>'

def cornstalk(x, y, s=1, sway=False):
    body = (f'<path d="M0 0 V-260" stroke="{K}" stroke-width="14"/><path d="M0 0 V-260" stroke="#5bbf4a" stroke-width="8"/>'
            f'<path d="M0 -80 Q-60 -110 -80 -70 Q-40 -96 0 -70 Z M0 -150 Q60 -190 90 -150 Q40 -170 0 -138 Z M0 -210 Q-50 -250 -70 -220 Q-30 -236 0 -200 Z" fill="#5bbf4a" {O4}/>'
            f'<ellipse cx="14" cy="-120" rx="12" ry="28" fill="#ffd23f" {O4}/><path d="M6 -96 l8 -40 l8 40" fill="#8fd46a" {O4}/>'
            f'<path d="M0 -260 l-12 -26 M0 -260 l0 -30 M0 -260 l12 -26" stroke="#c9a06a" stroke-width="5"/>')
    g = f'<g transform="translate({x} {y}) scale({s})">{body}</g>'
    return part("tilt", g, f"{x}px {y}px") if sway else g

def cornrow(y, s=.6, step=60, x0=0, x1=600, sway=False, skip=()):
    return "".join(cornstalk(x, y, s, sway) for x in range(x0, x1 + 1, step) if x not in skip)

def scarecrow(x, y, s=1, arms="still"):
    """the pole stands at x,y; arms: still, one (left arm lifts), both"""
    def arm(side, move):
        d = side
        sl = (f'<path d="M0 -330 L{d * 150} {-330 + 10}" stroke="{K}" stroke-width="50" stroke-linecap="round"/><path d="M0 -330 L{d * 150} {-330 + 10}" stroke="#3fae49" stroke-width="36" stroke-linecap="round"/>'
              f'<path d="M{d * 170} -330 l{d * 20} -14 M{d * 170} -322 l{d * 24} 0 M{d * 170} -314 l{d * 20} 14" stroke="#e8c15a" stroke-width="7" stroke-linecap="round"/>'
              f'<rect x="{d * 140 - 10}" y="-344" width="20" height="30" fill="#9fdd7a" {O4}/>')
        return part("tilt", sl, "0px -330px") if move else sl
    lm = arms in ("one", "both")
    rm = arms == "both"
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-10" y="-300" width="20" height="300" fill="#8a5a33" {O4}/>'
            + arm(-1, lm) + arm(1, rm)
            + f'<path d="M-60 -350 H60 V-170 Q0 -150 -60 -170 Z" fill="#3f6fb5" {O}/><rect x="-40" y="-310" width="80" height="60" rx="6" fill="#5a8fd8" {O4}/>'
            f'<path d="M-50 -350 V-380 M50 -350 V-380" stroke="#3f6fb5" stroke-width="16"/><circle cx="-40" cy="-336" r="6" fill="#ffd23f" {O4}/><circle cx="40" cy="-336" r="6" fill="#ffd23f" {O4}/>'
            f'<path d="M-30 -170 l-8 24 l10 -4 l4 10 l8 -26 M30 -170 l8 24 l-10 -4 l-4 10 l-8 -26" fill="#e8c15a" {O4}/>'
            f'<rect x="-50" y="-390" width="100" height="24" rx="8" fill="#3fae49" {O4}/>'
            f'<circle cx="0" cy="-440" r="56" fill="#d9b27a" {O}/>'
            f'<path d="M-24 -450 l12 12 M-12 -450 l-12 12 M12 -450 l12 12 M24 -450 l-12 12" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M-26 -414 Q0 -396 26 -414" fill="none" stroke="{K}" stroke-width="5"/>' + "".join(f'<path d="M{dx} -416 v10" stroke="{K}" stroke-width="3"/>' for dx in (-14, 0, 14))
            + f'<path d="M-110 -472 Q0 -440 110 -472 Q90 -456 60 -460 L40 -540 Q0 -556 -40 -540 L-60 -460 Q-90 -456 -110 -472 Z" fill="#ffd23f" {O}/>'
            f'<path d="M-58 -470 Q0 -456 58 -470" fill="none" stroke="#ef3b2c" stroke-width="10"/></g>')

def sky(kind, cid):
    if kind == "evening":
        top, bot = "#ff9a6a", "#ffd88a"
    else:
        top, bot = "#151236", "#2f2a6a"
    r = random.Random(len(cid) * 7)
    stars = "" if kind == "evening" else part("twinkle", "".join(f'<circle cx="{r.randint(10, 590)}" cy="{r.randint(10, 300)}" r="{r.choice((2, 3))}" fill="#fff"/>' for _ in range(30)))
    return f'<defs><linearGradient id="{cid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs><rect width="600" height="600" fill="url(#{cid})"/>' + stars

def ground(y=470, c="#6b8f3a"):
    return f'<rect y="{y}" width="600" height="{600 - y}" fill="{c}"/><path d="M0 {y} H600" stroke="{K}" stroke-width="6"/>'

def fence(y=470, x0=-10, x1=610):
    posts = "".join(f'<rect x="{x}" y="{y - 110}" width="18" height="120" fill="#b98a5e" {O4}/>' for x in range(x0 + 20, x1, 110))
    return f'<rect x="{x0}" y="{y - 90}" width="{x1 - x0}" height="16" fill="#c9a06a" {O4}/><rect x="{x0}" y="{y - 50}" width="{x1 - x0}" height="16" fill="#c9a06a" {O4}/>' + posts

def wind(y0=120, n=3):
    return part("drift", "".join(f'<path d="M{20 + k * 60} {y0 + k * 70} q80 -30 160 0 t160 0 q30 0 30 -24 q0 -20 -20 -20" fill="none" stroke="#bfe6ff" stroke-width="7" stroke-linecap="round"/>' for k in range(n)))

def moon_(x=500, y=90):
    return moon(x, y, 36)

P = {}
# cover: Spike and Billy on the fence at dusk, the scarecrow in the corn behind them
P["cover"] = svg("#ffb27a", sky("evening", "c0") + sun(470, 400, 50) + ground(460) + cornrow(470, .55, 70, 0, 600, skip=(210, 280))
    + scarecrow(250, 520, .65) + fence(560) + crowbird(150, 456, .9, "spike") + crowbird(430, 456, .9, "billy", flip=True))

# p3 "Let's sleep here," Spike said. "Is that the farmer over there?" Billy asked.
P["p3"] = svg("#ffb27a", sky("evening", "c3") + sun(90, 380, 44) + ground(430) + cornrow(440, .45, 60, 280, 600, skip=(460,)) + scarecrow(460, 470, .45)
    + fence(580, -10, 320) + crowbird(80, 476, .95, "spike", talk=True) + crowbird(240, 476, .95, "billy", wing_up=True)
    + bubble(185, 90, "Let's sleep here.", 26, "left") + bubble(330, 170, "Is that the farmer?", 26, "left"))

# p4 "I think it's a scarecrow. But he does not scare me!"  Spike puffs up on a post
P["p4"] = svg("#ffb27a", sky("evening", "c4") + ground(420) + cornrow(430, .5, 70, 0, 600, skip=(350, 420, 490)) + scarecrow(430, 520, .62)
    + f'<rect x="100" y="420" width="40" height="180" fill="#b98a5e" {O}/>' + crowbird(110, 420, 1.15, "spike", wing_up=True, talk=True)
    + crowbird(200, 590, .7, "billy", eyes="look") + bubble(210, 80, "He does not scare me!", 26, "left"))

# p5 that night an arm moved; Spike hides under the corn
P["p5"] = svg("#151236", sky("night", "c5") + moon_(90, 90) + ground(470, "#3f5a2a") + scarecrow(400, 560, .7, "one")
    + cornrow(480, .5, 70, 0, 240) + crowbird(150, 560, .8, "spike", eyes="wide", sweat=True)
    + cornstalk(110, 600, .75) + cornstalk(220, 600, .7) + soundword(250, 160, "?!", 50, "#ffd23f"))

# p6 then both arms and the corn moved; Spike hides under the tractor
P["p6"] = svg("#151236", sky("night", "c6") + moon_(520, 80) + ground(470, "#3f5a2a") + cornrow(470, .5, 60, 360, 600, True) + scarecrow(490, 520, .55, "both")
    + wind(60, 2) + tractor(190, 600, 1.4, "#3fae49") + crowbird(238, 598, .55, "spike", eyes="wide", sweat=True))

# p7 "Spike, why are you hiding?" Billy asked. "I am hiding from the farmer."
P["p7"] = svg("#151236", sky("night", "c7") + moon_(520, 80) + ground(470, "#3f5a2a") + cornrow(470, .45, 60, 360, 600) + tractor(200, 600, 1.4, "#3fae49")
    + crowbird(248, 598, .55, "spike", eyes="wide", talk=True) + crowbird(470, 590, .9, "billy", flip=True, talk=True)
    + bubble(390, 90, "Why are you hiding?", 26, "right") + bubble(170, 200, "From the farmer!", 24, "left"))

# p8 Billy thinks about why the scarecrow moved
P["p8"] = svg("#151236", sky("night", "c8") + ground(470, "#3f5a2a") + f'<rect x="360" y="470" width="40" height="130" fill="#b98a5e" {O}/>'
    + crowbird(370, 470, 1.2, "billy", flip=True) + thought(220, 160, 300, 180, f'<g transform="translate(200 236) scale(.3)">{scarecrow(0, 0, 1, "both")}</g>' + f'<path d="M90 130 q30 -16 60 0 M90 170 q30 -16 60 0" fill="none" stroke="#7cc7ff" stroke-width="6"/>' + text(310, 180, "?", 50, "#7c4dff"), (360, 380)))

# p9 the wind stopped: corn and scarecrow are still
P["p9"] = svg("#151236", sky("night", "c9") + moon_(300, 110) + ground(470, "#3f5a2a") + cornrow(480, .55, 70, 0, 600, skip=(280, 350)) + scarecrow(310, 560, .7)
    + crowbird(90, 590, .55, "billy") + text(140, 260, "Shh ...", 40, "#fff"))

# p10 Billy: "Now I know. The wind moved the scarecrow and the corn."
P["p10"] = svg("#151236", sky("night", "c10") + moon_(80, 80) + wind(150, 2) + ground(470, "#3f5a2a") + cornrow(470, .45, 60, 360, 600, True) + scarecrow(470, 520, .55, "both")
    + crowbird(170, 560, 1.1, "billy", wing_up=True, talk=True, eyes="happy") + bubble(170, 230, "Now I know!", 30, "left") + soundword(330, 110, "!", 60, "#ffd23f"))

# p11 "It is the wind moving the scarecrow. Don't be scared."  Billy and Spike side by side
P["p11"] = svg("#151236", sky("night", "c11") + moon_(520, 70) + wind(120, 2) + ground(470, "#3f5a2a") + cornrow(470, .45, 70, 0, 160, True) + scarecrow(110, 520, .5, "both")
    + crowbird(290, 590, .9, "billy", talk=True) + crowbird(500, 590, .8, "spike", flip=True, eyes="wide") + bubble(360, 240, "It's the wind!", 28, "left"))

# p12 "Oh, no! Silly me," said Spike.  he covers his face with a wing; Billy laughs
P["p12"] = svg("#ffd88a", sky("evening", "c12") + ground(450) + cornrow(460, .45, 70, 0, 600, skip=(420,)) + scarecrow(420, 500, .5)
    + crowbird(160, 590, 1.1, "spike", eyes="shut", wing_up=True, talk=True) + crowbird(450, 590, .8, "billy", flip=True, eyes="happy") + bubble(150, 110, "Silly me!", 32, "left"))

save("scaredy-crow", P)

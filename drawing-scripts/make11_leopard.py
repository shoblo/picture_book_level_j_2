"""Leopard, Ram, and Jackal — new pictures for Picture books 11th part 1 (our own drawings, not the book's).
New characters of our own: Leopard (a gold big cat with ring spots), Jackal (a slim tan dog with big ears and a dark
saddle), Ram (a woolly sheep with curled horns), his wife (a woolly sheep with a pink flower) and their baby lamb
in a purple blanket.  New: a round grass hut with a pointed thatched roof, a flat-topped savanna tree, a long
string from Leopard's neck to Jackal's leg, rocks, a hut inside with a little table and a window.
Gentle on purpose: no hunting or biting is shown; the crying baby has tears only.
From the shared library: svg, part, shadow, cloud, sun, bush, think.
Moving parts: eyes blink, tails wag, heads tilt, clouds drift, the crying baby's tears bob.  The sun never moves."""
from b11lib import *

GOLD, GOLD2, SPOT = "#f2b84b", "#fff2cf", "#7a4a1a"
TAN, TAN2, SADDLE = "#d9b26a", "#fff3dc", "#6b5a4a"
WOOL, FACE, HORN = "#fbf6ea", "#f2dcc4", "#b07a3a"


def eyes(ex, ey, expr, dx=26, r=7):
    """a pair of eyes at ex, ey (side view: the far eye peeks behind); scared eyes are big and round"""
    if expr == "scared":
        e = (f'<circle cx="{ex}" cy="{ey}" r="{r + 7}" fill="#fff" {O4}/><circle cx="{ex + 3}" cy="{ey}" r="{r - 2}" fill="{K}"/>'
             f'<circle cx="{ex + dx}" cy="{ey}" r="{r + 6}" fill="#fff" {O4}/><circle cx="{ex + dx + 3}" cy="{ey}" r="{r - 2}" fill="{K}"/>')
    elif expr in ("laugh", "happy"):
        e = f'<path d="M{ex - 9} {ey + 3} q9 -12 18 0 M{ex + dx - 9} {ey + 3} q9 -12 18 0" fill="none" stroke="{K}" stroke-width="5"/>'
    else:
        e = f'<circle cx="{ex}" cy="{ey}" r="{r}" fill="{K}"/><circle cx="{ex + dx}" cy="{ey}" r="{r}" fill="{K}"/>'
    return part("blink", e)


def leopard(x, y, s=1, flip=False, expr="calm", pose="stand", collar=False):
    """Leopard, side view facing right, feet at y.  pose: stand | run | sit; expr: calm | scared | happy"""
    f = -1 if flip else 1
    run = pose == "run"
    sit = pose == "sit"
    by = -120 if not run else -110
    spots = "".join(f'<circle cx="{px}" cy="{py}" r="9" fill="none" stroke="{SPOT}" stroke-width="5"/><circle cx="{px}" cy="{py}" r="3" fill="{SPOT}"/>'
                    for px in range(-110, 120, 30) for py in (by - 26, by, by + 24) if (px // 30 + py // 26) % 2 == 0)

    def leg(lx, ang, cls=None):
        g = (f'<g transform="rotate({ang} {lx} {by + 20})"><rect x="{lx - 15}" y="{by + 10}" width="30" height="{-by - 6}" rx="13" fill="{GOLD}" {O}/>'
             f'<ellipse cx="{lx + 6}" cy="-4" rx="21" ry="10" fill="{GOLD2}" {O4}/></g>')
        return g
    if run:
        back, front = leg(-80, 40) + leg(70, -45), leg(-50, 30) + leg(100, -55)
    elif sit:
        back, front = "", leg(70, 0) + leg(100, 0)
    else:
        back, front = leg(-80, 0) + leg(70, 0), leg(-50, 0) + leg(100, 0)
    td = "M-70 -14 Q-170 -10 -180 -60 Q-184 -90 -160 -96" if sit else f"M-110 {by - 10} Q-190 {by - 20} -200 {by + 50} Q-205 {by + 80} -180 {by + 90}"
    tail = part("wag", f'<path d="{td}" fill="none" stroke="{K}" stroke-width="26" stroke-linecap="round"/>'
                f'<path d="{td}" fill="none" stroke="{GOLD}" stroke-width="15" stroke-linecap="round"/>', "100% 0%")
    if sit:
        body = (f'<defs><clipPath id="lb{x}{y}"><path d="M-80 0 Q-110 -120 40 -190 Q120 -200 120 -120 Q110 -40 80 0 Z"/></clipPath></defs>'
                f'<path d="M-80 0 Q-110 -120 40 -190 Q120 -200 120 -120 Q110 -40 80 0 Z" fill="{GOLD}" {O}/>'
                f'<g clip-path="url(#lb{x}{y})">' + "".join(f'<circle cx="{px}" cy="{py}" r="9" fill="none" stroke="{SPOT}" stroke-width="5"/>' for px, py in ((-40, -60), (0, -100), (40, -150), (-20, -20), (30, -50), (60, -100))) + '</g>'
                f'<ellipse cx="-70" cy="-8" rx="40" ry="14" fill="{GOLD2}" {O4}/>')
        hx, hy = 120, -230
    else:
        body = (f'<defs><clipPath id="lb{x}{y}"><ellipse cx="0" cy="{by}" rx="125" ry="50"/></clipPath></defs>'
                f'<ellipse cx="0" cy="{by}" rx="125" ry="50" fill="{GOLD}" {O}/><g clip-path="url(#lb{x}{y})">{spots}<ellipse cx="0" cy="{by + 44}" rx="100" ry="18" fill="{GOLD2}"/></g>')
        hx, hy = 150, by - 60
    ears_down = expr == "scared"
    ear = lambda ex, ang: f'<g transform="rotate({ang} {ex} {hy - 40})"><path d="M{ex - 18} {hy - 30} Q{ex} {hy - 74} {ex + 18} {hy - 30} Z" fill="{GOLD}" {O4}/><path d="M{ex - 8} {hy - 36} Q{ex} {hy - 60} {ex + 8} {hy - 36} Z" fill="#ff9fb0"/></g>'
    mouth = (f'<ellipse cx="{hx + 40}" cy="{hy + 30}" rx="9" ry="11" fill="#7a2a1a" {O4}/>' if expr == "scared" else
             f'<path d="M{hx + 26} {hy + 26} q14 10 30 0" fill="none" stroke="{K}" stroke-width="4"/>')
    head = (ear(hx - 26, -40 if ears_down else -10) + ear(hx + 20, 40 if ears_down else 12)
            + f'<circle cx="{hx}" cy="{hy}" r="50" fill="{GOLD}" {O}/>'
            + "".join(f'<circle cx="{hx + px}" cy="{hy + py}" r="5" fill="{SPOT}"/>' for px, py in ((-30, -24), (-36, 4), (-20, -38), (-14, 26)))
            + f'<ellipse cx="{hx + 30}" cy="{hy + 18}" rx="30" ry="22" fill="{GOLD2}" {O4}/>'
            + f'<path d="M{hx + 44} {hy + 6} h16 l-8 9 Z" fill="#8a4a2a"/>' + mouth
            + f'<path d="M{hx + 52} {hy + 18} l34 -6 M{hx + 52} {hy + 24} l34 6" stroke="{K}" stroke-width="2"/>'
            + eyes(hx + 6, hy - 14, expr, 30, 7))
    neck = f'<path d="M{hx - 50} {hy + 34} Q{hx - 10} {hy + 64} {hx + 10} {hy + 48}" fill="none" stroke="#ef3b2c" stroke-width="10"/>' if collar else ""
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">' + shadow(0, 2, 130) + tail + back + body + front
            + part("tilt", head, f"{hx}px {hy + 50}px") + neck + '</g>')


def jackal(x, y, s=1, flip=False, expr="calm", pose="stand"):
    """Jackal, side view facing right, feet at y.  expr: calm | laugh | scared | dizzy; pose: stand | sit"""
    f = -1 if flip else 1
    sit = pose == "sit"
    by = -110
    legs = lambda xs: "".join(f'<rect x="{lx - 9}" y="{by + 10}" width="18" height="{-by - 4}" rx="8" fill="{TAN}" {O4}/><ellipse cx="{lx + 4}" cy="-3" rx="13" ry="7" fill="{TAN2}" {O4}/>' for lx in xs)
    tail = part("wag", f'<path d="M-80 {by - 6} Q-150 {by + 10} -150 {by + 90} Q-110 {by + 70} -80 {by + 14} Z" fill="{TAN}" {O}/><path d="M-150 {by + 90} Q-140 {by + 60} -126 {by + 66} Z" fill="{K}"/>', "100% 0%")
    if sit:
        body = (f'<path d="M-70 0 Q-90 -100 20 -170 Q90 -180 90 -110 Q80 -40 60 0 Z" fill="{TAN}" {O}/><path d="M-50 -60 Q-20 -150 40 -166 Q-40 -110 -50 -60 Z" fill="{SADDLE}"/>'
                f'<ellipse cx="-60" cy="-6" rx="34" ry="11" fill="{TAN2}" {O4}/>' + legs((50, 74)))
        hx, hy = 90, -210
    else:
        body = (legs((-60, 50)) + f'<ellipse cx="0" cy="{by}" rx="95" ry="36" fill="{TAN}" {O}/><path d="M-80 {by - 14} Q0 {by - 50} 80 {by - 18} Q0 {by - 30} -80 {by - 4} Z" fill="{SADDLE}"/>'
                f'<ellipse cx="0" cy="{by + 26}" rx="70" ry="10" fill="{TAN2}"/>' + legs((-36, 74)))
        hx, hy = 100, by - 50
    mouth = {"laugh": f'<path d="M{hx + 30} {hy + 14} Q{hx + 56} {hy + 40} {hx + 80} {hy + 12} Z" fill="#b3261e" {O4}/>',
             "scared": f'<ellipse cx="{hx + 50}" cy="{hy + 22}" rx="8" ry="9" fill="#7a2a1a" {O4}/>'}.get(expr, f'<path d="M{hx + 34} {hy + 16} q20 8 40 -2" fill="none" stroke="{K}" stroke-width="4"/>')
    eye = (f'<path d="M{hx - 4} {hy - 16} a8 8 0 1 1 8 8 a4 4 0 1 1 -4 -4" fill="none" stroke="{K}" stroke-width="3"/>' if expr == "dizzy" else eyes(hx + 2, hy - 12, expr, 22, 6))
    head = (f'<path d="M{hx - 26} {hy - 18} L{hx - 30} {hy - 84} L{hx + 2} {hy - 30} Z" fill="{TAN}" {O4}/><path d="M{hx - 24} {hy - 30} L{hx - 26} {hy - 66} L{hx - 8} {hy - 34} Z" fill="#ffc9b0"/>'
            f'<path d="M{hx + 4} {hy - 24} L{hx + 14} {hy - 88} L{hx + 32} {hy - 22} Z" fill="{TAN}" {O4}/>'
            f'<path d="M{hx - 34} {hy + 10} Q{hx - 30} {hy - 34} {hx + 10} {hy - 30} Q{hx + 50} {hy - 20} {hx + 90} {hy + 6} Q{hx + 60} {hy + 30} {hx} {hy + 32} Q{hx - 30} {hy + 30} {hx - 34} {hy + 10} Z" fill="{TAN}" {O}/>'
            f'<circle cx="{hx + 90}" cy="{hy + 6}" r="8" fill="{K}"/>' + mouth + eye)
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">' + shadow(0, 2, 100) + tail + body
            + part("tilt", head, f"{hx}px {hy + 30}px") + '</g>')


def horns():
    return (f'<path d="M-24 -40 Q-80 -70 -76 -10 Q-72 30 -36 24 Q-10 18 -20 -6" fill="none" stroke="{K}" stroke-width="30" stroke-linecap="round"/>'
            f'<path d="M-24 -40 Q-80 -70 -76 -10 Q-72 30 -36 24 Q-10 18 -20 -6" fill="none" stroke="{HORN}" stroke-width="20" stroke-linecap="round"/>'
            + "".join(f'<path d="M{rx} {ry} l12 6" stroke="#8a5a26" stroke-width="4"/>' for rx, ry in ((-56, -50), (-74, -20), (-66, 10))))


def sheep(x, y, s=1, flip=False, expr="happy", ram=True, bundle="", flower=False):
    """a woolly sheep standing, side view facing right, feet at y.  ram=True adds curled horns; bundle (svg in sheep
    coordinates) is drawn in front of the chest, held close; expr: happy | gruff | scared | calm"""
    f = -1 if flip else 1
    wool = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WOOL}" {O}/>' for cx, cy, r in
                   ((-90, -120, 44), (-40, -150, 50), (20, -152, 50), (70, -130, 46), (-60, -86, 44), (0, -90, 50), (60, -92, 44)))
    fill = f'<ellipse cx="0" cy="-118" rx="110" ry="54" fill="{WOOL}"/>'
    legs = "".join(f'<rect x="{lx - 11}" y="-70" width="22" height="70" rx="8" fill="#5a4a3a" {O4}/>' for lx in (-70, -30, 40, 80))
    hx, hy = 120, -170
    brow = {"gruff": f'<path d="M{hx - 4} {hy - 20} l24 10 M{hx + 26} {hy - 12} l20 -6" stroke="{K}" stroke-width="6"/>',
            "scared": f'<path d="M{hx - 4} {hy - 14} l22 -8 M{hx + 26} {hy - 22} l20 8" stroke="{K}" stroke-width="5"/>'}.get(expr, "")
    mouth = {"gruff": f'<path d="M{hx + 26} {hy + 40} h26" stroke="{K}" stroke-width="5"/>',
             "scared": f'<ellipse cx="{hx + 38}" cy="{hy + 40}" rx="8" ry="9" fill="#7a2a1a" {O4}/>'}.get(expr, f'<path d="M{hx + 24} {hy + 36} q16 12 32 0" fill="none" stroke="{K}" stroke-width="5"/>')
    head = (f'<ellipse cx="{hx - 30}" cy="{hy - 4}" rx="26" ry="14" transform="rotate(-20 {hx - 30} {hy - 4})" fill="{FACE}" {O4}/>'
            f'<path d="M{hx - 30} {hy - 30} Q{hx + 10} {hy - 50} {hx + 60} {hy + 10} Q{hx + 66} {hy + 50} {hx + 30} {hy + 52} Q{hx - 20} {hy + 50} {hx - 30} {hy - 30} Z" fill="{FACE}" {O}/>'
            + "".join(f'<circle cx="{hx + cx}" cy="{hy + cy}" r="16" fill="{WOOL}" {O4}/>' for cx, cy in ((-20, -34), (4, -42), (-30, -14)))
            + f'<path d="M{hx + 48} {hy + 22} q6 4 8 -2" fill="none" stroke="{K}" stroke-width="4"/>' + mouth + brow
            + eyes(hx + 14, hy - 2, expr if expr != "gruff" else "calm", 22, 6))
    hornset = f'<g transform="translate({hx - 34} {hy + 14})">{horns()}</g>' if ram else ""
    flw = (f'<g transform="translate({hx - 20} {hy - 40})">' + "".join(f'<circle cx="{px}" cy="{py}" r="10" fill="#ff5fa2" {O4}/>' for px, py in ((0, -10), (10, 0), (0, 10), (-10, 0)))
           + f'<circle r="6" fill="#ffd23f"/></g>') if flower else ""
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">' + shadow(0, 2, 120) + legs + wool + fill
            + part("tilt", hornset + head + flw, f"{hx - 20}px {hy + 40}px") + bundle + '</g>')


def baby(x, y, s=1, cry=False):
    """the baby lamb wrapped in a purple blanket, centre at x,y"""
    face = (f'<circle cx="0" cy="-20" r="30" fill="{FACE}" {O4}/>' + "".join(f'<circle cx="{cx}" cy="{cy}" r="12" fill="{WOOL}" {O4}/>' for cx, cy in ((-16, -46), (4, -52), (22, -42)))
            + (f'<path d="M-16 -24 q6 -6 12 0 M6 -24 q6 -6 12 0" fill="none" stroke="{K}" stroke-width="4"/><ellipse cx="0" cy="-4" rx="10" ry="8" fill="#b3261e" {O4}/>'
               + part("bob", '<path d="M-16 -16 q-6 10 0 14 q6 -4 0 -14 Z M18 -16 q-6 10 0 14 q6 -4 0 -14 Z" fill="#6ec3ff" stroke="#2f7de1" stroke-width="2"/>')
               if cry else f'<circle cx="-10" cy="-22" r="4" fill="{K}"/><circle cx="10" cy="-22" r="4" fill="{K}"/><path d="M-8 -6 q8 6 16 0" fill="none" stroke="{K}" stroke-width="3"/>'))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 0 Q-60 -50 -10 -54 Q50 -56 60 -10 Q70 50 0 56 Q-60 50 -60 0 Z" fill="#9b6fd8" {O}/>'
            + face + f'<path d="M-50 10 Q0 30 50 4" fill="none" stroke="#7c4dff" stroke-width="5"/></g>')


def flattree(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-10 0 L-6 -150 L-60 -220 M-6 -150 L50 -226" stroke="{K}" stroke-width="24" stroke-linecap="round"/>'
            f'<path d="M-10 0 L-6 -150 L-60 -220 M-6 -150 L50 -226" stroke="#8a5a33" stroke-width="14" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="-236" rx="140" ry="36" fill="#5bbf4a" {O}/><ellipse cx="-40" cy="-256" rx="70" ry="24" fill="#6fd05a" {O4}/></g>')


def hut(x, y, s=1, door=True):
    """a round grass hut with a pointed thatched roof, bottom at y"""
    straws = "".join(f'<path d="M{-150 + 30 * k} -150 L{-150 + 30 * k + 8} -110" stroke="#b8862a" stroke-width="4"/>' for k in range(11))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-120" y="-150" width="240" height="150" fill="#d9b26a" {O}/>'
            + "".join(f'<path d="M{-100 + 25 * k} -140 V-6" stroke="#b8862a" stroke-width="4"/>' for k in range(9))
            + (f'<path d="M-36 0 V-90 Q0 -120 36 -90 V0 Z" fill="#5a3a24" {O4}/>' if door else "")
            + f'<path d="M-160 -130 L0 -290 L160 -130 Q0 -100 -160 -130 Z" fill="#e8c46a" {O}/>{straws}</g>')


def plains(sky="#bfe9ff", gy=430, hill=False):
    h = f'<path d="M0 {gy + 10} Q150 {gy - 70} 330 {gy + 10} Z" fill="#a8d86a" {O}/>' if hill else ""
    return (f'<rect width="600" height="600" fill="{sky}"/>' + part("drift", cloud(140, 80, .55)) + sun(520, 80, 34)
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#c6e27a"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>' + h
            + "".join(f'<path d="M{gx} {gy + gyy} l6 -22 l6 22 l6 -18" fill="none" stroke="#7fae3a" stroke-width="5"/>' for gx, gyy in ((40, 120), (250, 70), (420, 140), (560, 60), (140, 40))))


def string(x1, y1, x2, y2, sag=40):
    return f'<path d="M{x1} {y1} Q{(x1 + x2) / 2} {max(y1, y2) + sag} {x2} {y2}" fill="none" stroke="#f4f4f4" stroke-width="7"/><path d="M{x1} {y1} Q{(x1 + x2) / 2} {max(y1, y2) + sag} {x2} {y2}" fill="none" stroke="{K}" stroke-width="2" stroke-dasharray="6 6"/>'


def rock(x, y, s=1):
    return f'<path d="M{x - 50 * s} {y} Q{x - 46 * s} {y - 40 * s} {x} {y - 44 * s} Q{x + 50 * s} {y - 40 * s} {x + 54 * s} {y} Z" fill="#9aa3ad" {O}/>'


def hutinside():
    return (f'<rect width="600" height="600" fill="#e8c890"/>' + "".join(f'<path d="M{wx} 0 V430" stroke="#c9a060" stroke-width="5"/>' for wx in range(30, 600, 50))
            + f'<rect x="210" y="60" width="180" height="140" fill="#bfe9ff" {O}/><path d="M210 170 Q300 120 390 170 V200 H210 Z" fill="#a8d86a"/>'
            + f'<rect y="430" width="600" height="170" fill="#b8864a"/><path d="M0 430 H600" stroke="{K}" stroke-width="5"/>')


P = {}
# cover: Ram holds his baby; Leopard and Jackal (tied by a string) look on from the grass
P["cover"] = svg("#bfe9ff", plains() + flattree(110, 430, .7) + sheep(150, 570, .85, False, "gruff", bundle=baby(150, -90, .9))
                 + jackal(545, 470, .36, True, "calm") + leopard(500, 585, .56, True, "scared", collar=True)
                 + string(416, 495, 525, 468, 30))

# p3 One day, Leopard went out hunting. He came upon Ram's house. Leopard was a great hunter, but he had never seen Ram in his life.
P["p3"] = svg("#bfe9ff", plains() + hut(440, 430, .9) + sheep(470, 520, .45, False, "happy") + leopard(170, 560, .8, False, "calm"))

# p4 Leopard was a little afraid of him. He went to Ram and said meekly, "Good day, friend. Who might you be?" "I am Ram," said Ram in a gruff voice.
P["p4"] = svg("#bfe9ff", plains() + leopard(160, 560, .8, False, "scared") + sheep(460, 560, 1.05, True, "gruff"))

# p5 "I am only Leopard," said Leopard softly. Leopard was so scared, he ran straight home ... to Jackal.
P["p5"] = svg("#bfe9ff", plains() + hut(100, 430, .6) + sheep(540, 470, .3, True, "gruff") + leopard(320, 540, .85, True, "scared", "run"))

# p6 "I had such a fright!" panted Leopard. "I saw such a fierce fellow! He had a large head, terrible horns, and a rough voice!"
P["p6"] = svg("#bfe9ff", plains() + leopard(170, 590, .8, False, "scared", "sit") + jackal(480, 570, .85, True, "calm", "sit")
              + think(150, 140, 230, 150, sheep(180, 250, .5, True, "gruff"), (266, 362)))

# p7 "How foolish you are!" Jackal laughed. "Ram cannot hurt a flea ... Tomorrow we shall go and eat him."
P["p7"] = svg("#bfe9ff", plains() + flattree(80, 430, .7) + leopard(160, 590, .8, False, "calm", "sit") + jackal(460, 580, .85, True, "laugh"))

# p8 Leopard was still afraid ... The next day, Jackal tied Leopard to his leg with a string. This way, Leopard could not run away.
P["p8"] = svg("#bfe9ff", plains() + leopard(200, 570, .75, False, "scared", collar=True) + jackal(470, 560, .7, False, "calm")
              + string(318, 432, 440, 545, 40))

# p9 Ram saw the two friends as they came to the top of the hill. Ram ran into his house. "Wife, what shall we do?"
P["p9"] = svg("#e8c890", hutinside() + f'<g transform="translate(300 160) scale(.18)">{leopard(-200, 0, 1, False, "calm", collar=True)}{jackal(300, 0, 1, False, "calm")}</g>'
              + sheep(150, 570, .85, False, "scared") + sheep(470, 570, .8, True, "calm", ram=False, flower=True))

# p10 "Have no fear," said his wife. "Take our child in your arms and go outside. Pinch her to make her cry as if she were hungry."
P["p10"] = svg("#e8c890", hutinside() + sheep(150, 570, .85, False, "happy", bundle=baby(160, -80, .8))
               + sheep(470, 570, .8, True, "happy", ram=False, flower=True))

# p11 Ram took the child and did as he was told. He stepped outside just as Leopard and Jackal arrived.
P["p11"] = svg("#bfe9ff", plains() + hut(500, 430, .7) + sheep(470, 580, .7, True, "calm", bundle=baby(150, -90, .8))
               + leopard(100, 560, .5, False, "scared", collar=True) + jackal(250, 560, .45, False, "calm") + string(175, 477, 241, 555, 30))

# p12 As soon as Leopard saw Ram, he grew afraid. He pulled back, but Jackal jerked the string. "Come on," he said. "He cannot hurt you."
P["p12"] = svg("#bfe9ff", plains() + leopard(170, 570, .8, True, "scared", collar=True) + jackal(440, 560, .8, False, "calm")
               + string(56, 450, 420, 555, 0))

# p13 Ram saw Leopard's fear, and he pinched the child. The child began to cry ... "Jackal, you have done well ..."
P["p13"] = svg("#bfe9ff", plains() + sheep(160, 570, .95, False, "gruff", bundle=baby(160, -90, .95, True))
               + leopard(540, 580, .56, True, "scared", collar=True) + jackal(560, 470, .34, True, "scared"))

# p14 These words were more than Leopard could stand. He leaped away and began to run, dragging Jackal with him ...
P["p14"] = svg("#bfe9ff", plains() + bush(80, 440, .8) + rock(540, 600, 1.2) + rock(330, 470, .7)
               + leopard(420, 520, .7, False, "scared", "run", collar=True)
               + f'<g transform="rotate(-150 150 470)">{jackal(150, 470, .55, False, "dizzy")}</g>'
               + string(160, 520, 520, 415, 10))

save("leopard-ram-and-jackal", P)

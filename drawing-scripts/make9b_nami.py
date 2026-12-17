"""Nami's Gifts — new pictures for Picture books 9th part 2.
Nami is roster girl Mia; Grandma Kato is Abuela (in a purple cardigan), Grandpa Kato is Grandpa, Cousin Mika is
Zoe, Uncle Yuri is Uncle and Aunt Hoshi is Aunt (in a baseball cap at the end).  New props: a craft table with
paints and glue, red gift boxes with gold ribbon (b4lib.gift), a painted flowerpot with a plant, a plate of sugar
cookies, a little elephant storybook, a big clay coin, a baseball key ring, socks with tiny baseballs, a TV with
a baseball game, a magnifying glass, a basement with a bat, a ball and a home plate.  Thought clouds point at
the thinker's head.  Moving parts: eyes blink, snow drifts past the window, gifts' ribbons bob, the TV picture
twinkles, the ball bobs.  No sun in this book."""
from b9blib import *

flowerpot = borrow9("make5_nolily.py", ["flowerpot"])["flowerpot"]
bat = borrow9("make5_team.py", ["bat"])["bat"]
bulb = borrow9("make7_lessenergy.py", ["bulb"])["bulb"]
NAMI, GMA, GPA, MIKA, YURI, HOSHI = "mia", "abuela", "grandpa", "zoe", "uncle", "aunt"
GMA_C = dict(shirt="#7c4dff")
HOSHI_C = dict(shirt="#3fbf7f", pants="#2f3f8a")

def hoshi(x, y, s=.7, expr="happy", **k):
    """Aunt Hoshi: roster Aunt in green, so she never looks like Nami in pink"""
    return person(HOSHI, x, y, s, expr, colors=HOSHI_C, **k)

def redbox(x, y, s=1):
    return gift(x, y, s, "#ef3b2c", "#ffd23f")

def craftroom(wall="#fff1e0"):
    win = (f'<rect x="380" y="60" width="180" height="150" rx="8" fill="#9fb4d8" {O}/>' + f'<clipPath id="cw"><rect x="380" y="60" width="180" height="150"/></clipPath>'
           f'<g clip-path="url(#cw)">' + part("drift", "".join(f'<circle cx="{wx}" cy="{wy}" r="6" fill="#fff"/>' for wx, wy in ((400, 90), (440, 140), (500, 100), (530, 170), (470, 190), (420, 200)))) + '</g>'
           f'<path d="M470 60 V210 M380 135 H560" stroke="#ffffff" stroke-width="8"/>')
    return f'<rect width="600" height="600" fill="{wall}"/><rect y="470" width="600" height="140" fill="#c98a4b" {O}/>' + win

def crafttable(x=300, y=470, w=420, items=""):
    return (f'<rect x="{x - w / 2 + 20}" y="{y + 20}" width="20" height="{600 - y}" fill="#8a5a34" {O4}/><rect x="{x + w / 2 - 40}" y="{y + 20}" width="20" height="{600 - y}" fill="#8a5a34" {O4}/>'
            f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="26" rx="6" fill="#e0a85a" {O}/>{items}')

def sugarcookies(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="90" ry="22" fill="#ffffff" {O}/>'
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="24" fill="#f2d39a" {O4}/><circle cx="{cx - 6}" cy="{cy - 4}" r="3" fill="#ff5fa2"/><circle cx="{cx + 7}" cy="{cy + 3}" r="3" fill="#2f9be1"/>' for cx, cy in ((-40, -16), (0, -24), (40, -16), (-18, -44), (20, -44))) + '</g>')

def elephantbook(x, y, s=1, rot=0):
    ele = f'<ellipse cx="0" cy="0" rx="34" ry="24" fill="#9aa3ad"/><circle cx="-30" cy="-14" r="18" fill="#9aa3ad"/><path d="M-44 -6 q-10 20 4 30" fill="none" stroke="#9aa3ad" stroke-width="8" stroke-linecap="round"/><circle cx="-34" cy="-18" r="3" fill="{K}"/>'
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-80" y="-100" width="160" height="200" rx="8" fill="#7c4dff" {O}/><rect x="-62" y="-82" width="124" height="164" rx="4" fill="#fff6d8"/>'
            f'<g transform="translate(6 -10)">{ele}</g><path d="M-44 50 h88 M-44 66 h60" stroke="#9fb0c8" stroke-width="5"/></g>')

def claycoin(x, y, r=60):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#c98a4b" {O}/><circle cx="{x}" cy="{y}" r="{r * .78:.0f}" fill="none" stroke="#8a5a34" stroke-width="5" stroke-dasharray="8 6"/>'
            f'<circle cx="{x}" cy="{y}" r="{r * .3:.0f}" fill="#fff1d6" {O4}/>')

def keyring(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-70" r="20" fill="none" stroke="#9aa3ad" stroke-width="7"/><path d="M0 -50 V-34" stroke="#9aa3ad" stroke-width="5"/>'
            f'<circle cx="0" cy="0" r="34" fill="#ffffff" {O}/><path d="M-22 -24 q14 24 0 48 M22 -24 q-14 24 0 48" fill="none" stroke="#ef3b2c" stroke-width="4"/>'
            f'<path d="M30 -60 h40 v12 h-10 v10 h-10 v-10 h-20 Z" fill="#ffd23f" {O4}/></g>')

def ballsock(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><path d="M-30 -160 H30 V-50 Q30 0 70 0 Q100 0 100 26 Q100 50 70 50 H-10 Q-30 50 -30 20 Z" fill="#ffffff" {O}/>'
            f'<rect x="-30" y="-160" width="60" height="24" fill="#2f6fd0" {O4}/>' + "".join(f'<circle cx="{bx}" cy="{by}" r="9" fill="#ffffff" stroke="#ef3b2c" stroke-width="3"/>' for bx, by in ((0, -100), (-6, -60), (20, -20), (60, 24))) + '</g>')

def baseballtv(x, y, w=240, h=170):
    screen = part("twinkle", f'<rect x="{x - w / 2 + 14}" y="{y - h + 14}" width="{w - 28}" height="{h - 28}" rx="6" fill="#4caa3a"/>'
                  f'<path d="M{x} {y - 30} l-40 -40 l40 -40 l40 40 Z" fill="#d9b98a" stroke="#fff" stroke-width="3"/><circle cx="{x + 50}" cy="{y - h + 50}" r="8" fill="#fff"/>')
    return f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" rx="12" fill="#2b2b3b" {O}/>{screen}<rect x="{x - 34}" y="{y}" width="68" height="30" fill="#2b2b3b" {O4}/>'

def magnifier(x, y, s=1, rot=-30):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><circle cx="0" cy="-60" r="40" fill="#dff3ff" fill-opacity=".7" stroke="{K}" stroke-width="10"/><rect x="-8" y="-20" width="16" height="70" rx="6" fill="#8a5a34" {O4}/></g>'

def ball(x, y, r=26):
    return part("bob", f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" {O}/><path d="M{x - r * .6:.0f} {y - r * .7:.0f} q{r * .5:.0f} {r * .7:.0f} 0 {r * 1.4:.0f} M{x + r * .6:.0f} {y - r * .7:.0f} q-{r * .5:.0f} {r * .7:.0f} 0 {r * 1.4:.0f}" fill="none" stroke="#ef3b2c" stroke-width="3"/>')

def cap(c="#2f6fd0"):
    """a baseball cap (person head coordinates, radius 98)"""
    return f'<path d="M-100 -20 Q-100 -130 0 -132 Q100 -130 100 -20 Z" fill="{c}" {O}/><path d="M-100 -20 Q-150 -16 -170 0 Q-120 6 -96 -4 Z" fill="{c}" {O4}/><circle cx="0" cy="-130" r="10" fill="{c}" {O4}/>'

def livingroom(wall="#fff1d6"):
    return f'<rect width="600" height="600" fill="{wall}"/><rect y="470" width="600" height="140" fill="#b07a4a" {O}/><ellipse cx="300" cy="560" rx="260" ry="46" fill="#7c9ad8" {O}/>'

P = {}
# cover: Nami holds a red gift box, with a stack of more boxes beside her
P["cover"] = svg("#fff1e0", craftroom() + redbox(450, 590, 1.2) + redbox(470, 470, .8) + person(NAMI, 220, 600, .72, "excited", over=redbox(0, -170, .75)))

# p3 the winter holidays were here at last!
P["p3"] = svg("#2b3a66", f'<rect width="600" height="600" fill="#2b3a66"/>' + part("twinkle", stars([(80, 80, .6), (300, 50, .5), (520, 100, .6)], "#fff36b"))
    + house(110, 470, 380, 270, "#f2c98a", "#8a3a2a", "#c0392b") + f'<path d="M96 200 L300 130 L504 200" fill="none" stroke="#ffffff" stroke-width="14" stroke-linecap="round"/>'
    + part("twinkle", "".join(f'<circle cx="{lx}" cy="{215 + (lx % 3) * 4}" r="9" fill="{c}" {O4}/>' for lx, c in ((140, "#ef3b2c"), (200, "#ffd23f"), (260, "#3fbf7f"), (320, "#2f9be1"), (380, "#ff5fa2"), (440, "#ffd23f"))))
    + f'<path d="M-10 470 Q300 450 610 470 V610 H-10 Z" fill="#ffffff" {O}/>' + person(NAMI, 300, 590, .4, "excited", wave="both"))

# p4 it was Nami's job to make a special gift for everyone: her family's tradition
P["p4"] = svg("#fff1e0", craftroom() + crafttable(300, 470, 440, redbox(130, 470, .6) + redbox(470, 470, .6) + f'<rect x="250" y="440" width="40" height="30" rx="4" fill="#2f9be1" {O4}/><rect x="300" y="430" width="24" height="40" rx="4" fill="#ff5fa2" {O4}/>')
    + f'<clipPath id="ct"><rect x="0" y="0" width="600" height="470"/></clipPath><g clip-path="url(#ct)">{person(NAMI, 300, 640, .66, "happy")}</g>')

# p5 Grandma Kato loves plants: Nami made her a flowerpot and put it in a red box
P["p5"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/><rect y="470" width="600" height="140" fill="#c98a4b" {O}/>'
    + think(400, 150, 220, 160, flowerpot(385, 200, .6, "#ff8a1f") + flower(430, 150, .45, "#ff5fa2"), (220, 290))
    + person(NAMI, 180, 600, .62, "happy", over=flowerpot(0, -180, .8, "#2f9be1") + flower(0, -260, .6, "#ffd23f")) + redbox(470, 590, .9))

# p6 Grandpa Kato loves sugar cookies: Nami made him cookies and put them in a red box
P["p6"] = svg("#fff6d8", craftroom("#fff6d8") + crafttable(300, 470, 440, sugarcookies(220, 460, .9) + redbox(440, 470, .7))
    + f'<clipPath id="c6"><rect x="0" y="0" width="600" height="470"/></clipPath><g clip-path="url(#c6)">{person(GPA, 300, 650, .6, "happy")}</g>')

# p7 Cousin Mika loves elephants: Nami wrote her an elephant story and put it in a red box
P["p7"] = svg("#e8f0ff", f'<rect width="600" height="600" fill="#e8f0ff"/><rect y="470" width="600" height="140" fill="#c98a4b" {O}/>'
    + elephantbook(420, 260, 1.2, 6) + person(MIKA, 170, 600, .62, "excited", wave="both") + redbox(470, 590, .8))

# p8 Uncle Yuri collects coins: Nami made him a large clay coin and put it in a red box
P["p8"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/><rect y="470" width="600" height="140" fill="#c98a4b" {O}/>'
    + f'<rect x="330" y="120" width="230" height="160" rx="10" fill="#7a4a24" {O}/>' + "".join(coin(cx, cy, 20, "#c9ced6", "#eef2f6") for cx, cy in ((370, 160), (420, 160), (470, 160), (520, 160), (395, 220), (445, 220), (495, 220)))
    + person(YURI, 170, 600, .66, "happy", over=claycoin(92, -230, 60)) + redbox(450, 590, .8))

# p9 Nami didn't know what to make for Aunt Hoshi; she looked for clues
P["p9"] = svg("#fff1e0", craftroom() + think(390, 150, 200, 140, f'<text x="390" y="178" text-anchor="middle" font-size="90" fill="#7c4dff" {FONT}>?</text>', (350, 300))
    + person(NAMI, 250, 600, .66, "lookup", over=magnifier(92, -226, .8)))

# p10 first, Nami saw that Aunt Hoshi had a baseball key ring
P["p10"] = svg("#e8f0ff", f'<rect width="600" height="600" fill="#e8f0ff"/><rect y="470" width="600" height="140" fill="#c98a4b" {O}/>'
    + hoshi(380, 600, .74, "happy", over=keyring(110, -200, .9)) + person(NAMI, 130, 600, .5, "lookup", over=magnifier(92, -226, .8)))

# p11 then Nami saw Aunt Hoshi's socks with tiny baseballs on them
P["p11"] = svg("#fff1d6", livingroom() + ballsock(240, 330, 1.2) + ballsock(380, 330, 1.2, flip=True)
    + f'<path d="M150 400 H470" stroke="{K}" stroke-width="6"/>' + person(NAMI, 100, 600, .5, "excited", over=magnifier(92, -226, .8)))

# p12 next, Nami saw Aunt Hoshi watching baseball on TV; Nami knew just what to do
P["p12"] = svg("#fff1d6", livingroom() + baseballtv(370, 330) + sofa(220, 560, 300, "#ef6f6c", "#d95654")
    + f'<clipPath id="c12"><rect x="0" y="0" width="600" height="470"/></clipPath><g clip-path="url(#c12)">{hoshi(220, 640, .6, "excited")}</g>'
    + person(NAMI, 540, 600, .44, "excited") + bulb(545, 310, .5))

# p13 at last it was time to give the gifts: each person smiled when they opened the gift made just for them
P["p13"] = svg("#fff1e0", livingroom("#fff1e0") + person(GMA, 80, 600, .5, "happy", colors=GMA_C, over=flowerpot(0, -180, .6, "#2f9be1"))
    + person(GPA, 210, 600, .54, "happy", over=sugarcookies(0, -200, .5)) + person(MIKA, 330, 600, .44, "excited", over=elephantbook(0, -220, .4))
    + person(YURI, 450, 600, .54, "happy", over=claycoin(0, -230, 34)) + person(NAMI, 560, 600, .4, "smile"))

# p14 Aunt Hoshi jumped up when she took hers out of the box: "Let's play ball!"
P["p14"] = svg("#fff1e0", livingroom("#fff1e0") + redbox(170, 590, .8) + hoshi(330, 600, .78, "excited", hat=cap(), wave=True, over=bat(-92, -226, .8, -30)))

# p15 then she went to the basement with her ball and bat; the family played baseball late into the holiday night
P["p15"] = svg("#d8d0e8", f'<rect width="600" height="600" fill="#d8d0e8"/><rect y="470" width="600" height="140" fill="#9aa3ad" {O}/><rect x="40" y="60" width="140" height="70" rx="6" fill="#2b3a66" {O}/>'
    + f'<path d="M260 560 h80 l10 20 h-100 Z" fill="#ffffff" {O4}/>' + hoshi(300, 590, .6, "excited", hat=cap(), over=bat(92, -226, .8, 40))
    + person(NAMI, 110, 600, .46, "excited", wave="both") + person(YURI, 500, 600, .56, "happy") + ball(420, 280, 22))

save("namis-gifts", P)

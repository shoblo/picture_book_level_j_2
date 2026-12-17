"""A Broken Leg for Bonk — new pictures for Picture books 10th part 1.
Bonk and Lurk are the monster friends of the earlier sites (b10lib.mon: pink Bonk, green Lurk); the doctor is
Uzzle in a white coat.  Borrowed, unchanged: park() from make9b_wheels.py, swingset from make5_neighborhood.py,
livingroom from make9_anna.py, clinic from make6_doctorjen.py, pie from make5_clouds.py.
New: a swing that tilts with the push, a crutch, a checkers board, a cherry pie, a banana split, a trash can,
b10lib's cast, hand bell and ring lines.
Moving parts: eyes blink, tails wag, the swing swings (wag), ring lines and bump stars twinkle, steam bobs,
clouds drift.  The sun never moves."""
from b10lib import *

park = borrow10("make9b_wheels.py", ["park"])["park"]
livingroom = borrow10("make9_anna.py", ["livingroom"])["livingroom"]
clinic = borrow10("make6_doctorjen.py", ["clinic"])["clinic"]
pie = borrow10("make5_clouds.py", ["pie"])["pie"]

def frame(x0=120, x1=480, top=170, gy=520):
    """the swing set's A-frame legs and top bar"""
    legs = "".join(f'<path d="M{x - 50} {gy} L{x} {top} L{x + 50} {gy}" fill="none" stroke="{K}" stroke-width="16"/><path d="M{x - 50} {gy} L{x} {top} L{x + 50} {gy}" fill="none" stroke="#ef4b3c" stroke-width="8"/>' for x in (x0, x1))
    return legs + f'<path d="M{x0 - 10} {top} H{x1 + 10}" stroke="{K}" stroke-width="18" stroke-linecap="round"/><path d="M{x0 - 10} {top} H{x1 + 10}" stroke="#ef4b3c" stroke-width="9" stroke-linecap="round"/>'

def swinging(x, top, h, ang, rider="", moving=True):
    """a swing hanging from (x, top), tilted ang degrees; rider: drawn sitting on the seat (seat at 0,0)"""
    body = (f'<path d="M{x - 44} {top} V{top + h} M{x + 44} {top} V{top + h}" stroke="{K}" stroke-width="6"/>'
            f'<g transform="translate({x} {top + h})">{rider}<rect x="-62" y="-6" width="124" height="20" rx="7" fill="#ffd23f" {O4}/></g>')
    g = f'<g transform="rotate({ang} {x} {top})">{body}</g>'
    return part("wag", g, f"{x}px {top}px") if moving else g

def rider(who="bonk", s=.62, expr="happy", hands=((-70, -330), (70, -330)), **k):
    """a monster sitting on a swing seat (seat top at 0,0): hands up on the ropes"""
    return mon(who, 0, 24 * s, s, hands, expr, **k)

def crutch(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-14 -260 L-8 -40 M14 -260 L8 -40" stroke="{K}" stroke-width="12"/><path d="M-14 -260 L-8 -40 M14 -260 L8 -40" stroke="#c9ced6" stroke-width="6"/>'
            f'<rect x="-30" y="-276" width="60" height="18" rx="9" fill="#7c4dff" {O4}/><rect x="-18" y="-160" width="36" height="12" rx="6" fill="#7c4dff" {O4}/>'
            f'<path d="M0 -44 V0" stroke="{K}" stroke-width="14" stroke-linecap="round"/></g>')

def checkers(x, y, s=1):
    sq = "".join(f'<rect x="{-120 + i * 30}" y="{-60 + j * 30}" width="30" height="30" fill="{"#ef3b2c" if (i + j) % 2 else "#2b2b2b"}"/>' for i in range(8) for j in range(4))
    pcs = "".join(f'<circle cx="{-105 + i * 30}" cy="{-45 + j * 30}" r="11" fill="{c}" {O4}/>' for i, j, c in ((1, 0, "#ffffff"), (3, 0, "#ffffff"), (6, 1, "#ffffff"), (0, 3, "#ffd23f"), (4, 2, "#ffd23f"), (7, 3, "#ffd23f")))
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-128" y="-68" width="256" height="136" rx="6" fill="#a0683a" {O}/>{sq}{pcs}<rect x="-120" y="-60" width="240" height="120" fill="none" {O4}/></g>'

def lowtable(x, y, w=220, c="#c98a4b"):
    return f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="22" rx="6" fill="{c}" {O}/><rect x="{x - w / 2 + 16}" y="{y + 22}" width="16" height="70" fill="{c}" {O4}/><rect x="{x + w / 2 - 32}" y="{y + 22}" width="16" height="70" fill="{c}" {O4}/>'

def cherrypie(x, y, s=1, steam=True):
    ch = "".join(f'<circle cx="{cx}" cy="{cy}" r="9" fill="#c0102a" {O4}/>' for cx, cy in ((-40, -26), (-12, -32), (18, -28), (44, -22), (0, -18)))
    st = part("bob", '<path d="M-24 -50 q-10 -20 0 -40 M0 -54 q10 -20 0 -40 M24 -50 q-10 -20 0 -40" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity=".9"/>') if steam else ""
    return f'<g transform="translate({x} {y}) scale({s})">{st}<g transform="translate(-300 -300)">{pie(300, 300, 1)}</g>{ch}</g>'

def bananasplit(x, y, s=1):
    scoops = "".join(f'<circle cx="{sx}" cy="-46" r="30" fill="{c}" {O}/>' for sx, c in ((-56, "#ff9fc0"), (0, "#fff3d6"), (56, "#7a4a2a")))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-130 -30 Q-140 10 -100 20 H100 Q140 10 130 -30 Z" fill="#cfeaff" {O}/>'
            f'<path d="M-140 -24 Q0 -10 140 -24 L120 -40 Q0 -26 -120 -40 Z" fill="#ffd84a" {O4}/>{scoops}'
            f'<path d="M-80 -70 q10 -14 22 0 q10 -14 22 0 M30 -70 q10 -14 22 0 q10 -14 22 0" fill="none" stroke="#ffffff" stroke-width="10" stroke-linecap="round"/>'
            f'<circle cx="0" cy="-86" r="14" fill="#e01b3c" {O4}/><path d="M0 -100 q6 -18 18 -24" fill="none" stroke="{K}" stroke-width="4"/>'
            f'<rect x="-30" y="20" width="60" height="30" rx="6" fill="#cfeaff" {O4}/></g>')

def trashcan(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 -150 H60 L50 0 H-50 Z" fill="#a8b4c0" {O}/><path d="M-30 -130 L-26 -20 M0 -130 V-20 M30 -130 L26 -20" stroke="#7d8794" stroke-width="6"/>'
            f'<rect x="-70" y="-166" width="140" height="22" rx="8" fill="#8794a3" {O}/></g>')

def coatm(c="#ffffff"):
    """an open white doctor's coat over a monster body, with a stethoscope (body coordinates)"""
    return (f'<path d="M-82 -190 Q-96 -110 -78 -30 H-26 L-14 -200 Z M82 -190 Q96 -110 78 -30 H26 L14 -200 Z" fill="{c}" {O}/>'
            f'<path d="M-24 -206 Q-30 -150 0 -136 Q30 -150 24 -206" fill="none" stroke="{K}" stroke-width="6"/><circle cx="0" cy="-130" r="11" fill="#c9d1d9" {O4}/>')

def doctor(x, y, s=.8, hands=DOWN, expr="happy", held=""):
    return mon("uzzle", x, y, s, hands, expr, over=coatm(), held=held)

def stars_at(x, y):
    return part("twinkle", stars([(x - 50, y - 30, .8), (x + 40, y - 50, .7), (x + 10, y + 10, .6)], "#ffd23f"))

def motion(x, y, flip=1):
    return "".join(f'<path d="M{x + flip * 10 * k} {y + 30 * k} h{flip * 40}" stroke="{K}" stroke-width="5" stroke-linecap="round" opacity=".5"/>' for k in range(3))

def sofaback(w=440):
    return sofa(300, 520, w, "#ff9f43", "#e8822a")

P = {}
# cover: Bonk with his cast rings the bell; Lurk brings a cherry pie
P["cover"] = svg("#fff1d6", livingroom() + sofaback() + mon("lurk", 410, 585, .82, ((-150, -230), (-60, -230)), "happy", held=cherrypie(-105, -250, .55))
    + mon("bonk", 170, 585, .72, ((-140, -260), (80, -100)), "happy", over=cast(1), held=handbell(-140, -270, .8, -20)) + ringlines(70, 360, .8))

# p3 Bonk and Lurk are at the playground. "Push me on the swing, Lurk."
P["p3"] = svg("#bfe9ff", park(gy=470, sun_at=(520, 80), path=False) + frame(150, 450, 200, 540) + swinging(300, 200, 220, 0)
    + mon("bonk", 140, 590, .62, ((-80, -100), (160, -230)), "happy") + mon("lurk", 470, 590, .74, DOWN, "look", flip=True))

# p4 "What's the magic word?" "Presto Change-o?" "Try again." "Please?"
P["p4"] = svg("#bfe9ff", park(gy=470, sun_at=(520, 80), path=False) + frame(110, 400, 200, 540) + swinging(255, 200, 220, 0, rider("bonk", .6, "happy"))
    + mon("lurk", 480, 590, .74, ((-150, -230), (80, -100)), "look", flip=True) + bubble(170, 120, "Please?", 40, "right"))

# p5 Lurk pushes Bonk on the swing. "Push harder!" Lurk gives a big push.
P["p5"] = svg("#bfe9ff", park(gy=470, sun_at=(520, 80), path=False) + frame(110, 400, 200, 540) + swinging(255, 200, 220, -18, rider("bonk", .6, "happy"))
    + mon("lurk", 470, 590, .74, ((-150, -230), (-150, -170)), "happy", flip=True) + motion(110, 400, -1))

# p6 "Harder!" ... Lurk gives a giant push!
P["p6"] = svg("#bfe9ff", park(gy=470, sun_at=(520, 80), path=False) + frame(110, 400, 200, 540) + swinging(255, 200, 220, -40, rider("bonk", .6, "surprised"))
    + mon("lurk", 520, 590, .7, ((-150, -260), (-150, -200)), "happy", flip=True) + motion(60, 300, -1) + motion(80, 200, -1))

# p7 Bonk's hands slip; he tumbles to the ground. "My leg!"
P["p7"] = svg("#bfe9ff", park(gy=470, sun_at=(520, 80), path=False) + frame(110, 400, 200, 540) + swinging(255, 200, 220, 10)
    + mon("lurk", 480, 590, .74, ((-150, -260), (150, -260)), "surprised", flip=True)
    + f'<g transform="rotate(-14 220 560)">{mon("bonk", 220, 590, .62, ((-150, -260), (150, -100)), "upset")}</g>' + stars_at(250, 590))

# p8 Lurk takes Bonk to the doctor. "Bonk has a broken leg ... He will need your help."
P["p8"] = svg("#e6f7f0", clinic() + doctor(470, 580, .8, ((-150, -230), (80, -100)), "happy")
    + mon("lurk", 300, 580, .8, ((-80, -100), (-34, -160)), "look") + crutch(70, 585, .8, -6)
    + mon("bonk", 140, 585, .66, ((-110, -200), (80, -100)), "upset", over=cast(1)))

# p9 At home, Lurk gives Bonk a bell ... "I need a story." Lurk reads him a story.
P["p9"] = svg("#fff1d6", livingroom() + sofaback() + mon("bonk", 170, 585, .7, ((-150, -260), (80, -100)), "happy", over=cast(1), held=handbell(-150, -270, .8, -20))
    + ringlines(65, 380, .8) + mon("lurk", 420, 585, .8, FRONT, "happy", held=bigbook(0, -170, .55, "#2f9be1")))

# p10 "I need you to play checkers with me." Lurk plays many games of checkers with Bonk.
P["p10"] = svg("#fff1d6", livingroom() + sofaback() + mon("bonk", 140, 560, .66, ((80, -150), (150, -200)), "happy", over=cast(1)) + handbell(70, 430, .7)
    + mon("lurk", 460, 560, .74, ((-80, -150), (80, -100)), "look", flip=True) + lowtable(300, 480, 240) + checkers(300, 440, .8))

# p11 "I need you to bake me a cherry pie." Lurk bakes a cherry pie for Bonk.
P["p11"] = svg("#fff1d6", kitchen_bg("#fff1d6", 470) + mon("lurk", 400, 590, .8, ((-130, -220), (-40, -220)), "proud", held=cherrypie(-85, -240, .6))
    + mon("bonk", 150, 590, .68, ((-150, -260), (80, -100)), "happy", over=cast(1), held=handbell(-150, -270, .8, -20)) + ringlines(48, 380, .8))

# p12 "This is nice. I ring the bell, and you do what I want." Lurk frowns. "You are being bossy."
P["p12"] = svg("#fff1d6", livingroom() + sofaback() + mon("bonk", 170, 585, .7, ((-150, -260), (80, -100)), "proud", over=cast(1), held=handbell(-150, -270, .8, -20))
    + ringlines(65, 380, .8) + mon("lurk", 430, 585, .8, ((-40, -170), (40, -170)), "upset", flip=True))

# p13 "I am?" "You are." Bonk rings the bell again. "I need to say I'm sorry." "Apology accepted."
P["p13"] = svg("#fff1d6", livingroom() + sofaback() + mon("bonk", 170, 585, .7, ((-150, -260), (80, -100)), "surprised", over=cast(1), held=handbell(-150, -270, .8, -20))
    + ringlines(65, 380, .8) + mon("lurk", 430, 585, .8, ((-150, -230), (80, -100)), "happy", flip=True) + heart(300, 140, .8))

# p14 "I also need some ice cream." Lurk brings him a banana split.
P["p14"] = svg("#fff1d6", livingroom() + sofaback() + mon("bonk", 170, 585, .7, OUT, "happy", over=cast(1)) + handbell(90, 560, .6)
    + mon("lurk", 420, 585, .8, ((-120, -200), (-40, -200)), "happy", held=bananasplit(-80, -210, .6)))

# p15 Soon, Bonk's leg heals. "Bonk is as good as new." "No more cast!"
P["p15"] = svg("#e6f7f0", clinic() + doctor(460, 580, .8, ((-150, -230), (80, -100)), "happy") + crutch(560, 585, .7, 8)
    + f'<rect x="110" y="540" width="80" height="50" rx="20" fill="#ffffff" {O}/>'
    + mon("bonk", 280, 560, .7, UP, "happy") + part("twinkle", stars([(170, 180, .8), (390, 200, .7)], "#ffd23f")))

# p16 "I know something better than no more cast." ... "No more bell!"
P["p16"] = svg("#e9f7e0", park(gy=440, sun_at=(80, 80), path=False) + trashcan(470, 590, .9)
    + mon("lurk", 320, 590, .8, ((-80, -100), (150, -260)), "happy", held=handbell(160, -300, .7, 40)) + mon("bonk", 120, 590, .66, ((-150, -260), (150, -260)), "happy"))

save("a-broken-leg-for-bonk", P)

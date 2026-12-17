"""Bonk and the Big Splash — new pictures for Picture books 10th part 1.
The monster friends of the earlier sites (b10lib.mon: pink Bonk, purple Jupe, green Lurk, orange Snag); the swim
teacher is teal Uzzle with a whistle.  Swimwear comes from b10lib (trunks, swimtop, goggles); the bathtub is
make5_whycant.py's tub and the soap bubbles its soap() (borrowed, unchanged).
New: a pool deck with an in-ground pool whose front water hides the swimmers' lower halves, a dolphin, towels,
a life jacket, water wings, a dinosaur float ring and a whistle.
Moving parts: eyes blink, tails wag, bubbles bob and drift, splashes twinkle, thought clouds bob, a dolphin
bobs.  The sun never moves."""
from b10lib import *

_T = borrow10("make5_whycant.py", ["tub", "soap"])
tub, soap = _T["tub"], _T["soap"]
WL = 430   # water line of the pool

def deck(sky="#bfe9ff", sun_at=(520, 80)):
    g = f'<rect width="600" height="600" fill="{sky}"/>' + (sun(*sun_at, 36) if sun_at else "") + part("drift", cloud(140, 90, .5))
    g += blob([(40, 300, 50), (110, 290, 40), (500, 300, 46), (570, 292, 44)], "#5bbf4a")
    g += f'<rect y="320" width="600" height="290" fill="#e8dcc0" {O}/>'
    return g

def pool_back(top=380):
    tiles = "".join(f'<rect x="{x}" y="{top - 14}" width="40" height="14" fill="#ffffff" stroke="#9fc8e8" stroke-width="2"/>' for x in range(0, 600, 40))
    return tiles + f'<rect x="-10" y="{top}" width="620" height="240" fill="#2f9be1" {O}/>'

def pool_front(wl=WL):
    return (f'<path d="M-10 {wl} q25 -14 50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 V610 H-10 Z" fill="#5ac8f5" stroke="{K}" stroke-width="5"/>'
            + "".join(f'<path d="M{x} {wl + 50 + (x % 3) * 30} q20 -10 40 0" fill="none" stroke="#ffffff" stroke-width="5" opacity=".7"/>' for x in range(30, 600, 110)))

def poolside(sun_at=(520, 80)):
    """the deck with a strip of pool behind the monsters, who stand on the deck in front"""
    return deck(sun_at=sun_at) + pool_back(370) + f'<path d="M-10 380 q25 -10 50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 V450 H-10 Z" fill="#5ac8f5"/>' + f'<rect x="-10" y="450" width="620" height="160" fill="#e8dcc0" {O}/>'

def splash(x, y, s=1):
    return part("twinkle", f'<path transform="translate({x} {y}) scale({s})" d="M-40 0 Q-50 -40 -30 -60 Q-26 -30 -12 -20 Q-6 -70 10 -80 Q8 -40 18 -24 Q36 -60 52 -56 Q36 -30 40 0 Z" fill="#cfeaff" {O4}/>')

def towel(x, y, s=1, c="#ff5fa2", c2="#ffffff", rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-50" y="-80" width="100" height="160" rx="10" fill="{c}" {O}/>'
            f'<path d="M-50 50 H50 M-50 62 H50" stroke="{c2}" stroke-width="6"/></g>')

def bigtowel(x, y, s=1, c="#7c4dff"):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 -120 H110 Q120 40 100 130 H-100 Q-120 40 -110 -120 Z" fill="{c}" {O}/><path d="M-104 100 H104" stroke="#ffffff" stroke-width="8"/></g>'

def dolphin(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return part("bob", f'<g transform="translate({x} {y}) scale({f * s} {s})"><path d="M-120 10 Q-60 -60 60 -40 Q110 -30 140 -6 L170 -4 Q150 10 120 12 Q40 40 -60 30 L-110 50 L-100 20 Z" fill="#8fa8c0" {O}/>'
                f'<path d="M-10 -52 L10 -90 L30 -46 Z" fill="#8fa8c0" {O4}/><path d="M-60 26 Q20 36 120 12" fill="none" stroke="#dfe9f2" stroke-width="10"/><circle cx="96" cy="-18" r="6" fill="{K}"/></g>')

def lifejacket(c="#ff8a1f"):
    """an orange life jacket over a monster's body (body coordinates)"""
    return (f'<path d="M-78 -200 Q-90 -110 -70 -50 H-14 L-10 -196 Z M78 -200 Q90 -110 70 -50 H14 L10 -196 Z" fill="{c}" {O}/>'
            f'<path d="M-70 -150 H-12 M12 -150 H70 M-70 -110 H-12 M12 -110 H70" stroke="#ffffff" stroke-width="7"/>')

def wings_at(pts, s=1):
    """water wings round both arms near the hands (body coordinates of the hands)"""
    return "".join(f'<g transform="translate({x} {y + 30}) scale({s})"><rect x="-30" y="-22" width="60" height="44" rx="20" fill="#ff5fa2" {O4}/><path d="M-30 0 H30" stroke="#ffffff" stroke-width="5"/></g>' for x, y in pts)

def dinofloat(s=1):
    """a green dinosaur float ring round a monster's middle (body coordinates)"""
    return (f'<g transform="scale({s})"><ellipse cx="0" cy="-90" rx="120" ry="44" fill="#8bd34a" {O}/><ellipse cx="0" cy="-96" rx="70" ry="20" fill="#ffd0d6" {O4}/>'
            + "".join(f'<circle cx="{dx}" cy="-78" r="8" fill="#ffd23f"/>' for dx in (-90, -50, 50, 90))
            + f'<path d="M100 -110 Q140 -190 170 -190 Q200 -186 196 -160 Q176 -150 150 -140 Q140 -110 118 -90 Z" fill="#8bd34a" {O}/><circle cx="178" cy="-172" r="6" fill="{K}"/></g>')

def whistle():
    """a teacher's whistle on a string (body coordinates)"""
    return f'<path d="M-30 -210 Q0 -150 30 -210" fill="none" stroke="#ef4b3c" stroke-width="5"/><rect x="-14" y="-170" width="30" height="18" rx="8" fill="#ffd23f" {O4}/>'

def swimmer(who, x, s=.7, expr="happy", hands=UP, gog=True, c="#ef4b3c", girl=False, dive=0):
    """a monster standing in the pool: the front water (drawn later) hides it from the waist down;
    dive: how far further down it is (a diving monster shows only its hands and horns)"""
    over = swimtop() if girl else trunks(c)
    return mon(who, x, WL + 160 * s + dive, s, hands, expr, helmet=goggles() if gog else "", over=over)

def gear(who, x, y, s, expr="happy", hands=DOWN, c="#ef4b3c", girl=False, gog=True, held="", tilt=0):
    over = swimtop() if girl else trunks(c)
    return mon(who, x, y, s, hands, expr, helmet=goggles() if gog else "", over=over, held=held, tilt=tilt)

def team(y=590, s=.66):
    return (gear("jupe", 380, y, s, "happy", girl=True) + gear("lurk", 470, y, s * 1.1, "happy", c="#ff8a1f") + gear("snag", 560, y, s, "happy", c="#3fbf7f"))

P = {}
# cover: the monsters splash in the pool; Bonk sits at the side
P["cover"] = svg("#bfe9ff", deck() + pool_back() + swimmer("lurk", 140, .7, "happy", UP, c="#ff8a1f") + swimmer("jupe", 300, .62, "happy", OUT, girl=True)
    + swimmer("snag", 450, .62, "happy", UP, c="#3fbf7f") + pool_front() + splash(220, 430) + splash(380, 430, .8)
    + mon("bonk", 540, 400, .5, DOWN, "upset", over=trunks()))

# p3 Bonk is bragging: "I swam across the ocean. I swam faster than dolphins."
P["p3"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/>' + mon("bonk", 150, 600, .85, ((-80, -100), (34, -230)), "proud")
    + think(400, 150, 330, 220, f'<rect x="260" y="80" width="280" height="140" rx="60" fill="#5ac8f5"/>' + dolphin(340, 180, .45) + mon("bonk", 480, 200, .28, OUT, "happy", over=trunks()), (215, 300)))

# p4 "Good for you. You can help us at swimming lessons." "Swimming lessons?" "They start today."
P["p4"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/><rect y="470" width="600" height="140" fill="#e8dcc0" {O}/>'
    + mon("bonk", 120, 590, .7, ((-80, -100), (34, -230)), "surprised") + mon("jupe", 290, 590, .7, ((-150, -230), (80, -100)), "happy", flip=True)
    + mon("lurk", 430, 590, .78, DOWN, "happy") + mon("snag", 545, 590, .62, DOWN, "look"))

# p5 Jupe, Lurk, and Snag get ready: swimsuits, swim trunks, towels and goggles
P["p5"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/><rect y="470" width="600" height="140" fill="#e8dcc0" {O}/>'
    + gear("jupe", 120, 590, .72, "happy", FRONT, girl=True, held=towel(0, -160, .8, "#3fbf7f"))
    + gear("lurk", 300, 590, .82, "happy", FRONT, c="#ff8a1f", held=towel(0, -160, .8, "#ff5fa2"))
    + gear("snag", 480, 590, .72, "happy", FRONT, c="#3fbf7f", held=towel(0, -160, .8, "#7c4dff")))

# p6 "My swim trunks are too small. My towel is too big. My goggles are too big. I can't go."
P["p6"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/><rect y="470" width="600" height="140" fill="#d9a066" {O}/>'
    + mon("bonk", 300, 590, .9, ((-150, -230), (150, -230)), "upset", over=f'<g transform="translate(0 -40) scale(.7 .5)">{trunks("#ffd23f")}</g>',
          helmet='<g transform="scale(1.6)">' + goggles("#ff5fa2") + '</g>', held=bigtowel(150, -150, .8)))

# p7 Snag, Lurk and Jupe trade with Bonk. "Now you can go with us."
P["p7"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/><rect y="470" width="600" height="140" fill="#d9a066" {O}/>'
    + gear("snag", 90, 590, .62, "happy", ((-80, -100), (150, -210)), c="#ffd23f", gog=False)
    + gear("bonk", 260, 590, .7, "happy", FRONT, c="#3fbf7f", held=towel(0, -160, .8, "#7c4dff"))
    + gear("lurk", 420, 590, .8, "happy", c="#ff8a1f", gog=False) + gear("jupe", 545, 590, .62, "look", girl=True, gog=False, held=bigtowel(-60, -120, .5, "#ff5fa2")))

# p8 At the pool, monsters dive and splash. They meet their teacher. "It is time to get in the water."
P["p8"] = svg("#bfe9ff", poolside() + splash(80, 380) + splash(170, 380, .7)
    + gear("lurk", 230, 590, .62, "happy", c="#ff8a1f") + gear("jupe", 330, 590, .56, "happy", girl=True) + gear("snag", 420, 590, .56, "look", c="#3fbf7f")
    + mon("uzzle", 530, 590, .66, ((-150, -230), (80, -100)), "happy", over=trunks("#ef4b3c", dots=False) + whistle(), flip=True))

# p9 The monsters jump in. Bonk sits at the side: "Too cold. Too wet. I will just watch today."
P["p9"] = svg("#bfe9ff", deck() + pool_back() + swimmer("lurk", 120, .68, "happy", UP, c="#ff8a1f") + swimmer("jupe", 270, .6, "happy", UP, girl=True)
    + swimmer("snag", 400, .6, "surprised", OUT, c="#3fbf7f") + pool_front() + splash(190, 430) + splash(330, 432, .7)
    + mon("bonk", 530, 400, .5, ((-40, -170), (40, -170)), "upset", over=trunks("#3fbf7f")))

# p10 The monsters dive under the water. They blow bubbles. They kick their feet. But Bonk does not have fun.
P["p10"] = svg("#bfe9ff", deck() + pool_back() + swimmer("lurk", 120, .68, "happy", UP, c="#ff8a1f", dive=100) + swimmer("jupe", 270, .6, "happy", UP, girl=True, dive=90)
    + swimmer("snag", 400, .6, "happy", UP, c="#3fbf7f", dive=90)
    + pool_front() + bubbles([(110, 410, 12), (140, 390, 8), (280, 412, 14), (300, 388, 9), (420, 410, 12), (440, 390, 8)])
    + splash(220, 432, .9) + splash(360, 432, .9) + mon("bonk", 530, 400, .5, ((-40, -170), (40, -170)), "upset", over=trunks("#3fbf7f")))

# p11 After lessons, Jupe sits by Bonk. "Are you afraid of the water?" Bonk crosses his arms and stomps his feet.
P["p11"] = svg("#bfe9ff", poolside()
    + gear("jupe", 200, 590, .78, "look", girl=True, gog=False, held=bigtowel(0, -110, .5, "#7c4dff")) + gear("bonk", 420, 590, .78, "mean", ((-34, -170), (34, -170)), c="#3fbf7f", gog=False)
    + part("twinkle", f'<path d="M340 590 l-30 -20 M510 590 l30 -20 M330 600 h-34 M520 600 h34" stroke="{K}" stroke-width="6" stroke-linecap="round"/>'))

# p12 Jupe is quiet. "Okay, I am not a good swimmer. I know how to swim a little bit."
P["p12"] = svg("#bfe9ff", poolside()
    + gear("jupe", 200, 590, .78, "look", girl=True, gog=False) + gear("bonk", 420, 590, .78, "surprised", OUT, c="#3fbf7f", gog=False))

# p13 Jupe is still quiet. Bonk hangs his head. "I don't know how to swim at all!"
P["p13"] = svg("#bfe9ff", poolside()
    + gear("jupe", 200, 590, .78, "look", girl=True, gog=False) + gear("bonk", 420, 590, .78, "sleepy", DOWN, c="#3fbf7f", gog=False, tilt=16))

# p14 Jupe pats Bonk's back and rubs his head. "Then we can all learn together."
P["p14"] = svg("#bfe9ff", poolside()
    + gear("bonk", 380, 590, .78, "happy", DOWN, c="#3fbf7f", gog=False) + gear("jupe", 220, 590, .8, "happy", ((-80, -100), (230, -350)), girl=True, gog=False) + heart(300, 150, .8))

# p15 The next day, Bonk is the first monster ready: life jacket, water wings, dinosaur float
P["p15"] = svg("#bfe9ff", deck() + mon("jupe", 70, 560, .5, DOWN, "happy", over=swimtop()) + mon("snag", 160, 560, .5, DOWN, "happy", over=trunks("#ffd23f")) + mon("lurk", 255, 560, .56, DOWN, "happy", over=trunks("#ff8a1f"))
    + mon("bonk", 430, 590, .82, OUT, "happy", helmet=goggles(), over=trunks("#3fbf7f") + lifejacket() + dinofloat(), held=wings_at(OUT, .9)))

# p16 "I went swimming last night." "The pool was closed. Where did you swim?" "In my bathtub!"
P["p16"] = svg("#bfe9ff", deck() + mon("jupe", 120, 590, .7, ((-80, -100), (150, -210)), "surprised", over=swimtop())
    + mon("bonk", 330, 590, .7, ((-150, -230), (80, -100)), "proud", over=trunks("#3fbf7f") + lifejacket())
    + think(450, 170, 260, 200, tub(450, 230, .5, mon("bonk", 0, -20, .45, UP, "happy")) + soap([(380, 150, 14), (520, 140, 12), (450, 120, 10)]), (360, 330)))

save("bonk-and-the-big-splash", P)

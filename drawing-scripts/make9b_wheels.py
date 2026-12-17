"""Monsters on Wheels — new pictures for Picture books 9th part 2.
The monsters of the earlier sites (MON from make6_snag.py: pink Bonk, teal Uzzle, green Lurk, orange Snag) are
drawn with b6lib's biped like before; mon() here adds an optional helmet or winter hat and something worn over
the body.  Bonk has a red bike (vehicles.bike, a monster on its seat), Uzzle a purple skateboard, Snag yellow
roller skates, Lurk a tiny unicycle (make_wheels.unicycle).  New: a park path with a bench, seasons (blossom,
summer sun, autumn leaves, snow), shivering lines, a dripping nose, a kitchen with spilled batter and paint, a
toy-and-sport shop with a sled, a snowboard, ice skates and a shovel, thought clouds pointing at heads, coins.
Moving parts: eyes blink, tails wag, bike and unicycle wheels spin, snow and leaves drift, shiver lines shake
(twinkle), coins twinkle.  The sun never moves."""
from b9blib import *

_S = borrow9("make6_snag.py", ["mon", "MON"])
MON = _S["MON"]
unicycle = borrow9("make_wheels.py", ["unicycle", "wheel4"])["unicycle"]
skates = borrow9("make_goanimals.py", ["skates"])["skates"]
bike, skateboard = V.bike, V.skateboard
bulb = borrow9("make7_lessenergy.py", ["bulb"])["bulb"]
DOWN, OUT, UP = ((-80, -100), (80, -100)), ((-150, -210), (150, -210)), ((-100, -360), (100, -360))

def mon(who, x, y, s=.5, hands=DOWN, expr="happy", held="", flip=False, tilt=0, helmet="", over=""):
    """a monster; helmet: a hat drawn over its horns (head coordinates, radius 68)"""
    cols, horns_ = MON[who]
    return biped(x, y, s, "monster", hands, expr, hat=horns_ + helmet, over=over, held=held, flip=flip, tilt=tilt, colors=cols)

def helmet(c="#2f9be1"):
    return f'<g transform="translate(0 -6) scale(.72)">{bikehelmet(c)}</g>'

def woolhat(c="#ef4b3c", c2="#ffd23f"):
    return (f'<path d="M-72 -10 Q-74 -90 0 -94 Q74 -90 72 -10 Z" fill="{c}" {O}/><rect x="-76" y="-26" width="152" height="26" rx="10" fill="{c2}" {O4}/>'
            f'<circle cx="0" cy="-98" r="18" fill="{c2}" {O4}/>')

def wintercoat(c="#2f6fd0"):
    """a coat over a monster body (body coordinates)"""
    return f'<path d="M-90 -40 Q-100 -230 0 -250 Q100 -230 90 -40 Z" fill="{c}" {O}/><path d="M0 -240 V-50" stroke="{K}" stroke-width="5"/>' + "".join(f'<circle cx="14" cy="{by}" r="7" fill="#ffd23f" {O4}/>' for by in (-200, -150, -100))

def park(sky="#bfe9ff", gy=450, sun_at=(510, 80), grass="#8bd46a", path=True):
    g = f'<rect width="600" height="600" fill="{sky}"/>' + (sun(*sun_at, 38) if sun_at else "") + part("drift", cloud(130, 90, .5))
    g += f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="{grass}" {O}/>'
    if path:
        g += f'<path d="M-10 {gy + 70} Q300 {gy + 40} 610 {gy + 70} V{gy + 150} Q300 {gy + 120} -10 {gy + 150} Z" fill="#d9c7a0" {O}/>'
    return g

def board(x, y, s=1, c="#7c4dff", rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})">{skateboard(0, 0, s, c)}</g>'

def snowboard(x, y, s=1, rot=0, c="#3fbf7f"):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-110" y="-14" width="220" height="28" rx="14" fill="{c}" {O}/><path d="M-60 -2 H60" stroke="#ffd23f" stroke-width="6" stroke-dasharray="14 10"/></g>'

def iceskates(x, y, s=1):
    one = lambda dx: (f'<path d="M{dx - 26} -80 H{dx + 10} V-30 H{dx + 30} Q{dx + 40} -30 {dx + 40} -16 H{dx - 26} Z" fill="#ffffff" {O4}/>'
                      f'<path d="M{dx - 30} -4 H{dx + 44}" stroke="#9aa3ad" stroke-width="6" stroke-linecap="round"/><path d="M{dx - 20} -16 V-4 M{dx + 30} -16 V-4" stroke="{K}" stroke-width="4"/>')
    return f'<g transform="translate({x} {y}) scale({s})">{one(-40)}{one(40)}</g>'

def bigsled(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-120 0 H100 Q140 0 140 -36" fill="none" stroke="{K}" stroke-width="10"/>'
            f'<rect x="-120" y="-54" width="220" height="28" rx="8" fill="#ef3b2c" {O}/><path d="M-90 -26 V0 M60 -26 V0" stroke="{K}" stroke-width="8"/></g>')

def snowshovel(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 V-220" stroke="{K}" stroke-width="16"/><path d="M0 0 V-220" stroke="#a8743f" stroke-width="8"/>'
            f'<rect x="-22" y="-240" width="44" height="22" rx="8" fill="{K}"/><path d="M-50 0 H50 L40 70 H-40 Z" fill="#2f9be1" {O}/></g>')

def snowscene(sky="#d8e4f2", gy=450, n=30, seed=3):
    r = random.Random(seed)
    flakes = part("drift", "".join(f'<circle cx="{r.randint(5, 595)}" cy="{r.randint(5, gy + 100)}" r="{r.randint(4, 9)}" fill="#fff" stroke="#9fb0c8" stroke-width="2"/>' for _ in range(n)))
    return f'<rect width="600" height="600" fill="{sky}"/>' + f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="#ffffff" {O}/>' + flakes

def shiver(x, y, s=1):
    return part("twinkle", f'<g transform="translate({x} {y}) scale({s})"><path d="M-20 -30 q-10 10 0 20 q10 10 0 20 M20 -30 q10 10 0 20 q-10 10 0 20" fill="none" stroke="#2f6fd0" stroke-width="5" stroke-linecap="round"/></g>')

def kitchen(wall="#fff1d6"):
    return f'<rect width="600" height="600" fill="{wall}"/><rect y="470" width="600" height="140" fill="#d9a066" {O}/><rect x="0" y="330" width="600" height="20" fill="#a8743f" {O4}/>'

def shopshelf(x, y, w, h, items=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#e8d4b0" {O}/>' + "".join(f'<path d="M{x} {yy} H{x + w}" stroke="{K}" stroke-width="6"/>' for yy in range(int(y + h / 2), int(y + h), int(h / 2))) + items

def coins(x, y):
    return part("twinkle", "".join(coin(x + dx, y + dy, 18, "#ffd23f", "#ffe98a") for dx, dy in ((-30, 0), (0, -6), (30, 0), (-14, -24), (16, -24))))

P = {}
# cover: the four monsters on their wheels in the park
P["cover"] = svg("#bfe9ff", park("#bfe9ff", 430) + unicycle(470, 560, .9) + mon("lurk", 470, 400, .42, OUT, "proud", helmet=helmet("#3fbf7f"))
    + bike(170, 560, .9) + mon("bonk", 150, 500, .4, ((60, -230), (150, -220)), "happy", helmet=helmet("#ef4b3c"))
    + board(320, 575, .8) + mon("uzzle", 320, 560, .36, OUT, "happy", helmet=helmet("#ffd23f")))

# p3 Bonk, Uzzle, Snag and Lurk love wheels: Bonk has a shiny bike, Uzzle a cool skateboard, Snag fast Rollerblades, Lurk a tiny unicycle
P["p3"] = svg("#c8ecff", park("#c8ecff", 430, None, path=False) + bike(120, 560, .6, "#ef3b2c") + mon("bonk", 120, 470, .34, OUT, "proud")
    + mon("uzzle", 260, 560, .34, UP, "happy") + board(260, 580, .6) + mon("snag", 390, 560, .32, OUT, "happy") + skates(370, 575, .8, "#ffd23f") + skates(410, 575, .8, "#ffd23f")
    + unicycle(520, 590, .5) + mon("lurk", 520, 470, .3, UP, "proud"))

# p4 "Let's ride!" they say. "Don't forget our helmets and pads!" says Bonk. They race to the park
P["p4"] = svg("#bfe9ff", park() + bike(140, 560, .75) + mon("bonk", 120, 510, .36, ((60, -230), (150, -220)), "proud", helmet=helmet("#ef4b3c"))
    + mon("snag", 330, 560, .34, OUT, "happy", helmet=helmet("#ffd23f")) + skates(310, 575, .7, "#ffd23f") + skates(350, 575, .7, "#ffd23f")
    + board(480, 585, .7) + mon("uzzle", 480, 570, .34, OUT, "happy", helmet=helmet("#7c4dff")))

# p5 they ride in the spring, the summer and the fall
blossoms = "".join(flower(fx, 470, .6, c) for fx, c in ((50, "#ff5fa2"), (110, "#ffd23f"), (170, "#c77ee0")))
leaves = part("drift", "".join(f'<path d="M{lx} {ly} q10 -16 20 0 q-10 16 -20 0 Z" fill="{c}" {O4}/>' for lx, ly, c in ((420, 160, "#ff8a1f"), (500, 230, "#ef4b3c"), (560, 120, "#ffd23f"), (460, 300, "#c0392b"))))
P["p5"] = svg("#bfe9ff", f'<rect width="200" height="600" fill="#e0f4ff"/><rect x="200" width="200" height="600" fill="#bfe9ff"/><rect x="400" width="200" height="600" fill="#ffe2b0"/>'
    + sun(300, 90, 34) + f'<path d="M-10 470 H610 V610 H-10 Z" fill="#8bd46a" {O}/><path d="M400 470 H610 V610 H400 Z" fill="#c9a24a" {O}/>' + blossoms + leaves
    + "".join(f'<path d="M{x} 0 V600" stroke="#ffffff" stroke-width="8"/>' for x in (200, 400))
    + board(100, 590, .6) + mon("uzzle", 100, 575, .3, OUT, "happy") + skates(280, 585, .6, "#ffd23f") + skates(320, 585, .6, "#ffd23f") + mon("snag", 300, 575, .3, UP, "happy")
    + unicycle(500, 600, .45) + mon("lurk", 500, 495, .27, OUT, "proud"))

# p6 then one day it is very cold: the wind blows, snowflakes fall, the park is covered in snow
wind = part("drift", "".join(f'<path d="M{wx} {wy} q40 -20 80 0 t80 0" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>' for wx, wy in ((40, 140), (300, 220), (120, 320))))
P["p6"] = svg("#d8e4f2", snowscene("#c8d4e4", 430, 40, 2) + tree(120, 450, .7) + f'<path d="M40 310 Q120 260 200 300 Z" fill="#ffffff" {O4}/>'
    + f'<rect x="380" y="420" width="160" height="16" rx="6" fill="#a8743f" {O4}/><path d="M390 436 v40 M530 436 v40" stroke="{K}" stroke-width="10"/><path d="M372 420 Q460 396 548 420 Z" fill="#ffffff" {O4}/>' + wind
    + unicycle(300, 560, .4) + f'<path d="M260 560 Q300 520 340 560 Z" fill="#ffffff" {O4}/>')

# p7 Snag's teeth chatter, Bonk's two toes are frozen, Lurk's nose drips, Uzzle's tail shivers
drip = part("drift", f'<path d="M0 0 q-8 16 0 22 q8 -6 0 -22 Z" fill="#7cc7ff" stroke="{K}" stroke-width="3"/>')
P["p7"] = svg("#d8e4f2", snowscene("#c8d4e4", 450, 26, 5)
    + mon("snag", 90, 590, 0.47, DOWN, "scared") + shiver(90, 400) + mon("bonk", 230, 590, 0.49, DOWN, "upset") + f'<path d="M190 580 h80" stroke="#7cc7ff" stroke-width="12" stroke-linecap="round" opacity=".7"/>'
    + mon("lurk", 380, 590, 0.57, DOWN, "upset") + f'<g transform="translate(360 395)">{drip}</g>' + mon("uzzle", 520, 590, 0.47, DOWN, "scared") + shiver(560, 520, .9))

# p8 "It's WINTER!" says Bonk. "Wheels don't work in the snow! We'll have to play inside."
P["p8"] = svg("#d8e4f2", snowscene("#c8d4e4", 470, 30, 7) + bike(420, 560, .7) + f'<path d="M330 540 Q420 480 510 540 Z" fill="#ffffff" {O4}/>'
    + mon("bonk", 200, 590, 0.65, UP, "surprised", helmet=woolhat()))

# p9 they play hide-and-seek (Lurk is too big to hide), make a cake (Snag eats the batter), paint (Uzzle knocks it over)
batter = f'<path d="M300 560 Q340 500 400 560 Z" fill="#ffe08a" {O}/><path d="M280 560 H420 L400 600 H300 Z" fill="#c9d3df" {O}/>'
paint = f'<path d="M430 590 q40 -30 90 -10 q40 20 10 30 Z" fill="#3fbf7f" {O4}/><path d="M460 595 q30 -20 70 0" fill="#ef4b3c" stroke="{K}" stroke-width="3"/><rect x="500" y="560" width="40" height="30" rx="6" fill="#ffd23f" {O4} transform="rotate(70 520 575)"/>'
P["p9"] = svg("#fff1d6", kitchen() + f'<rect x="20" y="270" width="160" height="200" rx="10" fill="#e8b468" {O}/>' + mon("lurk", 100, 590, 0.57, OUT, "surprised")
    + batter + mon("snag", 250, 590, 0.47, ((-60, -130), (120, -150)), "chew") + paint + mon("uzzle", 480, 590, 0.44, OUT, "scared"))

# p10 Bonk has an idea: "Let's go shopping!"  Candy?  Comic books?  Bubble gum?  "No candy, comic books, or bubble gum!"
nocandy = (f'<rect x="-50" y="-30" width="100" height="60" rx="16" fill="#ff5fa2" {O4}/><path d="M-50 0 l-30 -20 v40 Z M50 0 l30 -20 v40 Z" fill="#ff5fa2" {O4}/>')
P["p10"] = svg("#e8f0ff", f'<rect width="600" height="600" fill="#e8f0ff"/><rect y="470" width="600" height="140" fill="#c9a77a" {O}/>'
    + think(170, 130, 250, 150, f'<g transform="translate(110 130) scale(.7)">{nocandy}</g><rect x="160" y="95" width="60" height="80" rx="4" fill="#2f9be1" {O4}/><circle cx="250" cy="125" r="26" fill="#ff8fc0" {O4}/>', (170, 300))
    + mon("lurk", 170, 590, 0.57, OUT, "look") + mon("bonk", 420, 590, 0.6, UP, "proud") + bulb(500, 130, .8))

# p11 the monsters count their money and put on their boots and coats
P["p11"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/><rect y="470" width="600" height="140" fill="#c9a77a" {O}/>'
    + f'<rect x="200" y="420" width="200" height="20" rx="6" fill="#a8743f" {O}/>' + coins(300, 410)
    + mon("bonk", 120, 590, 0.55, OUT, "happy", over=wintercoat("#ef4b3c"), helmet=woolhat("#3fbf7f")) + mon("uzzle", 480, 590, 0.52, OUT, "happy", over=wintercoat("#7c4dff"), helmet=woolhat("#2f9be1", "#ffffff")))

# p12 at the store there are no bikes, skateboards, Rollerblades or unicycles, but there is something else
items = bigsled(130, 250, .55) + snowboard(320, 245, .6, -8) + snowshovel(480, 270, .45, 70) + iceskates(300, 410, .7)
P["p12"] = svg("#fff6e8", f'<rect width="600" height="600" fill="#fff6e8"/>' + shopshelf(20, 150, 560, 290, items) + f'<rect y="470" width="600" height="140" fill="#c9d3df" {O}/>'
    + mon("snag", 120, 600, 0.47, OUT, "surprised", over=wintercoat("#ff8a1f")) + mon("lurk", 470, 600, 0.55, OUT, "surprised", over=wintercoat("#2f6fd0")))

# p13 "Here's what we need!" says Bonk. "This sled will be fun." "I can snowboard," says Uzzle. "I'll ice skate," says Snag
P["p13"] = svg("#d8e4f2", snowscene("#d8e4f2", 450, 18, 9)
    + think(150, 120, 220, 140, bigsled(150, 140, .6), (130, 330)) + think(450, 110, 220, 140, snowboard(450, 120, .75, -10), (470, 330))
    + mon("bonk", 110, 590, 0.52, UP, "proud", over=wintercoat("#ef4b3c")) + mon("snag", 300, 590, 0.46, ((-80, -100), (110, -170)), "happy", over=wintercoat("#ff8a1f"), held=iceskates(110, -100, .8)) + mon("uzzle", 490, 590, 0.5, OUT, "happy", over=wintercoat("#7c4dff")))

# p14 Lurk thinks for a minute: "I'm going to buy a shovel."  "What for?" asks Bonk
P["p14"] = svg("#fff6e8", f'<rect width="600" height="600" fill="#fff6e8"/><rect y="470" width="600" height="140" fill="#c9d3df" {O}/>'
    + think(400, 120, 200, 140, snowshovel(400, 200, .45, 0), (370, 280)) + mon("lurk", 360, 590, 0.65, ((-80, -100), (100, -300)), "look") + mon("bonk", 130, 590, 0.49, OUT, "surprised", over=wintercoat("#ef4b3c")))

# p15 "I'll shovel away the snow in the park so we can use our wheels again!" says Lurk
P["p15"] = svg("#d8e4f2", snowscene("#c8eaff", 450, 10, 11) + f'<path d="M170 610 Q300 500 430 610 Z" fill="#d9c7a0" {O}/>'
    + bike(80, 560, .45) + board(500, 595, .45) + mon("lurk", 300, 590, 0.62, ((-60, -200), (90, -150)), "proud", held=snowshovel(70, -60, .9, 25)) + mon("bonk", 500, 585, 0.46, UP, "happy"))

save("monsters-on-wheels", P)

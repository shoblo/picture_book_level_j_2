"""Bonk and the Lucky Buckeye — new pictures for Picture books 10th part 1.
The monster friends of the earlier sites (b10lib.mon: pink Bonk, green Lurk, purple Jupe, teal Uzzle); Bonk's
teacher is orange Snag at a chalkboard.  Borrowed, unchanged: squirrel from make_forest.py, bulb from
make7_lessenergy.py, toast from make7_taste.py, pencil from make5_eraser.py.
New: a buckeye nut (shiny brown with its pale "eye"), Bonk's bedroom by day and by night with a window and a
dresser, a broken pencil, a jelly toast face down, a spelling-bee ribbon, a dug hole with a pile of earth.
Thought clouds (b9lib.think) point their dots at Bonk's head.
Moving parts: eyes blink, tails wag, stars and the lucky nut twinkle, thought clouds and the idea bulb bob,
zzz drift.  The sun never moves."""
from b10lib import *

squirrel = borrow10("make_forest.py", ["squirrel"])["squirrel"]
bulb = borrow10("make7_lessenergy.py", ["bulb"])["bulb"]
toast = borrow10("make7_taste.py", ["toast"])["toast"]
pencil = borrow10("make5_eraser.py", ["pencil"])["pencil"]

def buckeye(x, y, s=1, glow=False):
    nut = (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="30" ry="26" fill="#7a3e1c" {O4}/>'
           f'<ellipse cx="4" cy="8" rx="16" ry="11" fill="#e8c99a"/><path d="M-14 -14 q8 -6 16 -4" fill="none" stroke="#ffffff" stroke-width="4" opacity=".7"/></g>')
    return nut + (part("twinkle", stars([(x + 34 * s, y - 30 * s, .5 * s), (x - 36 * s, y - 24 * s, .4 * s)], "#ffd23f")) if glow else "")

def bedroom(night=False, open_win=False):
    wall, floor = ("#6a5a9a", "#5a4a6a") if night else ("#fff1d6", "#d9a066")
    inner = (f'<rect x="380" y="60" width="170" height="150" fill="{"#1e2650" if night else "#bfe9ff"}"/>'
             + (moon(510, 100, 22) + stars([(420, 90, .4), (450, 160, .3)], "#fff6b0") if night else sun(510, 100, 24)))
    return (f'<rect width="600" height="600" fill="{wall}"/><rect y="470" width="600" height="140" fill="{floor}" {O}/>'
            + f'<rect x="380" y="60" width="170" height="150" rx="8" fill="none" {O}/>' + inner
            + ("" if open_win else f'<path d="M465 60 V210 M380 135 H550" stroke="#a0683a" stroke-width="8"/>')
            + f'<rect x="380" y="60" width="170" height="150" rx="8" fill="none" {O}/>')

def dresser2(x=470, y=470, night=False):
    c = "#8a6a9a" if night else "#ff9f6b"
    return (f'<rect x="{x - 90}" y="{y - 170}" width="180" height="170" rx="8" fill="{c}" {O}/>'
            + "".join(f'<rect x="{x - 76}" y="{y - 156 + k * 54}" width="152" height="44" rx="6" fill="none" {O4}/><circle cx="{x}" cy="{y - 134 + k * 54}" r="7" fill="#ffd23f" {O4}/>' for k in range(3)))

def ribbon_bee(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-24 20 L-40 90 L-14 74 L0 96 L10 20 Z M24 20 L40 90 L14 74 L0 96 Z" fill="#2f9be1" {O4}/>'
            f'<circle cx="0" cy="0" r="38" fill="#ffd23f" {O}/>' + text(0, 12, "1st", 30) + '</g>')

def brokenpencil(x, y, s=1):
    return (pencil(x - 40 * s, y, s * .8, -20) + pencil(x + 50 * s, y + 10 * s, s * .8, 30, stub=True)
            + part("twinkle", f'<path d="M{x} {y - 40 * s} l-10 -24 M{x + 14} {y - 40 * s} l10 -24" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'))

def splat(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 0 Q-90 -20 -60 -26 H60 Q90 -20 80 0 Z" fill="#d9a066" {O}/><path d="M-90 4 q20 -10 30 4 q20 -14 40 0 q24 -12 40 0 q24 -12 40 0" fill="none" stroke="#8a2a7a" stroke-width="10" stroke-linecap="round"/></g>'

def chalkboard(words=("Insects", "bees", "ants")):
    return (f'<rect width="600" height="600" fill="#bfe2d4"/><rect y="470" width="600" height="140" fill="#c9a77a" {O}/>'
            f'<rect x="250" y="50" width="320" height="200" rx="8" fill="#2f5a46" stroke="#a0683a" stroke-width="12"/>'
            + "".join(text(410, 110 + k * 50, w, 36, "#ffffff") for k, w in enumerate(words)))

def hole(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="80" ry="22" fill="#3a2414" {O}/>'
            f'<path d="M70 -4 Q110 -60 150 -4 Z" fill="#8a5a34" {O4}/></g>')

def nightwoods():
    return (nightsky() + moon(500, 90, 34) + part("twinkle", stars([(80, 80, .5), (200, 50, .4), (360, 90, .4)], "#fff6b0"))
            + f'<rect y="400" width="600" height="210" fill="#5a7a3a" {O}/>')

def ask(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="0" r="36" fill="#ffffff" {O4}/>' + text(0, 16, "?", 48, "#ef4b3c") + '</g>'

P = {}
# cover: Bonk skips along holding his lucky buckeye
P["cover"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(520, 80, 36) + tree(120, 450, 1.1)
    + f'<rect y="450" width="600" height="160" fill="#8bd46a" {O}/><path d="M-10 540 Q300 500 610 540 V610 H-10 Z" fill="#e6d3f0" {O}/>'
    + squirrel(110, 300, .5) + mon("bonk", 340, 580, .85, ((-150, -230), (80, -100)), "happy", held=buckeye(-150, -240, 1, True)))

# p3 Bonk carries a lucky nut in his pocket. It is a buckeye nut. "This nut brings me good luck."
P["p3"] = svg("#fff1d6", bedroom() + dresser2() + mon("bonk", 220, 590, .9, ((-80, -100), (34, -200)), "happy", held=buckeye(40, -210, 1, True)))

# p4 "It was with me when I found a nickel."
P["p4"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff6d8"/>' + mon("bonk", 170, 640, .95, ((-80, -100), (40, -220)), "happy", held=buckeye(44, -230, .9))
    + think(400, 140, 320, 210, f'<rect x="275" y="70" width="250" height="140" rx="40" fill="#cfeaff"/><rect x="275" y="165" width="250" height="45" fill="#8bd46a"/>'
            + mon("bonk", 350, 200, .3, ((-80, -100), (150, -210)), "surprised") + coin(450, 184, 20, "#c9ced6", "#e8ecf0", "5"), (255, 300)))

# p5 "It was with me when I won the spelling bee."
P["p5"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff6d8"/>' + mon("bonk", 170, 640, .95, ((-80, -100), (40, -220)), "happy", held=buckeye(44, -230, .9))
    + think(400, 140, 320, 210, f'<rect x="275" y="70" width="250" height="140" rx="40" fill="#e8d4ff"/>' + text(400, 92, "SPELLING BEE", 20)
            + mon("bonk", 340, 212, .24, UP, "happy") + ribbon_bee(460, 150, .55), (255, 300)))

# p6 One night, Bonk takes the nut out of his pocket. He puts it on his dresser.
P["p6"] = svg("#6a5a9a", bedroom(True) + dresser2(night=True) + buckeye(500, 286, .8)
    + mon("bonk", 260, 590, .9, ((-80, -100), (150, -290)), "sleepy", over=f'<ellipse cx="0" cy="-125" rx="82" ry="108" fill="#7cc7ff" fill-opacity=".6"/>'))

# p7 In the morning, Bonk's lucky nut is gone! "Oh, no!"
P["p7"] = svg("#fff1d6", bedroom() + dresser2() + ask(470, 250, .8) + mon("bonk", 240, 590, .9, OUT, "surprised"))

# p8 That day, Bonk has bad luck: toast on the jelly side, his best pencil breaks at school
P["p8"] = svg("#bfe2d4", chalkboard() + mon("snag", 470, 590, .72, ((-150, -230), (80, -100)), "surprised", flip=True)
    + mon("bonk", 200, 590, .82, ((-150, -230), (80, -100)), "upset") + brokenpencil(80, 340, .9) + splat(320, 585, .45))

# p9 He talks to Lurk, Jupe, and Uzzle. "Did you take my lucky nut?" "No," they all say.
P["p9"] = svg("#e6f4ff", f'<rect width="600" height="600" fill="#e6f4ff"/><rect y="470" width="600" height="140" fill="#c9c3d8" {O}/>'
    + mon("bonk", 110, 590, .7, ((-80, -100), (34, -200)), "upset") + ask(110, 140, .8)
    + mon("lurk", 290, 590, .8, ((-150, -210), (150, -210)), "look", flip=True) + mon("jupe", 420, 590, .66, OUT, "look", flip=True) + mon("uzzle", 535, 590, .62, OUT, "look", flip=True))

# p10 "This is a mystery," says Jupe. Then she has an idea.
P["p10"] = svg("#e6f4ff", f'<rect width="600" height="600" fill="#e6f4ff"/><rect y="470" width="600" height="140" fill="#c9c3d8" {O}/>'
    + mon("bonk", 140, 590, .7, ((-80, -100), (34, -230)), "look") + mon("jupe", 370, 590, .85, ((-80, -100), (100, -360)), "happy") + part("bob", bulb(380, 110, .9)))

# p11 That night, Jupe, Lurk, and Uzzle go to Bonk's house. Jupe puts an acorn on Bonk's dresser.
P["p11"] = svg("#6a5a9a", bedroom(True) + dresser2(night=True) + acorn(470, 286, .3)
    + mon("lurk", 120, 590, .8, DOWN, "happy") + mon("uzzle", 260, 590, .62, DOWN, "look") + mon("jupe", 370, 590, .78, ((-80, -100), (100, -300)), "proud"))

# p12 They turn off the lights and wait. Everyone falls asleep except Jupe.
P["p12"] = svg("#3a2f5a", bedroom(True) + dresser2(night=True) + acorn(470, 286, .3) + f'<rect width="600" height="600" fill="#1a1530" opacity=".35"/>'
    + mon("lurk", 100, 590, .62, DOWN, "sleepy") + mon("bonk", 210, 590, .56, DOWN, "sleepy") + mon("uzzle", 300, 590, .52, DOWN, "sleepy")
    + mon("jupe", 440, 590, .66, DOWN, "look") + zzz(120, 300, .7) + zzz(240, 340, .6))

# p13 Something crawls in the window. It is a squirrel! The squirrel takes the acorn.
P["p13"] = svg("#3a2f5a", bedroom(True, open_win=True) + dresser2(night=True) + squirrel(500, 296, .45, flip=True) + acorn(420, 292, .28)
    + mon("jupe", 160, 590, .8, ((-80, -100), (34, -240)), "surprised"))

# p14 Jupe wakes up the monsters. "Follow that squirrel!" The monsters follow the squirrel.
P["p14"] = svg("#3a2f5a", bedroom(True, open_win=True) + squirrel(500, 200, .35) + mon("jupe", 380, 590, .78, ((-80, -100), (150, -320)), "happy")
    + mon("lurk", 110, 590, .74, OUT, "surprised") + mon("bonk", 240, 590, .64, OUT, "surprised") + bubble(200, 100, "Follow that squirrel!", 30, "right"))

# p15 They spy from the bushes. The squirrel digs and digs. It hides the acorn and runs into the woods.
P["p15"] = svg("#1e2650", nightwoods() + hole(380, 520) + squirrel(310, 510, .5) + acorn(345, 500, .22)
    + mon("lurk", 90, 470, .55, DOWN, "look") + mon("bonk", 180, 470, .5, DOWN, "look") + mon("jupe", 520, 470, .5, DOWN, "look", flip=True)
    + bush(130, 450, 1.3) + bush(520, 450, 1.1))

# p16 Bonk and the monsters dig, too. They find the lucky buckeye! "We solved the mystery." "That's good luck!"
P["p16"] = svg("#1e2650", nightwoods() + hole(300, 560, 1.2) + mon("bonk", 190, 560, .78, ((-80, -100), (150, -290)), "happy", held=buckeye(150, -300, 1, True))
    + mon("jupe", 440, 560, .74, OUT, "happy", flip=True))

save("bonk-and-the-lucky-buckeye", P)

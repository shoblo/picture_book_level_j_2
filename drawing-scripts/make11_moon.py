"""The Disappearing Moon — new pictures for Picture books 11th part 2 (our own drawings, not the book's).
Squirrel, Raccoon, Deer, Skunk and Owl are animals of the earlier sites (borrowed, unchanged).
New: a night forest with a moon that can be drawn in any phase (full, three-quarters, half, crescent or a dark new
moon), a pile of acorns, a lesson picture with the sun lighting one side of a moon ball going around Earth, a row
of moon shapes from new to full, party streamers and a party table of nuts and berries.
Borrowed, unchanged: squirrel from make_forest.py, raccoon from make_woodsyband.py,
skunk from make7_hibernation.py, owl from make_birdcolors.py (through borrow11file).
From the shared library: deer, stars, sun, pine, tree, bush, sparkle, confetti.
Moving parts: eyes blink, tails wag, stars twinkle, streamers wag.  The sun (in Owl's lesson) never moves."""
import math
from b11lib import *

squirrel = borrow11file("make_forest.py", ["squirrel"])["squirrel"]
raccoon = borrow11file("make_woodsyband.py", ["raccoon"])["raccoon"]
skunk = borrow11file("make7_hibernation.py", ["skunk"])["skunk"]
owl = borrow11file("make_birdcolors.py", ["owl"])["owl"]

NIGHT, NIGHT2 = "#1f2a5a", "#33407a"


def moonphase(x, y, r, lit):
    """a moon of radius r; lit = 1 full, .75 three-quarters, .5 half (right half), .2 a thin crescent, 0 new (dark)"""
    dark = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#3d4670" stroke="#5a6494" stroke-width="4"/>'
    if lit <= 0:
        return dark
    if lit >= 1:
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff6c9" stroke="#e8d27a" stroke-width="4"/>'
    # the terminator is an ellipse of half-width w: lit > .5 bulges left (gibbous), lit < .5 bulges right (crescent)
    w = abs(1 - 2 * lit) * r
    sweep = 1 if lit > .5 else 0
    d = f"M{x} {y - r} A{r} {r} 0 0 1 {x} {y + r} A{w:.1f} {r} 0 0 {sweep} {x} {y - r} Z"
    return dark + f'<path d="{d}" fill="#fff6c9" stroke="#e8d27a" stroke-width="4"/>'


def nightwoods(lit=1, gy=470, mx=470, my=110):
    st = stars([(80, 60, .7), (200, 110, .5), (300, 50, .6), (360, 160, .5), (560, 220, .6), (150, 200, .5)], "#fff36b")
    return (f'<rect width="600" height="600" fill="{NIGHT}"/>{st}' + moonphase(mx, my, 56, lit)
            + pine(60, gy, .8, "#2f6f4a") + pine(560, gy, .9, "#2f6f4a")
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#2f5a3a"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>')


def acorns(x, y, n=6):
    return "".join(f'<g transform="translate({x + (k % 3) * 34 + (k // 3) * 17} {y - (k // 3) * 26})"><ellipse cy="6" rx="14" ry="17" fill="#c98a4b" {O4}/>'
                   f'<path d="M-16 -4 Q0 -20 16 -4 Z" fill="#7a4a2e" {O4}/></g>' for k in range(n))


def lesson():
    """the sun on the left lights one side of the moon ball as it goes around Earth"""
    orbit = f'<ellipse cx="400" cy="300" rx="150" ry="110" fill="none" stroke="#9aa3ad" stroke-width="5" stroke-dasharray="14 12"/>'
    earth = f'<circle cx="400" cy="300" r="50" fill="#2f9be1" {O}/><path d="M370 280 q20 -20 40 0 q10 20 -10 30 Z M410 310 q20 0 24 20 q-20 10 -30 -6 Z" fill="#3fae49"/>'
    moons = "".join(f'<g><circle cx="{400 + 150 * math.cos(a):.0f}" cy="{300 + 110 * math.sin(a):.0f}" r="24" fill="#3d4670" {O4}/>'
                    f'<path d="M{400 + 150 * math.cos(a):.0f} {300 + 110 * math.sin(a) - 24:.0f} A24 24 0 0 0 {400 + 150 * math.cos(a):.0f} {300 + 110 * math.sin(a) + 24:.0f} Z" fill="#fff6c9"/></g>'
                    for a in (0, math.pi / 2, math.pi, 3 * math.pi / 2))
    beams = "".join(f'<path d="M140 {yy} H220" stroke="#ffd23f" stroke-width="6" stroke-linecap="round"/>' for yy in (250, 300, 350))
    return f'<rect width="600" height="600" fill="{NIGHT}"/>' + sun(80, 300, 50) + beams + orbit + earth + moons


def phases_row(y=170):
    return "".join(moonphase(80 + 110 * k, y, 44, lit) for k, lit in enumerate((0, .2, .5, .75, 1)))


def streamers():
    cols = ("#ef4b3c", "#ffd23f", "#3fbf7f", "#ff5fa2", "#2f9be1")
    return part("wag", "".join(f'<path d="M{sx} 0 q20 40 0 80 q-20 40 0 80" fill="none" stroke="{cols[k % 5]}" stroke-width="10"/>' for k, sx in enumerate(range(60, 420, 110))), "50% 0%")


def stump(x, y, w=200):
    return f'<rect x="{x - w / 2}" y="{y - 60}" width="{w}" height="60" rx="10" fill="#a0683a" {O}/><ellipse cx="{x}" cy="{y - 60}" rx="{w / 2}" ry="18" fill="#d9a066" {O}/>'


P = {}
# cover: the animals look up at a crescent moon
P["cover"] = svg(NIGHT, nightwoods(.2) + squirrel(150, 560, .7) + raccoon(330, 570, .45) + owl(480, 560, .55))

# p3 The Scared Squirrel. Squirrel was scared. He could not eat. He could not sleep. He could only worry.
P["p3"] = svg(NIGHT, nightwoods(.75) + acorns(330, 560, 6) + squirrel(220, 570, .95))

# p4 "What is the matter, Squirrel?" asked Raccoon ... "The moon is disappearing. We need to get all the food we can now ..."
P["p4"] = svg(NIGHT, nightwoods(.75) + squirrel(180, 570, .8) + acorns(250, 580, 3) + raccoon(430, 580, .55))

# p5 Deer and Raccoon looked up at the moon. "The moon is not disappearing," said Raccoon. "Yes, it is," said Squirrel ...
P["p5"] = svg(NIGHT, nightwoods(.75) + deer(170, 570, .55) + raccoon(360, 580, .45) + squirrel(500, 580, .6, True))

# p6 The next night, the animals looked at the moon. "Is the moon really getting smaller?" asked Deer. "I don't know," said Raccoon.
P["p6"] = svg(NIGHT, nightwoods(.7) + deer(200, 570, .6) + raccoon(420, 580, .5))

# p7 But there was no question a few nights later. The moon really was smaller. "Squirrel is right," said Raccoon ...
P["p7"] = svg(NIGHT, nightwoods(.6) + raccoon(200, 580, .55) + squirrel(420, 580, .75, True))

# p8 "What is this I hear about the moon disappearing?" asked Skunk. "Look!" Squirrel pointed up at the moon. Only three-quarters ...
P["p8"] = svg(NIGHT, nightwoods(.75) + skunk(180, 580, .7) + squirrel(420, 580, .75, True))

# p9 The Wise Old Owl. A few nights passed and only half of the moon was left ... The moon disappeared. They all ran to wise old Owl ...
P["p9"] = svg(NIGHT, nightwoods(0) + tree(470, 470, 1.0) + owl(500, 330, .5) + squirrel(110, 580, .55) + raccoon(230, 585, .38) + skunk(350, 585, .5))

# p10 "There are two things you need to know about the moon," said Owl. "First, the moon does not shine on its own. The sun lights up the moon ..."
P["p10"] = svg(NIGHT, lesson())

# p11 "Oh, yes," said Owl. "There is one more thing you need to know. The moon is like a ball." ...
P["p11"] = svg(NIGHT, f'<rect width="600" height="600" fill="{NIGHT}"/>' + sun(80, 120, 46)
               + "".join(f'<path d="M140 {yy} H260" stroke="#ffd23f" stroke-width="6" stroke-linecap="round"/>' for yy in (90, 120, 150))
               + f'<circle cx="400" cy="200" r="120" fill="#3d4670" {O}/><path d="M400 80 A120 120 0 0 0 400 320 A40 120 0 0 1 400 80 Z" fill="#fff6c9"/>'
               + owl(300, 590, .55))

# p12 Owl went on to say that sometimes you only see half of the lighted side ... half moon ... full moon ... new moon.
P["p12"] = svg(NIGHT, f'<rect width="600" height="600" fill="{NIGHT}"/>' + phases_row(170) + owl(300, 590, .6))

# p13 "But don't worry. The moon did not disappear," said Owl. "Soon after a new moon, you will see a small part of the lighted side come back." ...
P["p13"] = svg(NIGHT, nightwoods(.15) + owl(150, 570, .5) + squirrel(330, 580, .6) + deer(480, 575, .45, True))

# p14 A few nights after Owl's lesson, the animals were out playing. Squirrel looked up and saw a small sliver of the moon ...
P["p14"] = svg(NIGHT, nightwoods(.2) + squirrel(200, 580, .85) + raccoon(400, 580, .45) + skunk(520, 585, .45))

# p15 The moon grew bigger each night. Soon there was a full moon again. The animals had a full moon party!
P["p15"] = svg(NIGHT, nightwoods(1) + streamers() + stump(300, 580, 220) + acorns(250, 510, 6)
               + squirrel(110, 580, .55) + raccoon(470, 585, .4) + owl(560, 585, .35) + skunk(220, 590, .4) + deer(380, 590, .35))

save("the-disappearing-moon", P)

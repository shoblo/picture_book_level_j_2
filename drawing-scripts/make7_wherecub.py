"""Where Is Cub? — new pictures for Picture books 7th.
Mother Bear is a brown biped bear in a green apron with a red headscarf (not a dress or bow); her cub is a
small biped bear in a little blue beanie.  She looks for him in a rocky cave, then asks Freddy Fox (fishing
on a riverbank), Doris Deer (by a big rock), Rita Rabbit (peeking out of her burrow) and Robert Raccoon (reading under a tree).  A bee buzzes by a flower, and the cub is found up a tree
eating honey from a hive.  Borrowed: bee and hive (shared libs).
Moving parts: eyes blink, the bee's wings flap, the fox's tail wags, the river drifts, honey drips (bob)."""
from b7lib import *

SCARF = f'<path d="M-72 -10 Q-70 -80 0 -84 Q70 -80 72 -10 Q40 -40 0 -42 Q-40 -40 -72 -10 Z" fill="#ef3b2c" {O4}/>' + "".join(f'<circle cx="{dx}" cy="-58" r="6" fill="#fff"/>' for dx in (-36, 0, 36))

def mom(x, y, s=.75, expr="happy", hands=((-80, -100), (80, -100)), held="", flip=False, tilt=0):
    return biped(x, y, s, "bear", hands, expr, hat=SCARF, over=b_apron("#5bbf4a", "#2f8f3a"), held=held, flip=flip, tilt=tilt)

def cub(x, y, s=.4, expr="happy", hands=((-80, -100), (80, -100)), held=""):
    return biped(x, y, s, "bear", hands, expr, hat=b_beanie("#2f9be1", "#fff"), held=held)

def meadow(sky="#cfeaff", gy=440, g="#9fd46a"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + "".join(f'<circle cx="{x}" cy="{gy - 20}" r="{r}" fill="#3f9f4a" {O4}/>' for x, r in ((40, 70), (150, 60), (480, 66), (580, 70)))
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="{g}"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="6"/>')

def cave(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-260 0 Q-260 -300 0 -320 Q260 -300 280 0 Z" fill="#9aa3ad" {O}/>'
            f'<path d="M-120 0 Q-120 -190 0 -200 Q120 -190 120 0 Z" fill="#2b2b38" {O}/>' + "".join(f'<path d="M{dx} {dy} l30 10" stroke="#6f7891" stroke-width="5"/>' for dx, dy in ((-200, -160), (160, -200), (-180, -60), (190, -80))) + '</g>')

def blanket(x, y):
    return f'<path d="M{x - 200} {y} L{x - 150} {y - 80} H{x + 170} L{x + 220} {y} Z" fill="#7cc7ff" {O}/><path d="M{x - 170} {y - 40} H{x + 190} M{x - 40} {y - 80} L{x - 60} {y}" stroke="#fff" stroke-width="6"/>'

def basket_(x, y):
    return f'<rect x="{x - 50}" y="{y - 60}" width="100" height="60" rx="6" fill="#d9a86a" {O}/><path d="M{x - 40} {y - 60} Q{x} {y - 110} {x + 40} {y - 60}" fill="none" stroke="{K}" stroke-width="8"/><path d="M{x - 50} {y - 30} H{x + 50}" stroke="#a0683a" stroke-width="5"/>'

def burrow(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-150 0 Q-140 -110 0 -120 Q140 -110 150 0 Z" fill="#a8692f" {O}/><ellipse cx="0" cy="-10" rx="90" ry="60" fill="#3b2414" {O4}/></g>'

def fishrod(x0, y0, x1, y1):
    return f'<path d="M{x0} {y0} L{x1} {y1}" stroke="#7a4a22" stroke-width="8" stroke-linecap="round"/><path d="M{x1} {y1} Q{x1 - 40} {y1 + 80} {x1 - 60} {y1 + 200}" fill="none" stroke="{K}" stroke-width="2"/><circle cx="{x1 - 60}" cy="{y1 + 200}" r="8" fill="#ef3b2c" {O4}/>'

def bigtree(x, y, s=1, branch=False):
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 L-36 -360 H36 L50 0 Z" fill="#8a5a33" {O}/>'
    if branch:
        g += f'<path d="M20 -260 Q140 -300 260 -280" stroke="{K}" stroke-width="44" fill="none" stroke-linecap="round"/><path d="M20 -260 Q140 -300 260 -280" stroke="#8a5a33" stroke-width="32" fill="none" stroke-linecap="round"/>'
    return g + f'<circle cx="0" cy="-420" r="150" fill="#3fae49" {O}/><circle cx="-110" cy="-360" r="90" fill="#4fbf5a" {O}/><circle cx="110" cy="-370" r="90" fill="#4fbf5a" {O}/></g>'

def flower_(x, y, s=1, c="#ef3b2c"):
    return flower(x, y, s, c, 90)

def ask(x, y):
    return bubble(x, y, "Have you seen my cub?", 26, "left")

P = {}
# cover: Mother Bear peeks into the cave
P["cover"] = svg("#cfeaff", meadow() + cave(380, 470, 1.0) + mom(190, 590, .8, "look", ((-80, -100), (100, -300))) + text(390, 380, "?", 70, "#ffd23f"))

# p3 Mother Bear wakes up; her cub is missing (an empty little spot on the blanket)
P["p3"] = svg("#cfeaff", meadow() + bigtree(80, 470, .7) + blanket(330, 560) + basket_(160, 540) + mom(300, 590, .7, "surprised", ((-120, -260), (120, -260)))
    + f'<ellipse cx="470" cy="520" rx="44" ry="14" fill="none" stroke="#2f6fb5" stroke-width="5" stroke-dasharray="10 8"/>' + text(470, 470, "?", 60, "#ef3b2c"))

# p4 she looks for her cub in the cave and cannot find him
P["p4"] = svg("#cfeaff", meadow("#cfeaff", 470, "#c9b27a") + cave(300, 520, 1.25) + mom(300, 600, .65, "sad", ((-130, -260), (130, -260))) + part("bob", text(300, 200, "?", 60, "#ffd23f")))

# p5 Mother Bear goes to Freddy Fox, fishing by the river: "Have you seen my cub?"
P["p5"] = svg("#cfeaff", meadow("#cfeaff", 420) + f'<path d="M-10 460 Q300 440 610 465 V530 Q300 510 -10 535 Z" fill="#5ab8e6" {O}/>' + part("drift", f'<path d="M100 495 q20 -8 40 0 M400 490 q20 -8 40 0" fill="none" stroke="#fff" stroke-width="5"/>')
    + fox(440, 450, .75, True, True) + fishrod(410, 370, 310, 290) + mom(130, 600, .62, "look", ((-80, -100), (110, -280))) + ask(220, 90))

# p6 Mother Bear goes to Doris Deer by a big rock
P["p6"] = svg("#cfeaff", meadow() + rock(330, 470, 1.8, "#9aa3ad") + deer(380, 560, .8, True) + mom(130, 600, .62, "look", ((-80, -100), (110, -280))) + ask(230, 90) + flower_(530, 480, .5))

# p7 Mother Bear goes to Rita Rabbit, who peeks out of her burrow
rita = A.rabbit(420, 650, .6)
P["p7"] = svg("#cfeaff", meadow() + burrow(420, 600, 1.2) + f'<clipPath id="br7"><rect x="0" y="0" width="600" height="585"/></clipPath><g clip-path="url(#br7)">{rita}</g>'
    + mom(150, 600, .62, "look", ((-80, -100), (110, -280))) + ask(230, 90) + flower_(540, 470, .5, "#ffd23f"))

# p8 Mother Bear goes to Robert Raccoon, reading a book under a tree
P["p8"] = svg("#cfeaff", meadow() + bigtree(420, 520, .75) + biped(420, 600, .5, "raccoon", ((-34, -160), (34, -160)), "look", held=f'<rect x="-50" y="-200" width="100" height="70" rx="6" fill="#ef3b2c" {O4}/><path d="M0 -200 V-130" stroke="#fff" stroke-width="4"/>')
    + mom(140, 600, .62, "look", ((-80, -100), (110, -280))) + ask(230, 90))

# p9 Mother Bear hears a bee buzzing by a flower
P["p9"] = svg("#cfeaff", meadow() + flower_(200, 440, 1.3, "#ef3b2c") + part("bob", bee(290, 300, .9)) + part("drift", f'<path d="M340 270 q20 -16 40 0 t40 0" fill="none" stroke="{K}" stroke-width="4" stroke-dasharray="6 8"/>')
    + mom(450, 600, .72, "look", ((-110, -250), (80, -100)), flip=True) + text(330, 220, "bzz", 34, "#ff8a1f"))

# p10 "Yes, I have," says the bee. "And he is eating our honey!"  The cub sits up the tree with the hive
P["p10"] = svg("#cfeaff", meadow() + bigtree(150, 600, 1.0, True) + hive(350, 360, .55) + part("bob", f'<path d="M340 360 q-4 20 0 30 q4 -10 0 -30 Z" fill="#ffb627" {O4}/>')
    + cub(250, 345, .32, "chew", ((-34, -160), (34, -160)), f'<ellipse cx="0" cy="-160" rx="30" ry="20" fill="#ffb627" {O4}/>')
    + bee(450, 200, .6) + bee(500, 260, .45) + mom(470, 600, .5, "surprised", ((-120, -260), (120, -260)), flip=True))

save("where-is-cub", P)

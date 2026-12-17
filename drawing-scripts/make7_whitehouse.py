"""Weird White House Pets — new pictures for Picture books 7th.
No real people are drawn: the White House is a generic white mansion with columns and a flag of plain
stripes, and the "president" or "daughter" is an ordinary cartoon person in a dark suit or a sailor dress.
Animals: a dog, a cat and a parrot; sheep on the lawn; a raccoon on a leash; a striped snake; a goat
pulling a little cart; a flying squirrel; two bears in the garden; an alligator in a bathtub; and an
elephant, a lion, a tiger and a hippo walking through a zoo gate.  Borrowed: sheep (make5_clouds.py),
squirrel (make_forest.py), alligator (make_whowhowho.py), tub (make5_whycant.py).
Moving parts: eyes blink, tails wag, the flag waves (wag), the snake's tongue flicks, the squirrel flaps."""
from b7lib import *

sheep = borrow7("make5_clouds.py", ["sheep"])["sheep"]
squirrel = borrow7("make_forest.py", ["squirrel"])["squirrel"]
alligator = borrow7("make_whowhowho.py", ["alligator"])["alligator"]
tub = borrow7("make5_whycant.py", ["tub"])["tub"]

SUIT = dict(shirt="#2b3440", pants="#2b3440", shoes="#2b2b2b")
TIE = f'<path d="M-10 -380 L10 -380 L6 -300 L0 -290 L-6 -300 Z" fill="#ef3b2c" {O4}/>'

def suitman(x, y, s=.6, expr="happy", wave=False, over=""):
    return person("uncle", x, y, s, expr, wave=wave, over=TIE + over, colors=SUIT)

def mansion(x, y, s=1):
    cols = "".join(f'<rect x="{cx - 10}" y="-200" width="20" height="200" fill="#fff" {O4}/>' for cx in (-90, -45, 0, 45, 90))
    wins = "".join(f'<rect x="{wx}" y="{wy}" width="30" height="40" fill="#bfe0f0" {O4}/>' for wx in (-260, -200, 170, 230) for wy in (-170, -90))
    flag = part("wag", f'<path d="M0 -320 h70 v40 h-70 Z" fill="#fff" {O4}/><path d="M0 -310 h70 M0 -296 h70 M0 -282 h70" stroke="#ef3b2c" stroke-width="6"/><rect x="0" y="-320" width="24" height="22" fill="#2f6fb5"/>', "0% 50%")
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-290" y="-200" width="580" height="200" fill="#f7f7f2" {O}/>{wins}'
            f'<path d="M-130 -200 L0 -260 L130 -200 Z" fill="#f7f7f2" {O}/>{cols}<rect x="-140" y="-210" width="280" height="16" fill="#e6e6de" {O4}/>'
            f'<path d="M0 -260 V-320" stroke="{K}" stroke-width="5"/>{flag}<rect x="-20" y="-60" width="40" height="60" fill="#5a3a24" {O4}/></g>')

def lawn(sky="#cfeaff", gy=430):
    return (f'<rect width="600" height="600" fill="{sky}"/><rect y="{gy}" width="600" height="{600 - gy}" fill="#7fcf5a"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="6"/>' + cloud(90, 70, .6))

def parrot(x, y, s=1):
    return A.bird(x, y, s, "#3fae49", "#ffd23f", "#2f9be1", beak="#ff8a1f", hook=True)

def cart(x, y, s=1, kids=""):
    return (f'<g transform="translate({x} {y}) scale({s})">{kids}<path d="M-90 -110 H90 L80 -40 H-80 Z" fill="#ef3b2c" {O}/>'
            f'<circle cx="-50" cy="-30" r="30" fill="#ffd23f" {O}/><circle cx="50" cy="-30" r="30" fill="#ffd23f" {O}/><path d="M90 -80 L170 -70" stroke="#8a5a33" stroke-width="10"/></g>')

def hippo(x, y, s=1):
    c = "#b9a3c9"
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-110" y="-70" width="34" height="70" rx="14" fill="{c}" {O}/><rect x="60" y="-70" width="34" height="70" rx="14" fill="{c}" {O}/>'
            f'<ellipse cx="0" cy="-100" rx="140" ry="80" fill="{c}" {O}/><ellipse cx="150" cy="-120" rx="70" ry="56" fill="{c}" {O}/><ellipse cx="190" cy="-104" rx="40" ry="34" fill="#d9c9e6" {O4}/>'
            f'<circle cx="198" cy="-110" r="5" fill="{K}"/><circle cx="214" cy="-100" r="5" fill="{K}"/><circle cx="130" cy="-176" r="14" fill="{c}" {O4}/>'
            + part("blink", f'<circle cx="150" cy="-146" r="7" fill="{K}"/>', "150px -146px") + '</g>')

def zoogate(x, y):
    return (f'<rect x="{x - 200}" y="{y - 300}" width="40" height="300" fill="#7a4a22" {O}/><rect x="{x + 160}" y="{y - 300}" width="40" height="300" fill="#7a4a22" {O}/>'
            f'<rect x="{x - 220}" y="{y - 340}" width="440" height="60" rx="12" fill="#3fae49" {O}/>' + text(x, y - 296, "ZOO", 40, "#fff"))

P = {}
# cover: a dog sleeps on the lawn in front of a big white house
P["cover"] = svg("#cfeaff", lawn() + mansion(300, 430, .95) + A.critter(300, 560, .8, "dog") + text(450, 520, "z z", 34, "#7c4dff"))

# p3 odd pets: most presidents had dogs, cats, birds — but some pets were odd (a question mark over a raccoon)
P["p3"] = svg("#fff8e8", f'<rect width="600" height="600" fill="#fff8e8"/>' + "".join(f'<rect x="{x}" y="40" width="160" height="180" rx="16" fill="{c}" {O}/>' for x, c in ((30, "#dff3ff"), (220, "#ffe9c2"), (410, "#e8f8dc")))
    + A.critter(110, 210, .55, "dog") + sitcat(300, 210, .5) + parrot(490, 180, .4)
    + f'<rect x="150" y="270" width="300" height="300" rx="20" fill="#fff" {O}/>' + biped(300, 540, .62, "raccoon", expr="happy") + part("bob", text(400, 340, "?!", 50, "#ef3b2c")))

# p4 sheep lived at the White House and kept the grass trimmed
P["p4"] = svg("#cfeaff", lawn("#cfeaff", 380) + mansion(300, 380, .7) + sheep(150, 520, .9) + sheep(420, 560, 1.0, True) + sheep(300, 470, .6)
    + "".join(f'<path d="M{x} 600 q-4 -20 0 -30 M{x + 8} 600 q6 -16 0 -26" fill="none" stroke="#3f8f3a" stroke-width="5"/>' for x in range(20, 600, 50)))

# p5 a raccoon lived there; a president walked it on a leash
P["p5"] = svg("#cfeaff", lawn() + mansion(300, 430, .6) + suitman(180, 600, .62, "happy", over=f'<path d="M92 -226 Q200 -100 300 -260" fill="none" stroke="#ef3b2c" stroke-width="6"/>')
    + biped(420, 600, .55, "raccoon", expr="happy", over=f'<path d="M-70 -200 Q0 -170 70 -200" fill="none" stroke="#ef3b2c" stroke-width="12"/>'))

# p6 a snake lived there; a president's daughter took care of it
P["p6"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 450, None) + person("zoe", 200, 600, .62, "excited", colors=dict(shirt="#fff", pants="#2f6fb5", shoes="#2b2b2b"), over=f'<path d="M-70 -390 L0 -340 L70 -390" fill="none" stroke="#2f6fb5" stroke-width="12"/>')
    + f'<rect x="350" y="450" width="220" height="20" fill="#a0683a" {O4}/>' + snake(460, 425, .5, "#3fae49", "#ffd23f") + f'<rect x="360" y="320" width="200" height="130" rx="10" fill="#e8f6ff" fill-opacity=".35" {O}/>' + heart(330, 180, .5))

# p7 goats lived there; one pulled a president's grandchildren in a cart
kids7 = (f'<clipPath id="ck7"><rect x="-100" y="-300" width="200" height="220"/></clipPath><g clip-path="url(#ck7)">'
         + bust("kai", -36, -150, .3, "excited") + bust("nina", 36, -146, .28, "excited") + '</g>')
P["p7"] = svg("#cfeaff", lawn() + mansion(300, 430, .55) + cart(220, 600, 1.0, kids7) + A.baby(440, 590, .7, "kid", False)
    + f'<path d="M390 530 L420 520" stroke="#8a5a33" stroke-width="8"/>')

# p8 a flying squirrel lived there; a president let it climb on him
P["p8"] = svg("#e8f6ff", room("#e8f6ff", "#c9a77a", 470, None) + f'<rect x="60" y="80" width="160" height="200" fill="#cfeaff" {O}/><path d="M140 80 V280 M60 180 H220" stroke="{K}" stroke-width="5"/>'
    + suitman(330, 600, .66, "excited") + part("flap", squirrel(330, 290, .45, True), "50% 50%") + part("bob", text(470, 200, "whee!", 34, "#7c4dff")))

# p9 bears lived there; a president walked them in the garden
P["p9"] = svg("#cfeaff", lawn() + "".join(bush(x, 430, .6, "#3f8f3a") for x in (40, 160, 440, 560)) + "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="{c}" {O4}/>' for x, y, c in ((60, 400, "#ff5fa2"), (180, 395, "#ffd23f"), (450, 400, "#ff5fa2"), (570, 398, "#fff")))
    + suitman(130, 600, .6, "happy", over=f'<path d="M92 -226 Q200 -150 250 -250" fill="none" stroke="#8a5a33" stroke-width="5"/>') + biped(330, 600, .55, "bear", expr="happy") + biped(480, 600, .48, "bear", expr="happy"))

# p10 an alligator lived there, in a bathtub
P["p10"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + "".join(f'<rect x="{x}" y="{y}" width="56" height="56" fill="#fff" stroke="#bfe0f0" stroke-width="3"/>' for x in range(0, 600, 60) for y in range(0, 420, 60))
    + f'<rect y="420" width="600" height="180" fill="#c9d1d9"/>' + tub(300, 560, 1.3, f'<g transform="translate(20 -120) scale(.7)">{alligator(0, 0, 1)}</g>')
    + part("bob", f'<circle cx="120" cy="380" r="16" fill="#fff" {O4}/><circle cx="160" cy="350" r="10" fill="#fff" {O4}/><circle cx="470" cy="370" r="14" fill="#fff" {O4}/>'))

# p11 pets that couldn't stay: an elephant, a lion, a tiger and a hippo walk into the zoo
P["p11"] = svg("#e8f6ff", lawn("#e8f6ff", 450) + zoogate(300, 450) + A.sitter(300, 450, .45, "elephant") + bigcat(110, 590, .5, "lion") + bigcat(480, 590, .5, "tiger") + hippo(250, 600, .55))

save("weird-white-house-pets", P)

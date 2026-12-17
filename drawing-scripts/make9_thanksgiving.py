"""Carlos's First Thanksgiving — new pictures for Picture books 9th.
Carlos and Selena are the roster kids of the 6th and 8th sites (Sam and Mia), Mama is roster Mom; Abuela (grey
bun, purple top), big brother Mateo (green top) and the neighbours Mr. Otero (bald, beard, blue coat),
Mrs. Aliso (long dark hair, green coat) and Ms. Nolan (fair hair, red coat, with her baby) are this site's own.
New here: winter hats with pompoms, a scarf, a roast turkey, tamales and black beans, baked potatoes, board
games, the snowy street at night, the shared Thanksgiving table (people seated at it are busts clipped by the
table).  Borrowed: pumpkin pie (make5_clouds), pasta (make7_needs), salad (make5_growveg), the baby
(make5_caretakers), a snow shovel (make9_monsterfish).  Moving parts: eyes blink, snow twinkles, steam bobs,
the baby blinks.  The sun never moves (there is none: it is snowy)."""
import random
from b9lib import *

pie = borrow9("make5_clouds.py", ["pie"])["pie"]
pasta = borrow9("make7_needs.py", ["pasta"])["pasta"]
saladbowl = borrow9("make5_growveg.py", ["saladbowl"])["saladbowl"]
baby = borrow9("make5_caretakers.py", ["baby"])["baby"]
shovel = borrow9("make9_monsterfish.py", ["shovel"])["shovel"]

CARLOS, SELENA, MAMA = "sam", "mia", "mom"
WINTER = ("shirt", "pants", "shoes", "jacket")

def beanie(c="#ef4b3c", c2="#ffd23f"):
    """a knitted winter hat with a pompom (person head coordinates: centre 0,0, radius 98)"""
    return (f'<path d="M-102 -10 Q-104 -120 0 -124 Q104 -120 102 -10 Z" fill="{c}" {O}/><rect x="-108" y="-34" width="216" height="36" rx="14" fill="{c2}" {O}/>'
            f'<circle cx="0" cy="-130" r="26" fill="{c2}" {O}/>' + "".join(f'<path d="M{dx} -40 V-110" stroke="{K}" stroke-width="3" opacity=".3"/>' for dx in (-60, -20, 20, 60)))

def earmuffs(c="#ff8fc0"):
    return f'<path d="M-96 -20 Q-90 -130 0 -132 Q90 -130 96 -20" fill="none" stroke="{K}" stroke-width="14"/><circle cx="-100" cy="0" r="34" fill="{c}" {O}/><circle cx="100" cy="0" r="34" fill="{c}" {O}/>'

def scarf(c="#ffd23f"):
    """a scarf round the neck with one end hanging (person body coordinates)"""
    return f'<path d="M-70 -386 Q0 -356 70 -386 L66 -362 Q0 -334 -66 -362 Z" fill="{c}" {O4}/><path d="M30 -366 l14 110 l26 -4 l-10 -110 Z" fill="{c}" {O4}/>'

def snowfall(seed=1, n=34, y1=600):
    r = random.Random(seed)
    return part("twinkle", "".join(f'<circle cx="{r.randint(5, 595)}" cy="{r.randint(5, y1)}" r="{r.randint(4, 9)}" fill="#fff" stroke="#9fb0c8" stroke-width="2"/>' for _ in range(n)))

def turkey(x, y, s=1):
    """a roast turkey on a platter (platter at y)"""
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="150" ry="36" fill="#e8eef4" {O}/>'
            f'<path d="M-110 -10 Q-120 -120 0 -126 Q120 -120 110 -10 Z" fill="#d98a3a" {O}/><path d="M-60 -90 Q-20 -110 30 -96" fill="none" stroke="#f2b46a" stroke-width="14" stroke-linecap="round"/>'
            + "".join(f'<path d="M{sx * 100} -60 L{sx * 150} -100" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M{sx * 100} -60 L{sx * 150} -100" stroke="#d98a3a" stroke-width="18" stroke-linecap="round"/><circle cx="{sx * 158}" cy="-106" r="14" fill="#fff" {O4}/>' for sx in (-1, 1))
            + "".join(f'<circle cx="{gx}" cy="-6" r="12" fill="#7cbf5a" {O4}/>' for gx in (-120, -90, 90, 120))
            + part("bob", '<path d="M-30 -140 q-10 -20 0 -40 M30 -140 q10 -20 0 -40" fill="none" stroke="#fff" stroke-width="6" opacity=".9"/>') + '</g>')

def tamales(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="100" ry="26" fill="#ffd23f" {O}/>'
            + "".join(f'<path d="M{tx - 40} -10 Q{tx} -36 {tx + 40} -10 Q{tx} 8 {tx - 40} -10 Z" fill="#e8d088" {O4}/><path d="M{tx - 10} -22 v14" stroke="#a0683a" stroke-width="4"/>' for tx in (-40, 30))
            + '</g>')

def beanpot(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 -80 H70 L60 0 H-60 Z" fill="#c0503a" {O}/><ellipse cx="0" cy="-80" rx="70" ry="16" fill="#3d2a24" {O4}/>'
            + "".join(f'<ellipse cx="{bx}" cy="-82" rx="8" ry="5" fill="#2b1a14"/>' for bx in (-40, -16, 10, 34)) + '<path d="M-80 -70 h10 M70 -70 h10" stroke="#2b2118" stroke-width="10"/></g>')

def potatoes(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-100" y="-20" width="200" height="30" rx="8" fill="#c9ced6" {O}/>'
            + "".join(f'<ellipse cx="{px}" cy="-26" rx="34" ry="24" fill="#c99a5a" {O4}/><path d="M{px - 12} -34 l24 0" stroke="#fff6d8" stroke-width="8" stroke-linecap="round"/>' for px in (-56, 0, 56)) + '</g>')

def gamebox(x, y, s=1, c="#2f9be1", rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-90" y="-24" width="180" height="48" rx="6" fill="{c}" {O}/>'
            f'<rect x="-60" y="-14" width="56" height="28" rx="4" fill="#fff"/><circle cx="40" cy="0" r="12" fill="#ffd23f" {O4}/></g>')

def cookbook(x, y, s=1, rot=0, c="#ef3b2c", pic="#f2b46a"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 L-110 -20 V-130 L0 -110 Z" fill="#fff" {O}/><path d="M0 0 L110 -20 V-130 L0 -110 Z" fill="#fff" {O}/>'
            f'<ellipse cx="-56" cy="-74" rx="34" ry="20" fill="{pic}" {O4}/><path d="M20 -90 l70 -12 M20 -70 l70 -12 M20 -50 l60 -10" stroke="#c9ced6" stroke-width="6"/>'
            f'<path d="M-112 -16 L0 6 L112 -16 V-6 L0 16 L-112 -6 Z" fill="{c}" {O4}/></g>')

def kitchen(wall="#fff1d6"):
    fridge = (f'<rect x="440" y="60" width="150" height="420" rx="14" fill="#e8eef4" {O}/><path d="M440 200 H590 M460 120 v40 M460 230 v60" stroke="{K}" stroke-width="6"/>'
              f'<rect x="490" y="250" width="70" height="80" rx="4" fill="#fff" {O4}/><circle cx="525" cy="280" r="20" fill="#d98a3a"/><path d="M505 268 l-10 -16 M525 262 v-18 M545 268 l10 -16" stroke="#ef4b3c" stroke-width="6"/>')
    return f'<rect width="600" height="600" fill="{wall}"/><rect y="470" width="600" height="130" fill="#d9a066"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>' + fridge

def at_table(people, cut=400, x0=30, x1=570, cid="tb", cloth="#ffd27a"):
    """busts clipped at the table top (cut), then the table with a cloth"""
    return (f'<clipPath id="{cid}"><rect x="0" y="0" width="600" height="{cut}"/></clipPath><g clip-path="url(#{cid})">{people}</g>'
            f'<path d="M{x0} {cut} H{x1} L{x1 + 20} {cut + 90} H{x0 - 20} Z" fill="{cloth}" {O}/>'
            + "".join(f'<path d="M{fx} {cut + 90} l10 -14 l10 14" fill="#ff8a1f" stroke="{K}" stroke-width="3"/>' for fx in range(x0, x1, 40)))

def street_night(snowy=True):
    houses = house(40, 420, 200, 170, "#c98a6a", "#6a4a8a", "#ffd23f") + house(370, 420, 200, 180, "#9ab0d0", "#3f4f7a", "#ffd23f")
    return (f'<rect width="600" height="600" fill="#2b3a66"/>' + moon(520, 80, 34) + houses
            + f'<path d="M-10 420 Q300 400 610 420 V610 H-10 Z" fill="#f4f8ff" {O}/>' + (snowfall(7) if snowy else ""))

def snowday(sky="#c8d4e4", gy=430):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + building(20, gy, 180, 260, "#b08a6a") + building(410, gy, 200, 230, "#a87a5a")
            + f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="#ffffff" {O}/>' + snowfall(3, 28, gy))

P = {}
# cover: everyone together at the Thanksgiving table, snow falling outside the window
win = f'<rect x="200" y="50" width="200" height="150" rx="8" fill="#3a4a7a" {O}/>' + f'<clipPath id="cw"><rect x="200" y="50" width="200" height="150"/></clipPath><g clip-path="url(#cw)">{snowfall(2, 10, 200)}</g><path d="M300 50 V200 M200 125 H400" stroke="#fff" stroke-width="8"/>'
diners = (bust(MAMA, 120, 300, .42, "happy") + bust("otero", 230, 290, .42, "happy") + bust(CARLOS, 370, 300, .42, "excited") + bust("nolan", 480, 290, .42, "smile"))
P["cover"] = svg("#ffe9c8", f'<rect width="600" height="600" fill="#ffe9c8"/>' + win + at_table(diners, 400, cid="tc") + turkey(300, 430, .7) + pie(110, 450, .5) + pasta(490, 450, .55))

# p3 Carlos and his family plan their first Thanksgiving dinner in America and invite some new friends
P["p3"] = svg("#fff1d6", kitchen() + at_table(bust(MAMA, 140, 270, .5, "smile") + bust(CARLOS, 300, 300, .45, "happy") + bust("abuela", 420, 280, .5, "happy"), 410, 20, 420, "t3")
    + cookbook(300, 470, .7) + f'<rect x="100" y="420" width="90" height="60" rx="4" fill="#fff" {O4} transform="rotate(-8 145 450)"/><path d="M115 440 h50 M115 456 h40" stroke="#9ab0d0" stroke-width="5"/>')

# p4 "Abuela will help me cook the turkey," said Mama (thinking, with her list and pencil)
P["p4"] = svg("#fff1d6", kitchen("#ffe9d6") + person(MAMA, 220, 600, .85, "smile", over=f'<rect x="-110" y="-280" width="70" height="90" rx="4" fill="#fff" {O4}/><path d="M-100 -260 h46 M-100 -240 h40 M-100 -220 h46" stroke="#9ab0d0" stroke-width="5"/>')
    + person(CARLOS, 380, 600, .62, "lookup"))

# p5 "Mrs. Cortez will bring tamales and black beans," said Abuela, "and the Lupins will bring dessert"
P["p5"] = svg("#e8f6ff", kitchen("#e8f6ff") + at_table(bust("abuela", 180, 280, .55, "happy") + bust(SELENA, 380, 330, .45, "lookup"), 420, 20, 420, "t5")
    + cookbook(250, 490, .75, 0, "#7c4dff", "#e0703a") + tamales(120, 470, .5))

# p6 Carlos and Mateo planned games to play (the Lupins' four children would be there, too)
closet = f'<rect x="230" y="80" width="200" height="400" fill="#7a6a5a" {O}/><path d="M230 120 H430" stroke="#c9ced6" stroke-width="8"/>' + "".join(gamebox(330, sy, .8, c) for sy, c in ((200, "#ef4b3c"), (250, "#2f9be1"), (300, "#3fbf7f")))
P["p6"] = svg("#e8e0f8", room("#e8e0f8", "#c9a77a", 480) + closet + person(CARLOS, 140, 600, .65, "excited", over=gamebox(0, -240, .9, "#ffd23f")) + person("mateo", 470, 600, .75, "happy", over=gamebox(0, -240, .9, "#7c4dff", -6)))

# p7 but during the night there was a big snowstorm: "No one will be able to drive." "No one will come to dinner."
def snowcar(x, y, c="#ef4b3c", w=180):
    """a parked car (wheels at y) with a thick cap of snow on its roof and bonnet"""
    return (f'<rect x="{x - w / 2}" y="{y - 60}" width="{w}" height="50" rx="16" fill="{c}" {O}/><path d="M{x - w / 3:.0f} {y - 60} L{x - w / 5:.0f} {y - 100} H{x + w / 5:.0f} L{x + w / 3:.0f} {y - 60} Z" fill="#bfe3ff" {O}/>'
            f'<circle cx="{x - w / 3:.0f}" cy="{y - 8}" r="20" fill="#3d4b5c" {O4}/><circle cx="{x + w / 3:.0f}" cy="{y - 8}" r="20" fill="#3d4b5c" {O4}/>'
            f'<path d="M{x - w / 3 - 10:.0f} {y - 100} Q{x} {y - 150} {x + w / 3 + 10:.0f} {y - 100} L{x + w / 3:.0f} {y - 92} H{x - w / 3:.0f} Z" fill="#ffffff" {O}/>'
            f'<path d="M{x - w / 2 - 6} {y - 58} Q{x - w / 2 + 30} {y - 84} {x - w / 3:.0f} {y - 62} M{x + w / 3:.0f} {y - 62} Q{x + w / 2 - 30} {y - 84} {x + w / 2 + 6} {y - 58}" fill="#ffffff" {O4}/>')

P["p7"] = svg("#2b3a66", street_night() + snowcar(150, 580, "#ef4b3c") + snowcar(450, 590, "#3fbf7f", 170))

# p8 Carlos and his family went outside; their neighbors were looking at the falling snow, very unhappy
P["p8"] = svg("#c8d4e4", snowday() + person("otero", 90, 600, .6, "sorry", wear=WINTER, colors=dict(jacket="#2f6fd0"), hat=beanie("#ef4b3c", "#fff"))
    + person(MAMA, 250, 600, .72, "sorry", wear=WINTER, colors=dict(jacket="#7c4dff"), hat=earmuffs())
    + person(CARLOS, 380, 600, .58, "sorry", wear=WINTER, colors=dict(jacket="#ff8a1f"), hat=beanie("#3fbf7f", "#ffd23f"))
    + person(SELENA, 500, 600, .5, "sorry", wear=WINTER, colors=dict(jacket="#2e8b57"), hat=beanie("#ff5fa2", "#fff")))

# p9 "I was going to my son's house," said Mr. Otero. "I made baked potatoes and beans, but no turkey."
P["p9"] = svg("#c8d4e4", snowday("#c8d4e4", 440) + person("otero", 260, 600, .82, "sorry", wear=WINTER, colors=dict(jacket="#2f6fd0"), hat=beanie("#ef4b3c", "#fff"),
    over=shovel(92, -226, .9, 160)) + potatoes(480, 560, .7))

# p10 "I was going to my sister's house," said Mrs. Aliso. "I made fresh pasta. But no turkey."
P["p10"] = svg("#d8e2ee", snowday("#d8e2ee", 440) + person("aliso", 260, 600, .85, "sorry", wear=WINTER, colors=dict(jacket="#2e8b57"), over=scarf("#ef4b3c")) + pasta(470, 520, .9))

# p11 "I don't have turkey, either," said Ms. Nolan. "I made salad and pumpkin pie."
P["p11"] = svg("#c8d4e4", snowday("#c8d4e4", 440) + person("nolan", 250, 600, .85, "sorry", wear=WINTER, colors=dict(jacket="#c0392b"), over=scarf("#c98a4b") + baby(-60, -300, .6, "#7cc7ff", SKINS["light"]))
    + saladbowl(470, 520, .6) + pie(470, 580, .55))

# p12 Carlos smiled up at Mama: "They could have dinner with us."  "We have lots of chairs!" said Selena
P["p12"] = svg("#c8d4e4", snowday() + person(MAMA, 290, 600, .85, "smile", wear=WINTER, colors=dict(jacket="#7c4dff"), hat=earmuffs())
    + person(CARLOS, 140, 600, .6, "excited", wear=WINTER, colors=dict(jacket="#ff8a1f"), hat=beanie("#3fbf7f", "#ffd23f"))
    + person(SELENA, 460, 600, .52, "excited", wave="both", wear=WINTER, colors=dict(jacket="#2e8b57"), hat=beanie("#ff5fa2", "#fff")))

# p13 "We have a big turkey!  This is our first Thanksgiving.  Would you share it with us?"  (the neighbours cheer)
P["p13"] = svg("#c8d4e4", snowday("#c8d4e4", 440) + person("nolan", 80, 600, .62, "excited", wear=WINTER, colors=dict(jacket="#c0392b"))
    + person("otero", 200, 600, .62, "happy", wear=WINTER, colors=dict(jacket="#2f6fd0"), hat=beanie("#ef4b3c", "#fff"))
    + person("aliso", 330, 600, .62, "excited", wave=True, wear=WINTER, colors=dict(jacket="#2e8b57"))
    + person(CARLOS, 460, 600, .55, "excited", wave="both", wear=WINTER, colors=dict(jacket="#ff8a1f"), hat=beanie("#3fbf7f", "#ffd23f")))

# p14 the snow kept falling, so their neighbours all came (in through the door with their dishes)
door = f'<rect x="40" y="130" width="200" height="350" fill="#3a4a7a" {O}/><clipPath id="dr"><rect x="40" y="130" width="200" height="350"/></clipPath><g clip-path="url(#dr)">{snowfall(5, 12, 480)}</g>'
P["p14"] = svg("#ffe9c8", room("#ffe9c8", "#c98a4b", 480) + door + person("aliso", 160, 600, .72, "happy", over=pasta(0, -240, .8))
    + person("nolan", 320, 600, .72, "happy", over=pie(0, -230, .7)) + person("otero", 470, 600, .72, "happy", over=potatoes(0, -230, .6)))

# p15 they had lots of food to share; they were all safe and warm
diners15 = (bust("abuela", 60, 290, .38, "happy") + bust(SELENA, 150, 310, .36, "excited") + bust("aliso", 240, 290, .38, "happy") + bust("mateo", 340, 300, .38, "happy")
            + bust("nolan", 430, 290, .38, "smile") + bust(MAMA, 530, 290, .38, "happy"))
P["p15"] = svg("#ffe2c0", f'<rect width="600" height="600" fill="#ffe2c0"/>' + at_table(diners15, 400, cid="t15")
    + turkey(300, 440, .55) + pasta(100, 445, .42) + saladbowl(450, 440, .38) + potatoes(180, 478, .32) + pie(530, 472, .32) + tamales(390, 480, .3))

# p16 "Thanksgiving is a good holiday!"  Thankful for his family, his neighbours, and pumpkin pie, too!
P["p16"] = svg("#ffe9c8", f'<rect width="600" height="600" fill="#ffe9c8"/>' + at_table(bust(CARLOS, 220, 300, .55, "excited") + bust("mateo", 420, 280, .52, "happy"), 420, cid="t16")
    + pie(220, 470, .9) + f'<rect x="420" y="400" width="60" height="80" rx="8" fill="#fff" {O}/><rect x="420" y="400" width="60" height="22" fill="#2f9be1" {O4}/>')

save("carlos-first-thanksgiving", P)

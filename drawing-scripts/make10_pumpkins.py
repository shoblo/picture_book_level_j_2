"""The Monster Pumpkins — new pictures for Picture books 10th part 2 (our own drawings, not the book's).
Bonk (pink), Lurk (green) and Uzzle (teal) are the monster friends of the earlier sites (b10lib.mon).
Borrowed, unchanged: bike from vehicles.py.
From the shared library: pumpkin, yard, sun, cloud, think, notes, heart, knife, birdie, lines, sparkle.
New: a seed packet, a watering can, pumpkin vines with leaves and flowers, sprouting stages in the soil, a
blanket, a big scale with a dial, a pumpkin pie, a mixing bowl with a whisk, a measuring cup, a pie dish, a
grocery bag with cans.
Moving parts: eyes blink, tails wag, water drops and notes twinkle, steam bobs, the bike's wheels spin.
The sun never moves."""
from b10lib import *

bike = borrow10("vehicles.py", ["bike", "head"], kid=KD.kid)["bike"]


def packet(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-34" y="-46" width="68" height="92" rx="4" fill="#fff" {O4}/>'
            f'<circle cx="0" cy="6" r="20" fill="#ff8a1f" {O4}/><text x="0" y="-22" text-anchor="middle" {FONT} font-size="16" fill="{K}">Seeds</text></g>')


def can(x, y, s=1, pour=False):
    drops = part("twinkle", "".join(f'<path d="M{dx} {dy} q-6 10 0 14 q6 -4 0 -14 Z" fill="#6ec3ff"/>' for dx, dy in ((120, -10), (136, 16), (110, 30)))) if pour else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 V-70 H40 V0 Z" fill="#9aa3ad" {O}/><path d="M40 -50 L100 -90" stroke="{K}" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M40 -50 L100 -90" stroke="#9aa3ad" stroke-width="8" stroke-linecap="round"/><path d="M-50 -60 Q-80 -60 -70 -20" fill="none" stroke="{K}" stroke-width="7"/>{drops}</g>')


def vine(y=470, n=6, seed=0):
    """pumpkin vines and big leaves along the ground"""
    g = f'<path d="M0 {y} Q150 {y - 40} 300 {y} T600 {y}" fill="none" stroke="#3f8f3a" stroke-width="10"/>'
    for k in range(n):
        x = 40 + k * 100 + (seed * 37) % 40
        g += f'<path d="M{x} {y - 8} q-30 -50 0 -70 q30 20 0 70 Z" fill="#4fb84a" {O4}/><path d="M{x} {y - 10} q30 -40 50 -30 q-10 40 -50 30 Z" fill="#5bcf4a" {O4}/>'
    return g


def soil(y=470):
    return f'<rect y="{y}" width="600" height="{600 - y}" fill="#c9905a" {O}/>' + "".join(f'<circle cx="{x}" cy="{y + 30 + (x * 7) % 90}" r="4" fill="#8a5a34"/>' for x in range(30, 600, 55))


def fence(y=470):
    return f'<rect y="{y - 220}" width="600" height="220" fill="#f2e0b0" {O}/>' + "".join(f'<path d="M{x} {y - 220} V{y}" stroke="#d9c08a" stroke-width="5"/>' for x in range(40, 600, 50))


def garden(sky="#cfeaff", sun_=True):
    return f'<rect width="600" height="600" fill="{sky}"/>' + (sun(520, 70, 38) if sun_ else "") + fence(400) + soil(400)


def sprout(x, y, stage=1):
    """a pumpkin seedling in a soil cut-away: stage 1 seed with roots, 2 small plant, 3 plant with flowers"""
    roots = f'<path d="M{x} {y} q-30 30 -50 40 M{x} {y} q10 40 0 60 M{x} {y} q30 30 50 36" fill="none" stroke="#e8d8b0" stroke-width="4"/>'
    if stage == 1:
        return roots + f'<ellipse cx="{x}" cy="{y - 6}" rx="16" ry="10" fill="#f7f0d0" {O4}/>'
    stem = f'<path d="M{x} {y} Q{x - 10} {y - 60} {x} {y - 100}" fill="none" stroke="#3f8f3a" stroke-width="8"/>'
    leaves = f'<path d="M{x} {y - 80} q-60 -30 -80 10 q50 20 80 -10 Z M{x} {y - 90} q60 -30 80 10 q-50 20 -80 -10 Z" fill="#4fb84a" {O4}/>'
    flowers = "".join(f'<path d="M{fx} {fy} l-12 -16 l12 4 l12 -4 Z" fill="#ffd23f" {O4}/>' for fx, fy in ((x - 90, y - 60), (x + 90, y - 60))) if stage == 3 else ""
    return roots + stem + leaves + flowers


def blanket(x, y, w=200):
    return f'<path d="M{x - w / 2} {y} Q{x} {y - 110} {x + w / 2} {y} Z" fill="#7cc7ff" {O}/>' + "".join(f'<circle cx="{x + dx}" cy="{y - 30 - abs(dx) * .2:.0f}" r="5" fill="#fff"/>' for dx in range(-int(w / 2) + 30, int(w / 2) - 20, 30))


def scale(x, y, s=1, load=""):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 0 L-70 -50 H70 L90 0 Z" fill="#c9ced6" {O}/>'
            f'<rect x="-100" y="-62" width="200" height="16" rx="6" fill="#9aa3ad" {O4}/><circle cx="0" cy="-24" r="16" fill="#cfeaff" {O4}/><path d="M0 -24 L8 -34" stroke="{K}" stroke-width="3"/>{load}</g>')


def pie(x, y, s=1, slice_=False):
    if slice_:
        return f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 L40 0 L0 -60 Z" fill="#e8903a" {O4}/><path d="M-40 0 L40 0 L36 10 L-36 10 Z" fill="#d9a060" {O4}/><circle cx="0" cy="-30" r="10" fill="#fff"/></g>'
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="90" ry="30" fill="#d9a060" {O}/><ellipse cx="0" cy="-6" rx="74" ry="22" fill="#e8903a"/>'
            + part("bob", f'<path d="M-20 -40 q-10 -20 0 -40 M20 -40 q-10 -20 0 -40" fill="none" stroke="#c9ced6" stroke-width="5"/>') + '</g>')


def mixbowl(x, y, s=1, c="#7cc7ff"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 -50 Q-60 20 0 20 Q60 20 70 -50 Z" fill="{c}" {O}/><ellipse cx="0" cy="-50" rx="70" ry="16" fill="#f7e0a8" {O4}/>'
            f'<path d="M20 -50 L60 -120" stroke="#9aa3ad" stroke-width="8"/><ellipse cx="12" cy="-40" rx="12" ry="20" fill="none" stroke="#9aa3ad" stroke-width="4"/></g>')


def cup(x, y, s=1, c="#ff5fa2"):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 -50 L-26 0 H26 L30 -50 Z" fill="{c}" {O4}/><path d="M30 -40 Q50 -30 30 -10" fill="none" stroke="{K}" stroke-width="5"/></g>'


def grocery(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 L-56 -100 H56 L50 0 Z" fill="#c9a06a" {O}/>'
            f'<rect x="-30" y="-130" width="30" height="40" fill="#ff8a1f" {O4}/><rect x="4" y="-124" width="30" height="34" fill="#ef4b3c" {O4}/></g>')


def table_top(y=440, c="#c9b08a"):
    return f'<rect y="{y}" width="600" height="{600 - y}" fill="{c}" {O}/>'


P = {}

# cover: Lurk and Bonk in the pumpkin patch
P["cover"] = svg("#cfeaff", garden() + vine(470, 6) + pumpkin(400, 460, .7) + pumpkin(160, 560, .5)
    + mon("lurk", 200, 430, .6, OUT, "happy") + mon("bonk", 420, 590, .5, DOWN, "happy") + birdie(500, 220, .3, "#ef4b3c", fly=True))

# p3 "Let's have a contest," says Bonk to Lurk. "Grandpa gave me pumpkin seeds ... who can grow the biggest pumpkin."
P["p3"] = svg("#cfeaff", yard("#cfeaff", 470) + mon("lurk", 200, 600, .72, DOWN, "happy") + mon("bonk", 430, 600, .55, ((-80, -100), (-130, -230)), "happy", held=packet(-130, -260, 1))
    + birdie(520, 120, .3, "#ef4b3c", fly=True))

# p4 "What will the winner get?" ... "The loser will make the winner a pumpkin pie." Lurk licks his monster lips. "Yum. Okay!"
P["p4"] = svg("#cfeaff", yard("#cfeaff", 470) + mon("lurk", 180, 600, .75, FRONT, "chew") + mon("bonk", 440, 600, .55, OUT, "happy")
    + think(230, 150, 230, 140, pie(230, 168, .9), (200, 260)))

# p5 Bonk and Lurk plant their pumpkin seeds. They water the seeds.
P["p5"] = svg("#cfeaff", garden() + mon("lurk", 160, 400, .55, ((-80, -100), (100, -170)), "happy", held=can(100, -170, 1, True))
    + mon("bonk", 380, 590, .5, FRONT, "happy") + part("twinkle", "".join(f'<circle cx="{sx}" cy="{sy}" r="5" fill="#f7f0d0" {O4}/>' for sx, sy in ((340, 540), (380, 560), (420, 540))))
    + packet(510, 560, .8, 20))

# p6 The seeds sprout and grow.
P["p6"] = svg("#f2e6c8", f'<rect width="600" height="600" fill="#f2e6c8"/>' + "".join(f'<rect x="20" y="{yy}" width="560" height="80" fill="#c9905a" {O4}/>' for yy in (110, 300, 490))
    + sprout(300, 120, 1) + sprout(300, 310, 2) + sprout(300, 500, 3))

# p7 In the fall, there are pumpkins!
P["p7"] = svg("#cfeaff", garden() + vine(460, 6) + vine(540, 6, 2) + pumpkin(420, 450, .6) + pumpkin(200, 540, .55)
    + mon("lurk", 120, 400, .5, UP, "happy") + mon("bonk", 470, 600, .45, UP, "happy") + birdie(520, 200, .3, "#ef4b3c", fly=True))

# p8 Lurk sits with his pumpkin. He sings songs and tells stories ... covers it with a blanket at night.
P["p8"] = svg("#f2b08a", garden("#e8a8c8", False) + sun(500, 100, 40) + vine(470, 6) + mon("lurk", 200, 470, .6, OUT, "chew") + pumpkin(400, 470, .7) + blanket(400, 480, 200)
    + notes([(250, 160, 1), (330, 120, .8)]))

# p9 "That is silly," says Bonk. "My pumpkin doesn't think so," says Lurk.
P["p9"] = svg("#e8a8c8", garden("#e8a8c8", False) + vine(470, 6) + mon("lurk", 380, 420, .55, DOWN, "happy") + blanket(420, 470, 200)
    + mon("bonk", 170, 600, .55, OUT, "upset") + pumpkin(500, 570, .5))

# p10 Soon, it is harvest time. Uzzle brings a scale to the pumpkin patch. They weigh the pumpkins.
P["p10"] = svg("#cfeaff", yard("#cfeaff", 470) + scale(430, 590, 1.2, pumpkin(0, -60, .6)) + mon("lurk", 180, 600, .72, OUT, "happy") + mon("uzzle", 560, 600, .38, DOWN, "happy"))

# p11 "They are the same weight!" says Lurk. "Now what do we do?"
P["p11"] = svg("#cfeaff", yard("#cfeaff", 470) + scale(440, 590, 1.2, pumpkin(0, -60, .6)) + mon("lurk", 220, 600, .75, UP, "surprised") + mon("bonk", 120, 600, .5, DOWN, "surprised"))

# p12 Bonk thinks. "We'll cut up both pumpkins for two pies." ... "Cut up my pumpkin?" ... "How else would you make a pumpkin pie?"
P["p12"] = svg("#cfeaff", yard("#cfeaff", 470) + pumpkin(200, 590, .6) + pumpkin(420, 590, .6) + mon("bonk", 110, 580, .5, OUT, "happy")
    + mon("lurk", 480, 580, .65, FRONT, "upset") + think(240, 150, 220, 130, pie(190, 178, .55) + pie(290, 178, .55), (140, 290)))

# p13 Bonk cuts up his pumpkin. Lurk rides his bike to the grocery store.
P["p13"] = svg("#f2e6c8", f'<rect width="600" height="600" fill="#f2e6c8"/>' + f'<rect x="350" y="70" width="220" height="200" fill="#cfeaff" {O}/>'
    + f'<rect x="350" y="220" width="220" height="50" fill="#8bd46a"/>' + bike(460, 256, .3, "#3fbf7f") + mon("lurk", 460, 226, .22, OUT, "happy")
    + f'<path d="M460 70 V270 M350 170 H570" stroke="{K}" stroke-width="5"/>'
    + cut_below(mon("bonk", 220, 560, .7, ((-110, -170), (120, -150)), "happy"), 452, "pk13") + table_top(470, "#e8d0a8") + pumpkin(220, 530, .75) + knife(330, 500, .6, -40))

# p14 Bonk measures, stirs, and bakes.
P["p14"] = svg("#ffe3c4", kitchen_bg("#ffe3c4", 440) + cut_below(mon("bonk", 300, 560, .62, ((-80, -150), (60, -170)), "happy"), 444, "pk14") + table_top(480, "#e8d0a8")
    + mixbowl(320, 540, 1, "#7cc7ff") + cup(480, 540, 1) + pie(140, 535, .8))

# p15 Lurk measures, stirs, and bakes.
P["p15"] = svg("#ffe3c4", kitchen_bg("#ffe3c4", 440) + cut_below(mon("lurk", 300, 580, .75, ((-80, -150), (60, -170)), "happy"), 444, "pk15") + table_top(480, "#e8d0a8")
    + mixbowl(320, 540, 1, "#d9a8e8") + cup(480, 540, 1, "#ffd23f") + grocery(120, 545, .8))

# p16 "Here is your pie," Bonk says. "Here is yours," says Lurk. "Yum!" they both say.
P["p16"] = svg("#cfeaff", yard("#cfeaff", 470) + mon("lurk", 170, 600, .7, ((-80, -100), (120, -200)), "happy", held=pie(120, -200, .6, True))
    + mon("bonk", 430, 600, .55, ((-120, -200), (80, -100)), "happy", held=pie(-120, -200, .8, True)) + pumpkin(300, 590, .5) + heart(300, 200, .6))

save("the-monster-pumpkins", P)

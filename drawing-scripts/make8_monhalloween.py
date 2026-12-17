"""Monster Halloween — new pictures for Picture books 8th.
The same monster friends as "Bonk's Loose Tooth" (mon8 from make8_loosetooth.py): pink Bonk, teal Uzzle,
green Lurk and lilac Jupe.  Costumes are drawn over them in body coordinates (feet 0,0; head centre 0,-280,
radius about 72; hands at (+-80, -100)): Jupe the pirate (eye patch, black hat, hook), Uzzle the clown
(rainbow wig, red nose, horn), Lurk the cowboy (hat, boots, stick horse), and Bonk as a ghost, a mummy and
finally a giant pumpkin.  Moving parts: eyes blink, tails wag, jack-o'-lanterns flicker (twinkle),
bump stars and the sneeze drift, the bunting tilts."""
from b8lib import *

_s = borrow8("make6_snag.py", ["MON"]); MON = _s["MON"]
mon8 = borrow8("make8_loosetooth.py", ["mon8"], MON=MON)["mon8"]
_h = borrow8("make5_hair.py", ["scissors", "paintpot", "brush"])
scissors, paintpot, brush = _h["scissors"], _h["paintpot"], _h["brush"]

UP_R = ((-80, -100), (80, -300))

# ---------------- costume pieces (body coordinates) ----------------
def eyepatch():
    return f'<path d="M-70 -320 L60 -268" stroke="{K}" stroke-width="5"/><ellipse cx="-26" cy="-298" rx="22" ry="18" fill="{K}"/>'

def piratehat():
    return (f'<path d="M-110 -330 Q-60 -420 0 -410 Q60 -420 110 -330 Q0 -360 -110 -330 Z" fill="#2b2b2b" {O}/>'
            f'<path d="M-14 -392 l14 -12 l14 12 l-14 12 Z" fill="#fff" stroke="{K}" stroke-width="3"/>')

def hook(hx, hy):
    return (f'<rect x="{hx - 16}" y="{hy - 10}" width="32" height="22" rx="4" fill="#3d4651" {O4}/>'
            f'<path d="M{hx} {hy + 12} V{hy + 40} Q{hx} {hy + 70} {hx + 26} {hy + 66} Q{hx + 40} {hy + 60} {hx + 34} {hy + 44}" fill="none" stroke="{K}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M{hx} {hy + 12} V{hy + 40} Q{hx} {hy + 70} {hx + 26} {hy + 66} Q{hx + 40} {hy + 60} {hx + 34} {hy + 44}" fill="none" stroke="#c9d1d9" stroke-width="6" stroke-linecap="round"/>')

def rainbowwig():
    cols = ("#ef3b2c", "#ff8a1f", "#ffd23f", "#3fbf7f", "#2f9be1", "#7c4dff")
    puffs = [(-80, -300), (-70, -350), (-30, -380), (20, -385), (64, -356), (82, -306)]
    return "".join(f'<circle cx="{x}" cy="{y}" r="30" fill="{c}" {O4}/>' for (x, y), c in zip(puffs, cols))

def rednose():
    return f'<circle cx="0" cy="-272" r="16" fill="#ef3b2c" {O4}/><circle cx="-5" cy="-277" r="4" fill="#fff"/>'

def clownhorn(hx, hy):
    return (f'<circle cx="{hx - 6}" cy="{hy}" r="20" fill="#ef3b2c" {O4}/><path d="M{hx + 10} {hy - 6} L{hx + 60} {hy - 30} V{hy + 30} L{hx + 10} {hy + 6} Z" fill="#ffd23f" {O4}/>'
            + part("drift", text(hx + 90, hy - 40, "Honk!", 28, "#ef3b2c")))

def cowboyhat():
    return (f'<path d="M-130 -336 Q0 -300 130 -336 Q120 -312 0 -300 Q-120 -312 -130 -336 Z" fill="#a0683a" {O}/>'
            f'<path d="M-62 -330 Q-70 -410 -30 -404 Q0 -392 30 -404 Q70 -410 62 -330 Z" fill="#a0683a" {O}/><path d="M-62 -344 H62" stroke="#ef4b3c" stroke-width="10"/>')

def boots():
    return "".join(f'<path d="M{x - 24} -70 H{x + 24} V-14 Q{x + 56} -14 {x + 60} 6 H{x - 30} Z" fill="#7a4a22" {O4}/>' for x in (-44, 36))

def stickhorse(hx, hy):
    head = (f'<path d="M{hx - 40} {hy - 120} Q{hx - 30} {hy - 170} {hx + 10} {hy - 160} L{hx + 20} {hy - 110} Q{hx - 10} {hy - 100} {hx - 40} {hy - 120} Z" fill="#c98a4b" {O4}/>'
            f'<path d="M{hx + 6} {hy - 166} Q{hx + 30} {hy - 150} {hx + 26} {hy - 110}" fill="none" stroke="#5a3a24" stroke-width="10"/><circle cx="{hx - 10}" cy="{hy - 140}" r="5" fill="{K}"/>')
    return f'<path d="M{hx} {hy - 110} L{hx + 110} {hy + 100}" stroke="{K}" stroke-width="14" stroke-linecap="round"/><path d="M{hx} {hy - 110} L{hx + 110} {hy + 100}" stroke="#e0b070" stroke-width="7" stroke-linecap="round"/>' + head

def pirate(x, y, s=.5, expr="happy"):
    return mon8("jupe", x, y, s, expr, held=eyepatch() + piratehat() + hook(80, -100))

def clown(x, y, s=.5, expr="happy"):
    return mon8("uzzle", x, y, s, expr, held=rainbowwig() + rednose() + clownhorn(80, -100))

def cowboy(x, y, s=.5, expr="happy"):
    return mon8("lurk", x, y, s, expr, held=cowboyhat() + boots() + stickhorse(-80, -100))

def ghost(x, y, s=.5):
    """Bonk under a white sheet (his antennae make two bumps on top)"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-120 0 Q-130 -200 -100 -300 Q-90 -380 -50 -390 L-40 -430 L-20 -386 Q0 -390 20 -386 L40 -430 L50 -390 Q90 -380 100 -300 Q130 -200 120 0'
            f' Q90 -20 60 0 Q30 -20 0 0 Q-30 -20 -60 0 Q-90 -20 -120 0 Z" fill="#fff" {O}/>'
            f'<ellipse cx="-28" cy="-290" rx="14" ry="18" fill="{K}"/><ellipse cx="28" cy="-290" rx="14" ry="18" fill="{K}"/></g>')

def strips(n=5, y0=-330, dy=60):
    return "".join(f'<path d="M-90 {y0 + k * dy} Q0 {y0 + k * dy + 16} 90 {y0 + k * dy - 10}" fill="none" stroke="{K}" stroke-width="30"/><path d="M-90 {y0 + k * dy} Q0 {y0 + k * dy + 16} 90 {y0 + k * dy - 10}" fill="none" stroke="#fff" stroke-width="22"/>' for k in range(n))

def floorstrips(x, y):
    return "".join(f'<path d="M{x + dx} {y + dy} q40 -14 80 4" fill="none" stroke="{K}" stroke-width="20" stroke-linecap="round"/><path d="M{x + dx} {y + dy} q40 -14 80 4" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round"/>' for dx, dy in ((-160, 0), (-60, 20), (40, -6), (120, 18)))

def pumpkinsuit(painted=True):
    """the orange paper pumpkin around Bonk's body, with a painted face and a green paper stem collar"""
    ribs = "".join(f'<path d="M{x} -230 Q{x * 1.3:.0f} -110 {x} 0" fill="none" stroke="#d96a12" stroke-width="5"/>' for x in (-60, 0, 60))
    face = f'<path d="M-70 -150 l20 -28 l20 28 Z M30 -150 l20 -28 l20 28 Z M-70 -90 Q0 -40 70 -90 L50 -80 L30 -96 L10 -78 L-10 -96 L-30 -78 L-50 -96 Z" fill="{K}"/>' if painted else ""
    return (f'<ellipse cx="0" cy="-112" rx="150" ry="124" fill="#ff8a1f" {O}/>' + ribs + face
            + f'<path d="M-60 -226 Q0 -256 60 -226 L40 -206 Q0 -220 -40 -206 Z" fill="#3fbf7f" {O4}/>')

# ---------------- rooms ----------------
def room(wall="#efe3ff", floor="#b98a5a"):
    return (f'<rect width="600" height="600" fill="{wall}"/>' + part("tilt", "".join(f'<path d="M{x} 20 l30 50 l30 -50" fill="{c}" {O4}/>' for x, c in zip(range(20, 600, 70), ("#ff8a1f", "#2b2b2b") * 5)), "50% 0%")
            + f'<path d="M0 20 H600" stroke="{K}" stroke-width="4"/><rect y="470" width="600" height="130" fill="{floor}"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>')

def night():
    return (f'<rect width="600" height="600" fill="#2b2457"/>' + stars([(60, 60, 1), (200, 120, .7), (330, 60, .8), (560, 200, .6)]) + moon(480, 90, 40)
            + f'<path d="M-10 460 Q300 440 610 460 V610 H-10 Z" fill="#3d4a3a" {O}/>')

def closet_(x=330):
    hang = f'<path d="M{x + 10} 120 H{x + 210}" stroke="{K}" stroke-width="6"/>' + "".join(f'<path d="M{cx} 120 l-40 50 V300 H{cx + 40} V170 Z" fill="{c}" {O4}/>' for cx, c in ((x + 60, "#2f9be1"), (x + 140, "#ffd23f")))
    return f'<rect x="{x}" y="80" width="230" height="390" fill="#7a4a22" {O}/>' + hang + f'<path d="M{x} 80 L{x - 70} 100 V470 L{x} 470 Z" fill="#c98a4b" {O}/>'

def toybox(x, y, w=200):
    return (f'<path d="M{x - w / 2} {y - 110} L{x - w / 2 - 20} {y - 190} H{x + w / 2 + 20} L{x + w / 2} {y - 110}" fill="#ffd23f" {O4}/>'
            f'<rect x="{x - w / 2}" y="{y - 120}" width="{w}" height="120" fill="#ef4b3c" {O}/>' + text(x, y - 46, "TOYS", 34, "#fff")
            + f'<circle cx="{x - 40}" cy="{y - 130}" r="22" fill="#2f9be1" {O4}/><rect x="{x + 10}" y="{y - 150}" width="40" height="30" fill="#3fbf7f" {O4}/>')

def attic():
    return (f'<rect width="600" height="600" fill="#5a3a24"/><path d="M0 470 L300 40 L600 470 Z" fill="#e8c99a" {O}/>'
            + "".join(f'<path d="M{300 - k * 50} {40 + k * 72} H{300 + k * 50}" stroke="#c9a77a" stroke-width="6"/>' for k in range(1, 6))
            + f'<circle cx="300" cy="170" r="40" fill="#cfeaff" {O4}/><path d="M300 130 V210 M260 170 H340" stroke="{K}" stroke-width="5"/>'
            + f'<rect y="470" width="600" height="130" fill="#8a5a33"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
            + f'<rect x="60" y="390" width="110" height="80" fill="#c98a4b" {O4}/><rect x="430" y="400" width="120" height="70" fill="#c98a4b" {O4}/><rect x="450" y="340" width="80" height="60" fill="#d9a066" {O4}/>')

def mirror(x, y, w=170, h=300, inner=""):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#a0683a" {O}/><rect x="{x + 14}" y="{y + 14}" width="{w - 28}" height="{h - 28}" rx="8" fill="#e6f6ff"/>'
            f'<clipPath id="mir"><rect x="{x + 14}" y="{y + 14}" width="{w - 28}" height="{h - 28}" rx="8"/></clipPath><g clip-path="url(#mir)">{inner}</g>'
            f'<path d="M{x + 30} {y + 60} l40 -30 M{x + 30} {y + 90} l60 -44" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".8"/>')

def door(x=430):
    return f'<rect x="{x}" y="200" width="140" height="270" fill="#a0683a" {O}/><circle cx="{x + 116}" cy="340" r="10" fill="#ffd23f" {O4}/>'

P = {}
# cover: the four friends in their costumes under the moon
P["cover"] = svg("#2b2457", night() + pirate(90, 580, .42) + clown(225, 580, .42) + cowboy(360, 580, .42) + mon8("bonk", 500, 580, .44, held=pumpkinsuit()))

# p3 "It is Halloween," says Bonk. "We need costumes," says Uzzle
P["p3"] = svg("#efe3ff", room() + door() + mon8("bonk", 170, 580, .55, "happy", hands=UP_R) + mon8("uzzle", 340, 580, .48, "look") + jackolantern(520, 560, .45))

# p4 Bonk looks in his closet: an eye patch, a black hat and a hook. "Who wants to be a pirate?" "Me!" says Jupe
P["p4"] = svg("#efe3ff", room() + closet_() + mon8("bonk", 330, 580, .45, "look") + pirate(140, 580, .52, "proud") + soundword(150, 130, "Me!", 46))

# p5 Bonk looks in his toy box: a rainbow wig, a red nose and a horn — "Me!" says Uzzle
P["p5"] = svg("#e8f7ff", room("#e8f7ff", "#7cc7ff") + toybox(450, 560) + mon8("bonk", 290, 580, .45, "look") + clown(110, 580, .5, "proud"))

# p6 Bonk looks in the attic: a stick horse, a hat and boots — "Me!" says Lurk
P["p6"] = svg("#e8c99a", attic() + mon8("bonk", 430, 580, .45, "look") + cowboy(220, 580, .52, "proud"))

# p7 "Let's go trick-or-treating," says Lurk. "But Bonk needs a costume!" says Jupe
P["p7"] = svg("#efe3ff", room() + door(40) + cowboy(120, 580, .4) + pirate(250, 580, .4, "surprised") + clown(380, 580, .4) + mon8("bonk", 510, 580, .45, "upset"))

# p8 they cover Bonk with a white sheet: "You're a ghost!" — Bonk bumps into the wall
bump = part("drift", "".join(f'<path d="M{x} {y} l6 14 15 2 -11 10 3 15 -13 -8 -13 8 3 -15 -11 -10 15 -2 Z" fill="#ffd23f" {O4}/>' for x, y in ((470, 200), (510, 250), (440, 260))))
P["p8"] = svg("#efe3ff", room() + f'<rect x="530" y="20" width="70" height="450" fill="#d9c9f0" {O}/>' + ghost(440, 580, .55) + bump
    + mon8("uzzle", 110, 580, .4, "happy") + mon8("jupe", 230, 580, .4, "surprised"))

# p9 they wrap Bonk in strips: "Now you're a mummy!" — Bonk sneezes and all the strips fall off
P["p9"] = svg("#efe3ff", room() + floorstrips(330, 540) + mon8("bonk", 330, 580, .55, "surprised", held=strips(2, -150, 70)) + part("drift", text(330, 120, "Achoo!", 54, "#7c4dff"))
    + mon8("jupe", 110, 580, .4, "surprised") + mon8("lurk", 520, 580, .4, "surprised"))

# p10 Uzzle has a plan: orange paper, scissors and black paint
tbl = f'<rect x="250" y="400" width="320" height="24" fill="#a0683a" {O}/><rect x="270" y="424" width="20" height="160" fill="#8a5626" {O4}/><rect x="530" y="424" width="20" height="160" fill="#8a5626" {O4}/>'
props = f'<rect x="290" y="340" width="150" height="60" fill="#ff8a1f" {O4}/>' + scissors(480, 380, .9, -20) + paintpot(520, 400, "#2b2b2b")
P["p10"] = svg("#efe3ff", room() + tbl + props + mon8("uzzle", 140, 580, .5, "proud", hands=UP_R)
    + thought(150, 140, 150, 110, mon8("bonk", 150, 186, .18, held=pumpkinsuit(False)), (150, 340)))

# p11 they cut and paint the orange paper; "Close your eyes, Bonk"; they put the paper around him
P["p11"] = svg("#efe3ff", room() + mon8("bonk", 300, 580, .55, "sleepy", held=pumpkinsuit(False)) + mon8("uzzle", 110, 580, .42, "happy", held=brush(80, -100, -40, "#2b2b2b"))
    + mon8("lurk", 490, 580, .42, "happy", held=scissors(80, -100, .9, -30)))

# p12 Bonk looks in the mirror: "This is the perfect costume — I'm a giant pumpkin!"  "Let's go trick-or-treating!"
inner = f'<rect x="0" y="0" width="600" height="600" fill="#e6f6ff"/>' + mon8("bonk", 485, 440, .36, "proud", held=pumpkinsuit())
P["p12"] = svg("#efe3ff", room() + mirror(400, 140, 170, 320, inner) + mon8("bonk", 220, 580, .58, "proud", held=pumpkinsuit()) + jackolantern(520, 575, .3))

save("monster-halloween", P)

"""The Chase — new pictures for Picture books 8th.
A new dog drawn here (dog8): a scruffy white terrier with black patches and a red collar, side view, in five
poses (run, stand, sit-and-howl, crouch, swim).  The cat is b4lib's sidecat recoloured as a black-and-white
tuxedo cat (not the book's ginger cat), plus her own swimming head, her tail sticking out from under a car and
a crouch on a branch.  Places: a flower field, deep mud, a stone wall and a stream, a meadow, a car park, a
ditch and a tree.  Mud is drawn as brown splodges over both animals.
Moving parts: eyes blink, tails wag, legs swing (tilt/wag), water ripples bob, splash drops drift."""
import random
from b8lib import *

DOG, PATCH = "#fbfbf6", "#2b2b2b"
CAT, CATB, CATD = "#2f2f38", "#ffffff", "#1d1d24"

def dog8(x, y, s=.6, pose="run", expr="grr", flip=False, mud=False):
    """a scruffy terrier facing right, feet at x,y (about 220 tall at s=1)"""
    def leg(lx, ang, cls):
        return part(cls, f'<g transform="rotate({ang} {lx} -90)"><rect x="{lx - 13}" y="-96" width="26" height="92" rx="12" fill="{DOG}" {O}/></g>', "50% 0%")
    if pose == "run":
        legs = leg(-70, 40, "wag") + leg(-40, 20, "tilt") + leg(60, -40, "wag") + leg(84, -20, "tilt"); by = -110; hy = -170
    elif pose == "crouch":
        legs = leg(-60, 10, "wag") + leg(-30, 0, "tilt") + leg(70, -60, "wag") + leg(94, -60, "tilt"); by = -90; hy = -100
    else:
        legs = leg(-70, 0, "wag") + leg(-40, 0, "tilt") + leg(60, 0, "wag") + leg(84, 0, "tilt"); by = -110; hy = -170
    if pose == "sit":
        legs = (f'<ellipse cx="-50" cy="-30" rx="56" ry="34" fill="{DOG}" {O}/>' + leg(60, 0, "wag") + leg(84, 0, "tilt"))
        body = f'<path d="M-90 -40 Q-110 -150 -20 -190 Q60 -210 90 -120 Q100 -60 60 -40 Z" fill="{DOG}" {O}/><path d="M-40 -150 q30 -20 50 10 q-10 30 -40 20 Z" fill="{PATCH}"/>'
        hx, hy, rot = 70, -240, -40
    else:
        body = (f'<ellipse cx="0" cy="{by}" rx="110" ry="52" fill="{DOG}" {O}/><path d="M-60 {by - 30} q30 -20 60 6 q-14 34 -50 22 Z" fill="{PATCH}"/>'
                + "".join(f'<path d="M{dx} {by - 50} l6 -14 l6 14" fill="{DOG}" stroke="{K}" stroke-width="3"/>' for dx in (-60, -30, 0, 30)))
        hx, rot = 110, 0
    tail = part("wag", f'<path d="M-104 {by - 20 if pose != "sit" else -60} q-40 -50 -20 -90" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M-104 {by - 20 if pose != "sit" else -60} q-40 -50 -20 -90" fill="none" stroke="{DOG}" stroke-width="12" stroke-linecap="round"/>', "100% 100%")
    if expr == "howl":
        mouth = f'<ellipse cx="72" cy="12" rx="14" ry="18" fill="#e05050" {O4}/>'; eye = f'<path d="M14 -24 q10 -8 20 0" fill="none" stroke="{K}" stroke-width="5"/>'
    elif expr == "happy":
        mouth = f'<path d="M50 14 q20 18 40 2" fill="none" stroke="{K}" stroke-width="5"/><path d="M62 22 q6 20 16 2" fill="#ff7a90" {O4}/>'; eye = part("blink", f'<circle cx="26" cy="-18" r="8" fill="{K}"/>')
    else:
        mouth = f'<path d="M48 16 L94 12" stroke="{K}" stroke-width="5"/>' + "".join(f'<path d="M{tx} 16 l4 10 l4 -10" fill="#fff" stroke="{K}" stroke-width="2"/>' for tx in (58, 70, 82))
        eye = part("blink", f'<circle cx="26" cy="-18" r="8" fill="{K}"/>') + f'<path d="M12 -36 L40 -28" stroke="{K}" stroke-width="6"/>'
    head = (f'<g transform="translate({hx} {hy}) rotate({rot})"><path d="M-40 -20 Q-40 -60 10 -60 Q60 -60 70 -20 L106 -6 Q110 20 80 24 L20 30 Q-40 30 -40 -20 Z" fill="{DOG}" {O}/>'
            f'<circle cx="106" cy="-4" r="10" fill="{K}"/><path d="M-20 -50 Q-60 -40 -50 10 Q-30 -10 -10 -30 Z" fill="{PATCH}" {O4}/>'
            + "".join(f'<path d="M{bx} 24 l4 12 l4 -12" fill="{DOG}" stroke="{K}" stroke-width="3"/>' for bx in (30, 44))
            + eye + mouth + f'<path d="M-30 18 Q0 34 30 26" fill="none" stroke="#ef3b2c" stroke-width="12"/></g>')
    muddy = ""
    if mud:
        r = random.Random(5)
        muddy = "".join(f'<ellipse cx="{r.randint(-90, 120)}" cy="{r.randint(-200, -60)}" rx="{r.randint(12, 24)}" ry="{r.randint(8, 14)}" fill="#7a5230" opacity=".85"/>' for _ in range(9))
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{tail}{legs}{body}{head}{muddy}</g>'

def cat8(x, y, s=.6, pose="run", flip=False, mud=False, rot=0):
    g = sidecat(0, 0, 1, CAT, CATB, CATD, "#ef3b2c", pose, flip)
    muddy = ""
    if mud:
        r = random.Random(7)
        muddy = "".join(f'<ellipse cx="{r.randint(-80, 90)}" cy="{r.randint(-150, -60)}" rx="{r.randint(10, 20)}" ry="{r.randint(7, 12)}" fill="#7a5230" opacity=".9"/>' for _ in range(7))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{g}{muddy}</g>'

def swimhead(x, y, s=1, who="cat", flip=False):
    """an animal's head just above the water line y, ripples around it"""
    if who == "cat":
        h = (f'<path d="M-40 0 Q-46 -50 0 -54 Q46 -50 40 0 Z" fill="{CAT}" {O}/><path d="M-36 -36 l-6 -34 l26 18 M36 -36 l6 -34 l-26 18" fill="{CAT}" stroke="{K}" stroke-width="4"/>'
             f'<path d="M-20 -6 Q0 -40 20 -6 Z" fill="{CATB}"/><circle cx="-14" cy="-28" r="7" fill="#ffd23f" {O4}/><circle cx="14" cy="-28" r="7" fill="#ffd23f" {O4}/><circle cx="-14" cy="-28" r="3" fill="{K}"/><circle cx="14" cy="-28" r="3" fill="{K}"/>'
             f'<path d="M-4 -16 h8 l-4 5 Z" fill="#ff8fb1"/>')
    else:
        h = (f'<path d="M-44 0 Q-48 -60 4 -60 Q50 -60 56 -20 L84 -10 Q86 2 70 0 Z" fill="{DOG}" {O}/><circle cx="82" cy="-10" r="7" fill="{K}"/>'
             f'<path d="M-20 -54 Q-56 -44 -46 -6 Q-30 -20 -10 -34 Z" fill="{PATCH}" {O4}/>' + part("blink", f'<circle cx="18" cy="-34" r="6" fill="{K}"/>') + f'<path d="M6 -48 L30 -42" stroke="{K}" stroke-width="5"/>')
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">{h}</g>'
            + part("bob", f'<path d="M{x - 60 * s} {y + 4} q{15 * s} -10 {30 * s} 0 t{30 * s} 0 t{30 * s} 0 t{30 * s} 0" fill="none" stroke="#fff" stroke-width="5"/>'))

def flowers(seed=1, n=16, y0=440, y1=590):
    r = random.Random(seed)
    cols = ("#ff5fa2", "#ffd23f", "#ef3b2c", "#7c4dff", "#ff8a1f")
    return "".join(f'<path d="M{x} {y} v-30" stroke="#3fae49" stroke-width="4"/><circle cx="{x}" cy="{y - 34}" r="12" fill="{cols[i % 5]}" {O4}/><circle cx="{x}" cy="{y - 34}" r="4" fill="#fff36b"/>'
                   for i, (x, y) in enumerate((r.randint(10, 590), r.randint(y0, y1)) for _ in range(n)))

def meadow(sky="#cfeeff", tall=False):
    grass = "".join(f'<path d="M{x} 600 q{-10 if x % 2 else 10} -90 {(-20 if x % 2 else 20)} -{150 if tall else 60}" fill="none" stroke="#4fae46" stroke-width="7"/>' for x in range(0, 600, 18)) if tall else ""
    return (f'<rect width="600" height="600" fill="{sky}"/>' + sun(520, 80, 34) + cloud(130, 80, .7)
            + f'<path d="M-10 380 Q300 350 610 380 V610 H-10 Z" fill="#8bd46a" {O}/>' + grass)

def splash(x, y):
    return part("drift", "".join(f'<path d="M{x + dx} {y} q{dx * .3:.0f} -40 {dx * .6:.0f} -60" fill="none" stroke="#9fd8ff" stroke-width="8" stroke-linecap="round"/>' for dx in (-50, -20, 20, 50))
                + "".join(f'<circle cx="{x + dx}" cy="{y - dy}" r="7" fill="#9fd8ff" {O4}/>' for dx, dy in ((-70, 70), (60, 80), (10, 100))))

def stream(y0=420):
    return (f'<rect y="{y0}" width="600" height="{600 - y0}" fill="#3fa6e0"/><path d="M0 {y0} H600" stroke="{K}" stroke-width="5"/>'
            + part("bob", "".join(f'<path d="M{x} {y} q20 -10 40 0" fill="none" stroke="#fff" stroke-width="5"/>' for x, y in ((40, y0 + 60), (250, y0 + 120), (480, y0 + 80)))))

def stonewall(x0, x1, top, bottom):
    stones = "".join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="16" fill="#a8a29a" {O4}/>' for y in range(top + 16, bottom, 30) for x in range(x0 + 20 + (y // 30 % 2) * 20, x1, 50))
    return f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{bottom - top}" fill="#8f8a82" {O}/>' + stones

def parkedcar(x, y, c="#ef3b2c"):
    return (f'<path d="M{x - 170} {y - 50} V{y - 110} Q{x - 160} {y - 130} {x - 110} {y - 134} L{x - 70} {y - 190} H{x + 70} L{x + 120} {y - 134} Q{x + 170} {y - 130} {x + 170} {y - 90} V{y - 50} Z" fill="{c}" {O}/>'
            + f'<path d="M{x - 60} {y - 176} H{x - 6} V{y - 134} H{x - 96} Z M{x + 6} {y - 176} H{x + 62} L{x + 96} {y - 134} H{x + 6} Z" fill="#cfeaff" {O4}/>')

def wheel_(x, y, r=40):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#3d4651" {O}/><circle cx="{x}" cy="{y}" r="{r * .4:.0f}" fill="#b8c0ca" {O4}/>'

P = {}
# cover: the dog chases the cat through the flowers
P["cover"] = svg("#cfeeff", meadow() + flowers(1, 22) + dog8(170, 560, .62, "run", "grr") + cat8(440, 540, .6, "run"))

# p3 a dog and a cat got into a spat: what do you think the cat thought of that?
P["p3"] = svg("#cfeeff", meadow() + flowers(2, 10) + dog8(150, 560, .72, "stand", "grr") + cat8(480, 560, .66, "walk", flip=True) + soundword(450, 160, "Hiss!", 44)
    + bubble(170, 150, "Grrr!", 40))

# p4 the dog chases the cat through a field of flowers; they run and run for hours and hours
P["p4"] = svg("#ffe9c9", meadow("#ffe9c9") + flowers(3, 30) + dog8(180, 560, .55, "run", "happy") + cat8(450, 500, .55, "run", rot=-8))

# p5 the dog chases the cat through deep, deep mud: his hair and her fur are covered with crud
mud = f'<path d="M-10 430 Q300 400 610 430 V610 H-10 Z" fill="#8a5a33" {O}/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="9" fill="#6b4426"/>' for x, y in ((100, 520), (330, 470), (480, 560), (240, 580)))
P["p5"] = svg("#cfeeff", meadow() + mud + dog8(170, 570, .58, "run", "grr", mud=True) + cat8(440, 560, .55, "run", mud=True)
    + part("drift", "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#7a5230" {O4}/>' for x, y in ((90, 440), (270, 450), (360, 430)))))

# p6 the cat leaps over a wall with a dash, over comes the dog in a flash, and into the water goes the cat — splash!
bank = f'<rect width="600" height="600" fill="#cfeeff"/>' + cloud(470, 70, .7) + f'<path d="M-10 300 H610 V440 H-10 Z" fill="#8bd46a" {O}/>' + stream(440)
P["p6"] = svg("#cfeeff", bank + stonewall(30, 210, 270, 440) + f'<g transform="rotate(-18 190 250)">{dog8(190, 250, .42, "run", "grr")}</g>'
    + swimhead(430, 500, .9, "cat") + splash(430, 480))

# p7 the cat swims quickly from shore to shore; the dog swims behind, to chase her some more
far = f'<rect width="600" height="600" fill="#cfeeff"/>' + cloud(120, 80, .7) + f'<path d="M-10 260 H610 V330 H-10 Z" fill="#8bd46a" {O}/>' + stream(330)
P["p7"] = svg("#cfeeff", far + swimhead(430, 430, 1.0, "cat") + swimhead(170, 470, 1.1, "dog"))

# p8 the cat crawls out and shakes off the water; the dog keeps swimming as fast as an otter
drops = part("drift", "".join(f'<path d="M{x} {y} q-6 14 0 18 q6 -4 0 -18 Z" fill="#9fd8ff" stroke="{K}" stroke-width="2"/>' for x, y in ((380, 300), (520, 290), (450, 260), (560, 360), (350, 360))))
shore = f'<rect width="600" height="600" fill="#cfeeff"/>' + cloud(120, 80, .7) + stream(420) + f'<path d="M300 610 V430 Q300 380 360 380 H610 V610 Z" fill="#8bd46a" {O}/>'
P["p8"] = svg("#cfeeff", shore + cat8(460, 440, .6, "walk", flip=True) + drops + swimhead(150, 500, 1.1, "dog"))

# p9 the cat runs through the tall grass of a meadow; the dog that chases her is one angry fellow
P["p9"] = svg("#cfeeff", meadow("#cfeeff") + flowers(6, 8) + dog8(170, 560, .6, "run", "grr") + cat8(450, 540, .55, "run")
    + "".join(f'<path d="M{x} 600 q{8 if x % 3 else -8} -80 {16 if x % 3 else -16} -150" fill="none" stroke="#3f9a3a" stroke-width="8"/>' for x in range(5, 600, 22)))

# p10 she hides under a car with her tail sticking out; the dog finds her there, after looking about
lot = f'<rect width="600" height="600" fill="#cfeeff"/>' + cloud(450, 70, .7) + f'<rect y="380" width="600" height="220" fill="#9aa3ad"/><path d="M0 380 H600" stroke="{K}" stroke-width="5"/>'
lot += "".join(f'<path d="M{x} 600 L{x + 40} 380" stroke="#fff" stroke-width="6"/>' for x in (40, 560))
cattail = part("wag", f'<path d="M420 570 q50 -10 60 -60" fill="none" stroke="{K}" stroke-width="20" stroke-linecap="round"/><path d="M420 570 q50 -10 60 -60" fill="none" stroke="{CAT}" stroke-width="12" stroke-linecap="round"/>', "0% 100%")
eyes = part("blink", f'<circle cx="270" cy="560" r="8" fill="#ffd23f" {O4}/><circle cx="296" cy="560" r="8" fill="#ffd23f" {O4}/>')
P["p10"] = svg("#cfeeff", lot + f'<rect x="150" y="540" width="300" height="40" fill="#2b2b2b"/>' + eyes + parkedcar(300, 560, "#ef3b2c") + wheel_(180, 560) + wheel_(420, 560)
    + cattail + dog8(110, 600, .5, "crouch", "grr"))

# p11 from under the car the cat runs like a shot, into a ditch; the dog follows after — the ditch stops him not
ditch = (f'<rect width="600" height="600" fill="#cfeeff"/>' + sun(520, 70, 30)
         + f'<path d="M-10 300 L200 300 Q300 520 400 300 L610 300 V610 H-10 Z" fill="#b8a888" {O}/><path d="M220 330 Q300 500 380 330" fill="none" stroke="#9a8a6a" stroke-width="5"/>')
P["p11"] = svg("#cfeeff", ditch + f'<g transform="rotate(30 210 340)">{dog8(210, 340, .45, "run", "grr")}</g>' + cat8(470, 300, .5, "run", rot=-24))

# p12 the chase came to a stop: the cat climbed a tree straight to the top; the dog sat beneath her and howled
branch = f'<path d="M300 600 V160" stroke="{K}" stroke-width="66"/><path d="M300 600 V160" stroke="#8a5626" stroke-width="54"/><path d="M300 210 L470 160" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M300 210 L470 160" stroke="#8a5626" stroke-width="24" stroke-linecap="round"/>'
leaves = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4fae46" {O}/>' for x, y, r in ((300, 130, 100), (190, 180, 76), (440, 140, 86)))
P["p12"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/><path d="M-10 500 H610 V610 H-10 Z" fill="#8bd46a" {O}/>' + leaves + branch
    + cat8(420, 175, .42, "crouch", flip=True) + dog8(170, 590, .66, "sit", "howl") + part("drift", text(120, 330, "Owooo!", 40, "#7c4dff")))

save("the-chase", P)

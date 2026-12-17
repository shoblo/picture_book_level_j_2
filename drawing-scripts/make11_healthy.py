"""Bonk, the Healthy Monster — new pictures for Picture books 11th part 1 (our own drawings, not the book's).
Bonk, Lurk and Uzzle are the monster friends of the earlier sites (b10lib.mon); Snag runs the candy store; the
dentist is a new blue monster (biped "monster" with our own colours).
New: a candy store front and shelves, cotton candy, chocolate eggs, rainbow taffy, a root beer float, a bubble-gum
bubble, a "#1" balloon, Bonk's round tummy (bigtummy), a picnic blanket with apples, cheese and brown bread,
a candy bag, a jump rope, a number-one rosette.
Borrowed, unchanged: piggybank from make5_dollars.py, candybowl from make6_carlos.py, candy from make7_taste.py,
office and chair_ from make8_dentist.py, bike from vehicles.py, park from make9b_wheels.py, ridebike from make11_barber.py.
From the shared library: mon, mhelmet, apron, shop, biped, horns, apple, stars, lines, sun.
Moving parts: eyes blink, wheels spin, the balloon bobs, stars twinkle, the piggy bank's tail wags, clouds drift.
The sun never moves."""
from b11lib import *

piggybank = borrow11("make5_dollars.py", ["piggybank"])["piggybank"]
candybowl = borrow11("make6_carlos.py", ["candybowl"])["candybowl"]
candy = borrow11("make7_taste.py", ["candy"])["candy"]
_D = borrow11("make8_dentist.py", ["office", "chair_"])
office, dchair = _D["office"], _D["chair_"]
bike = borrow11("vehicles.py", ["bike", "head"], kid=KD.kid)["bike"]
park = borrow11("make9b_wheels.py", ["park"])["park"]
ridebike = borrow11("make11_barber.py", ["ridebike"], bike=bike)["ridebike"]
PINK, PINK2 = "#ff7a8a", "#ffd0d6"


def bigtummy(k=1.0):
    """a round, too-full tummy over a monster's body (body coordinates); k = how round"""
    return (f'<ellipse cx="0" cy="-130" rx="{92 * k:.0f}" ry="{84 * k:.0f}" fill="{PINK}" {O}/>'
            f'<ellipse cx="0" cy="-122" rx="{62 * k:.0f}" ry="{58 * k:.0f}" fill="{PINK2}"/>')


def dentist(x, y, s=.7, hands=DOWN, expr="happy", held=""):
    return biped(x, y, s, "monster", hands, expr, hat=horns("#ffffff", "pointy"), over=coat(), held=held, colors=("#6fa8ff", "#dbe9ff", "#3f6fd0"))


def owner(x, y, s=.72, hands=DOWN, expr="happy", held=""):
    return mon("snag", x, y, s, hands, expr, over=apron("#ffffff"), held=held, flip=True)


def cottoncandy(x, y, s=1):
    fluff = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffb3d9" {O4}/>' for cx, cy, r in ((0, -60, 34), (-26, -44, 26), (26, -44, 26), (0, -30, 26)))
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -20 V40" stroke="#e8d8b8" stroke-width="8"/>{fluff}</g>'


def choceggs(x, y, s=1):
    return "".join(f'<ellipse cx="{x + dx * s}" cy="{y}" rx="{20 * s}" ry="{26 * s}" fill="#7a4a22" {O4}/><path d="M{x + dx * s - 14 * s} {y} h{28 * s}" stroke="{c}" stroke-width="5"/>'
                   for dx, c in ((-50, "#ffd23f"), (0, "#ff5fa2"), (50, "#3fbf7f")))


def taffy(x, y, s=1, rot=0):
    cols = ("#ef4b3c", "#ff8a1f", "#ffd23f", "#3fbf7f", "#2f9be1", "#7c4dff")
    band = "".join(f'<rect x="{-60 + i * 20}" y="-14" width="20" height="28" fill="{c}"/>' for i, c in enumerate(cols))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-62" y="-16" width="124" height="32" rx="10" fill="#fff" {O}/>{band}<rect x="-62" y="-16" width="124" height="32" rx="10" fill="none" {O}/></g>'


def float_(x, y, s=1):
    """a root beer float with a straw and a cherry"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M30 -130 L10 -60" stroke="#ef4b3c" stroke-width="8"/><path d="M-36 -70 H36 L28 0 H-28 Z" fill="#8a4a1e" {O}/>'
            f'<path d="M-40 -72 Q-30 -100 0 -96 Q30 -100 40 -72 Z" fill="#fff8ee" {O}/><circle cx="0" cy="-104" r="10" fill="#e01b3c" {O4}/></g>')


def gumbubble(r=34):
    """a pink bubble-gum bubble in front of a monster's mouth (head coordinates)"""
    return f'<circle cx="0" cy="34" r="{r}" fill="#ff8fd0" {O}/><path d="M-14 22 q8 -10 18 -8" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'


def onetag(x, y, s=1, c="#2fc4d9"):
    """a round "#1" balloon on a string that hangs down to y + 150*s"""
    ball = (f'<ellipse cx="0" cy="0" rx="50" ry="60" fill="{c}" {O}/><text x="0" y="18" text-anchor="middle" {FONT} font-size="48" fill="{K}">#1</text>'
            f'<path d="M-6 60 h12 l-6 10 Z" fill="{c}" {O4}/>')
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 68 q-14 40 4 80" fill="none" stroke="{K}" stroke-width="3"/>'
            + part("bob", ball) + '</g>')


def candystore_front():
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(90, 70, .5))
            + shop(130, 480, 380, 380, "#fff3d6", "#ff5fa2", "CANDY", candybowl(240, 400, .7) + candy(320, 320, .6, "#3fbf7f"))
            + sidewalk(480, 120))


def shelves(wall="#fff3d6"):
    jars = "".join(f'<g transform="translate({jx} {jy})"><rect x="-38" y="-70" width="76" height="70" rx="16" fill="#e8f6ff" fill-opacity=".85" {O}/>'
                   + "".join(f'<circle cx="{-18 + 18 * (k % 3)}" cy="{-18 - 18 * (k // 3)}" r="8" fill="{c}"/>' for k, c in enumerate(cs)) + '</g>'
                   for (jx, jy), cs in (((90, 160), ("#ef4b3c", "#ffd23f", "#3fbf7f", "#2f9be1", "#ff5fa2", "#7c4dff")),
                                        ((210, 160), ("#ff8a1f",) * 6), ((330, 160), ("#ff5fa2", "#fff", "#ff5fa2", "#fff", "#ff5fa2", "#fff")),
                                        ((450, 160), ("#7a4a22",) * 6), ((540, 160), ("#3fbf7f", "#ffd23f") * 3)))
    planks = "".join(f'<rect x="20" y="{py}" width="560" height="16" rx="4" fill="#c98a4b" {O4}/>' for py in (160, 300))
    return (f'<rect width="600" height="600" fill="{wall}"/>' + planks + jars
            + f'<rect y="480" width="600" height="120" fill="#e8d0b0"/><path d="M0 480 H600" stroke="{K}" stroke-width="6"/>')


def counter(x0=300, x1=600, y=430):
    return f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{600 - y}" fill="#ff8fb1" {O}/><rect x="{x0 - 10}" y="{y - 16}" width="{x1 - x0 + 20}" height="22" rx="6" fill="#fff3d6" {O}/>'


def candybag(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 L-60 -110 Q0 -124 60 -110 L50 0 Z" fill="#ffd23f" {O}/>'
            f'<path d="M-46 -112 l10 -24 l10 18 l10 -22 l10 20 l10 -22 l10 20 l10 -22 l10 26" fill="none" stroke="{K}" stroke-width="5"/>'
            + candy(0, -50, .6, "#ff5fa2") + '</g>')


def blanket(x, y, w=460):
    sq = "".join(f'<rect x="{x - w / 2 + i * w / 8:.0f}" y="{y - 40 + j * 40}" width="{w / 8:.0f}" height="40" fill="{"#ef4b3c" if (i + j) % 2 else "#ffffff"}"/>' for i in range(8) for j in range(2))
    return sq + f'<rect x="{x - w / 2}" y="{y - 40}" width="{w}" height="80" fill="none" {O}/>'


def cheese(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 L40 0 L40 -40 L-40 -14 Z" fill="#ffd84a" {O}/>'
            f'<circle cx="10" cy="-14" r="6" fill="#e8b830"/><circle cx="26" cy="-28" r="5" fill="#e8b830"/></g>')


def bread(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 V-40 Q-50 -70 0 -70 Q50 -70 50 -40 V0 Z" fill="#a0683a" {O}/><path d="M-30 -50 q30 -14 60 0" fill="none" stroke="#7a4a22" stroke-width="5"/></g>'


def jumprope(x, y, s=.7, top=False):
    """Bonk jumping rope: the rope runs from his hands (out at his sides) under his feet, or over his head (top=True)"""
    hl, hr = (x - 120 * s, y - 230 * s), (x + 120 * s, y - 230 * s)
    lowy = y - 470 * s if top else y + 30
    rope = f'<path d="M{hl[0]:.0f} {hl[1]:.0f} Q{x} {lowy * 2 - (hl[1] + hr[1]) / 2:.0f} {hr[0]:.0f} {hr[1]:.0f}" fill="none" stroke="#a0683a" stroke-width="7"/>'
    grips = "".join(f'<rect x="{hx - 8:.0f}" y="{hy - 22:.0f}" width="16" height="34" rx="6" fill="#ffd23f" {O4}/>' for hx, hy in (hl, hr))
    return rope + mon("bonk", x, y - 30, s, ((-120, -230), (120, -230)), "happy") + grips


def rosette(x, y, s=1, c="#ffd23f"):
    """a number-one prize rosette with two blue tails"""
    import math
    petals = "".join(f'<circle cx="{34 * math.cos(a * math.pi / 5):.1f}" cy="{34 * math.sin(a * math.pi / 5):.1f}" r="16" fill="{c}" {O4}/>' for a in range(10))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-18 20 L-34 90 L-16 78 L-4 96 L4 24 Z M18 20 L34 90 L16 78 L4 96 L-4 24 Z" fill="#2f9be1" {O4}/>'
            f'{petals}<circle r="32" fill="{c}" {O}/><text x="0" y="14" text-anchor="middle" {FONT} font-size="40" fill="{K}">1</text></g>')


def speed(x, y, n=3):
    """short dashes behind something that moves fast (drawn to the left of x,y)"""
    return "".join(f'<path d="M{x - k * 8} {y + k * 26} h-{60 - k * 10}" stroke="{K}" stroke-width="6" stroke-linecap="round" opacity=".55"/>' for k in range(n))


def hop(x, y):
    """little bounce marks under jumping feet"""
    return f'<path d="M{x - 70} {y} q20 -14 40 0 M{x + 30} {y} q20 -14 40 0" fill="none" stroke="{K}" stroke-width="5" opacity=".5"/>'


def outdoors(gy=460):
    return park(gy=gy, sun_at=(520, 80), path=False)


P = {}
# cover: Bonk jumps rope
P["cover"] = svg("#bfe9ff", outdoors() + jumprope(300, 570, .72) + hop(300, 590))

# p3 A candy store has just opened. Bonk runs inside with money from his piggy bank. "Wow!"
P["p3"] = svg("#bfe9ff", candystore_front() + mon("bonk", 130, 590, .66, ((-60, -160), (60, -160)), "surprised", held=piggybank(0, -150, .3)))

# p4 "There's cotton candy!" chocolate eggs and rainbow taffy. Bonk buys and eats the candy.
P["p4"] = svg("#fff3d6", shelves() + owner(460, 590, .8, ((-150, -230), (80, -100)), "happy") + counter(300, 600, 480) + choceggs(410, 450, 1) + taffy(530, 450, .7, -10)
              + mon("bonk", 170, 590, .72, ((-80, -100), (150, -230)), "happy", held=cottoncandy(150, -230, 1)))

# p5 Root beer; bubble gum and jelly beans. Bonk drinks the soda and blows big bubbles.
P["p5"] = svg("#fff3d6", shelves() + counter(260, 600) + float_(360, 410, 1) + candybowl(500, 410, .7)
              + mon("bonk", 160, 590, .74, ((-80, -100), (150, -200)), "happy", helmet=gumbubble(40)))

# p6 Day after day, Bonk eats junk food. His piggy bank gets lighter and lighter. But Bonk does not.
P["p6"] = svg("#e9f7e0", outdoors(470) + piggybank(470, 580, .55) + candy(420, 560, .5, "#3fbf7f") + candy(540, 540, .5, "#ffd23f")
              + mon("bonk", 220, 590, .78, ((-150, -230), (150, -230)), "chew", over=bigtummy(1.1), held=icecream(-150, -250, .6) + candy(150, -240, .8, "#ff5fa2")))

# p7 The candy store owner gives Bonk a balloon. "You are my number one customer."
P["p7"] = svg("#fff3d6", shelves() + owner(430, 590, .72, ((-150, -230), (80, -100)), "happy")
              + mon("bonk", 190, 590, .74, ((-80, -100), (150, -300)), "happy", over=bigtummy(1.1)) + onetag(301, 238, .9))

# p8 Later, Bonk visits the dentist. "Candy and soda are not healthy for you or your teeth."
P["p8"] = svg("#e8fbf6", office() + dchair(220, 590, 1.0) + mon("bonk", 210, 470, .58, ((80, -100), (110, -60)), "talk", over=bigtummy(1.05))
              + dentist(450, 590, .72, ((-150, -230), (80, -100)), "talk"))

# p9 Bonk can't ride as fast; jumping rope is hard work, too. Sometimes his tummy hurts.
P["p9"] = svg("#bfe9ff", outdoors() + bike(450, 560, .6, "#ef4b3c")
              + mon("bonk", 230, 590, .76, ((-40, -150), (40, -150)), "upset", over=bigtummy(1.15), helmet=mhelmet("#2f9be1"))
              + f'<path d="M150 330 q8 -16 16 0 q-8 10 -16 0 Z" fill="#7cc7ff" {O4}/><path d="M320 320 q8 -16 16 0 q-8 10 -16 0 Z" fill="#7cc7ff" {O4}/>')

# p10 "What should I do?" Bonk asks Lurk and Uzzle. "I know," says Lurk. "Me, too," says Uzzle.
P["p10"] = svg("#bfe9ff", outdoors() + mon("bonk", 130, 590, .66, OUT, "upset", over=bigtummy(1.1), helmet=mhelmet("#2f9be1"))
               + mon("lurk", 330, 590, .78, ((-80, -100), (100, -360)), "happy", flip=True) + mon("uzzle", 500, 590, .62, ((-100, -360), (80, -100)), "happy", flip=True)
               + bubble(130, 160, "?", 50, "left"))

# p11 Lurk, Uzzle, and Bonk go for a long walk. "You need exercise to be healthy."
P["p11"] = svg("#bfe9ff", park(gy=440, sun_at=(520, 80), path=True) + mon("lurk", 140, 590, .74, DOWN, "talk")
               + mon("bonk", 320, 590, .68, DOWN, "happy", over=bigtummy(1.05)) + mon("uzzle", 480, 590, .6, DOWN, "happy"))

# p12 A picnic of apples, cheese, and fresh brown bread. "But what about rainbow taffy and cotton candy?"
P["p12"] = svg("#bfe9ff", outdoors(420) + blanket(300, 520) + mon("lurk", 110, 500, .66, DOWN, "happy") + mon("uzzle", 500, 500, .58, ((-120, -180), (80, -100)), "talk", flip=True, held=cheese(-130, -180, .8))
               + mon("bonk", 300, 470, .56, ((-80, -100), (100, -240)), "look", over=bigtummy(1.0))
               + apple(230, 560, 22) + apple(270, 570, 22, "#ffd23f") + cheese(360, 570, .9) + bread(450, 570, .8)
               + think(330, 120, 200, 120, taffy(330, 120, .8, -10), (312, 236)))

# p13 "You can have a piece or two." "I can't have the whole bag?" "No, never have the whole bag."
P["p13"] = svg("#bfe9ff", outdoors(420) + mon("uzzle", 80, 590, .52, ((-80, -100), (150, -210)), "talk") + mon("bonk", 270, 590, .7, ((-80, -100), (130, -180)), "surprised", over=bigtummy(1.0), held=candybag(130, -170, .7))
               + mon("lurk", 480, 590, .76, ((-150, -260), (-80, -100)), "talk", flip=True))

# p14 Bonk's tummy begins to feel better. Soon, he can race his bike and jump rope again.
P["p14"] = svg("#bfe9ff", outdoors() + jumprope(200, 570, .66, top=True) + bike(450, 560, .62, "#ef4b3c"))

# p15 Now, Bonk is not the number one customer at the candy store. But he is number one at being healthy!
P["p15"] = svg("#bfe9ff", outdoors() + ridebike("bonk", 280, 570, .85, "#ef4b3c", "proud", "", mhelmet("#2f9be1"), .5) + speed(150, 440)
               + rosette(470, 200, 1.4) + stars([(110, 200, 1), (560, 340, .8)]))

save("bonk-the-healthy-monster", P)

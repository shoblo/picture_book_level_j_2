"""Bonk's New Bike — new pictures for Picture books 11th part 1 (our own drawings, not the book's).
Bonk, Jupe, Lurk and Uzzle are the monster friends of the earlier sites (b10lib.mon); Snag is a dog owner.
New: leashes that run from a hand to a dog's collar (leash), a wall phone with ring lines, a notepad, five
pennies, a dream bike in a thought cloud, a mud puddle, dollar bills changing hands.
Borrowed, unchanged: bike from vehicles.py, piggybank from make5_dollars.py, tv from make7_weather.py,
newspaper from make6_timeforbed.py, scooter from make_wheels.py, park from make9b_wheels.py,
ridebike from make11_barber.py.
From the shared library: mon, standdog, sniffer, runpup, fluffy, runcat, house, room, table, coin, bill,
think, puddle, stars, sun.
Moving parts: eyes blink, wheels spin, dogs' tails wag, ring lines and stars twinkle, clouds drift.
The sun never moves."""
from b11lib import *

bike = borrow11("vehicles.py", ["bike", "head"], kid=KD.kid)["bike"]
piggybank = borrow11("make5_dollars.py", ["piggybank"])["piggybank"]
tv = borrow11("make7_weather.py", ["tv"])["tv"]
newspaper = borrow11("make6_timeforbed.py", ["newspaper"])["newspaper"]
scooter = borrow11("make_wheels.py", ["scooter"])["scooter"]
park = borrow11("make9b_wheels.py", ["park"])["park"]
ridebike = borrow11("make11_barber.py", ["ridebike"], bike=bike)["ridebike"]


def leash(a, b, c="#ef4b3c"):
    """a leash from point a (a hand) to point b (a collar), sagging a little"""
    mx, my = (a[0] + b[0]) / 2, max(a[1], b[1]) + 40
    return f'<path d="M{a[0]:.0f} {a[1]:.0f} Q{mx:.0f} {my:.0f} {b[0]:.0f} {b[1]:.0f}" fill="none" stroke="{c}" stroke-width="5"/>'


def hand(x, y, s, side):
    """where a monster's hand is: x,y = its feet, s = its scale, side = (hx, hy) in body coordinates"""
    return (x + side[0] * s, y + side[1] * s)


# dogs and their collar points (absolute), so leashes can reach them
def bigdog(x, y, s=.8, flip=False):
    return sniffer(x, y, s, flip, "#c98a4b", "#7a4a22"), (x + (-108 if flip else 108) * s, y - 105 * s)


def plaindog(x, y, s=.6, flip=False):
    return standdog(x, y, s, flip), (x + (-105 if flip else 105) * s, y - 105 * s)


def littledog(x, y, s=.5, flip=False):
    return runpup(x, y, s, "#9a9a9a", "#2f9be1", flip), (x + (-85 if flip else 85) * s, y - 150 * s)


def fancydog(x, y, s=.5):
    return fluffy(x, y, s, bow="#ff5fa2"), (x, y - 122 * s)


def phone(x, y, s=1):
    """a wall phone with a curly cord and a handset"""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-40" y="-110" width="80" height="140" rx="16" fill="#ffd23f" {O}/>'
            + "".join(f'<circle cx="{-20 + 20 * (k % 3)}" cy="{-80 + 22 * (k // 3)}" r="6" fill="{K}"/>' for k in range(9)) + '</g>')


def handset(x, y, s=1, rot=-20):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-40 -14 Q0 -30 40 -14 L46 10 L24 10 L20 -2 Q0 -8 -20 -2 L-24 10 L-46 10 Z" fill="#ffd23f" {O}/></g>'


def notepad(x, y, s=1):
    lines_ = "".join(f'<path d="M-40 {-40 + 18 * k} h80" stroke="#7cc7ff" stroke-width="3"/>' for k in range(5))
    return f'<g transform="translate({x} {y}) rotate(-6) scale({s})"><rect x="-52" y="-64" width="104" height="128" rx="6" fill="#fff" {O}/>{lines_}</g>'


def pennies(x, y, n=5):
    return "".join(coin(x + i * 38, y + (i % 2) * 8, 16, "#d98b4a", "#f0b07a") for i in range(n))


def dreambike():
    return bike(0, 30, .6, "#ef3b2c")


def mud(x, y, rx=110):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="26" fill="#8a6a4a" {O}/><ellipse cx="{x - 20}" cy="{y - 6}" rx="{rx * .4:.0f}" ry="8" fill="#a8866a"/>'


def money(x, y, s=.4, rot=-10):
    return bill(x, y, 220 * s, rot)


def outdoors(gy=460, path=True):
    return park(gy=gy, sun_at=(520, 80), path=path)


def home():
    return room("#ffe9d0", "#d9a066", 470, (420, 80))


P = {}
# cover: Bonk dreams of the bike while he reads the newspaper
P["cover"] = svg("#ffe9d0", home() + mon("bonk", 200, 640, .75, ((60, -190), (150, -190)), "happy") + table(300, 600, 480, 110)
                 + newspaper(270, 520, .6) + piggybank(470, 490, .3) + think(330, 140, 280, 170, bike(330, 190, .7, "#ef3b2c"), (220, 262)))

# p3 Bonk has dreams about the bike: red, cool handlebars and spokes. He sees it on TV and in the newspaper.
P["p3"] = svg("#ffe9d0", home() + tv(440, 470, .9, bike(0, -100, .7, "#ef3b2c")) + mon("bonk", 170, 590, .72, ((-80, -100), (150, -230)), "happy")
              + newspaper(110, 535, .55))

# p4 He opens his monster bank. He has only five pennies. "I will start a dog walking business."
P["p4"] = svg("#ffe9d0", home() + table(300, 600, 500, 130) + piggybank(500, 470, .3) + pennies(300, 456)
              + mon("bonk", 200, 600, .62, ((40, -220), (120, -240)), "look") + think(400, 150, 170, 120, text(400, 176, "?", 80), (226, 300)))

# p5 He goes door to door. "Can we help walk dogs, too?" asks Jupe. "I'll do it by myself."
DOG5, C5 = plaindog(570, 600, .4, flip=True)
P["p5"] = svg("#bfe9ff", outdoors(470, False) + house(300, 470, 260, 200, "#ffd27a", "#ef6f6c", "#2f9be1")
              + mon("snag", 460, 590, .6, ((-150, -230), (80, -100)), "happy", flip=True) + DOG5 + leash(hand(460, 590, .6, (80, -100)), C5)
              + mon("bonk", 250, 590, .64, ((-80, -100), (150, -230)), "talk", held=notepad(150, -250, .6))
              + mon("jupe", 75, 590, .5, ((-80, -100), (150, -230)), "talk"))

# p6 Soon, Bonk's phone begins to ring. People knock on his door. They all want Bonk to walk their dogs!
P["p6"] = svg("#ffe9d0", home() + phone(480, 300, .9) + ringlines(480, 270, .9) + table(240, 600, 380, 130)
              + mon("bonk", 220, 600, .62, ((140, -300), (60, -200)), "happy", held=handset(140, -310, .9, -40)) + notepad(330, 450, .6))

# p7 On Saturday, Bonk picks up each dog: big dogs, little dogs, fancy dogs, plain dogs, barking and jumping.
D1, c1 = bigdog(130, 590, .6, flip=True)
D2, c2 = littledog(470, 600, .45)
D3, c3 = fancydog(520, 470, .42)
D4, c4 = plaindog(110, 470, .42, flip=True)
BH = ((-150, -200), (150, -200))
P["p7"] = svg("#bfe9ff", outdoors() + D4 + D3 + mon("bonk", 300, 560, .66, BH, "surprised")
              + "".join(leash(hand(300, 560, .66, BH[i]), c) for i, c in ((0, c4), (1, c3), (0, c1), (1, c2))) + D1 + D2)

# p8 One dog tangles up his leash. Another rolls in the mud. Another chases a cat!
D1, c1 = littledog(440, 470, .42)
D2, c2 = plaindog(200, 530, .5, flip=True)
P["p8"] = svg("#bfe9ff", outdoors() + mud(200, 560, 150) + runcat(520, 420, .36) + D1
              + f'<g transform="rotate(170 200 500)">{D2}</g>'
              + mon("bonk", 330, 590, .66, ((-150, -230), (150, -230)), "upset")
              + leash(hand(330, 590, .66, (150, -230)), c1) + leash(hand(330, 590, .66, (-150, -230)), (200, 540))
              + f'<path d="M290 470 c40 20 -40 40 0 60 c40 20 -40 40 0 50" fill="none" stroke="#ef4b3c" stroke-width="5"/>')

# p9 "This is not fun! It is not easy either!" Lurk, Uzzle, and Jupe ride their scooters past.
P["p9"] = svg("#bfe9ff", outdoors() + scooter(150, 500, .5, "#ff8a1f") + mon("lurk", 140, 486, .42, ((150, -210), (180, -230)), "happy")
              + scooter(330, 470, .45, "#2f9be1") + mon("uzzle", 322, 458, .36, ((150, -230), (180, -250)), "happy")
              + mon("bonk", 470, 590, .66, OUT, "upset") + bubble(450, 150, "Help!", 40, "right")
              + plaindog(300, 600, .42, flip=True)[0] + littledog(540, 600, .3)[0])

# p10 The dog owners pay the monsters. "I'm sorry ... I couldn't have done it without you."
P["p10"] = svg("#bfe9ff", outdoors(460, False) + mon("snag", 500, 590, .62, ((-150, -230), (80, -100)), "happy", held=money(-150, -240))
               + mon("bonk", 300, 590, .66, ((-150, -230), (150, -230)), "happy", held=money(150, -240))
               + mon("jupe", 110, 590, .58, ((-80, -100), (150, -230)), "happy", held=money(150, -240)) + plaindog(200, 600, .32)[0])

# p11 Jupe, Lurk, and Uzzle give their money to Bonk. "We want something other than money," says Lurk.
P["p11"] = svg("#bfe9ff", outdoors(460, False) + mon("bonk", 120, 590, .68, ((-80, -100), (150, -230)), "surprised")
               + mon("jupe", 280, 590, .58, ((-150, -230), (80, -100)), "happy", flip=True, held=money(-150, -240))
               + mon("lurk", 420, 590, .66, ((-150, -260), (80, -100)), "talk", flip=True, held=money(-150, -270))
               + mon("uzzle", 548, 590, .44, ((-150, -230), (80, -100)), "happy", flip=True))

# p12 "When you get your new bike, we want to take turns riding it!" "It's a deal!"
P["p12"] = svg("#bfe9ff", outdoors() + ridebike("bonk", 300, 580, .8, "#ef3b2c", "happy", "", mhelmet("#2f9be1"), .48)
               + mon("jupe", 90, 590, .56, UP, "happy") + mon("lurk", 500, 590, .64, UP, "happy", flip=True)
               + stars([(300, 160, 1), (150, 220, .8), (450, 220, .8)]))

save("bonks-new-bike", P)

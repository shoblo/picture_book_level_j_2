"""Bonk at the Barbershop — new pictures for Picture books 11th part 1 (our own drawings, not the book's).
Bonk, Jupe and Uzzle are the monster friends of the earlier sites (b10lib.mon); Uzzle is the barber here.
New: Bonk's fur in three lengths (shaggy over his eyes, a ponytail sticking up, short), tiny slippers, a bed
that is too short, a bike bump, a first aid kit, a barber pole, a haircut book, a barber chair and cape,
fur clippings, and monsters riding bikes (ridebike).
Borrowed, unchanged: bike from vehicles.py, mirror from make9_clubmonster.py, scissors and cape from make5_hair.py,
park from make9b_wheels.py.  From the shared library: mon, mhelmet, room, bed, shop, stars, lines, bubble, sun.
Moving parts: eyes blink, bike wheels spin, stars and the barber pole twinkle, clouds drift.  The sun never moves."""
from b11lib import *

bike = borrow11("vehicles.py", ["bike", "head"], kid=KD.kid)["bike"]
mirror = borrow11("make9_clubmonster.py", ["mirror"])["mirror"]
_H = borrow11("make5_hair.py", ["scissors", "cape"])
scissors, cape = _H["scissors"], _H["cape"]
park = borrow11("make9b_wheels.py", ["park"])["park"]
FUR = "#2b2118"


def fur(kind="long"):
    """Bonk's black fur (head coordinates, head centre 0,0, radius 68): long hangs over his eyes and shoulders,
    pony is tied in a tuft that sticks straight up, short is a neat little crop"""
    if kind == "long":
        strands = "".join(f'<path d="M{sx} -60 Q{sx * 1.25:.0f} {-20 + abs(sx) * .2:.0f} {sx * 1.5:.0f} {ey}" fill="none" stroke="{FUR}" stroke-width="16" stroke-linecap="round"/>'
                          for sx, ey in ((-56, 70), (-40, 40), (-24, 6), (-8, 0), (8, 2), (24, 6), (40, 40), (56, 70)))
        return f'<path d="M-66 -20 Q-70 -80 0 -82 Q70 -80 66 -20 Q30 -50 0 -46 Q-30 -50 -66 -20 Z" fill="{FUR}"/>{strands}'
    if kind == "pony":
        up = "".join(f'<path d="M0 -70 Q{dx * .4:.0f} -120 {dx} -170" fill="none" stroke="{FUR}" stroke-width="14" stroke-linecap="round"/>' for dx in (-26, -10, 6, 22))
        return (f'<path d="M-64 -16 Q-66 -80 0 -82 Q66 -80 64 -16 Q30 -56 0 -54 Q-30 -56 -64 -16 Z" fill="{FUR}"/>{up}'
                f'<rect x="-14" y="-92" width="28" height="18" rx="6" fill="#ff5fa2" {O4}/>')
    return ('<path d="M-62 -26 Q-64 -84 0 -84 Q64 -84 62 -26 Q44 -56 22 -50 L12 -66 L2 -50 L-10 -66 L-20 -50 Q-44 -56 -62 -26 Z" fill="%s"/>' % FUR)


def slippers(x, y, s=1):
    """two tiny blue slippers, far too small for Bonk"""
    return "".join(f'<g transform="translate({x + dx} {y}) scale({s})"><path d="M-30 0 Q-34 -22 0 -22 Q34 -20 30 0 Z" fill="#2f6fd0" {O}/>'
                   f'<circle cx="-8" cy="-14" r="5" fill="#fff"/><circle cx="8" cy="-14" r="5" fill="#fff"/></g>' for dx in (0, 70))


def shortbed(x, y, s=1):
    """a little bed (headboard on the left) that is clearly too short: bottom-left x,y"""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="0" y="-150" width="26" height="150" rx="8" fill="#c98a4b" {O}/>'
            f'<rect x="20" y="-70" width="210" height="40" rx="10" fill="#ffffff" {O}/><rect x="80" y="-74" width="150" height="34" rx="10" fill="#3fbf7f" {O}/>'
            f'<rect x="230" y="-100" width="22" height="100" rx="8" fill="#c98a4b" {O}/><rect x="20" y="-34" width="232" height="18" fill="#c98a4b" {O4}/>'
            f'<ellipse cx="60" cy="-82" rx="34" ry="16" fill="#fff6d8" {O4}/></g>')


def bump(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 0 Q-40 -36 0 -40 Q40 -36 60 0 Z" fill="#a0683a" {O}/></g>'


def firstaid(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-50" y="-60" width="100" height="60" rx="10" fill="#ffffff" {O}/>'
            f'<rect x="-20" y="-80" width="40" height="22" rx="8" fill="none" stroke="{K}" stroke-width="6"/>'
            f'<path d="M0 -50 V-12 M-18 -31 H18" stroke="#ef3b2c" stroke-width="12"/></g>')


def bandage(x, y, s=1, rot=-20):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-26" y="-11" width="52" height="22" rx="10" fill="#f2c49a" {O4}/><rect x="-9" y="-9" width="18" height="18" fill="#e8a878"/></g>'


def pole(x, y, h=150):
    """a barber pole, bottom at x,y; the red stripes twinkle"""
    stripes = "".join(f'<path d="M{x - 18} {y - 20 - i * 26} L{x + 18} {y - 40 - i * 26}" stroke="#ef3b2c" stroke-width="9"/>' for i in range(5))
    return (f'<rect x="{x - 18}" y="{y - h}" width="36" height="{h - 10}" rx="6" fill="#ffffff" {O}/>' + part("twinkle", stripes)
            + f'<circle cx="{x}" cy="{y - h - 6}" r="20" fill="#2f6fd0" {O}/><rect x="{x - 22}" y="{y - 12}" width="44" height="14" rx="5" fill="#9aa5b1" {O4}/>')


def stylebook(x, y, s=1):
    """an open book of haircuts: curly, spiked, shaved"""
    def headpic(cx, cy, kind):
        hair = {"curly": "".join(f'<circle cx="{cx + dx}" cy="{cy - 30}" r="12" fill="#c0601e" {O4}/>' for dx in (-24, -8, 8, 24)),
                "spiked": f'<path d="M{cx - 26} {cy - 22} l6 -30 l10 22 l10 -30 l10 30 l10 -22 l6 30 Z" fill="#7c4dff" {O4}/>',
                "shaved": ""}[kind]
        return f'<circle cx="{cx}" cy="{cy}" r="26" fill="#ffd0a0" {O4}/>{hair}<circle cx="{cx - 9}" cy="{cy}" r="3" fill="{K}"/><circle cx="{cx + 9}" cy="{cy}" r="3" fill="{K}"/>'
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-170 -110 Q-85 -130 0 -110 Q85 -130 170 -110 V40 Q85 20 0 40 Q-85 20 -170 40 Z" fill="#fff" {O}/>'
            f'<path d="M0 -110 V40" stroke="{K}" stroke-width="4"/>' + headpic(-110, -40, "curly") + headpic(-50, -10, "spiked") + headpic(85, -30, "shaved") + '</g>')


def photo(x, y, s=1, who="bonk", kind="short", rot=-6):
    """a little picture of a monster with its usual haircut (to show the barber)"""
    inner = mon(who, 0, 74, .3, DOWN, "happy", helmet=fur(kind))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-70" y="-80" width="140" height="170" rx="8" fill="#ffffff" {O}/>'
            f'<rect x="-58" y="-68" width="116" height="146" fill="#dff3ff"/>{inner}</g>')


def barberchair(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-14" y="-110" width="28" height="100" fill="#9aa5b1" {O}/>'
            f'<ellipse cx="0" cy="-6" rx="80" ry="14" fill="#7d8794" {O}/><rect x="-100" y="-150" width="200" height="50" rx="20" fill="#ef3b2c" {O}/>'
            f'<rect x="-90" y="-330" width="180" height="190" rx="30" fill="#ef3b2c" {O}/></g>')


def clippings(pts):
    return "".join(f'<path d="M{cx - 20} {cy} q10 -12 20 0 q10 12 22 -2 M{cx - 14} {cy + 8} q12 -10 26 4" fill="none" stroke="{FUR}" stroke-width="7" stroke-linecap="round"/>' for cx, cy in pts)


def shopinside(wall="#fff1d6"):
    return room(wall, "#d7dde3", 480) + "".join(f'<rect x="{x}" y="480" width="60" height="120" fill="#c2cad3"/>' for x in range(0, 600, 120))


def ridebike(who, x, y, s=.7, c="#ef4b3c", expr="happy", hair="", hat="", ms=.42):
    """a monster riding a bike: the bike's ground at y, the bike scaled s (wheels about 80*s apart from the centre)"""
    feet = y - 88 * s + 100 * ms
    mx = x - 30 * s
    bar = ((x + 72 * s - mx) / ms, (y - 124 * s - feet) / ms)
    hands = ((bar[0] - 20, bar[1] - 10), bar)
    return bike(x, y, s, c) + mon(who, mx, feet, ms, hands, expr, helmet=hair + hat)


def sky():
    return park(gy=470, sun_at=(520, 80), path=False)


def road():
    return f'<path d="M0 520 Q300 480 600 520 V600 H0 Z" fill="#c2cad3" {O}/>'


P = {}
# cover: Bonk stands on his head with his long fur on the floor; Jupe watches
def upside(x, expr="surprised"):
    """Bonk standing on his head (his long fur on the floor), centred on x"""
    return f'<g transform="rotate(180 {x} 405)">{mon("bonk", x, 460, .62, OUT, expr, helmet=fur("long"))}</g>'
P["cover"] = svg("#fff1d6", room("#fff1d6", "#d9a066", 470, (420, 90)) + upside(160) + mon("jupe", 440, 590, .66, ((-40, -170), (40, -170)), "surprised"))

# p3 Bonk is growing. His slippers are too small. His bed is too short.
P["p3"] = svg("#fff1d6", room("#fff1d6", "#d9a066", 470, (400, 80)) + shortbed(40, 560, 1.0)
              + mon("bonk", 440, 590, .74, UP, "happy", helmet=fur("long")) + slippers(360, 585, .6))

# p4 Even his fur is growing! It hangs in his eyes. "You need a haircut, Bonk," says Jupe. "No, I don't."
P["p4"] = svg("#fff1d6", room("#fff1d6", "#d9a066", 470, (420, 80)) + mon("bonk", 190, 590, .72, DOWN, "upset", helmet=fur("long"))
              + mon("jupe", 440, 590, .7, ((-150, -230), (80, -100)), "talk", flip=True))

# p5 Bonk makes a ponytail with his fur. It sticks straight up.
P["p5"] = svg("#fff1d6", room("#fff1d6", "#d9a066", 470, (420, 80)) + mon("bonk", 200, 590, .74, ((-80, -150), (80, -150)), "proud", helmet=fur("pony"))
              + mon("jupe", 450, 590, .66, DOWN, "surprised", flip=True))

# p6 "My fur is out of my eyes now." Then Bonk looks in the mirror. "Maybe there is a better idea."
P["p6"] = svg("#fff1d6", room("#fff1d6", "#d9a066", 470) + mirror(430, 440, 200, 300, mon("bonk", 430, 520, .5, DOWN, "look", helmet=fur("pony"), flip=True))
              + mon("bonk", 170, 590, .72, DOWN, "look", helmet=fur("pony")))

# p7 Bonk stands on his head: "That will keep the hair out of my eyes."
P["p7"] = svg("#fff1d6", room("#fff1d6", "#d9a066", 470, (420, 80)) + upside(220, "proud")
              + mon("jupe", 460, 590, .64, DOWN, "surprised", flip=True))

# p8 Bonk stands on his head until it hurts. "Want to go for a bike ride? We could ride to the barbershop."
P["p8"] = svg("#fff1d6", room("#fff1d6", "#d9a066", 470, (420, 80)) + mon("bonk", 170, 590, .7, ((-60, -320), (60, -320)), "upset", helmet=fur("long"))
              + stars([(120, 150, .9), (230, 140, .8)]) + bike(330, 560, .55, "#7c4dff") + mon("jupe", 490, 590, .62, ((-150, -230), (80, -100)), "talk", helmet=mhelmet("#ffd23f"), flip=True))

# p9 Bonk straps on his helmet and backpack ... does not see the bump. "Watch out, Bonk!"
P["p9"] = svg("#bfe9ff", sky() + road() + bump(330, 556, .8) + ridebike("bonk", 200, 560, .75, "#ef4b3c", "happy", fur("long"), mhelmet("#2f9be1"))
              + ridebike("jupe", 480, 560, .65, "#7c4dff", "surprised", "", mhelmet("#ffd23f")) + bubble(380, 190, "Watch out!", 38, "right"))

# p10 Crash! Bonk falls off his bike and skins his knee. Jupe puts a bandage on Bonk's knee.
FALLEN = f'<g transform="rotate(-80 120 560)">{bike(120, 560, .7, "#ef4b3c")}</g>'
P["p10"] = svg("#bfe9ff", sky() + road() + FALLEN + mon("bonk", 300, 590, .66, OUT, "upset", helmet=fur("long") + mhelmet("#2f9be1"), over=bandage(30, -40, 1.6))
               + soundword(140, 150, "CRASH!", 54) + firstaid(510, 590, .9) + mon("jupe", 460, 590, .62, ((-110, -120), (80, -100)), "look", helmet=mhelmet("#ffd23f"), flip=True))

# p11 "Jupe, I think I need a haircut." "I will go with you." They ride to the Monster barber shop.
P["p11"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(100, 70, .5))
               + shop(240, 470, 330, 330, "#ffe3c4", "#2f6fd0", "BARBER", "") + pole(200, 470) + sidewalk(470, 40)
               + ridebike("bonk", 160, 590, .65, "#ef4b3c", "happy", fur("long"), mhelmet("#2f9be1"))
               + ridebike("jupe", 420, 590, .6, "#7c4dff", "happy", "", mhelmet("#ffd23f")))

# p12 They look through a book of haircuts: curly, spiked, shaved. "Which haircut do you like best?"
P["p12"] = svg("#fff1d6", shopinside() + mon("bonk", 150, 600, .7, ((60, -150), (150, -150)), "look", helmet=fur("long"))
               + mon("jupe", 460, 600, .66, ((-150, -150), (-60, -150)), "talk", flip=True) + stylebook(305, 520, .62))

# p13 Bonk thinks and thinks. He pulls a picture from his backpack and shows it to Uzzle.
UZZLE = lambda x, hands, expr="happy", held="": mon("uzzle", x, 590, .74, hands, expr, over=apron("#7cc7ff"), held=held)
P["p13"] = svg("#fff1d6", shopinside() + pole(560, 470, 120) + mon("bonk", 180, 590, .7, ((60, -200), (150, -230)), "proud", helmet=fur("long"))
               + photo(300, 330, .8, "bonk", "short") + UZZLE(440, ((-120, -200), (80, -100)), "look"))

# p14 "I think this is the haircut I like best." "The one you've always had?" "The one I've always had."
P["p14"] = svg("#fff1d6", shopinside() + mon("bonk", 170, 590, .7, ((-80, -100), (150, -260)), "happy", helmet=fur("long"))
               + photo(300, 330, .9, "bonk", "short", 4) + mon("jupe", 440, 590, .66, ((-80, -150), (80, -150)), "surprised", flip=True))

# p15 It is Bonk's turn. He climbs up on the chair. The barber cuts and cuts. A pile of fur on the floor.
P["p15"] = svg("#fff1d6", shopinside() + barberchair(220, 590, 1.0) + mon("bonk", 220, 470, .55, DOWN, "happy", helmet=fur("short"))
               + cape(220, 360, 200) + UZZLE(440, ((-150, -260), (80, -100)), "happy", scissors(-160, -270, 1.1, -30))
               + clippings([(110, 560), (170, 580), (300, 572), (340, 556), (240, 590)]))

# p16 Bonk does not need a ponytail or to stand on his head. "Getting a haircut was a good idea, Jupe!"
P["p16"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + shop(150, 470, 330, 330, "#ffe3c4", "#2f6fd0", "BARBER", "") + pole(110, 470)
               + sidewalk(470, 130) + mon("bonk", 230, 590, .7, UP, "happy", helmet=fur("short")) + mon("jupe", 450, 590, .66, DOWN, "happy", helmet=mhelmet("#ffd23f"), flip=True)
               + stars([(60, 300, .9), (560, 300, .8)]))

save("bonk-at-the-barbershop", P)

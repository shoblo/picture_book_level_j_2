"""Monster Cowboy — new pictures for Picture books 11th part 2 (our own drawings, not the book's).
Lurk, Uzzle, Bonk and Jupe are the monsters of the earlier sites (mon from the shared library).  The farmer is the
roster grandpa in a straw hat.
New: a cowboy hat, a red bandana and cowboy boots for Lurk, a farm with a fence and a barn, little ponies, a dusty
trail through the woods, horseshoes, a shopping mall with shop windows, a coin-operated ride-on horse with a quarter
slot, quarters.
Borrowed, unchanged: stickhorse from make8_monhalloween.py (through borrow11file).
From the shared library: mon, person, strawhat, horse, think, tree, pine, bush, cloud, sun.
Moving parts: eyes blink, tails wag, clouds drift, quarters twinkle, the ride-on horse rocks (bob).
The sun never moves."""
from b11lib import *

stickhorse = borrow11file("make8_monhalloween.py", ["stickhorse"])["stickhorse"]

DOWN, OUT, UP = ((-80, -100), (80, -100)), ((-150, -210), (150, -210)), ((-100, -360), (100, -360))


def cowboyhat(c="#c98a4b"):
    """a cowboy hat (monster head coordinates, head radius 68)"""
    return (f'<path d="M-120 -40 Q-130 -70 -100 -66 Q0 -40 100 -66 Q130 -70 120 -40 Q0 -10 -120 -40 Z" fill="{c}" {O}/>'
            f'<path d="M-62 -52 Q-70 -130 -20 -120 Q0 -108 20 -120 Q70 -130 62 -52 Q0 -40 -62 -52 Z" fill="{c}" {O}/>'
            f'<path d="M-60 -64 Q0 -52 60 -64" fill="none" stroke="#5a3a24" stroke-width="10"/>')


def bandana():
    """a red bandana with white dots around the neck (monster body coordinates)"""
    dots = "".join(f'<circle cx="{dx}" cy="{dy}" r="6" fill="#fff"/>' for dx, dy in ((-40, -196), (0, -186), (40, -196), (-14, -160), (16, -162), (0, -134)))
    return f'<path d="M-70 -206 Q0 -176 70 -206 L0 -120 Z" fill="#ef3b2c" {O4}/>{dots}'


def boots():
    one = lambda bx, f: (f'<g transform="translate({bx} 0) scale({f} 1)"><path d="M-22 -70 H22 L20 -24 Q54 -20 56 4 H-26 Z" fill="#8f9aa8" {O4}/>'
                         f'<path d="M-16 -52 q16 10 32 0" fill="none" stroke="#5a6470" stroke-width="5"/></g>')
    return one(-40, -1) + one(40, 1)


def lurk(x, y, s=.5, hands=DOWN, expr="happy", held="", flip=False, hat=True, tilt=0):
    return mon("lurk", x, y, s, hands, expr, held=held, flip=flip, tilt=tilt, helmet=cowboyhat() if hat else "", over=bandana() + boots())


def pony(x, y, s=.3, c="#a8643a", mane="#4a2a14", flip=False):
    return horse(x, y, s, flip, c, mane)


def farmer(x, y, s=.5, expr="happy", **k):
    return person("grandpa", x, y, s, expr, hat=strawhat(), colors=dict(shirt="#3f6fd0", pants="#5a6f9a"), **k)


def sky(gy=450, grass="#8bd46a", sun_at=(520, 80)):
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(140, 80, .55)) + sun(*sun_at, 36)
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="{grass}"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>')


def fence(y, x0=-10, x1=610):
    posts = "".join(f'<rect x="{px}" y="{y - 90}" width="18" height="96" fill="#fff" {O4}/>' for px in range(x0 + 20, x1, 90))
    return f'<rect x="{x0}" y="{y - 74}" width="{x1 - x0}" height="16" fill="#fff" {O4}/><rect x="{x0}" y="{y - 40}" width="{x1 - x0}" height="16" fill="#fff" {O4}/>{posts}'


def barn(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-110" y="-160" width="220" height="160" fill="#d9443a" {O}/>'
            f'<path d="M-130 -150 L0 -250 L130 -150 Z" fill="#a83228" {O}/><rect x="-44" y="-110" width="88" height="110" fill="#fff1d6" {O4}/>'
            f'<path d="M-44 -110 L44 0 M44 -110 L-44 0" stroke="#d9443a" stroke-width="8"/></g>')


def trail():
    return (sky(420, "#6cc04a") + f'<path d="M180 420 Q300 500 220 600 H460 Q520 500 330 420 Z" fill="#e8c890" {O}/>'
            + pine(60, 440, .8) + pine(540, 450, .9) + tree(130, 430, .6) + bush(470, 440, .7))


def horseshoe(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-34 30 V-6 A34 34 0 0 1 34 -6 V30" fill="none" stroke="{K}" stroke-width="26" stroke-linecap="round"/>'
            f'<path d="M-34 30 V-6 A34 34 0 0 1 34 -6 V30" fill="none" stroke="#c9ced6" stroke-width="16" stroke-linecap="round"/>'
            + "".join(f'<circle cx="{hx}" cy="{hy}" r="3" fill="{K}"/>' for hx, hy in ((-34, 10), (-30, -20), (34, 10), (30, -20))) + '</g>')


def quarter(x, y, r=16):
    return part("twinkle", f'<circle cx="{x}" cy="{y}" r="{r}" fill="#c9ced6" {O4}/><circle cx="{x}" cy="{y}" r="{r * .6:.0f}" fill="none" stroke="#9aa3ad" stroke-width="3"/>')


def mall():
    shops = "".join(f'<rect x="{sx}" y="110" width="170" height="210" fill="#cfeaff" {O}/><rect x="{sx}" y="80" width="170" height="40" fill="{c}" {O4}/>'
                    f'<path d="M{sx + 20} 140 l40 60 M{sx + 20} 190 l30 40" stroke="#fff" stroke-width="8"/>' for sx, c in ((20, "#ff8fb1"), (215, "#7c4dff"), (410, "#3fbf7f")))
    tiles = "".join(f'<path d="M{tx} 380 L{tx * 1.6 - 180:.0f} 600" stroke="#c9b9a0" stroke-width="3"/>' for tx in range(0, 620, 80))
    return (f'<rect width="600" height="600" fill="#fff6e0"/>{shops}<rect y="380" width="600" height="220" fill="#e8dcc4"/>'
            f'<path d="M0 380 H600" stroke="{K}" stroke-width="5"/>{tiles}')


def ridehorse(x, y, s=1, rider=""):
    """a coin-operated ride-on horse on a box with a quarter slot, bottom at y; rider (svg, drawn first so the horse
    hides its legs) sits on the horse's back - put a rider's feet near y -150 (ride coordinates)"""
    box = (f'<rect x="-120" y="-90" width="240" height="90" rx="10" fill="#2f9be1" {O}/><rect x="-24" y="-70" width="48" height="40" rx="6" fill="#ffd23f" {O4}/>'
           f'<rect x="-10" y="-58" width="20" height="6" fill="{K}"/><path d="M0 -90 V-200" stroke="{K}" stroke-width="16"/><path d="M0 -90 V-200" stroke="#c9ced6" stroke-width="8"/>')
    seat = horse(0, -120, .55, False, "#c98a4b", "#5a3a24")
    return f'<g transform="translate({x} {y}) scale({s})">{box}' + part("bob", rider + seat) + '</g>'


P = {}
# cover: Lurk the cowboy rides the ride-on horse, waving
P["cover"] = svg("#fff6e0", mall() + ridehorse(300, 590, 1.1, lurk(-20, -195, .5, UP, "excited")))

# p3 Lurk wants to be a cowboy. He has a cowboy hat and cowboy boots. "Get along, Little Doggies," he says.
home = (f'<rect width="600" height="600" fill="#fff1d6"/><rect x="380" y="70" width="160" height="150" fill="#bfe9ff" {O}/>'
        f'<path d="M460 70 V220 M380 145 H540" stroke="{K}" stroke-width="5"/><rect y="470" width="600" height="130" fill="#d9a066"/>'
        f'<path d="M0 470 H600" stroke="{K}" stroke-width="5"/>')
P["p3"] = svg("#fff1d6", home + lurk(260, 580, .62, ((-80, -100), (80, -170)), "excited", held=stickhorse(80, -170)))

# p4 The monsters plan a surprise for Lurk. "Let's take Lurk to a farm to ride a real horse," says Uzzle.
P["p4"] = svg("#bfe9ff", sky(470) + mon("uzzle", 160, 590, .5, OUT, "talk") + mon("bonk", 300, 590, .46) + mon("jupe", 430, 590, .44)
              + think(420, 130, 240, 160, pony(430, 190, .3), (170, 380)))

# p5 "Follow us, Lurk," says Uzzle ... The monsters lead Lurk on a dusty trail through the woods.
P["p5"] = svg("#bfe9ff", trail() + mon("uzzle", 340, 510, .32, ((-80, -100), (150, -230))) + mon("bonk", 230, 560, .36)
              + lurk(450, 590, .44, DOWN, "excited"))

# p6 "Horses!" Lurk says. "Cowboys love horses!" The farmer brings out horses for Lurk to see.
P["p6"] = svg("#bfe9ff", sky(440) + barn(470, 440, .8) + fence(470) + farmer(110, 590, .52) + pony(250, 580, .22) + pony(350, 585, .2, "#fff1d6", "#8a5a33")
              + lurk(480, 590, .5, UP, "excited"))

# p7 "They are all so small," Lurk says. "Will I be able to ride one of them?"
P["p7"] = svg("#bfe9ff", sky(440) + fence(470) + lurk(200, 590, .7, ((-80, -100), (150, -230)), "surprised") + pony(430, 590, .24))

# p8 "They are at a friend's farm," the farmer says. "They are all getting new shoes." ... "Not for a long time."
P["p8"] = svg("#bfe9ff", sky(440) + fence(470) + farmer(150, 590, .56, over=horseshoe(92, -226, 1.2))
              + lurk(430, 590, .58, DOWN, "upset")
              + think(150, 120, 230, 150, horse(140, 180, .28) + horseshoe(210, 150, .5, 20) + horseshoe(240, 190, .4, -10), (150, 270)))

# p9 "I really wanted to ride a horse," Lurk says. The monsters make another plan.
P["p9"] = svg("#bfe9ff", sky(440) + fence(470) + lurk(160, 590, .58, DOWN, "upset")
              + mon("uzzle", 360, 590, .42, OUT, "talk") + mon("bonk", 450, 590, .4, OUT) + mon("jupe", 540, 590, .38))

# p10 "Follow us, Lurk," says Bonk. "We'll find a horse you can ride." ... They walk to the shopping mall.
P["p10"] = svg("#bfe9ff", sky(470) + f'<rect x="120" y="160" width="360" height="310" fill="#e8dcc4" {O}/><rect x="120" y="120" width="360" height="56" fill="#7c4dff" {O}/>'
               + f'<rect x="240" y="300" width="120" height="170" fill="#cfeaff" {O}/><path d="M300 300 V470" stroke="{K}" stroke-width="5"/>'
               + mon("bonk", 120, 590, .42, ((-80, -100), (150, -230)), "talk") + mon("uzzle", 220, 590, .4) + lurk(420, 590, .48, DOWN, "happy"))

# p11 Jupe puts a quarter into the slot. Soon the ride begins, and the monsters cheer.
P["p11"] = svg("#fff6e0", mall() + ridehorse(380, 590, .95, lurk(-20, -195, .5, ((-80, -170), (80, -170)), "excited"))
               + mon("jupe", 170, 590, .42, ((-80, -100), (150, -150)), "happy", held=quarter(150, -150, 18)))

# p12 Lurk's cowboy hat flies off. "I'm riding a horse!" he says. He waves his hands in the air. "Yippee-ki-yay!"
P["p12"] = svg("#fff6e0", mall() + ridehorse(300, 590, 1.1, lurk(-20, -195, .5, UP, "excited", hat=False))
               + f'<g transform="translate(470 110) rotate(25) scale(.55)">{cowboyhat()}</g>')

# p13 When the ride is over, Lurk says, "There is one more thing that cowboys need."
P["p13"] = svg("#fff6e0", mall() + ridehorse(500, 590, .6) + lurk(200, 590, .6, ((-80, -100), (150, -300)), "talk")
               + mon("bonk", 360, 590, .36, OUT, "surprised"))

# p14 "What?" asks Bonk. "Lots of quarters so all his friends can ride horses, too!" Lurk says.
P["p14"] = svg("#fff6e0", mall() + ridehorse(150, 590, .62, mon("bonk", -20, -195, .5, UP, "excited")) + ridehorse(450, 590, .62, mon("uzzle", -20, -195, .5, UP, "excited"))
               + lurk(300, 590, .46, OUT, "excited", held=quarter(-150, -210, 22) + quarter(150, -210, 22)))

save("monster-cowboy", P)

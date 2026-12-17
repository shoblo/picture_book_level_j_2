"""Darby's Birthday Party — new pictures for Picture books 11th part 1 (our own drawings, not the book's).
Darby is our own old brown-and-white dog (b3lib.sniffer in brown); Mike and Mia are new roster kids with our own looks.
New: a party hat for a dog, a "15" bone cake, a list on a clipboard, a beach with a crab and shells, a pond in the
woods, a mall door with a no-dogs sign, a calendar page that turns from THU to FRI, a ZOO gate.
Borrowed, unchanged: elephant from make7_india.py, lion from make10_zoo.py, giraffe from make5_tongues.py, crab and
shell from make_coast.py, park from make9b_wheels.py (all through borrow11file).
From the shared library: person, sniffer, standdog, fluffy, runpup, room, rug, bowl, think, confetti, gift, notes,
tree, bush, pine, waves, sun, cloud.
Moving parts: eyes blink, tails wag, confetti and notes twinkle, waves drift, clouds drift.  The sun never moves."""
from b11lib import *

elephant = borrow11file("make7_india.py", ["elephant"])["elephant"]
lion = borrow11file("make10_zoo.py", ["lion"])["lion"]
giraffe = borrow11file("make5_tongues.py", ["giraffe"])["giraffe"]
_C = borrow11file("make_coast.py", ["crab", "shell"])
crab, shell = _C["crab"], _C["shell"]
park = borrow11file("make9b_wheels.py", ["park"])["park"]

ROSTER.update({
    "mike": (KD.P(style="messy", hair="#8a5a34", shirt="#6f8fe0"), SKINS["light"], dict(shirt="#6f8fe0", pants="#2f4fa0", shoes="#7c4dff")),
    "mia2": (KD.P(style="braids", hair="#5a2f1b", bow="#ff8a1f", shirt="#ffd23f"), SKINS["tan"], dict(shirt="#ffd23f", pants="#ff8a1f", shoes="#ef4b3c")),
})
BROWN, PATCH = "#d9893a", "#ffffff"


def darby(x, y, s=.6, flip=False, hat=False):
    """Darby: a brown dog with a white patch, side view facing right (left with flip), feet at y"""
    h = ""
    if hat:
        hx = x + (-100 if flip else 100) * s
        h = (f'<g transform="translate({hx:.0f} {y - 190 * s:.0f}) rotate({-14 if flip else 14}) scale({s})"><path d="M-30 0 L0 -80 L30 0 Z" fill="#2f9be1" {O}/>'
             f'<circle cx="0" cy="-84" r="12" fill="#ffd23f" {O4}/><circle cx="-8" cy="-26" r="5" fill="#ffd23f"/><circle cx="8" cy="-46" r="5" fill="#ff5fa2"/></g>')
    return sniffer(x, y, s, flip, PATCH, BROWN) + h


def kids(mx, my, ms, ax, ay, as_, mexpr="happy", aexpr="happy", mwave=False, awave=False):
    return person("mike", mx, my, ms, mexpr, wave=mwave) + person("mia2", ax, ay, as_, aexpr, wave=awave)


def listpad(x, y, s=1, rot=-6):
    rows = "".join(f'<path d="M-46 {-56 + 22 * k} h{60 + (k * 23) % 30}" stroke="#7cc7ff" stroke-width="5"/>' for k in range(5))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-64" y="-90" width="128" height="170" rx="8" fill="#a0683a" {O}/>'
            f'<rect x="-54" y="-74" width="108" height="144" fill="#fff" {O4}/><rect x="-22" y="-96" width="44" height="18" rx="6" fill="#c9ced6" {O4}/>{rows}</g>')


def dogcake(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 0 L-70 -60 H70 L80 0 Z" fill="#7c9cf0" {O}/>'
            f'<ellipse cx="0" cy="-60" rx="70" ry="16" fill="#ffd0e0" {O}/><path d="M-40 -70 q40 -40 80 0" fill="#ffd0e0"/>'
            f'<rect x="-6" y="-130" width="12" height="60" rx="5" fill="#ff5fa2" {O4}/>'
            + part("twinkle", '<path d="M0 -150 q-12 12 0 22 q12 -10 0 -22 Z" fill="#ffd23f" stroke="#2b2118" stroke-width="3"/>')
            + f'<text x="0" y="-18" text-anchor="middle" {FONT} font-size="34" fill="{K}">15</text></g>')


def daypage(x, y, word, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-80" y="-70" width="160" height="140" rx="10" fill="#fff" {O}/>'
            f'<rect x="-80" y="-70" width="160" height="34" rx="10" fill="#ef4b3c" {O4}/><text x="0" y="40" text-anchor="middle" {FONT} font-size="60" fill="{K}">{word}</text></g>')


def beach():
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(120, 80, .6)) + sun(520, 80, 38)
            + f'<rect y="260" width="600" height="160" fill="#5ab8f0"/><path d="M0 260 H600" stroke="{K}" stroke-width="5"/>'
            + part("drift", "".join(f'<path d="M{wx} {wy} q20 -14 40 0" fill="none" stroke="#fff" stroke-width="6"/>' for wx, wy in ((80, 320), (300, 300), (460, 350), (200, 380))))
            + f'<path d="M0 420 Q300 380 600 420 V600 H0 Z" fill="#f2d79a" {O}/>')


def woods():
    return (f'<rect width="600" height="600" fill="#cfeeff"/>' + part("drift", cloud(300, 80, .6)) + hills(420)
            + tree(80, 420, .9) + tree(520, 420, .95) + pine(200, 400, .7) + pine(430, 390, .6)
            + f'<ellipse cx="300" cy="520" rx="180" ry="44" fill="#7ccbd8" {O}/>')


def mall():
    door = "".join(f'<rect x="{dx}" y="120" width="150" height="350" fill="#cfeaff" fill-opacity=".9" {O}/><path d="M{dx + 30} 150 l40 60 M{dx + 30} 200 l30 40" stroke="#fff" stroke-width="8"/>' for dx in (150, 300))
    sign = (f'<circle cx="90" cy="200" r="56" fill="#fff" stroke="#ef3b2c" stroke-width="12"/>'
            + standdog(70, 240, .22) + '<path d="M50 160 L130 240" stroke="#ef3b2c" stroke-width="12"/>')
    return (f'<rect width="600" height="600" fill="#e8eef4"/><rect x="0" y="40" width="600" height="60" fill="#7c4dff" {O}/>'
            f'<text x="300" y="86" text-anchor="middle" {FONT} font-size="44" fill="#fff">MALL</text>{door}'
            f'<rect y="470" width="600" height="130" fill="#c9d1d9"/><path d="M0 470 H600" stroke="{K}" stroke-width="5"/>{sign}')


def zoogate():
    letters = "".join(f'<text x="{lx}" y="140" text-anchor="middle" {FONT} font-size="70" fill="{c}" stroke="{K}" stroke-width="3">{ch}</text>' for lx, ch, c in ((240, "Z", "#ef4b3c"), (300, "O", "#ffd23f"), (360, "O", "#2f9be1")))
    return (f'<rect x="170" y="70" width="260" height="90" rx="20" fill="#3fbf7f" {O}/>{letters}'
            f'<rect x="170" y="150" width="24" height="320" fill="#a0683a" {O}/><rect x="406" y="150" width="24" height="320" fill="#a0683a" {O}/>')


def yard_bg():
    return park(gy=440, sun_at=(520, 80), path=False)


def home():
    return room("#fff1d6", "#d9a066", 470, (420, 80))


P = {}
# cover: Darby in a party hat beside his bone cake
P["cover"] = svg("#bfe9ff", home() + rug(300, 560, 250, 40, "#8bd46a", "#ffffff") + darby(260, 570, .7, hat=True) + dogcake(470, 560, .9))

# p3 Darby the dog's birthday was two days away. On Friday, Darby would be 15 years old. That is old for a dog.
P["p3"] = svg("#fff1d6", home() + rug(300, 560, 260, 40, "#8bd46a", "#ffffff") + bowl(450, 560, .8, "#7c9cf0") + darby(260, 570, .72)
              + daypage(130, 180, "FRI", .8, -6))

# p4 "What shall we plan for Darby's birthday?" asked Mia. "We'd better think of something fast," said Mike.
P["p4"] = svg("#fff1d6", home() + sofa(450, 590, 260, "#8bd46a", "#6cc04a") + kids(160, 590, .55, 330, 590, .52, "scared", "excited"))

# p5 "Shall we have a party? ... the park? ... the beach? Or shall we take him on a hike?"
P["p5"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + person("mia2", 300, 600, .62, "excited", wave=True)
              + think(140, 140, 190, 140, darby(170, 185, .3, hat=True), (262, 292))
              + think(450, 140, 190, 140, sun(420, 110, 18) + f'<rect x="380" y="150" width="140" height="30" fill="#5ab8f0"/>' + f'<rect x="380" y="178" width="140" height="22" fill="#f2d79a"/>', (352, 236)))

# p6 "We must plan a special party for Darby ... a very special party."
P["p6"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + part("twinkle", confetti(36, 5, 30, 330)) + person("mike", 300, 600, .62, "excited", wave=True))

# p7 "Let's make a list," said Mike. "Who shall we invite? What shall we have to eat?"
P["p7"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + person("mike", 180, 600, .62, "happy")
              + think(420, 200, 220, 230, listpad(420, 210, .9), (240, 260)))

# p8 "Where shall we have the party? What shall we do for fun? What games shall we play?"
P["p8"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + person("mia2", 220, 600, .62, "excited", over=listpad(100, -260, .9, 8))
              + text(470, 180, "?", 120, "#ef4b3c") + text(400, 320, "?", 80, "#2f9be1"))

# p9 Mike and Mia planned a special party: friends, games and Darby's favorite food.
P["p9"] = svg("#fff1d6", home() + table(150, 600, 220, 160) + dogcake(150, 440, .8) + gift(330, 580, .8) + gift(420, 590, .7, "#ff5fa2", "#fff")
              + darby(110, 590, .45) + kids(300, 560, .48, 500, 590, .48, "happy", "happy"))

# p10 But they did not know where to have the party. They went to the park. "It is not special."
P["p10"] = svg("#bfe9ff", yard_bg() + darby(140, 590, .5) + kids(330, 590, .5, 470, 590, .5, "sorry", "excited"))

# p11 They went to the beach. "Is this a good place for the party?" "No," said Mike. "It is not special."
P["p11"] = svg("#bfe9ff", beach() + crab(470, 520, .8) + shell(120, 540, 1, "#ffb3c7") + shell(560, 570, .8, "#ffd23f", 30)
               + darby(330, 560, .45) + kids(120, 460, .32, 200, 460, .32, "sorry", "excited"))

# p12 They went to the woods. "Is this a good place for a party?" "No," said Mike.
P["p12"] = svg("#cfeeff", woods() + kids(180, 590, .48, 450, 590, .48, "sorry", "excited") + darby(320, 470, .35))

# p13 They went to the mall. "Is this a good place for a party?" "Not for a dog," said Mike.
P["p13"] = svg("#e8eef4", mall() + person("mike", 470, 600, .58, "excited", wave=True))

# p14 Soon it was Friday. It was the day of Darby's birthday party. Where did they have the party?
P["p14"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + daypage(430, 200, "FRI", 1.3) + daypage(360, 300, "THU", 1.1, 30)
               + darby(160, 560, .8) + lines(240, 300, 4, -90, 40))

# p15 At the zoo, of course. It was Darby's favorite place.
P["p15"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(100, 70, .5)) + hills(470)
               + zoogate() + elephant(80, 440, .4) + giraffe(470, 590, .42) + kids(250, 540, .36, 350, 540, .36, "excited", "excited", True, True)
               + darby(300, 595, .45, hat=True) + fluffy(110, 600, .3, bow="#ff5fa2"))

# p16 Darby saw all of his zoo friends. And they all sang, "Happy Birthday to Darby."
P["p16"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + notes([(80, 230, 1.2), (180, 290, 1), (440, 280, 1.1), (540, 220, 1.2)], "#7c4dff")
               + text(300, 90, "Happy Birthday!", 48, "#ef4b3c") + lion(140, 560, .5) + darby(330, 580, .62, hat=True) + dogcake(500, 580, .7))

save("darbys-birthday-party", P)

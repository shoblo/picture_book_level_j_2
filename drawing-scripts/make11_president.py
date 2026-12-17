"""Guess That President — new pictures for Picture books 11th part 1 (the book is photos and paintings of real
presidents; these are our own drawings, and no real person is drawn).  Each page shows the clue from the story
instead: question-mark silhouettes, a sick-day bed with books and boxing gloves, a hike with a fishing rod and a tent,
a gold mine, coins going into a helping jar, a late reader's first book, a college, peace doves over a globe, a
snowy faraway city, a government building, a horse jumping a fence, a general's cap beside a math board, and a
"Do You Know?" card with age numbers.
New: silhouette, gloves, fishingrod, pickaxe, nuggets, helpjar, college, dove, domes, capitol, jumpfence, generalcap,
numbercard.  Borrowed, unchanged: tent from make10_jane.py (through borrow11file).
From the shared library: person, bed, bigbook, globe, horse, flyer, hills, pine, sun, cloud, stars, board, coin.
Moving parts: eyes blink, question marks and stars twinkle, doves flap, the horse bobs, clouds drift.
The sun never moves."""
from b11lib import *

tent = borrow11file("make10_jane.py", ["tent"])["tent"]


def silhouette(x, y, s=1, c="#2f4fb5"):
    """a plain head-and-shoulders silhouette with a question mark on it (nobody in particular)"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 0 Q-80 -70 0 -76 Q80 -70 80 0 Z" fill="{c}" {O}/>'
            f'<circle cx="0" cy="-120" r="52" fill="{c}" {O}/>'
            + part("twinkle", f'<text x="0" y="-92" text-anchor="middle" {FONT} font-size="80" fill="#fff">?</text>') + '</g>')


def gloves(x, y, s=1):
    return "".join(f'<g transform="translate({x + dx * s} {y}) rotate({r}) scale({s})"><path d="M-30 -40 Q-36 -80 0 -80 Q40 -80 36 -30 Q34 10 0 14 Q-30 12 -30 -40 Z" fill="#ef3b2c" {O}/>'
                   f'<rect x="-26" y="10" width="54" height="30" rx="8" fill="#fff" {O4}/></g>' for dx, r in ((-40, -12), (40, 12)))


def fishingrod(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 L160 -260" stroke="{K}" stroke-width="10"/><path d="M0 0 L160 -260" stroke="#a0683a" stroke-width="5"/>'
            f'<path d="M160 -260 Q190 -120 180 -40" fill="none" stroke="#7d8794" stroke-width="2"/><circle cx="20" cy="-30" r="14" fill="#c9d1d9" {O4}/></g>')


def pickaxe(x, y, s=1, rot=-30):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-8" y="-150" width="16" height="170" rx="6" fill="#a0683a" {O4}/>'
            f'<path d="M-80 -150 Q0 -190 80 -150 Q0 -168 -80 -150 Z" fill="#9aa5b1" {O}/></g>')


def nuggets(pts):
    return "".join(f'<path d="M{nx - 16} {ny} q2 -18 18 -16 q16 0 14 16 q-14 8 -32 0 Z" fill="#ffd23f" {O4}/>' + part("twinkle", f'<path d="M{nx + 10} {ny - 26} l4 -10 l4 10 l10 4 l-10 4 l-4 10 l-4 -10 l-10 -4 Z" fill="#fff"/>') for nx, ny in pts)


def mine():
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(120, 80, .55)) + sun(520, 70, 36)
            + f'<path d="M-20 470 L120 200 L280 300 L420 160 L620 470 Z" fill="#a8866a" {O}/>'
            + f'<path d="M220 470 V340 Q300 260 380 340 V470 Z" fill="#3d2a1a" {O}/><path d="M210 470 V330 Q300 240 390 330 V470" fill="none" stroke="#a0683a" stroke-width="20"/>'
            + f'<rect y="470" width="600" height="130" fill="#c9a27a"/><path d="M0 470 H600" stroke="{K}" stroke-width="5"/>')


def helpjar(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 0 V-170 Q-80 -190 -60 -190 H60 Q80 -190 80 -170 V0 Z" fill="#dff3ff" fill-opacity=".9" {O}/>'
            f'<rect x="-70" y="-214" width="140" height="28" rx="8" fill="#ffd23f" {O}/>' + heart(0, -96, 1.2, "#ff5c8a")
            + "".join(coin(cx, cy, 18, "#d9a65a", "#f0c87a") for cx, cy in ((-40, -24), (0, -20), (40, -26), (-20, -50), (24, -52))) + '</g>')


def college(x, y, s=1):
    cols = "".join(f'<rect x="{-140 + k * 70}" y="-200" width="26" height="200" fill="#f6f2e8" {O4}/>' for k in range(5))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-180" y="-200" width="360" height="200" fill="#e8dcc8" {O}/>{cols}'
            f'<path d="M-200 -200 L0 -300 L200 -200 Z" fill="#c98a6a" {O}/><circle cx="0" cy="-236" r="22" fill="#fff" {O4}/>'
            f'<path d="M0 -236 V-252 M0 -236 H12" stroke="{K}" stroke-width="4"/><rect x="-30" y="-80" width="60" height="80" fill="#a0683a" {O4}/></g>')


def gradcap():
    """a graduation cap (head coordinates, head radius 98)"""
    return (f'<path d="M-130 -110 L0 -160 L130 -110 L0 -60 Z" fill="#2b2b2b" {O}/><path d="M-70 -88 V-50 Q0 -20 70 -50 V-88" fill="#2b2b2b" {O4}/>'
            f'<path d="M0 -110 L100 -80 V-30" stroke="#ffd23f" stroke-width="6"/>')


def dove(x, y, s=1, flip=False):
    return flyer(x, y, s, "#ffffff", "#f2f2f2", "#e8eef4", flip=flip, beak="#ffb020")


def domes(gy=470):
    """a snowy faraway city with onion-dome towers"""
    towers = "".join(f'<rect x="{tx - 30}" y="{gy - th}" width="60" height="{th}" fill="{c}" {O}/>'
                     f'<path d="M{tx - 40} {gy - th} Q{tx - 44} {gy - th - 60} {tx} {gy - th - 90} Q{tx + 44} {gy - th - 60} {tx + 40} {gy - th} Z" fill="{d}" {O}/>'
                     for tx, th, c, d in ((120, 160, "#e8dcc8", "#3fbf7f"), (300, 230, "#f2c49a", "#ef4b3c"), (470, 180, "#e8dcc8", "#2f9be1")))
    snow = part("drift", "".join(f'<circle cx="{(k * 97) % 600}" cy="{(k * 53) % 300 + 40}" r="5" fill="#fff"/>' for k in range(30)))
    return (f'<rect width="600" height="600" fill="#c9d6e3"/>' + towers + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#f6f8fb"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>' + snow)


def capitol(x, y, s=1):
    cols = "".join(f'<rect x="{-160 + k * 50}" y="-160" width="20" height="160" fill="#f6f2e8" {O4}/>' for k in range(7))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-200" y="-160" width="400" height="160" fill="#e8e4dc" {O}/>{cols}'
            f'<rect x="-120" y="-220" width="240" height="60" fill="#e8e4dc" {O}/><path d="M-90 -220 Q-90 -320 0 -320 Q90 -320 90 -220 Z" fill="#f6f2e8" {O}/>'
            f'<rect x="-8" y="-350" width="16" height="30" fill="#f6f2e8" {O4}/></g>')


def jumpfence(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-120" y="-120" width="16" height="120" fill="#fff" {O4}/><rect x="104" y="-120" width="16" height="120" fill="#fff" {O4}/>'
            f'<rect x="-120" y="-100" width="240" height="16" fill="#ef4b3c" {O4}/><rect x="-120" y="-60" width="240" height="16" fill="#fff" {O4}/></g>')


def generalcap(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 0 Q-100 -80 0 -90 Q100 -80 90 0 Z" fill="#2b3a6b" {O}/>'
            f'<path d="M-100 0 H100 Q80 30 -100 20 Z" fill="#1f1a17" {O4}/>' + stars([(-30, -40, .7), (0, -46, .7), (30, -40, .7)], "#ffd23f") + '</g>')


def numbercard(x, y, n, label, c):
    return (f'<rect x="{x - 90}" y="{y - 90}" width="180" height="180" rx="24" fill="{c}" {O}/>'
            f'<text x="{x}" y="{y + 24}" text-anchor="middle" {FONT} font-size="90" fill="#fff">{n}</text>'
            f'<text x="{x}" y="{y + 70}" text-anchor="middle" {FONT} font-size="24" fill="#fff">{label}</text>')


def outdoors(gy=470):
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(120, 80, .55) + cloud(380, 130, .4)) + sun(520, 70, 36)
            + f'<path d="M-20 {gy} L140 250 L300 380 L460 220 L620 {gy} Z" fill="#8a9bb5" {O}/>' + hills(gy))


P = {}
# cover: five question-mark silhouettes
SIL = "".join(silhouette(x, y, .9, c) for x, y, c in ((120, 260, "#2f4fb5"), (300, 220, "#ef4b3c"), (480, 260, "#3fbf7f"), (210, 520, "#7c4dff"), (400, 520, "#ff8a1f")))
P["cover"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + SIL)

# p3 Guess That President. Stories of kids who grew up to become president. Can you guess which one?
P["p3"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + "".join(silhouette(x, 250, .7, c) for x, c in ((110, "#2f4fb5"), (300, "#ef4b3c"), (490, "#3fbf7f")))
              + person("lola", 200, 600, .42, "excited", wave=True) + person("finn", 400, 600, .42, "excited"))

# p4 Sick Child. Often sick as a boy, taught at home. He made himself strong by playing outside and boxing.
P["p4"] = svg("#fff1d6", room("#fff1d6", "#d9a066", 470, (420, 80)) + bed(220, 590, 1.0) + bigbook(260, 500, .45, "#2f9be1") + gloves(520, 590, .8))

# p5 When he grew up, Teddy Roosevelt still loved the outdoor life: hunting, fishing, long hikes, new places.
P["p5"] = svg("#bfe9ff", outdoors() + tent(160, 560, .9) + fishingrod(400, 590, 1.0) + f'<ellipse cx="560" cy="560" rx="80" ry="20" fill="#5ab8f0" {O}/>')

# p6 Lost Both Parents. He worked in gold mines as a young man and became rich before he turned forty.
P["p6"] = svg("#bfe9ff", mine() + pickaxe(120, 590, 1.1) + nuggets([(300, 560), (340, 575), (380, 556), (460, 580)]))

# p7 Herbert Hoover did not take any money for being president. He gave the money to help others.
P["p7"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + helpjar(300, 520, 1.4)
              + "".join(coin(cx, cy, 22, "#d9a65a", "#f0c87a") for cx, cy in ((180, 160), (300, 110), (420, 170))))

# p8 Late Reader. He did not learn to read until he was eleven. He grew up to be a teacher and ran a college.
P["p8"] = svg("#fff1d6", room("#fff1d6", "#d9a066", 470) + board(130, 60, 340, 160, "A B C") + person("kai", 300, 600, .52, "excited", over=bigbook(0, -240, .5, "#ef4b3c")))

# p9 Woodrow Wilson was very smart. He started a group that helped countries work out problems instead of war.
P["p9"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + globe(300, 340, 170) + dove(140, 150, .6) + dove(460, 140, .6, flip=True))

# p10 World Traveler. He grew up outside the United States. At fourteen he went to Russia on a job for the government.
P["p10"] = svg("#c9d6e3", domes() + person("mateo", 300, 600, .48, "happy", hat='<path d="M-100 -60 Q0 -150 100 -60 Z" fill="#7a4a22" stroke="#2b2118" stroke-width="5"/>'))

# p11 John Quincy Adams worked for the government his whole life. He was the son of another president, John Adams.
P["p11"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(120, 80, .5)) + sun(520, 70, 36)
               + f'<rect y="470" width="600" height="130" fill="#8bd46a"/><path d="M0 470 H600" stroke="{K}" stroke-width="5"/>' + capitol(300, 480, 1.1))

# p12 Good with Horses. At nine, farmers paid him to train their horses. He set a horse-jumping record at college.
P["p12"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(120, 80, .5)) + sun(520, 70, 36) + hills(470)
               + jumpfence(300, 560, 1.1) + part("bob", horse(300, 420, 1.0)))

# p13 Ulysses S. Grant was a famous general before he became president. As a young man he wanted to be a math teacher.
P["p13"] = svg("#fff1d6", room("#fff1d6", "#d9a066", 470) + board(120, 60, 360, 200, "2 + 3 = 5") + table(300, 600, 320, 130) + generalcap(300, 470, 1.1))

# p14 Do You Know? A president must be at least 35. The youngest was 42; the oldest was almost 74.
P["p14"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + numbercard(300, 160, 35, "at least", "#2f6fd0")
               + numbercard(150, 420, 42, "youngest", "#3fbf7f") + numbercard(450, 420, 74, "oldest", "#ef4b3c"))

save("guess-that-president", P)

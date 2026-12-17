"""Going to the Art Museum — new pictures for Picture books 11th part 1 (the book is photos; these are our own
drawings, with made-up children and made-up artworks, not the museum's real art).
The narrator boy and his big sister are new roster kids (jin and sora) with our own looks; their mom is roster aunt.
New: a museum on a hill with a little tram, a "This Month" poster board, a museum map, a show banner with a small
cartoon volcano, our own simple paintings (a lady in a long dress, a little girl in a bonnet, a lady with a big white
collar), a chipped stone statue, a wall note, a snack table, a costume rack and a camera, drawing benches and a vase of
flowers, a touch-screen kiosk with headphones, a gift-shop book stand, garden chairs.
Borrowed, unchanged: museum_room and painting (sun, shapes, flowers) from make9_city.py (through borrow11file).
From the shared library: person, table, easel, flower, potplant, cloud, sun, stars.
Moving parts: eyes blink, the tram's wheels spin, volcano smoke drifts, clouds drift.  The sun never moves."""
from b11lib import *
import math

_M = borrow11file("make9_city.py", ["museum_room", "painting"])
museum_room, painting = _M["museum_room"], _M["painting"]

ROSTER.update({
    "jin": (KD.P(style="short", hair="#1f1a17", shirt="#f2f2f2", neck="collar"), SKINS["light"], dict(shirt="#f2f2f2", pants="#3d4b5c", shoes="#ffffff")),
    "sora": (KD.P(style="long", hair="#1f1a17", bow="#ffffff", shirt="#2b3a6b"), SKINS["light"], dict(shirt="#2b3a6b", pants="#2b3a6b", shoes="#2b2b2b")),
})


def kids(jx, sx, y=590, s=.5, je="happy", se="happy", jw=False, sw=False):
    return person("jin", jx, y, s * .9, je, wave=jw) + person("sora", sx, y, s, se, wave=sw)


def frame(x, y, w, h, inner, c="#d9a35a"):
    return (f'<rect x="{x - 14}" y="{y - 14}" width="{w + 28}" height="{h + 28}" rx="6" fill="{c}" {O}/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f6efe0" {O4}/>{inner}')


def ladyart(x, y, w, h):
    """our own painting: a lady in a long pale dress sitting by a window with a curtain"""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#9fd0e8"/><path d="M{x} {y} h{w * .25} v{h} h-{w * .25} Z" fill="#c0392b"/>'
            f'<ellipse cx="{x + w * .55}" cy="{y + h * .78}" rx="{w * .32}" ry="{h * .2}" fill="#f6efe0" stroke="{K}" stroke-width="3"/>'
            f'<path d="M{x + w * .48} {y + h * .62} Q{x + w * .55} {y + h * .35} {x + w * .62} {y + h * .62} Z" fill="#f6efe0" stroke="{K}" stroke-width="3"/>'
            f'<circle cx="{x + w * .55}" cy="{y + h * .32}" r="{h * .08}" fill="#f2c49a" stroke="{K}" stroke-width="3"/><path d="M{x + w * .5} {y + h * .3} q{w * .05} -{h * .12} {w * .1} 0" fill="#3b2414"/>')


def girlart(x, y, w, h):
    """our own painting: a little girl in a bonnet in front of a pale door"""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#dce8e4"/><rect x="{x + w * .2}" y="{y + h * .05}" width="{w * .6}" height="{h * .8}" fill="#eef4f2" stroke="#9fb4ad" stroke-width="3"/>'
            f'<path d="M{x + w * .4} {y + h * .85} L{x + w * .45} {y + h * .5} H{x + w * .55} L{x + w * .6} {y + h * .85} Z" fill="#b09070" stroke="{K}" stroke-width="3"/>'
            f'<circle cx="{x + w * .5}" cy="{y + h * .44}" r="{w * .06}" fill="#f6d6b8" stroke="{K}" stroke-width="3"/>'
            f'<path d="M{x + w * .43} {y + h * .44} q{w * .07} -{h * .14} {w * .14} 0" fill="#fde0e8" stroke="{K}" stroke-width="3"/>')


def collarart(x, y, w, h):
    """our own painting: a lady in black with a big round white collar"""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#4a3a2a"/><path d="M{x + w * .25} {y + h} L{x + w * .3} {y + h * .45} H{x + w * .7} L{x + w * .75} {y + h} Z" fill="#1f1a17"/>'
            f'<ellipse cx="{x + w * .5}" cy="{y + h * .42}" rx="{w * .24}" ry="{h * .07}" fill="#ffffff" stroke="{K}" stroke-width="2"/>'
            + "".join(f'<path d="M{x + w * .5} {y + h * .42} l{w * .22 * math.cos(a):.1f} {h * .06 * math.sin(a):.1f}" stroke="#c9ced6" stroke-width="1.5"/>' for a in [k * .4 for k in range(16)])
            + f'<circle cx="{x + w * .5}" cy="{y + h * .3}" r="{w * .09}" fill="#f2d4b0" stroke="{K}" stroke-width="3"/><rect x="{x + w * .44}" y="{y + h * .55}" width="{w * .12}" height="{h * .3}" fill="#d9a35a"/>')


def wallnote(x, y):
    return f'<rect x="{x}" y="{y}" width="50" height="64" fill="#fff" {O4}/>' + "".join(f'<path d="M{x + 8} {y + 14 + 12 * k} h34" stroke="#9aa5b1" stroke-width="3"/>' for k in range(4))


def statue(x, y, s=1):
    """a chipped stone statue of a sitting man with a beard (one arm broken off), on a block"""
    st = "#e8e0d0"
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-110" y="-60" width="220" height="60" fill="#c9c0b0" {O}/>'
            f'<rect x="-90" y="-200" width="160" height="140" rx="20" fill="{st}" {O}/><path d="M-50 -330 Q-80 -260 -60 -200 H40 Q60 -260 30 -330 Z" fill="{st}" {O}/>'
            f'<path d="M-50 -320 L-110 -250 L-90 -200" fill="none" stroke="{K}" stroke-width="40" stroke-linecap="round"/><path d="M-50 -320 L-110 -250 L-90 -200" fill="none" stroke="{st}" stroke-width="30" stroke-linecap="round"/>'
            f'<path d="M30 -320 L60 -300" stroke="{K}" stroke-width="40" stroke-linecap="round"/><path d="M30 -320 L60 -300" stroke="{st}" stroke-width="30" stroke-linecap="round"/>'
            f'<path d="M58 -312 l10 6 l-6 10" fill="none" stroke="#a8a090" stroke-width="4"/>'
            f'<circle cx="-10" cy="-380" r="48" fill="{st}" {O}/><path d="M-50 -370 Q-10 -310 30 -370 Q20 -330 -10 -326 Q-40 -330 -50 -370 Z" fill="#d9d0c0" {O4}/>'
            f'<path d="M-30 -390 h10 M0 -390 h10" stroke="{K}" stroke-width="4"/></g>')


def hill_museum():
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(110, 80, .5)) + sun(520, 70, 36)
            + f'<path d="M0 360 Q200 260 600 320 V600 H0 Z" fill="#8bd46a" {O}/>'
            + "".join(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#f6f2e8" {O}/>' for bx, by, bw, bh in ((180, 210, 160, 90), (330, 180, 120, 120), (440, 230, 110, 80)))
            + f'<circle cx="390" cy="180" r="50" fill="#f6f2e8" {O}/>')


def tram(x, y, s=1):
    wins = "".join(f'<rect x="{-120 + k * 62}" y="-110" width="48" height="50" rx="8" fill="#cfeaff" {O4}/>' for k in range(4))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-140" y="-130" width="280" height="110" rx="30" fill="#ffffff" {O}/>{wins}'
            f'<rect x="-140" y="-50" width="280" height="14" fill="#2f9be1"/>' + wheel4(-80, -14, 16) + wheel4(80, -14, 16) + '</g>')


def posterboard(x, y, title="This Month"):
    return (f'<rect x="{x - 6}" y="{y + 300}" width="12" height="160" fill="#7d8794"/><rect x="{x - 150}" y="{y}" width="300" height="320" rx="10" fill="#ef6f4c" {O}/>'
            f'<text x="{x}" y="{y + 50}" text-anchor="middle" {FONT} font-size="36" fill="#fff">{title}</text>'
            + "".join(f'<rect x="{x - 120 + i * 82}" y="{y + 80 + j * 72}" width="70" height="56" rx="6" fill="#fff6e0" {O4}/>' for i in range(3) for j in range(3)))


def museummap(x, y):
    paths = f'<path d="M{x - 100} {y + 200} Q{x} {y + 60} {x + 100} {y + 200} M{x - 60} {y + 120} H{x + 80}" fill="none" stroke="#9aa5b1" stroke-width="8"/>'
    spots = "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="16" fill="{c}" {O4}/>' for dx, dy, c in ((-100, 200, "#ef4b3c"), (100, 200, "#2f9be1"), (-60, 120, "#ffd23f"), (80, 120, "#3fbf7f")))
    return (f'<rect x="{x - 6}" y="{y + 300}" width="12" height="160" fill="#7d8794"/><rect x="{x - 150}" y="{y}" width="300" height="320" rx="10" fill="#fff" {O}/>'
            f'<rect x="{x - 150}" y="{y}" width="300" height="50" rx="10" fill="#ff8a1f" {O4}/><text x="{x}" y="{y + 36}" text-anchor="middle" {FONT} font-size="30" fill="#fff">Welcome</text>{paths}{spots}')


def volcanobanner(x, y):
    smoke = part("drift", f'<circle cx="{x}" cy="{y + 80}" r="26" fill="#c9c9c9"/><circle cx="{x + 24}" cy="{y + 60}" r="22" fill="#d9d9d9"/><circle cx="{x - 20}" cy="{y + 56}" r="18" fill="#d9d9d9"/>')
    return (f'<rect x="{x - 6}" y="{y + 300}" width="12" height="160" fill="#7d8794"/><rect x="{x - 110}" y="{y}" width="220" height="320" fill="#2b3a6b" {O}/>'
            f'<text x="{x}" y="{y + 40}" text-anchor="middle" {FONT} font-size="28" fill="#fff">ITALY</text>'
            f'<path d="M{x - 100} {y + 250} L{x - 20} {y + 120} H{x + 20} L{x + 100} {y + 250} Z" fill="#8a6a4a" {O4}/>{smoke}'
            f'<rect x="{x - 110}" y="{y + 250}" width="220" height="70" fill="#5ab8f0"/>')


def snack(x, y):
    juice = f'<rect x="{x - 90}" y="{y - 90}" width="40" height="80" rx="10" fill="#ff9f1c" {O4}/><path d="M{x - 70} {y - 90} V{y - 130}" stroke="#fff" stroke-width="5"/>'
    sandwich = f'<path d="M{x - 20} {y - 10} L{x + 30} {y - 60} L{x + 80} {y - 10} Z" fill="#f2d79a" {O4}/><path d="M{x - 10} {y - 18} L{x + 70} {y - 18}" stroke="#3fbf7f" stroke-width="6"/>'
    fruit = f'<ellipse cx="{x + 140}" cy="{y - 14}" rx="44" ry="14" fill="#cfeaff" {O4}/><circle cx="{x + 126}" cy="{y - 26}" r="12" fill="#ffd23f" {O4}/><circle cx="{x + 152}" cy="{y - 26}" r="12" fill="#ef4b3c" {O4}/>'
    return juice + sandwich + fruit


def costumerack(x, y):
    hangers = "".join(f'<path d="M{x + dx} {y - 300} q0 -20 14 -14" fill="none" stroke="{K}" stroke-width="4"/><path d="M{x + dx - 40} {y - 280} L{x + dx} {y - 300} L{x + dx + 40} {y - 280} L{x + dx + 30} {y - 120} H{x + dx - 30} Z" fill="{c}" {O4}/>'
                      for dx, c in ((-120, "#7c4dff"), (-20, "#ef4b3c"), (80, "#3fbf7f")))
    return f'<path d="M{x - 180} {y - 300} H{x + 140} M{x - 170} {y - 300} V{y} M{x + 130} {y - 300} V{y}" stroke="{K}" stroke-width="10"/>{hangers}'


def camera(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-40" width="120" height="80" rx="14" fill="#3d4b5c" {O}/>'
            f'<circle r="26" fill="#9fd8ff" {O}/><rect x="-40" y="-56" width="30" height="18" rx="4" fill="#3d4b5c" {O4}/>'
            f'<path d="M-30 40 L-50 200 M30 40 L50 200 M0 40 V200" stroke="{K}" stroke-width="8"/></g>')


def vase(x, y):
    return (f'<path d="M{x - 30} {y} L{x - 40} {y - 80} H{x + 40} L{x + 30} {y} Z" fill="#c9d1d9" {O}/>'
            + "".join(flower(x + dx, y - 80, .5, c, 90 + abs(dx)) for dx, c in ((-40, "#ff5fa2"), (0, "#ffd23f"), (40, "#7c4dff"), (-20, "#ffffff"), (24, "#ff8a1f"))))


def drawbench(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 0 L-20 -180 L20 -180 L-20 0 Z" fill="#3d3530" {O}/>'
            f'<rect x="-40" y="-180" width="120" height="150" transform="rotate(-10 -40 -180)" fill="#fff" {O4}/></g>')


def kiosk(x, y, s=1):
    rows = "".join(f'<rect x="-80" y="{-200 + k * 26}" width="{120 - (k * 17) % 40}" height="16" rx="4" fill="#5a8fd9"/>' for k in range(5))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-20" y="-60" width="40" height="60" fill="#c9d1d9" {O4}/>'
            f'<rect x="-110" y="-240" width="220" height="180" rx="16" fill="#f2f2f2" {O}/><rect x="-96" y="-226" width="192" height="152" rx="8" fill="#cfeaff" {O4}/>{rows}</g>')


def headphones():
    """headphones on a roster kid (head coordinates, head radius 98)"""
    return (f'<path d="M-100 -10 Q-100 -130 0 -130 Q100 -130 100 -10" fill="none" stroke="{K}" stroke-width="14"/>'
            f'<rect x="-120" y="-30" width="34" height="64" rx="14" fill="#2b2b2b" {O4}/><rect x="86" y="-30" width="34" height="64" rx="14" fill="#2b2b2b" {O4}/>')


def bookstand(x, y):
    shelves = "".join(f'<rect x="{x - 120}" y="{y - 280 + k * 90}" width="240" height="12" fill="#c98a4b" {O4}/>' for k in range(4))
    books = "".join(f'<rect x="{x - 110 + i * 34}" y="{y - 352 + k * 90}" width="28" height="70" rx="3" fill="{c}" {O4}/>'
                    for k in range(1, 4) for i, c in enumerate(("#ef4b3c", "#2f9be1", "#ffd23f", "#3fbf7f", "#7c4dff", "#ff5fa2")))
    return f'<rect x="{x - 130}" y="{y - 300}" width="260" height="300" fill="#f6e6c8" {O}/>{shelves}{books}'


def openbook(x, y, s=1):
    swirl = "".join(f'<circle cx="-50" cy="-10" r="{r}" fill="none" stroke="{c}" stroke-width="7"/>' for r, c in ((40, "#ef4b3c"), (28, "#ffd23f"), (16, "#2f9be1")))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-100 -60 Q-50 -76 0 -60 Q50 -76 100 -60 V50 Q50 34 0 50 Q-50 34 -100 50 Z" fill="#fff" {O}/>'
            f'<path d="M0 -60 V50" stroke="{K}" stroke-width="4"/>{swirl}<path d="M20 -30 l60 50 M80 -30 l-60 50" stroke="#7c4dff" stroke-width="8"/></g>')


def chairback(x, y):
    return (f'<path d="M{x - 70} {y - 80} V{y - 220} Q{x} {y - 250} {x + 70} {y - 220} V{y - 80} Z" fill="#e8c27a" stroke="{K}" stroke-width="10"/>'
            + "".join(f'<path d="M{x - 60} {y - 100 - k * 22} H{x + 60}" stroke="#c9a06a" stroke-width="5"/>' for k in range(5)))


def chairseat(x, y):
    return f'<path d="M{x - 70} {y} V{y - 80} H{x + 70} V{y}" fill="none" stroke="{K}" stroke-width="10"/><rect x="{x - 80}" y="{y - 96}" width="160" height="26" rx="8" fill="#e8c27a" {O}/>'


def sitting(who, x, y, s, expr, cid):
    """a roster kid sitting on a chair seat at y (legs hidden behind the seat)"""
    return cut_below(person(who, x, y + 130 * s, s, expr), y - 80, cid)


def gallery(wall="#8a9090"):
    return museum_room(wall, "#c9a06a", 480)


P = {}
# cover: brother and sister look up at a painting of a little girl
P["cover"] = svg("#8a9090", gallery() + frame(180, 60, 240, 260, girlart(180, 60, 240, 260), "#e8e0d0") + kids(240, 380, 600, .55))

# p3 My sister and I are going to the art museum. It is the Getty Museum in Los Angeles.
P["p3"] = svg("#f2f2f2", gallery("#e8e8e4") + posterboard(180, 90) + kids(400, 500, 600, .55))

# p4 A shuttle will take us to the museum. We can see the museum from the window. The building is art, too.
P["p4"] = svg("#bfe9ff", hill_museum() + f'<path d="M0 520 Q300 480 600 440" fill="none" stroke="#9aa5b1" stroke-width="16"/>' + tram(300, 500, 1.1))

# p5 This is a map of the museum. It tells us where the shows are. We use it to decide what to see.
P["p5"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(500, 80, .5)) + f'<rect y="480" width="600" height="120" fill="#e8e0d0"/>'
              + museummap(220, 80) + person("jin", 420, 600, .5, "excited", wave=True) + person("sora", 520, 600, .55))

# p6 The museum is having a special show of very old art from two cities in Italy. One was buried by a volcano.
P["p6"] = svg("#f2f2f2", gallery("#e8e8e4") + volcanobanner(200, 80) + kids(400, 500, 600, .55))

# p7 This is a very big painting. The light on the woman's dress makes it look like she's really sitting here.
P["p7"] = svg("#8a9090", gallery() + frame(80, 50, 400, 300, ladyart(80, 50, 400, 300), "#e0b84a") + wallnote(520, 200)
              + person("aunt", 220, 600, .55) + person("jin", 430, 600, .45))

# p8 This is a very old sculpture. Parts of it have broken off. I wonder if he was a king.
P["p8"] = svg("#f2ece0", gallery("#f2ece0") + statue(420, 560, .95) + kids(110, 220, 600, .45, "excited", "excited"))

# p9 I like this painting. It seems like the little girl is looking down at us. She looks surprised.
P["p9"] = svg("#8a9090", gallery() + frame(160, 50, 280, 280, girlart(160, 50, 280, 280), "#e8e0d0") + wallnote(480, 180) + kids(220, 380, 600, .52))

# p10 These old paintings are very beautiful. The lines on the lady's collar are so small. A very tiny brush.
P["p10"] = svg("#c9b8a8", gallery("#c9b8a8") + frame(250, 40, 260, 340, collarart(250, 40, 260, 340), "#2b2118") + wallnote(530, 200)
               + person("sora", 130, 600, .58, "excited"))

# p11 It's time for a snack. The museum has a snack bar. My sister is having lunch.
P["p11"] = svg("#f6efe0", room("#f6efe0", "#c9a06a", 470) + person("sora", 300, 600, .55, "happy") + table(300, 600, 460, 110) + snack(220, 490))

# p12 My sister's favorite part: a room with costumes. She dresses up like a person in an old painting; a picture is taken.
P["p12"] = svg("#3f8f3a", f'<rect width="600" height="600" fill="#3f8f3a"/>' + "".join(f'<path d="M{cx} 0 V480" stroke="#2f6f2a" stroke-width="10"/>' for cx in range(30, 600, 60))
               + f'<rect y="480" width="600" height="120" fill="#c9c0b0"/>' + costumerack(160, 480)
               + person("sora", 340, 600, .58, "smile", over=f'<ellipse cx="0" cy="-392" rx="84" ry="26" fill="#ffffff" {O4}/>', colors=dict(shirt="#1f1a17", pants="#1f1a17"))
               + camera(510, 380, .8))

# p13 We can even make art ourselves: special benches for drawing; we draw the flowers; a still life.
P["p13"] = svg("#f6efe0", room("#f6efe0", "#c9a06a", 470) + vase(130, 440) + person("sora", 300, 600, .5) + drawbench(390, 600, .9))

# p14 Too many paintings to show at once; you can see the stored ones on the computer, with a note about each.
P["p14"] = svg("#e8e4dc", room("#e8e4dc", "#c9a06a", 470) + kiosk(420, 600, 1.2) + person("jin", 200, 600, .55, "excited", hat=headphones()))

# p15 The museum has a gift shop with books about art, books for kids, colorful and crazy art. I'd like this book.
P["p15"] = svg("#f6efe0", room("#f6efe0", "#c9a06a", 470) + bookstand(460, 470) + person("jin", 200, 600, .55, "excited") + openbook(200, 500, .7))

# p16 My sister and I are tired, but we had fun. I hope we go to the art museum again soon.
P["p16"] = svg("#2b3a2a", f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(520, 70, 36) + potplant(60, 480, 1.4)
               + f'<rect y="470" width="600" height="130" fill="#e8c9a0"/>' + chairback(200, 600) + chairback(420, 600)
               + sitting("jin", 200, 600, .45, "sleepy", "s1") + sitting("sora", 420, 600, .48, "sleepy", "s2") + chairseat(200, 600) + chairseat(420, 600))

save("going-to-the-art-museum", P)

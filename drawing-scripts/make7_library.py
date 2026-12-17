"""Monster Reading Buddies — new pictures for Picture books 7th.
Lilac Jupe and green Lurk (the monster friends borrowed from make6_snag.py) at the library: Jupe picks a
pirate book, an ant book, a whale book and a joke book, checks them out with the librarian (a new
monster of our own: mint green with a purple bun-horn and red glasses), finds the stack too heavy, spots
Lurk with his red wagon, reads to him all the way home, and next Saturday they need two wagons.
Moving parts: eyes blink, tails wag, the clock hand turns (spin), the wagon wheels spin, books bob."""
from b7lib import *

mon = borrow7("make6_snag.py", ["mon"])["mon"]

def jupe(x, y, s=.7, hands=((-80, -100), (80, -100)), expr="happy", held="", flip=False, tilt=0):
    return mon("jupe", x, y, s, hands, expr, held, flip, tilt)

def lurk(x, y, s=.75, hands=((-80, -100), (80, -100)), expr="happy", held="", flip=False, tilt=0):
    return mon("lurk", x, y, s, hands, expr, held, flip, tilt)

def librarian(x, y, s=.7, hands=((-80, -100), (80, -100)), expr="happy", held=""):
    specs = f'<g fill="none" stroke="#ef3b2c" stroke-width="5"><circle cx="-28" cy="-13" r="22"/><circle cx="28" cy="-13" r="22"/><path d="M-6 -13 H6"/></g>'
    bun = f'<circle cx="0" cy="-88" r="30" fill="#9b6cff" {O}/>' + specs
    return biped(x, y, s, "monster", hands, expr, hat=bun, held=held, colors=("#8fe0c0", "#e8fff4", "#3faf8a"))

def book(x, y, c="#ef4b3c", label="", w=90, h=24, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="4" fill="{c}" {O4}/><rect x="{-w / 2 + 6}" y="{-h / 2}" width="8" height="{h}" fill="#fff" opacity=".6"/>' + (text(8, 6, label, 14, "#fff") if label else "") + '</g>'

def openbook(x, y, s=1, c="#2f9be1", pic=""):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -10 Q-40 -30 -80 -20 V40 Q-40 30 0 50 Q40 30 80 40 V-20 Q40 -30 0 -10 Z" fill="#fff" stroke="{K}" stroke-width="5"/>'
            f'<path d="M0 -10 V50" stroke="{K}" stroke-width="4"/><path d="M-84 -24 V44 Q-40 34 0 56 Q40 34 84 44 V-24" fill="none" stroke="{c}" stroke-width="6"/>{pic}</g>')

STACK = [("#ef4b3c", "PIRATES"), ("#2f9be1", "WHALES"), ("#ffd23f", "ANTS"), ("#3fbf7f", "JOKES"), ("#b06cff", ""), ("#ff8a1f", "")]

def stack(x, y, n=6, w=110):
    return "".join(book(x + (k % 2) * 6 - 3, y - 14 - k * 26, c, lab, w, 26) for k, (c, lab) in enumerate(STACK[:n]))

def shelves(y0=60, y1=470, wall="#fff4e0"):
    g = f'<rect width="600" height="600" fill="{wall}"/>'
    r = random.Random(7)
    for y in range(y0 + 90, y1, 110):
        g += f'<rect x="0" y="{y}" width="600" height="14" fill="#a8692f" {O4}/>'
        x = 10
        while x < 590:
            w = r.choice((20, 24, 28)); h = r.choice((60, 70, 80))
            g += f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{r.choice(("#ef4b3c", "#2f9be1", "#ffd23f", "#3fbf7f", "#b06cff", "#ff8a1f"))}" stroke="{K}" stroke-width="3"/>'
            x += w + 2
    return g + f'<rect y="{y1}" width="600" height="{600 - y1}" fill="#e0a86a"/><path d="M0 {y1} H600" stroke="{K}" stroke-width="6"/>'

def clock(x, y, r=46):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" {O}/><path d="M{x} {y} V{y - r * .6:.0f}" stroke="{K}" stroke-width="6" stroke-linecap="round"/>'
            + part("spin", f'<path d="M{x} {y} L{x + r * .7:.0f} {y}" stroke="#ef3b2c" stroke-width="5" stroke-linecap="round"/>'))

def wagon(x, y, s=1, load=""):
    return (f'<g transform="translate({x} {y}) scale({s})">{load}<path d="M-110 -90 H110 L100 -30 H-100 Z" fill="#ef3b2c" {O}/>'
            f'<path d="M110 -60 L200 -120" stroke="{K}" stroke-width="10"/><path d="M190 -130 h30" stroke="{K}" stroke-width="14" stroke-linecap="round"/>'
            + "".join(part("spin", f'<circle cx="{wx}" cy="-20" r="24" fill="#3d4b5c" {O4}/><circle cx="{wx}" cy="-20" r="8" fill="#d7dde3"/><path d="M{wx - 16} -20 H{wx + 16}" stroke="{K}" stroke-width="3"/>') for wx in (-70, 70)) + '</g>')

def deskcounter(x, y, w=300):
    return f'<rect x="{x - w / 2}" y="{y - 140}" width="{w}" height="140" fill="#c98a4b" {O}/><rect x="{x - w / 2 - 10}" y="{y - 150}" width="{w + 20}" height="20" rx="6" fill="#a8692f" {O}/>'

def street_out(y=470):
    return f'<rect width="600" height="600" fill="#cfeaff"/>' + smallcloud(110, 80) + smallcloud(470, 110, .7) + house(20, y, 160, 140, "#ffd27a", "#ef6f6c") + f'<rect y="{y}" width="600" height="{600 - y}" fill="#9ad66a"/><path d="M0 {y} H600" stroke="{K}" stroke-width="6"/><path d="M0 {y + 50} Q300 {y + 30} 600 {y + 60}" fill="none" stroke="#d9c09a" stroke-width="40"/>'

P = {}
# cover: Jupe reads on a pile of books while Lurk waits with his red wagon
P["cover"] = svg("#fff4e0", shelves() + wagon(430, 590, .8, stack(-10, -90, 4)) + lurk(520, 590, .55, ((-150, -160), (80, -100)), "happy", flip=True)
    + jupe(200, 590, .75, ((-50, -200), (50, -200)), "proud", held=openbook(0, -210, 1.2, "#ef4b3c")))

# p3 Jupe loves to read: every Saturday she goes to the library's kids' corner
P["p3"] = svg("#fff4e0", shelves() + text(300, 50, "KIDS' CORNER", 40, "#ef4b3c") + f'<ellipse cx="300" cy="560" rx="220" ry="30" fill="#7cc7ff"/>'
    + jupe(300, 590, .78, ((-50, -200), (50, -200)), "happy", held=openbook(0, -210, 1.2, "#2f9be1")))

# p4 a pirate book and a book about ants: Jupe stacks her books on the table
P["p4"] = svg("#fff4e0", shelves() + table(420, 600, 300, 140, "#e8b468") + stack(420, 460, 3) + jupe(190, 590, .78, ((-150, -240), (120, -200)), "excited",
    held=book(-150, -250, "#ef4b3c", "PIRATES", 110, 28, -10) + book(120, -210, "#ffd23f", "ANTS", 100, 26, 8)))

# p5 a whale book, a joke book - and the clock says it is the end of the day
P["p5"] = svg("#fff4e0", shelves() + clock(520, 60) + table(430, 600, 260, 140, "#e8b468") + stack(430, 460, 5) + jupe(190, 590, .78, ((-150, -240), (120, -200)), "excited",
    held=book(-150, -250, "#2f9be1", "WHALES", 110, 28, -10) + book(120, -210, "#3fbf7f", "JOKES", 100, 26, 8)))

# p6 the library is closing: Jupe hands her card to the librarian at the desk
P["p6"] = svg("#fff4e0", shelves() + clock(110, 70) + librarian(420, 450, .62, ((-110, -200), (80, -100)), "happy") + deskcounter(420, 600, 320)
    + jupe(150, 590, .72, ((-80, -100), (150, -260)), "happy", held=f'<rect x="130" y="-290" width="60" height="40" rx="6" fill="#ffd23f" {O4}/>') + stack(330, 455, 4, 90))

# p7 the stack is too heavy!  Jupe tries to lift it and wobbles
P["p7"] = svg("#fff4e0", shelves() + jupe(300, 590, .8, ((-70, -190), (70, -190)), "upset", tilt=-6, held=stack(0, -120, 6, 120)) + soundword(480, 120, "UGH!", 40, "#fff36b", -10, "#ff8a1f"))

# p8 "What will I do?": Jupe looks out of the library window
win = f'<rect x="250" y="70" width="300" height="300" rx="10" fill="#cfeaff" {O}/><path d="M400 70 V370 M250 220 H550" stroke="{K}" stroke-width="8"/>' + smallcloud(330, 120, .5) + tree(480, 360, .4)
P["p8"] = svg("#fff4e0", f'<rect width="600" height="600" fill="#fff4e0"/>' + win + f'<rect y="470" width="600" height="130" fill="#e0a86a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + stack(120, 590, 6, 120) + jupe(330, 590, .78, ((-40, -250), (80, -100)), "look") + part("bob", text(130, 200, "?", 80, "#7c4dff")))

# p9 she sees Lurk outside, pulling his red wagon
P["p9"] = svg("#cfeaff", street_out() + wagon(220, 580, .9) + lurk(430, 590, .75, ((-170, -170), (80, -100)), "happy", flip=False)
    + f'<rect x="420" y="40" width="160" height="160" rx="8" fill="#fff4e0" {O}/>' + cut_below(jupe(500, 250, .38, ((-80, -100), (80, -100)), "excited"), 200, "jwin"))

# p10 "Can I put my books in your wagon?"  "Sure!"
P["p10"] = svg("#cfeaff", street_out() + wagon(300, 590, 1.0, stack(0, -90, 5)) + jupe(110, 590, .66, ((-80, -100), (140, -220)), "happy") + lurk(480, 590, .72, ((-120, -240), (80, -100)), "proud", flip=True)
    + bubble(470, 120, "Sure!", 36, "right"))

# p11 Jupe reads to Lurk from the wagon as he pulls it home
P["p11"] = svg("#cfeaff", street_out() + lurk(470, 590, .7, ((-170, -170), (80, -100)), "happy")
    + cut_below(jupe(260, 570, .52, ((-50, -190), (50, -190)), "happy", held=openbook(0, -195, 1.0, "#3fbf7f")), 520, "jwag") + wagon(230, 590, 1.0, stack(-60, -90, 3, 90))
    + notes([(330, 200, .8), (380, 160, .6)]))

# p12 the next Saturday Lurk has his own card - now they need two wagons
P["p12"] = svg("#fff4e0", shelves() + wagon(150, 590, .7, stack(0, -90, 4, 90)) + wagon(450, 590, .7, stack(0, -90, 5, 90))
    + lurk(330, 590, .68, ((-80, -100), (130, -260)), "proud", held=f'<rect x="110" y="-290" width="60" height="40" rx="6" fill="#ffd23f" {O4}/>') + jupe(70, 590, .5, ((-80, -100), (80, -100)), "excited"))

save("monster-reading-buddies", P)

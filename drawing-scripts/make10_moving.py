"""Monster Moving Day — new pictures for Picture books 10th part 2 (our own drawings, not the book's).
The monster friends of the earlier sites (b10lib.mon): pink Bonk, purple Jupe, green Lurk, teal Uzzle.
From the shared library: room, house, street, yard, sidewalk, wagon, basket, think, lines, stars, moon, sun, cloud.
New: a tennis ball pile, a comic book stack, a stuffed bunny, a cardboard box (open or shut), a FOR SALE sign,
a flashlight with its beam, a light bulb, a shelf wall, a rake and a leaf pile.
Moving parts: eyes blink, tails wag, the bulb and stars twinkle, motion lines twinkle, clouds drift.
The sun never moves."""
from b10lib import *

BALL = "#d9f23f"


def balls(x, y, n=6, r=12):
    """a little pyramid of tennis balls, bottom middle x, y"""
    g, row, k = [], 0, 0
    while k < n:
        per = max(1, 4 - row)
        for i in range(per):
            if k >= n:
                break
            cx = x + (i - (per - 1) / 2) * r * 2.1
            cy = y - r - row * r * 1.8
            g.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r}" fill="{BALL}" {O4}/><path d="M{cx - r * .7:.0f} {cy - r * .3:.0f} Q{cx:.0f} {cy + r * .5:.0f} {cx + r * .7:.0f} {cy - r * .3:.0f}" fill="none" stroke="#fff" stroke-width="3"/>')
            k += 1
        row += 1
    return "".join(g)


def comics(x, y, n=4, w=80):
    """a stack of comic books, bottom middle x, y"""
    cols = ["#ef4b3c", "#2f9be1", "#ffd23f", "#3fbf7f", "#ff8a1f", "#7c4dff"]
    return "".join(f'<rect x="{x - w / 2 + (8 if i % 2 else 0)}" y="{y - 16 * (i + 1)}" width="{w}" height="16" rx="3" fill="{cols[i % 6]}" {O4}/>' for i in range(n))


def bunny(x, y, s=1, c="#8fd3ff", flip=False):
    """a floppy stuffed bunny sitting, bottom at y"""
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">'
            f'<ellipse cx="-16" cy="-112" rx="12" ry="34" fill="{c}" {O4} transform="rotate(-14 -16 -112)"/><ellipse cx="16" cy="-112" rx="12" ry="34" fill="{c}" {O4} transform="rotate(20 16 -112)"/>'
            f'<ellipse cx="0" cy="-34" rx="36" ry="34" fill="{c}" {O4}/><circle cx="0" cy="-80" r="28" fill="{c}" {O4}/>'
            f'<circle cx="-10" cy="-84" r="4" fill="{K}"/><circle cx="10" cy="-84" r="4" fill="{K}"/><path d="M-6 -72 Q0 -66 6 -72" fill="none" stroke="{K}" stroke-width="3"/>'
            f'<ellipse cx="-22" cy="-4" rx="14" ry="9" fill="{c}" {O4}/><ellipse cx="22" cy="-4" rx="14" ry="9" fill="{c}" {O4}/></g>')


def box(x, y, w=110, h=80, open_=False, label=""):
    """a cardboard box, bottom middle x, y"""
    flaps = (f'<path d="M{x - w / 2} {y - h} L{x - w / 2 - 24} {y - h - 30} L{x - 6} {y - h - 24} L{x} {y - h} Z" fill="#d9a066" {O4}/>'
             f'<path d="M{x + w / 2} {y - h} L{x + w / 2 + 24} {y - h - 30} L{x + 6} {y - h - 24} L{x} {y - h} Z" fill="#d9a066" {O4}/>') if open_ else f'<path d="M{x} {y - h} V{y - h + 26}" stroke="#a8743a" stroke-width="6"/>'
    lab = f'<text x="{x}" y="{y - h / 2 + 8}" text-anchor="middle" {FONT} font-size="20" fill="#8a5a33">{label}</text>' if label else ""
    return f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="#e8b878" {O}/>' + flaps + lab


def forsale(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-120 M0 -110 H60" stroke="{K}" stroke-width="8"/>'
            f'<rect x="10" y="-104" width="100" height="56" rx="6" fill="#fff" {O4}/>'
            f'<text x="60" y="-82" text-anchor="middle" {FONT} font-size="18" fill="#ef4b3c">FOR</text>'
            f'<text x="60" y="-60" text-anchor="middle" {FONT} font-size="18" fill="#ef4b3c">SALE</text></g>')


def flashlight(x, y, s=1, rot=0, beam=True):
    """a flashlight held at (x, y), shining towards rot degrees (0 = right)"""
    b = f'<path d="M40 -10 L220 -70 L220 70 L40 10 Z" fill="#fff6a8" fill-opacity=".7"/>' if beam else ""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + b
            + f'<rect x="-40" y="-12" width="60" height="24" rx="6" fill="#ef4b3c" {O4}/><path d="M20 -12 L44 -20 V20 L20 12 Z" fill="#ffd23f" {O4}/></g>')


def bulb(x, y, s=1):
    return part("twinkle", f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-10" r="32" fill="#fff36b" {O4}/>'
                f'<rect x="-14" y="18" width="28" height="20" rx="4" fill="#c9ced6" {O4}/><path d="M-8 -6 Q0 6 8 -6" fill="none" stroke="#e0a030" stroke-width="4"/>'
                f'<path d="M-50 -10 h-16 M50 -10 h16 M0 -56 v-16 M-36 -46 l-12 -12 M36 -46 l12 -12" stroke="#e0a030" stroke-width="5" stroke-linecap="round"/></g>')


def shelves(x, y, w=220):
    """an empty wall of shelves, bottom-left x, y"""
    return (f'<rect x="{x}" y="{y - 260}" width="{w}" height="260" fill="#c98a4b" {O}/>'
            + "".join(f'<rect x="{x + 10}" y="{y - 250 + k * 84}" width="{w - 20}" height="74" fill="#f2d9b0" {O4}/>' for k in range(3)))


def rake(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 L120 -240" stroke="{K}" stroke-width="12" stroke-linecap="round"/><path d="M0 0 L120 -240" stroke="#c98a4b" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M-40 -10 L40 20 M-34 -8 l-8 18 M-14 0 l-8 18 M6 8 l-8 18 M26 14 l-8 18" stroke="{K}" stroke-width="6" stroke-linecap="round"/></g>')


def clutter(y=560):
    """Bonk's collections all over the floor"""
    return (balls(80, y, 6) + comics(200, y, 5) + bunny(300, y, .7, "#8fd3ff") + balls(420, y, 4) + bunny(520, y, .6, "#ffb3d9", flip=True)
            + comics(560, y - 0, 3, 60))


def bonkroom(crowded=True, night=False):
    """Bonk's little room: wall, floor, a window (stars at night), and piles of his collections on shelves"""
    g = room("#2b3a66" if night else "#ffe9c4", "#d9a066", 470)
    g += f'<rect x="360" y="70" width="160" height="130" fill="{"#1f2a50" if night else "#bfe9ff"}" {O}/><path d="M440 70 V200 M360 135 H520" stroke="{K}" stroke-width="5"/>'
    if night:
        g += stars([(390, 100, .7), (480, 160, .6)])
    if crowded:
        g += (f'<rect x="40" y="120" width="200" height="16" fill="#c98a4b" {O4}/><rect x="40" y="230" width="200" height="16" fill="#c98a4b" {O4}/>'
              + balls(90, 120, 6, 11) + comics(190, 120, 4, 70) + bunny(90, 230, .55, "#ffb3d9") + balls(190, 230, 5, 11))
    return g


def bonkhouse(x, y, s=1, c="#ff9fb0"):
    """Bonk's little house"""
    return house(x, y, int(150 * s), int(120 * s), c, "#7c4dff", "#ffd23f")


P = {}

# cover: Bonk packing his things into boxes
P["cover"] = svg("#ffe9c4", room("#ffe9c4", "#d9a066", 470) + box(150, 560, 140, 100, True, "BALLS") + balls(150, 480, 5, 11)
    + box(450, 560, 140, 100, True, "COMICS") + comics(450, 474, 3, 70)
    + mon("bonk", 300, 590, .7, ((-60, -170), (60, -170)), "happy", held=bunny(0, -110, .7)))

# p3 Bonk's house is filled from corner to corner.
P["p3"] = svg("#ffe9c4", bonkroom() + clutter(560) + balls(330, 480, 5) + comics(440, 490, 6, 70)
    + mon("bonk", 260, 520, .6, OUT, "surprised"))

# p4 "There's no more room for my tennis ball collection! ... comic book collection. ... stuffed bunnies!"
P["p4"] = svg("#ffe9c4", bonkroom() + mon("bonk", 300, 560, .75, UP, "upset") + clutter(590) + lines(170, 220, 3, 200) + lines(430, 220, 3, -20))

# p5 "There is a big house across town," says Jupe. "Maybe you could move."
P["p5"] = svg("#dff3ff", street("#dff3ff", 470) + house(300, 470, 260, 190, "#ffb36b", "#ef6f6c", "#7c4dff") + forsale(260, 470, 1)
    + mon("jupe", 110, 590, .55, ((-80, -100), (150, -230)), "happy") + mon("bonk", 210, 590, .55, DOWN, "look"))

# p6 "But I like my little house ... next door to my friends ... secret hiding places ... a creaky floor."
P["p6"] = svg("#dff3ff", yard("#dff3ff", 440) + house(20, 440, 150, 120, "#9be0c8", "#3fbf7f", "#2f9be1") + bonkhouse(225, 440)
    + house(430, 440, 150, 120, "#d9c2f0", "#7c4dff", "#ef4b3c") + sidewalk(450, 30)
    + rake(470, 560, .7) + mon("lurk", 470, 590, .5, ((-80, -100), (30, -200)), "happy") + mon("bonk", 300, 590, .55, OUT, "happy"))

# p7 "That's true," says Jupe. "But the big house will have space for all your collections."
P["p7"] = svg("#ffe9c4", room("#ffe9c4", "#d9a066", 470) + think(390, 140, 300, 200, f'<g transform="translate(390 140) scale(.6)">{shelves(-110, 130, 220) + balls(-50, -36, 4, 9) + comics(50, -36, 3, 50)}</g>', (470, 300))
    + mon("jupe", 160, 590, .6, ((-120, -200), (110, -200)), "happy") + mon("bonk", 440, 590, .6, DOWN, "look", flip=True))

# p8 "Hmm," says Bonk. "I do like my collections." "Maybe moving is a good idea."
P["p8"] = svg("#dff3ff", yard("#dff3ff", 440) + bonkhouse(380, 440, 1.2) + sidewalk(450, 30)
    + mon("lurk", 140, 600, .7, DOWN, "happy") + mon("bonk", 330, 590, .6, ((-80, -100), (40, -250)), "look"))

# p9 The monsters help Bonk pack everything into boxes. They move the boxes to the new house.
P["p9"] = svg("#ffe9c4", room("#ffe9c4", "#d9a066", 470) + box(110, 560, 130, 90, True) + bunny(110, 480, .55)
    + mon("lurk", 300, 600, .7, ((-60, -170), (60, -170)), "happy", held=box(0, -130, 130, 90))
    + mon("jupe", 480, 590, .5, FRONT, "happy", held=comics(0, -130, 3, 70)) + mon("uzzle", 190, 600, .42, UP, "happy"))

# p10 "Now you have plenty of space," says Jupe.
P["p10"] = svg("#fff6e0", room("#fff6e0", "#e8c38a", 450) + shelves(40, 450, 240) + box(360, 560, 120, 80) + box(480, 560, 110, 80) + box(420, 480, 110, 80)
    + mon("jupe", 150, 590, .55, OUT, "happy") + mon("bonk", 290, 590, .45, DOWN, "look"))

# p11 That night, Bonk looks for secret hiding places, jumps on the floors to see if they are creaky ... "This is no good."
P["p11"] = svg("#2b3a66", room("#c9b7e8", "#b8956a", 470) + f'<rect x="380" y="60" width="160" height="130" fill="#1f2a50" {O}/>' + stars([(420, 100, .7), (500, 150, .6)])
    + box(500, 560, 110, 80) + mon("bonk", 260, 500, .6, ((-100, -200), (150, -200)), "upset", held=flashlight(150, -200, 1.3, 10))
    + lines(260, 560, 3, 90, 30) + part("twinkle", f'<path d="M170 540 q-20 -30 0 -50 M350 540 q20 -30 0 -50" fill="none" stroke="{K}" stroke-width="5"/>'))

# p12 That night, Bonk has a thought.
P["p12"] = svg("#c9b7e8", room("#c9b7e8", "#b8956a", 470) + f'<rect x="40" y="60" width="140" height="110" fill="#1f2a50" {O}/>' + stars([(80, 90, .6), (140, 130, .6)])
    + think(420, 140, 220, 160, bulb(420, 150, 1.1), (300, 230)) + mon("bonk", 300, 620, .85, ((-80, -100), (40, -270)), "look"))

# p13 He takes bags of tennis balls to Lurk's, comic books to Uzzle's, baskets of stuffed bunnies to Jupe's house.
P["p13"] = svg("#2b3a66", f'<rect width="600" height="600" fill="#2b3a66"/>' + moon(500, 80, 36) + stars([(80, 70, .7), (260, 50, .6), (380, 110, .6)])
    + house(20, 420, 170, 140, "#9be0c8", "#3fbf7f", "#2f9be1") + house(250, 420, 170, 140, "#d9c2f0", "#7c4dff", "#ef4b3c")
    + f'<rect y="420" width="600" height="190" fill="#7a8a6a" {O}/>' + balls(90, 440, 6) + comics(330, 440, 4, 70)
    + wagon(240, 570, .55) + box(330, 520, 110, 70, True) + bunny(310, 470, .5) + bunny(350, 470, .5, "#ffb3d9")
    + mon("bonk", 470, 580, .55, ((-80, -100), (150, -160)), "happy", flip=True))

# p14 Bonk moves everything else back to his old house. "Now I have space," says Bonk.
P["p14"] = svg("#ffe9c4", room("#ffe9c4", "#d9a066", 470) + f'<rect x="380" y="70" width="140" height="120" fill="#1f2a50" {O}/>' + stars([(420, 110, .6), (490, 150, .5)])
    + box(130, 560, 130, 90) + mon("bonk", 330, 590, .62, FRONT, "happy", held=box(0, -140, 120, 80, True) + f'<circle cx="0" cy="-226" r="30" fill="#ff8a1f" {O4}/><path d="M-30 -226 H30 M0 -256 V-196" stroke="{K}" stroke-width="3"/>'))

# p15 In the morning, the monsters have surprises: tennis balls, comic books and stuffed bunnies ... and Bonk next door again.
P["p15"] = svg("#dff3ff", yard("#dff3ff", 440) + sun(520, 80, 40)
    + balls(120, 600, 6) + mon("lurk", 120, 520, .55, ((-80, -100), (90, -260)), "happy")
    + comics(330, 600, 3, 70) + mon("uzzle", 300, 540, .45, FRONT, "happy", held=f'<rect x="-50" y="-190" width="100" height="70" rx="6" fill="#ffd23f" {O4}/>')
    + mon("jupe", 480, 560, .5, FRONT, "proud", held=bunny(0, -110, .6)) + heart(540, 300, .5))

# p16 "Welcome home, Bonk!"
P["p16"] = svg("#dff3ff", yard("#dff3ff", 440) + bonkhouse(210, 440, 1.2) + sidewalk(450, 30)
    + mon("bonk", 330, 470, .45, UP, "happy") + mon("lurk", 480, 600, .62, UP, "happy") + mon("jupe", 90, 590, .5, UP, "happy") + mon("uzzle", 220, 600, .42, UP, "happy"))

save("monster-moving-day", P)

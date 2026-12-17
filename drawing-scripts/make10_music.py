"""Monster Music — new pictures for Picture books 10th part 2 (our own drawings, not the book's).
Jupe (purple) and Lurk (green) are the monster friends of the earlier sites (b10lib.mon); the store owner is
Snag in a shirt and tie, and the other shoppers are Bonk and Uzzle. Borrowed, unchanged: shop front from the
shared library; the light pet dog is the library standdog.
New: a toy piano, a grand piano with an open lid, a tall (upright) piano, a piano bench, a SALE sign, a moving
truck, a tie, music swirls.
Moving parts: eyes blink, tails wag, music notes twinkle, the swirls drift, mouths talk. The sun never moves."""
from b10lib import *


def keys(x, y, w, n, h=34):
    """a row of piano keys, top-left x, y"""
    kw = w / n
    white = "".join(f'<rect x="{x + i * kw:.1f}" y="{y}" width="{kw:.1f}" height="{h}" fill="#fff" stroke="{K}" stroke-width="3"/>' for i in range(n))
    black = "".join(f'<rect x="{x + (i + .7) * kw:.1f}" y="{y}" width="{kw * .6:.1f}" height="{h * .6:.1f}" fill="{K}"/>' for i in range(n - 1) if i % 7 not in (2, 6))
    return white + black


def toypiano(x, y, s=1, c="#ef4b3c"):
    """a little toy piano on short legs, bottom middle x, y"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 0 V-40 M90 0 V-40" stroke="{K}" stroke-width="12"/>'
            f'<rect x="-110" y="-100" width="220" height="64" rx="10" fill="{c}" {O}/>' + keys(-96, -96, 192, 12, 30) + '</g>')


def grandpiano(x, y, s=1, c="#3d2b1f", open_=True):
    """a grand piano seen from the front-left, keyboard facing us, bottom middle x, y"""
    lid = f'<path d="M-150 -170 L60 -330 L200 -190 Z" fill="{c}" {O}/><path d="M40 -180 L60 -320" stroke="{K}" stroke-width="5"/>' if open_ else ""
    return (f'<g transform="translate({x} {y}) scale({s})">' + lid
            + f'<path d="M-160 -170 H170 Q230 -170 220 -120 Q210 -100 170 -100 H-160 Z" fill="{c}" {O}/>'
            f'<rect x="-160" y="-110" width="330" height="40" fill="{c}" {O}/>' + keys(-150, -106, 300, 16, 28)
            + f'<path d="M-140 -70 V0 M150 -70 V0 M60 -70 V-10" stroke="{K}" stroke-width="14"/></g>')


def tallpiano(x, y, s=1, c="#6b4a33"):
    """an upright piano, bottom middle x, y"""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-140" y="-300" width="280" height="300" rx="10" fill="{c}" {O}/>'
            f'<rect x="-120" y="-280" width="240" height="110" rx="6" fill="#8a6448" {O4}/>'
            f'<rect x="-40" y="-260" width="80" height="60" fill="#fff" {O4}/><path d="M-30 -245 H30 M-30 -230 H30 M-30 -215 H30" stroke="{K}" stroke-width="3"/>'
            f'<rect x="-150" y="-170" width="300" height="20" fill="{c}" {O4}/>' + keys(-140, -150, 280, 16, 30)
            + f'<rect x="-140" y="-120" width="280" height="120" fill="{c}" {O4}/></g>')


def bench(x, y, w=150, c="#6b4a33"):
    return f'<rect x="{x - w / 2}" y="{y - 70}" width="{w}" height="22" rx="6" fill="{c}" {O}/><path d="M{x - w / 2 + 14} {y - 50} V{y} M{x + w / 2 - 14} {y - 50} V{y}" stroke="{K}" stroke-width="12"/>'


def salesign(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-70" y="-34" width="140" height="68" rx="6" fill="#fff" {O}/>'
            f'<text x="0" y="14" text-anchor="middle" {FONT} font-size="38" fill="#ef4b3c">SALE!</text></g>')


def tie(c="#ef4b3c"):
    """a shirt collar and tie for mon(over=...) (body coordinates)"""
    return (f'<path d="M-40 -222 L0 -200 L40 -222 L30 -190 L0 -196 L-30 -190 Z" fill="#fff" {O4}/>'
            f'<path d="M-10 -198 H10 L16 -120 L0 -100 L-16 -120 Z" fill="{c}" {O4}/>')


def music(pts, c="#7c4dff"):
    return notes([(x, y, s) for x, y, s in pts], c)


def swirl(x, y, s=1, c="#fff6c8"):
    """a ribbon of sound floating up from the piano"""
    return part("drift", f'<path transform="translate({x} {y}) scale({s})" d="M0 0 Q60 -60 20 -120 Q-20 -180 50 -240" fill="none" stroke="{c}" stroke-width="22" stroke-linecap="round" opacity=".9"/>')


def homeroom():
    return (room("#fff6c8", "#ffc9d6", 460) + f'<rect x="420" y="60" width="140" height="130" fill="#bfe9ff" {O}/><path d="M490 60 V190 M420 125 H560" stroke="{K}" stroke-width="5"/>'
            + f'<path d="M400 50 H450 V200 H400 Z" fill="#2f6fd0" {O4}/><path d="M580 50 H530 V200 H580 Z" fill="#2f6fd0" {O4}/>')


def store():
    """inside the piano store"""
    return (f'<rect width="600" height="600" fill="#ffd9a8"/><rect y="430" width="600" height="180" fill="#6fc9c9" {O}/>'
            + salesign(470, 70, .9) + potplant(60, 430, .7))


def truck(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-180" y="-200" width="260" height="170" rx="10" fill="#3fbfd8" {O}/>'
            f'<path d="M80 -150 H150 Q180 -150 190 -110 V-30 H80 Z" fill="#3fbfd8" {O}/><rect x="104" y="-138" width="56" height="44" rx="6" fill="#cfeaff" {O4}/>'
            f'<circle cx="-110" cy="-30" r="30" fill="{K}"/><circle cx="130" cy="-30" r="30" fill="{K}"/><circle cx="-110" cy="-30" r="12" fill="#ccc"/><circle cx="130" cy="-30" r="12" fill="#ccc"/></g>')


P = {}

# cover: Jupe plays her toy piano
P["cover"] = svg("#fff6c8", homeroom() + standdog(110, 560, .55) + toypiano(330, 580, 1.1)
    + mon("jupe", 330, 520, .6, ((-90, -140), (90, -140)), "happy") + music([(220, 140, 1), (420, 120, .9), (500, 220, 1)]))

# p3 Jupe has a toy piano. She plinks and plunks. She makes up her own songs.
P["p3"] = svg("#fff6c8", homeroom() + mon("jupe", 300, 520, .62, ((-100, -140), (100, -140)), "happy") + toypiano(300, 590, 1.3)
    + music([(160, 120, 1), (440, 110, .9), (520, 250, 1)]))

# p4 "You make beautiful music," says Lurk as he sings along. "Thank you," says Jupe. "You do, too."
P["p4"] = svg("#fff6c8", homeroom() + mon("lurk", 200, 600, .75, UP, "surprised") + mon("jupe", 430, 540, .5, ((-90, -140), (90, -140)), "happy")
    + toypiano(430, 590, .9) + music([(120, 100, 1), (300, 120, 1.1), (520, 250, .9)], "#ef4b3c"))

# p5 One day, Jupe and Lurk see a piano in a store window. "I wish I had a real piano," says Jupe.
P["p5"] = svg("#dff3ff", street("#dff3ff", 480) + shop(60, 480, 480, 360, "#ffd9a8", "#7c4dff", "PIANOS", "", "#2f9be1")
    + f'<g transform="translate(240 410) scale(.38)">{grandpiano(0, 0, 1)}</g>' + salesign(330, 200, .6)
    + mon("lurk", 130, 600, .62, DOWN, "happy") + mon("jupe", 420, 600, .5, ((-150, -230), (80, -100)), "look"))

# p6 "Let's see if you can try it out," says Lurk. Jupe and Lurk go into the store.
P["p6"] = svg("#ffd9a8", store() + tallpiano(450, 450, .8) + f'<rect x="20" y="120" width="120" height="310" fill="#bfe9ff" {O}/>'
    + mon("lurk", 140, 600, .65, ((-80, -100), (150, -200)), "happy") + mon("jupe", 300, 600, .5, DOWN, "happy"))

# p7 There are pianos everywhere. But the store is quiet. There is no music.
P["p7"] = svg("#ffd9a8", store() + f'<g transform="translate(190 480) scale(.45)">{grandpiano(0, 0, 1)}</g>' + tallpiano(460, 440, .5)
    + f'<g transform="translate(330 575) scale(.4)">{grandpiano(0, 0, 1)}</g>'
    + mon("lurk", 70, 600, .5, DOWN, "look") + mon("jupe", 540, 600, .4, DOWN, "look"))

# p8 Jupe picks out a grand piano. She slides onto the bench. She plinks and plunks. Lurk begins to sing along.
P["p8"] = svg("#ffd9a8", store() + mon("jupe", 380, 500, .45, ((-100, -140), (100, -140)), "happy") + grandpiano(390, 560, .75, open_=False) + bench(380, 600, 160)
    + mon("lurk", 140, 600, .7, UP, "surprised") + swirl(200, 250, 1) + music([(260, 120, 1), (330, 80, .9), (470, 160, 1)]))

# p9 Monster shoppers come over to the grand piano. "I'll buy it!" says one monster.
P["p9"] = svg("#ffd9a8", store() + mon("jupe", 300, 470, .4, ((-100, -140), (100, -140)), "happy") + grandpiano(300, 530, .7, open_=False)
    + mon("uzzle", 90, 600, .5, ((-80, -100), (150, -260)), "happy") + mon("bonk", 500, 600, .5, OUT, "surprised")
    + music([(220, 100, 1), (380, 80, .9)]))

# p10 Jupe and Lurk move to a tall piano. Jupe slides onto the bench. She plinks and plunks. Lurk sings along.
P["p10"] = svg("#ffd9a8", store() + tallpiano(380, 480, .85) + mon("jupe", 380, 540, .45, ((-90, -150), (90, -150)), "happy") + bench(380, 590, 170)
    + mon("lurk", 140, 600, .7, UP, "surprised") + music([(200, 110, 1), (300, 90, .9), (520, 160, 1)]))

# p11 "That's the piano for me!" says another monster.
P["p11"] = svg("#ffd9a8", store() + tallpiano(200, 430, .7) + mon("jupe", 200, 480, .38, ((-90, -150), (90, -150)), "happy")
    + mon("snag", 450, 600, .6, ((-150, -230), (80, -100)), "happy", over=tie("#ffd23f")) + mon("bonk", 120, 600, .45, FRONT, "happy")
    + music([(330, 120, 1), (120, 80, .8)]))

# p12 This time, the storeowner talks to Jupe. "Your music is helping me sell pianos ... you can earn your own piano."
P["p12"] = svg("#ffd9a8", store() + mon("lurk", 120, 600, .65, DOWN, "happy") + mon("jupe", 260, 600, .5, DOWN, "surprised")
    + mon("snag", 450, 600, .62, ((-150, -220), (80, -100)), "happy", over=tie()))

# p13 Every day, Jupe plays a piano, and Lurk sings along.
P["p13"] = svg("#ffd9a8", store() + mon("uzzle", 90, 440, .4, UP, "happy") + mon("bonk", 520, 440, .4, UP, "happy")
    + mon("jupe", 380, 500, .45, ((-100, -140), (100, -140)), "happy") + grandpiano(390, 560, .75, open_=False)
    + mon("lurk", 150, 600, .65, UP, "surprised") + swirl(240, 260, 1) + music([(300, 90, 1), (330, 190, .9)]))

# p14 Soon, Jupe earns her very own piano!
P["p14"] = svg("#dff3ff", street("#dff3ff", 470) + sun(520, 80, 38) + truck(380, 460, .9) + tallpiano(150, 470, .55)
    + mon("jupe", 330, 600, .55, UP, "happy"))

# p15 "What will you do with your toy piano?" asks Lurk. "Hmm . . . ," says Jupe. "I'd like to give it to you."
P["p15"] = svg("#fff6c8", homeroom() + tallpiano(170, 460, .65) + toypiano(330, 590, .8)
    + mon("jupe", 200, 600, .5, ((-80, -100), (150, -160)), "happy") + mon("lurk", 470, 600, .7, DOWN, "surprised", flip=True))

# p16 Now, Jupe and Lurk plink and plunk and sing . . . together!
P["p16"] = svg("#fff6c8", homeroom() + tallpiano(170, 460, .65) + mon("jupe", 170, 520, .4, ((-90, -150), (90, -150)), "happy")
    + mon("lurk", 420, 540, .5, ((-90, -140), (90, -140)), "happy") + toypiano(420, 590, .9)
    + music([(300, 110, 1), (480, 120, .9), (100, 120, .9)]) + heart(300, 230, .6))

save("monster-music", P)

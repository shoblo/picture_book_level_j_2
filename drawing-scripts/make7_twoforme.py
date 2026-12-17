"""Two for Me, One for You — new pictures for Picture books 7th.
Justin (roster sam, green-and-white zigzag top) and his little brother Eric (roster billy, small, in orange
dungarees), with Mom (roster mom, teal cardigan).  A blue toy chest; Justin's pile always on the left on a
green rug, Eric's on the right on a yellow rug.  Toys: little cars, crayons, stacked blocks, books, marbles in
a jar and board-game boxes.  The last page: Mom gives Eric the bigger pile and Justin is mad.
Borrowed: crayon (make5_neighborhood.py), book (make7_library.py), marble (make7_sinkfloat.py).
Moving parts: eyes blink, marbles twinkle, cars bob, Justin's arms wave."""
from b7lib import *

crayon = borrow7("make5_neighborhood.py", ["crayon"])["crayon"]
book = borrow7("make7_library.py", ["book"])["book"]
marble = borrow7("make7_sinkfloat.py", ["marble"])["marble"]

ZIG = "".join(f'<path d="M-66 {yy} l22 -14 l22 14 l22 -14 l22 14 l22 -14 l22 14" fill="none" stroke="#fff" stroke-width="7"/>' for yy in (-340, -300))
DUNG = f'<path d="M-56 -330 H56 V-200 H-56 Z" fill="#ff8a1f" {O4}/><path d="M-46 -330 V-380 M46 -330 V-380" stroke="#ff8a1f" stroke-width="14"/>'

def justin(x, y, s=.55, expr="happy", wave=False, over=""):
    return person("sam", x, y, s, expr, wave=wave, over=ZIG + over, colors=dict(shirt="#3fae49", pants="#3d4b5c", shoes="#2f9be1"))

def eric(x, y, s=.42, expr="happy", wave=False, over=""):
    return person("billy", x, y, s, expr, wave=wave, over=DUNG + over, colors=dict(shirt="#7cc7ff", pants="#ff8a1f", shoes="#3d4b5c"))

def mom(x, y, s=.62, expr="happy", wave=False, over=""):
    return person("mom", x, y, s, expr, wave=wave, over=over, colors=dict(shirt="#2ec4b6", pants="#3f6fb5", shoes="#ef4b3c"))

def toycar(x, y, s=1, c="#ef3b2c"):
    return part("bob", f'<g transform="translate({x} {y}) scale({s})"><path d="M-44 0 V-20 Q-30 -48 0 -48 Q30 -48 40 -20 H48 V0 Z" fill="{c}" {O4}/><path d="M-22 -22 Q-14 -40 0 -40 V-22 Z" fill="#dff3ff" {O4}/>'
                f'<circle cx="-24" cy="2" r="11" fill="#3d4b5c" {O4}/><circle cx="26" cy="2" r="11" fill="#3d4b5c" {O4}/></g>')

def block(x, y, c, letter=""):
    return f'<rect x="{x - 26}" y="{y - 52}" width="52" height="52" rx="6" fill="{c}" {O4}/>' + (text(x, y - 14, letter, 30, "#fff") if letter else "")

def blockstack(x, y, n):
    """n blocks stacked as a pyramid (10 = 4+3+2+1, 6 = 3+2+1), otherwise one row"""
    cols = ("#ef3b2c", "#2f9be1", "#ffd23f", "#3fae49", "#7c4dff")
    rows = {10: (4, 3, 2, 1), 6: (3, 2, 1)}.get(n, (n,))
    g, k = "", 0
    for r, cnt in enumerate(rows):
        for i in range(cnt):
            g += block(x + (i - (cnt - 1) / 2) * 54, y - r * 52, cols[k % 5], "ABCDEFGHIJ"[k % 10])
            k += 1
    return g

def jar(x, y, n, s=1):
    r = random.Random(n)
    inside = "".join(marble(x + r.randint(-40, 40) * s, y - 30 * s - r.randint(0, 90) * s * min(1, n / 40), .4 * s) for _ in range(min(n, 26)))
    return (f'<path d="M{x - 60 * s} {y - 150 * s} V{y - 10 * s} Q{x} {y + 10 * s} {x + 60 * s} {y - 10 * s} V{y - 150 * s}" fill="#e8f6ff" fill-opacity=".6" {O}/>' + part("twinkle", inside)
            + f'<rect x="{x - 66 * s}" y="{y - 170 * s}" width="{132 * s}" height="24" rx="8" fill="#ef3b2c" {O4}/>')

def gamebox(x, y, c, w=150, h=34):
    return f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" rx="4" fill="{c}" {O4}/><path d="M{x - w / 2 + 14} {y - h / 2} h40" stroke="#fff" stroke-width="6"/><circle cx="{x + w / 2 - 24}" cy="{y - h / 2}" r="8" fill="#fff"/>'

def toychest(x, y, s=1, full=True):
    spill = (f'<g>{toycar(-40, -150, .7, "#2f9be1")}{book(30, -160, "#7c4dff", "", 70, 20, -20)}{crayon(60, -170, 50, "#ffd23f")}{marble(-70, -170, .5)}</g>' if full else "")
    return (f'<g transform="translate({x} {y}) scale({s})">{spill}<rect x="-110" y="-150" width="220" height="150" rx="10" fill="#2f6fb5" {O}/>'
            f'<rect x="-120" y="-170" width="240" height="30" rx="10" fill="#3f86d0" {O}/>' + text(0, -60, "TOYS", 40, "#ffd23f") + '</g>')

def playroom(wall="#fff1d6"):
    return (room(wall, "#d9b27a", 430, None) + "".join(f'<path d="M{x} 430 L{x - 60} 600" stroke="#c49a5e" stroke-width="3"/>' for x in range(60, 700, 110))
            + f'<rect x="440" y="70" width="120" height="110" fill="#cfeaff" {O}/><path d="M500 70 V180 M440 125 H560" stroke="{K}" stroke-width="5"/>')

def rugs():
    return f'<ellipse cx="160" cy="550" rx="140" ry="44" fill="#8fd16a" {O}/><ellipse cx="440" cy="550" rx="140" ry="44" fill="#ffd23f" {O}/>'

def piles(left, right, jexp="excited", eexp="sad"):
    """the two kids stand on the floor behind their rugs; the piles sit on the rugs in front of them"""
    return playroom() + justin(120, 520, .5, jexp) + eric(470, 520, .4, eexp) + rugs() + left + right

P = {}
# cover: Justin holds two cars, Eric has one
P["cover"] = svg("#fff1d6", playroom() + toychest(300, 440, .7) + justin(170, 600, .6, "excited", over=toycar(-120, -230, .9) + toycar(100, -500, .9, "#2f9be1"), wave=True)
    + eric(450, 600, .5, "sad", over=toycar(100, -230, .9, "#3fae49")))

# p3 Justin wants all the toys for himself; Mom tells him to share with Eric
P["p3"] = svg("#fff1d6", playroom() + toychest(240, 470, .9) + justin(120, 600, .55, "mad")
    + mom(430, 600, .6, "happy", wave=True) + eric(540, 600, .38, "sad") + bubble(400, 70, "Share with Eric!", 30, "right"))

# p4 Mom tells Justin to split the toys into two piles (two empty rugs, a toy chest)
P["p4"] = svg("#fff1d6", playroom() + rugs() + toychest(300, 470, .7) + justin(170, 600, .5, "lookup") + eric(380, 600, .38, "happy") + mom(520, 600, .55, "happy", wave=True)
)

# p5 two cars in his pile, one car for Eric
P["p5"] = svg("#fff1d6", piles(toycar(110, 560, 1.1, "#ef3b2c") + toycar(220, 560, 1.1, "#2f9be1"), toycar(440, 560, 1.1, "#3fae49")))

# p6 five crayons for him, two for Eric
cr = ("#ef3b2c", "#2f9be1", "#ffd23f", "#3fae49", "#7c4dff")
P["p6"] = svg("#fff1d6", piles("".join(crayon(90 + k * 36, 555, 70, cr[k]) for k in range(5)), "".join(crayon(420 + k * 40, 555, 70, cr[k]) for k in range(2))))

# p7 ten blocks for him, two for Eric
P["p7"] = svg("#fff1d6", piles(blockstack(160, 575, 10), blockstack(440, 575, 2)))

# p8 five books for him, one for Eric
bc = ("#ef3b2c", "#2f9be1", "#ffd23f", "#3fae49", "#7c4dff")
P["p8"] = svg("#fff1d6", piles("".join(book(160, 570 - k * 26, bc[k], "", 130, 26) for k in range(5)), book(440, 565, "#ff8a1f", "", 130, 26)))

# p9 fifty marbles for him, fifteen for Eric
P["p9"] = svg("#fff1d6", piles(jar(160, 580, 50, 1.0), jar(440, 575, 15, .7)))

# p10 two games for him, one for Eric
P["p10"] = svg("#fff1d6", piles(gamebox(160, 575, "#ef3b2c") + gamebox(160, 541, "#7c4dff"), gamebox(440, 575, "#3fae49")))

# p11 Mom looks at both piles and says Eric can play with the bigger pile
big = blockstack(160, 550, 6) + toycar(70, 575, .8) + toycar(250, 575, .8, "#2f9be1") + book(160, 585, "#ffd23f", "", 120, 24)
P["p11"] = svg("#fff1d6", playroom() + justin(70, 520, .48, "lookup") + mom(300, 520, .56, "happy", wave=True) + eric(530, 520, .4, "excited")
    + rugs() + big + toycar(440, 560, .8, "#3fae49"))

# p12 Justin is mad: "You wouldn't be mad if the piles were equal," Mom says
P["p12"] = svg("#fff1d6", playroom() + justin(150, 600, .62, "mad") + mom(410, 600, .62, "happy") + eric(540, 600, .38, "excited", over=toycar(100, -230, .9))
    + thought(400, 120, 300, 140, blockstack(322, 160, 2) + text(400, 140, "=", 50, "#7c4dff") + blockstack(478, 160, 2), (420, 230)) + part("bob", text(80, 200, "Hmph!", 36, "#ef3b2c")))

save("two-for-me-one-for-you", P)

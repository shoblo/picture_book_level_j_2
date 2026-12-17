"""SuperZero — new pictures for Picture books 7th.
SuperZero is a grown-up hero (roster uncle) in a purple suit with an orange cape, a purple eye mask and a
big white "0" on his chest.  The class: Chris the new boy (roster ben, with a backpack), Marcus (leo),
Maria (mia), Julie (zoe), Pedro (kai), Yin (nina) and Ann (mia's build with her own hair and skin), plus the
teacher.  Props: a "100" on the board, a letter with a zero stamp and a calendar with every tenth day
circled, ten little pizzas, 0/10/100/1000 on the board, a flexing zero turning 1 into 10, a box of zero-
shaped doughnuts, an empty homework tray, and a party with balloons and hats.
Cape pieces are borrowed from make6_carlos.py.  Moving parts: eyes blink, the cape waves (wag), balloons
bob, confetti and stars twinkle."""
from b7lib import *

_c = borrow7("make6_carlos.py", ["cape_back", "cape_collar"])
cape_back, cape_collar = _c["cape_back"], _c["cape_collar"]

ANN_P = dict(ROSTER["mia"][0], hair="#8a4a1f")
ANN_SKIN = "#f2c9a0"

def mask(c="#7c4dff"):
    return f'<path fill-rule="evenodd" d="M-100 -34 Q0 -50 100 -34 L104 14 Q0 2 -104 14 Z M-56 -12 a20 16 0 1 0 40 0 a20 16 0 1 0 -40 0 M16 -12 a20 16 0 1 0 40 0 a20 16 0 1 0 -40 0" fill="{c}" {O4}/>'

def hero(x, y, s=.62, expr="happy", wave=False):
    emblem = f'<circle cx="0" cy="-300" r="50" fill="#ff8a1f" {O4}/><ellipse cx="0" cy="-300" rx="26" ry="36" fill="none" stroke="#fff" stroke-width="13"/>'
    return person("uncle", x, y, s, expr, wave=wave, hat=mask(), under=part("wag", cape_back("#ff8a1f", "#ffb86b"), "50% 0%"), over=cape_collar("#ff8a1f") + emblem,
                  colors=dict(shirt="#7c4dff", pants="#7c4dff", shoes="#ff8a1f"))

KIDS = {"chris": ("ben", dict(shirt="#2ec4b6", pants="#3d4b5c", shoes="#2b2b2b")), "marcus": ("leo", None), "maria": ("mia", None), "julie": ("zoe", None),
        "pedro": ("kai", None), "yin": ("nina", None)}

def kid_(name, x, y, s=.48, expr="happy", wave=False, over=""):
    if name == "ann":
        body = KD.fullkid(0, 0, 1, ANN_P, ANN_SKIN, expr=expr, wave=wave, colors=dict(shirt="#ffd23f", pants="#2f9be1", shoes="#ef4b3c"))
        return f'<g transform="translate({x} {y}) scale({s})">{body}{over}</g>'
    who, cols = KIDS[name]
    under = f'<rect x="-80" y="-390" width="160" height="150" rx="30" fill="#ef4b3c" {O4}/>' if name == "chris" else ""
    straps = f'<path d="M-46 -380 V-290 M46 -380 V-290" stroke="#ef4b3c" stroke-width="14" stroke-linecap="round"/>' if name == "chris" else ""
    return person(who, x, y, s, expr, wave=wave, over=straps + over, under=under, colors=cols)

def ann_bust(x, y, s=1, expr="happy"):
    return KD.kid(ANN_P, ANN_SKIN, expr, x, y, s)

def classroom(board_txt="", size=90, floor="#e8c99a"):
    return (f'<rect width="600" height="600" fill="#fff1d6"/><rect y="470" width="600" height="130" fill="{floor}"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
            f'<rect x="120" y="50" width="360" height="190" rx="10" fill="#2f6f4a" stroke="#a0683a" stroke-width="14"/>' + (text(300, 145 + size * .35, board_txt, size, "#fff") if board_txt else ""))

def letter(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-40" width="120" height="80" fill="#fff" {O4}/><path d="M-60 -40 L0 6 L60 -40" fill="none" stroke="{K}" stroke-width="4"/>'
            f'<rect x="26" y="-34" width="26" height="30" fill="#ff8a1f" {O4}/><ellipse cx="39" cy="-19" rx="7" ry="10" fill="none" stroke="#fff" stroke-width="4"/></g>')

def calendar10(x, y):
    cells = ""
    for i in range(30):
        cx, cy = -105 + (i % 6) * 42, -60 + (i // 6) * 32
        cells += text(cx, cy + 8, str(i + 1), 18, K)
        if (i + 1) % 10 == 0:
            cells += f'<circle cx="{cx}" cy="{cy + 2}" r="16" fill="none" stroke="#ef3b2c" stroke-width="4"/>'
    return f'<g transform="translate({x} {y})"><rect x="-130" y="-110" width="260" height="220" rx="10" fill="#fff" {O4}/><rect x="-130" y="-110" width="260" height="34" rx="10" fill="#7c4dff" {O4}/>{cells}</g>'

def donut(x, y, s=1, icing="#ff8fb1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><circle r="40" fill="#d99a52" {O4}/><circle r="34" fill="{icing}"/><circle r="14" fill="#fff1d6" {O4}/>'
            + "".join(f'<path d="M{dx} {dy} l6 3" stroke="{c}" stroke-width="4" stroke-linecap="round"/>' for dx, dy, c in ((-22, -12, "#2f9be1"), (14, -24, "#ffd23f"), (20, 10, "#3fbf7f"), (-16, 18, "#7c4dff"))) + '</g>')

def tray(x, y, w=200):
    return f'<path d="M{x - w / 2} {y} L{x - w / 2 + 16} {y - 50} H{x + w / 2 - 16} L{x + w / 2} {y} Z" fill="#7cc7ff" {O}/>'

def table_(x=300, y=560, w=420):
    return table(x, y, w, 90, "#c98a4b")

P = {}
# cover: SuperZero waves; Chris and Maria cheer
P["cover"] = svg("#fff1d6", classroom("100") + kid_("maria", 110, 600, .46, "excited", wave=True) + hero(300, 600, .6, "happy", wave=True) + kid_("chris", 490, 600, .46, "excited") + confetti(20, 4, 20, 260))

# p3 "Today is the 100th day of school!" "SuperZero is coming!" the class yells
P["p3"] = svg("#fff1d6", classroom("100") + person("teacher", 90, 600, .56, "happy", wave=True)
    + "".join(cut_below(bust(w, x, 520, .4, "excited"), 600, f"b3{x}") for w, x in (("leo", 230), ("zoe", 330), ("kai", 430), ("nina", 530)))
    + bubble(410, 300, "SuperZero is coming!", 26, "left"))

# p4 "What's so great about SuperZero?" Chris asks; he is new and has a backpack
P["p4"] = svg("#fff1d6", classroom("?", 110) + kid_("chris", 210, 600, .5, "lookup") + kid_("maria", 430, 600, .5, "smile") + bubble(330, 290, "What's so great?", 30, "left"))

# p5 Marcus: SuperZero writes us letters every ten days
P["p5"] = svg("#fff1d6", classroom() + calendar10(300, 150) + kid_("marcus", 180, 600, .58, "excited", over=letter(130, -260, .9)) + letter(450, 400, 1.2))

# p6 Maria: SuperZero brings ten little pizzas
pz = "".join(pizza(170 + (i % 5) * 65, 450 + (i // 5) * 50, .25) for i in range(10))
P["p6"] = svg("#fff1d6", classroom("10", 110) + table_(300, 600, 440) + kid_("maria", 480, 600, .5, "excited", wave=True) + pz)

# p7 Julie: SuperZero knows everything about zero
P["p7"] = svg("#fff1d6", classroom() + text(300, 120, "0   10", 56, "#fff") + text(300, 210, "100   1000", 56, "#fff") + kid_("julie", 300, 600, .58, "excited", wave=True))

# p8 Pedro: SuperZero makes other numbers stronger: a zero joins a 1 and makes 10
P["p8"] = svg("#fff1d6", classroom() + text(170, 180, "1", 100, "#fff") + text(225, 170, "+", 56, "#ffd23f") + text(285, 180, "0", 100, "#ff8a1f") + text(340, 170, "=", 56, "#ffd23f")
    + part("pulse", text(410, 180, "10", 100, "#fff")) + kid_("pedro", 300, 600, .58, "excited", wave=True))

# p9 Yin: SuperZero brings doughnuts shaped like zeros
dn = "".join(donut(190 + (i % 4) * 75, 470 + (i // 4) * 50, .7, c) for i, c in enumerate(("#ff8fb1", "#ffd23f", "#7cc7ff", "#7c4dff", "#3fbf7f", "#ff8fb1", "#ffd23f", "#7cc7ff")))
P["p9"] = svg("#fff1d6", classroom("0 0 0", 90) + table_(300, 600, 440) + f'<rect x="140" y="430" width="320" height="120" rx="8" fill="#ffe0f0" {O}/>' + dn + kid_("yin", 520, 600, .46, "excited"))

# p10 Ann: SuperZero gives us zero homework: the homework tray is empty
P["p10"] = svg("#fff1d6", classroom("homework: 0", 44) + table_(240, 600, 340) + tray(240, 510, 220) + kid_("ann", 470, 600, .56, "excited", wave=True))

# p11 SuperZero comes in: "100 has two zeros in it!"
P["p11"] = svg("#fff1d6", classroom() + text(200, 180, "1", 120, "#fff") + part("pulse", text(300, 180, "0", 120, "#ff8a1f") + text(400, 180, "0", 120, "#ff8a1f"))
    + hero(300, 600, .6, "excited", wave=True) + cut_below(bust("leo", 80, 520, .38, "excited"), 600, "b11a") + cut_below(ann_bust(520, 520, .38, "excited"), 600, "b11b"))

# p12 Chris: SuperZero throws a party!
P["p12"] = svg("#fff1d6", classroom("100!", 100) + balloons([(60, 120, "#ff8a1f"), (540, 110, "#7c4dff")]) + confetti(26, 9, 20, 300)
    + kid_("chris", 120, 600, .46, "excited", wave=True, over=f'<g transform="translate(0 -470)">{partyhat("#ff5fa2", "#ffd23f")}</g>')
    + hero(300, 600, .56, "excited") + kid_("yin", 470, 600, .42, "excited", over=f'<g transform="translate(0 -470)">{partyhat("#2ec4b6", "#fff")}</g>'))

save("superzero", P)

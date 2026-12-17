"""The 100th Day Project — new pictures for Picture books 10th part 2 (our own drawings, not the book's).
Leticia, her mother, her brother, her teacher and classmates are new roster people with our own looks.
From the shared library: person, bust, cut_below, kitchen_bg, room, sofa, table, think, board, heart, sparkle.
New: a sink with a running tap and soap bubbles, a stove with a steaming pot, a big sheet ruled into 100
squares, tiny homemade books, scissors and a glue bottle, magazines, the "100 Reasons" poster covered in little
books, clapping hands lines.
Moving parts: eyes blink, water and bubbles twinkle, steam bobs, hearts bob. There is no sun in this book."""
from b10lib import *

ROSTER.update({
    "leticia": (KD.P(style="braids", hair="#2b2118", bow="#ef4b3c", shirt="#d9304a"), SKINS["brown"], dict(shirt="#d9304a", pants="#3f6fb5", shoes="#ffffff")),
    "letmom": (KD.P(style="bun", hair="#2b2118", shirt="#9a5ad9"), SKINS["brown"], dict(shirt="#9a5ad9", pants="#5a3a8a", shoes="#3a2a20")),
    "letbro": (KD.P(style="short", hair="#1f1a17", shirt="#c9ced6"), SKINS["dark"], dict(shirt="#c9ced6", pants="#2f4f8a", shoes="#ffffff")),
    "mrgary": (KD.P(style="short", hair="#8a5a2a", shirt="#5a8a5a", neck="collar", moustache=True), SKINS["light"], dict(shirt="#5a8a5a", pants="#6b5a4a", shoes="#3a2a20")),
    "kate": (KD.P(style="long", hair="#e8c050", shirt="#ff8fd0"), SKINS["light"], dict(shirt="#ff8fd0", pants="#3f6fb5", shoes="#ff5fa2")),
    "mia2": (KD.P(style="bun", hair="#2b2118", shirt="#ffd23f"), SKINS["tan"], dict(shirt="#ffd23f", pants="#3d4b5c", shoes="#ef4b3c")),
    "sam2": (KD.P(style="messy", hair="#c0601e", shirt="#3fbf7f"), SKINS["light"], dict(shirt="#3fbf7f", pants="#2f6fd0", shoes="#ffd23f")),
})
BOOKC = ["#ef4b3c", "#2f9be1", "#ffd23f", "#3fbf7f", "#7c4dff", "#ff8a1f", "#ff5fa2"]


def jersey7():
    """the number 7 on the brother's shirt (person over=..., body coordinates)"""
    return f'<text x="0" y="-280" text-anchor="middle" {FONT} font-size="70" fill="#2f6fd0">7</text>'


def sink(x, y, s=1, running=True):
    water = part("twinkle", f'<path d="M30 -150 V-60" stroke="#6ec3ff" stroke-width="12" stroke-linecap="round"/>'
                 + "".join(f'<circle cx="{bx}" cy="{by}" r="{r}" fill="#fff" stroke="#9ab" stroke-width="2"/>' for bx, by, r in ((0, -70, 10), (50, -66, 8), (20, -80, 7), (-20, -62, 6)))) if running else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-150" y="-60" width="300" height="60" fill="#c9ced6" {O}/>'
            f'<path d="M-110 -60 Q-110 -10 0 -10 Q110 -10 110 -60 Z" fill="#9ab3c9" {O4}/><path d="M0 -60 V-170 H40 V-150" fill="none" stroke="#9aa3ad" stroke-width="12"/>' + water + '</g>')


def stove(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-130" y="-190" width="260" height="190" fill="#f4f4f4" {O}/>'
            f'<rect x="-100" y="-120" width="200" height="90" rx="8" fill="#3d3d3d" {O4}/>'
            f'<path d="M-80 -190 Q-80 -260 0 -260 Q80 -260 80 -190 Z" fill="#2f6fd0" {O}/>'
            + part("bob", f'<path d="M-30 -280 q-12 -20 0 -40 M20 -280 q-12 -20 0 -40" fill="none" stroke="#c9ced6" stroke-width="6"/>') + '</g>')


def grid(x, y, w, h, n=10, fill=False):
    """a big sheet ruled into n by n squares (top-left x, y); fill=True puts a tiny coloured book in each square"""
    cw, ch = w / n, h / n
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff6d8" {O4}/>'
    if fill:
        g += "".join(f'<rect x="{x + i * cw + 2:.1f}" y="{y + j * ch + 2:.1f}" width="{cw - 4:.1f}" height="{ch - 4:.1f}" fill="{BOOKC[(i * 3 + j) % 7]}"/>' for i in range(n) for j in range(n))
    g += "".join(f'<path d="M{x + i * cw:.1f} {y} V{y + h}" stroke="#c9a06a" stroke-width="2"/>' for i in range(1, n))
    g += "".join(f'<path d="M{x} {y + j * ch:.1f} H{x + w}" stroke="#c9a06a" stroke-width="2"/>' for j in range(1, n))
    return g


def poster(x, y, w=300, h=260):
    """the 100 Reasons poster: a title band over a 10 x 10 grid of tiny books (top-left x, y)"""
    return (f'<rect x="{x - 8}" y="{y - 50}" width="{w + 16}" height="{h + 58}" rx="6" fill="#ff8a1f" {O}/>'
            f'<text x="{x + w / 2}" y="{y - 18}" text-anchor="middle" {FONT} font-size="{w / 14:.0f}" fill="#fff">100 Reasons I Love School</text>'
            + grid(x, y, w, h, 10, True))


def tinybook(x, y, s=1, c="#ef4b3c", rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-22" y="-28" width="44" height="56" rx="4" fill="{c}" {O4}/><rect x="-14" y="-18" width="28" height="18" fill="#fff"/></g>'


def scissors(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 L50 -8 M0 0 L50 8" stroke="#9aa3ad" stroke-width="8" stroke-linecap="round"/>'
            f'<circle cx="-14" cy="-10" r="10" fill="none" stroke="#2f6fd0" stroke-width="7"/><circle cx="-14" cy="10" r="10" fill="none" stroke="#2f6fd0" stroke-width="7"/></g>')


def glue(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-20" y="-60" width="40" height="60" rx="8" fill="#fff" {O4}/><path d="M-8 -60 L0 -84 L8 -60 Z" fill="#ff8a1f" {O4}/><rect x="-20" y="-40" width="40" height="18" fill="#ffd23f"/></g>'


def magazine(x, y, s=1, c="#2f9be1", rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-60" y="-40" width="120" height="80" rx="4" fill="{c}" {O4}/><rect x="-46" y="-26" width="50" height="34" fill="#fff"/><path d="M14 -20 h30 M14 -6 h30 M14 8 h24" stroke="#fff" stroke-width="5"/></g>'


def kitchen():
    return kitchen_bg("#ffe3c4", 430) + f'<rect x="40" y="60" width="160" height="40" rx="6" fill="#ff8a1f" {O4}/>' + "".join(f'<circle cx="{cx}" cy="120" r="14" fill="#c9ced6" {O4}/>' for cx in (70, 110, 150))


def classroom():
    return (room("#fff6d8", "#c9a77a", 470) + board(150, 70, 300, 120, "") + f'<text x="300" y="140" text-anchor="middle" {FONT} font-size="30" fill="#fff">100 Day Projects!</text>')


P = {}

# cover: Leticia and her mother in the kitchen
P["cover"] = svg("#ffe3c4", kitchen() + stove(420, 600, 1) + person("letmom", 280, 600, .55, "happy") + person("leticia", 130, 600, .45, "happy"))

# p3 Counting to 100. Leticia washed her hands for dinner. "Where were you?" ... "I've been counting. I need 100 things."
P["p3"] = svg("#ffe3c4", kitchen() + sink(380, 470, 1) + person("leticia", 250, 600, .48, "happy") + person("letmom", 500, 600, .5, "happy"))

# p4 "Tuesday is the 100th day of school ... bring in 100 things." "Your brother and I can help with your project."
P["p4"] = svg("#ffe3c4", kitchen() + stove(460, 600, .9) + person("letmom", 330, 600, .55, "happy", wave=True) + person("leticia", 150, 600, .45, "excited"))

# p5 100 of Something. Leticia showed her family a large piece of paper with 100 squares ... glue 100 things into these squares.
P["p5"] = svg("#e8f4d8", room("#e8f4d8", "#d9a066", 400) + sofa(300, 420, 460, "#ffd98a", "#e8b84a")
    + cut_below(bust("letmom", 200, 220, .55, "happy"), 330, "hsofa1") + cut_below(bust("letbro", 360, 220, .55, "smile"), 330, "hsofa2")
    + f'<g transform="translate(0 0)">{grid(120, 450, 300, 120, 10)}</g>' + person("leticia", 500, 600, .42, "happy"))

# p6 "Let's think. Do you read in school?" her mother asked. "We read every day," Leticia said.
P["p6"] = svg("#e8f4d8", room("#e8f4d8", "#d9a066", 470) + person("leticia", 420, 600, .5, "happy")
    + think(240, 190, 300, 230, f'<rect x="80" y="210" width="280" height="40" fill="#e8b468" {O4}/>' + tinybook(140, 200, 1.3, "#2f9be1") + tinybook(220, 196, 1.4, "#ef4b3c", 8) + tinybook(300, 200, 1.3, "#3fbf7f", -6)
            + f'<text x="220" y="140" text-anchor="middle" {FONT} font-size="30" fill="{K}">READ!</text>', (400, 290)))

# p7 Making Little Books. "What do you like about books?" ... "We could make little books" ... "Of course. It's your project."
P["p7"] = svg("#e8f4d8", room("#e8f4d8", "#d9a066", 470) + person("letbro", 170, 600, .55, "happy", over=tinybook(110, -230, 2.2, "#7c4dff", -10)) + person("leticia", 420, 600, .46, "happy")
    + sparkle([(300, 300, .8)]))

# p8 Secret Messages. Leticia and her family made the tiny books. Then Leticia wrote little notes in them. She had to write very small.
P["p8"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/><rect y="250" width="600" height="360" fill="#f2c29a" {O}/>'
    + cut_below(bust("leticia", 300, 150, .6, "happy"), 250, "htable") + magazine(130, 340, 1.1, "#2f9be1", -12) + magazine(470, 330, 1, "#ff8a1f", 10)
    + scissors(250, 460, 1.2, 20) + glue(400, 470, 1.2) + tinybook(160, 480, 1, "#ef4b3c", -20) + tinybook(320, 380, 1, "#3fbf7f", 10) + tinybook(520, 470, 1, "#7c4dff", 15))

# p9 When Leticia was done, she showed her project to her mother and brother. "Cool." "This is very creative."
P["p9"] = svg("#e8f4d8", room("#e8f4d8", "#d9a066", 470) + person("letmom", 530, 600, .55, "happy") + person("letbro", 420, 600, .52, "excited", over=jersey7())
    + poster(50, 360, 160, 150) + person("leticia", 290, 600, .46, "happy", wave=True))

# p10 On the 100th day ... Leticia showed her project to the class ... 100 Reasons I Love to Come to School ... friends read the little books.
P["p10"] = svg("#fff6d8", classroom() + poster(260, 290, 280, 220) + person("leticia", 140, 600, .48, "happy", wave=True))

# p11 The Special Project. "Look, Kate, this one says 'I like to see Kate smile'" ... a crowd ... the teacher read the books ... the class clapped.
P["p11"] = svg("#fff6d8", classroom() + poster(150, 270, 300, 220) + person("mrgary", 520, 600, .5, "happy", over=f'<g transform="translate(-100 -230)">{tinybook(0, 0, 1.6, "#ffd23f")}</g>')
    + person("kate", 120, 600, .42, "excited") + person("mia2", 250, 600, .42, "happy") + person("sam2", 380, 600, .42, "happy"))

# p12 A book for every student and everyone at the school. A creative way to celebrate the 100th day ... why they were special.
P["p12"] = svg("#fff6d8", classroom() + person("leticia", 300, 600, .5, "excited") + person("kate", 120, 600, .42, "happy") + person("sam2", 480, 600, .42, "happy")
    + lines(190, 380, 3, 200, 30) + lines(410, 380, 3, -20, 30) + heart(300, 240, .7) + sparkle([(150, 250, .8), (450, 250, .8)]))

save("the-100th-day-project", P)

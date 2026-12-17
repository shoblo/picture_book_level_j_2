"""Mike's Good Bad Day — new pictures for Picture books 10th part 2 (our own drawings, not the book's).
Mike, his older sister, Pam, Jose, Dave, Ms. Platt and Mom are new roster people with our own looks; Tiger is
the library's orange cat (sitcat / sidecat). Borrowed, unchanged: the school bus from make9b_hole.py.
From the shared library: person, bust, cut_below, kitchen_bg, room, desk, chair, bowl, pumpkin, soundword, lines.
New: a spill of cat food, a backpack, library shelves, a tipping stack of books, a tray of cookies, a frosting
tube, a cup of orange punch with a splash, a soccer shirt, an orange stain, a paper-towel roll, a bed with a
quilt, falling leaves for the fall festival, a staircase.
Moving parts: eyes blink, the cat's tail wags, the sound words and splashes twinkle, leaves drift.
The sun never moves."""
from b10lib import *

bus = borrow10("make9b_hole.py", ["bus"])["bus"]
TIGER = [("#ffb26b", "#ffb26b"), ("#fff1de", "#fff1de"), ("#e88a3a", "#e88a3a")]   # Tiger the orange cat (sitcat colours)

ROSTER.update({
    "mike": (KD.P(style="messy", hair="#e8c050", shirt="#b8322a"), SKINS["light"], dict(shirt="#b8322a", pants="#2f6fd0", shoes="#cfd8e6")),
    "mikesis": (KD.P(style="long", hair="#e8c050", shirt="#7c4dff"), SKINS["light"], dict(shirt="#7c4dff", pants="#2f4fa0", shoes="#ffffff")),
    "pam": (KD.P(style="long", hair="#2b2118", shirt="#ff8fd0"), SKINS["tan"], dict(shirt="#ff8fd0", pants="#e8e8f8", shoes="#ff5fa2")),
    "jose": (KD.P(style="short", hair="#3b2414", shirt="#7cd65a"), SKINS["tan"], dict(shirt="#7cd65a", pants="#3d4b5c", shoes="#2b2b2b")),
    "dave": (KD.P(style="short", hair="#1f1a17", shirt="#ffd23f"), SKINS["dark"], dict(shirt="#ffd23f", pants="#3fae49", shoes="#ffffff")),
    "msplatt": (KD.P(style="bun", hair="#3b2414", shirt="#4fb8b0", neck="collar"), SKINS["light"], dict(shirt="#4fb8b0", pants="#3d4b5c", shoes="#2b2b2b")),
    "mikemom": (KD.P(style="long", hair="#8a5a2a", shirt="#ff5fa2"), SKINS["light"], dict(shirt="#ff5fa2", pants="#7c4dff", shoes="#3a2a20")),
})


def spill(x, y, s=1, c="#a0522d"):
    """cat-food bits scattered on the floor around (x, y)"""
    return "".join(f'<circle cx="{x + dx * s:.0f}" cy="{y + dy * s:.0f}" r="{6 * s:.0f}" fill="{c}" {O4}/>' for dx, dy in ((-80, 0), (-40, 14), (10, -6), (50, 12), (90, -4), (-110, 20), (120, 18), (30, 26)))


def backpack(c="#2f9be1"):
    """a backpack strap and bag beside a person (person over=..., body coordinates)"""
    return f'<rect x="80" y="-420" width="90" height="130" rx="20" fill="{c}" {O}/><path d="M60 -440 Q90 -460 110 -420" fill="none" stroke="{K}" stroke-width="8"/>'


def shelves(x, y, w=260, h=300):
    """a library bookcase full of books, bottom-left x, y"""
    cols = ["#ef4b3c", "#2f9be1", "#ffd23f", "#3fbf7f", "#7c4dff", "#ff8a1f"]
    g = f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="#a8743a" {O}/>'
    for r in range(3):
        sy = y - h + 20 + r * (h - 20) / 3
        g += f'<rect x="{x + 10}" y="{sy:.0f}" width="{w - 20}" height="{(h - 20) / 3 - 12:.0f}" fill="#7a5230"/>'
        g += "".join(f'<rect x="{x + 14 + i * 22}" y="{sy + 8:.0f}" width="18" height="{(h - 20) / 3 - 22:.0f}" fill="{cols[(i + r) % 6]}" stroke="{K}" stroke-width="2"/>' for i in range(int((w - 30) / 22)))
    return g


def bookstack(x, y, n=5, rot=0):
    cols = ["#ef4b3c", "#2f9be1", "#ffd23f", "#3fbf7f", "#7c4dff", "#ff8a1f"]
    return f'<g transform="translate({x} {y}) rotate({rot})">' + "".join(f'<rect x="{-50 + (6 if i % 2 else 0)}" y="{-20 * (i + 1)}" width="100" height="20" rx="4" fill="{cols[i % 6]}" {O4}/>' for i in range(n)) + '</g>'


def tray(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-110" y="-12" width="220" height="16" rx="6" fill="#c9ced6" {O4}/>'
            + "".join(f'<circle cx="{cx}" cy="-24" r="18" fill="#e8b468" {O4}/><circle cx="{cx - 5}" cy="-28" r="3" fill="#6b4a33"/><circle cx="{cx + 6}" cy="-20" r="3" fill="#6b4a33"/>' for cx in (-80, -40, 0, 40, 80)) + '</g>')


def frosting(x, y, s=1, rot=0, c="#ff8fd0"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-50 -16 H30 L50 0 L30 16 H-50 Z" fill="#fff" {O4}/>'
            f'<rect x="-40" y="-10" width="50" height="20" fill="{c}"/><path d="M50 0 h16" stroke="{c}" stroke-width="10" stroke-linecap="round"/></g>')


def punch(x, y, s=1, rot=0, splash=False):
    sp = part("twinkle", f'<path d="M20 -70 Q60 -120 100 -90 Q70 -60 120 -40 Q60 -30 30 -40 Z" fill="#ff8a1f" {O4}/>') if splash else ""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + sp
            + f'<path d="M-30 -70 L-22 0 H22 L30 -70 Z" fill="#ef3b2c" {O}/><ellipse cx="0" cy="-70" rx="30" ry="8" fill="#ff8a1f" {O4}/></g>')


def stain():
    """an orange punch stain on a shirt front (person over=..., body coordinates)"""
    return f'<path d="M-40 -350 Q-10 -380 20 -350 Q50 -330 20 -300 Q-20 -290 -40 -320 Z" fill="#ff8a1f" opacity=".85"/>'


def soccershirt(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -60 L-80 -40 L-66 -10 L-44 -20 V60 H44 V-20 L66 -10 L80 -40 L40 -60 Q0 -40 -40 -60 Z" fill="#ffd23f" {O}/>'
            f'<path d="M-44 -6 H44 M-44 20 H44" stroke="#3fae49" stroke-width="10"/></g>')


def towel(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-40" y="-30" width="80" height="60" rx="10" fill="#fff" {O4}/>'
            f'<ellipse cx="-40" cy="0" rx="10" ry="30" fill="#eee" {O4}/><path d="M40 -30 Q60 20 40 60" fill="#fff" {O4}/></g>')


def kitchen():
    return kitchen_bg("#fff1e0", 440) + f'<rect x="380" y="60" width="170" height="140" fill="#bfe9ff" {O}/><path d="M465 60 V200 M380 130 H550" stroke="{K}" stroke-width="5"/>'


def classroom():
    return (room("#fff6d8", "#c9a77a", 470) + board(170, 90, 290, 130, "")
            + clockface(520, 90, 36, 2, 0) + f'<rect x="20" y="140" width="110" height="150" fill="#bfe9ff" {O}/>')


def fallleaves():
    return part("drift", "".join(leaf(x, y, .7, r, c) for x, y, r, c in ((60, 60, 20, "#e0902a"), (180, 40, -30, "#c0601e"), (300, 70, 40, "#d9b02a"), (430, 40, 10, "#c0601e"), (540, 80, -20, "#e0902a"))))


def nightroom():
    return (f'<rect width="600" height="600" fill="#5a6aa0"/><rect y="470" width="600" height="140" fill="#7a6a5a" {O}/>'
            + f'<rect x="420" y="60" width="140" height="120" fill="#1e2650" {O}/>' + moon(500, 100, 20) + stars([(450, 90, .35), (530, 150, .3)], "#fff6b0"))


def mikeinbed(x, y):
    """Mike sitting up in bed under a quilt, talking (bed foot at the right)"""
    return (f'<rect x="{x - 220}" y="{y - 200}" width="36" height="200" rx="10" fill="#c98a4b" {O}/>'
            + cut_below(bust("mike", x - 120, y - 190, .5, "happy"), y - 120, "mikebed")
            + f'<path d="M{x - 220} {y - 120} Q{x} {y - 160} {x + 200} {y - 120} V{y - 40} H{x - 220} Z" fill="#7cc7ff" {O}/>'
            + f'<rect x="{x - 230}" y="{y - 50}" width="440" height="26" fill="#c98a4b" {O}/>')


def stairs(x, y):
    return "".join(f'<rect x="{x + 40 * k}" y="{y - 40 * (k + 1)}" width="{200 - 40 * k}" height="40" fill="#c98a4b" {O4}/>' for k in range(5))


P = {}

# cover: Dave hands Mike his soccer shirt; a spilled cup of punch
P["cover"] = svg("#e8d4f8", f'<rect width="600" height="600" fill="#e8d4f8"/><rect y="500" width="600" height="110" fill="#c9a0e0" {O}/>'
    + person("dave", 160, 600, .5, "happy") + soccershirt(232, 470, .6) + person("mike", 420, 600, .5, "sorry", over=stain()) + punch(300, 580, .7, 80))

# p3 Mike was having a bad day. At breakfast, he tripped over Tiger's bowl. Cat food spilled everywhere.
P["p3"] = svg("#fff1e0", kitchen() + f'<g transform="rotate(-25 250 600)">{person("mike", 250, 600, .48, "scared")}</g>'
    + bowl(340, 560, .7, "#ef4b3c") + spill(420, 560) + sidecat(500, 590, .55, "#ffb26b", "#fff1de", "#e88a3a", pose="crouch", flip=True) + lines(140, 300, 3, 200, 30))

# p4 "I'll clean up, clumsy," teased his older sister. "You need to get on the bus." "Thanks!" called Mike.
P["p4"] = svg("#fff1e0", kitchen_bg("#fff1e0", 440) + f'<rect x="330" y="60" width="240" height="160" fill="#bfe9ff" {O}/>' + bus(450, 200, .7)
    + f'<path d="M330 220 H570" stroke="{K}" stroke-width="6"/>' + person("mikesis", 170, 600, .5, "happy", over=f'<g transform="translate(110 -230)">{towel(0, 0, .9)}</g>')
    + person("mike", 420, 600, .46, "happy", wave=True, over=backpack()) + spill(200, 580, .6) + sitcat(70, 600, .45, TIGER))

# p5 At the school library, Mike checked out eight shark books. THUMP THUMP fell the books. He couldn't carry them all.
P["p5"] = svg("#fff6d8", room("#fff6d8", "#c9a77a", 470) + shelves(20, 470, 240, 330) + shelves(340, 470, 240, 330)
    + person("mike", 300, 600, .5, "scared", over=f'<g transform="translate(0 -270)">{bookstack(0, 0, 4, -10)}</g>')
    + bookstack(140, 590, 2, 20) + bookstack(450, 590, 2, -15) + soundword(470, 120, "THUMP", 50))

# p6 "Need help?" asked Pam. "I only have two books." "Sure! Thanks, Pam!" Pam carried some of his books back to class.
P["p6"] = svg("#fff6d8", room("#fff6d8", "#c9a77a", 470) + shelves(170, 470, 260, 330)
    + person("pam", 160, 600, .5, "happy", over=f'<g transform="translate(0 -270)">{bookstack(0, 0, 3)}</g>')
    + person("mike", 430, 600, .5, "happy", over=f'<g transform="translate(0 -270)">{bookstack(0, 0, 4)}</g>'))

# p7 "Time to frost cookies for the fall festival," said Ms. Platt. "Take out your frosting." "Uh-oh ... My frosting is at home!"
P["p7"] = svg("#fff6d8", classroom() + person("msplatt", 160, 600, .55, "happy", over=f'<g transform="translate(110 -250)">{tray(0, 0, .8)}</g>')
    + cut_below(bust("mike", 430, 345, .55, "scared"), 470, "mdesk") + desk(430, 600, .8))

# p8 "You can use some of mine," said Jose. "I have a lot." Mike smiled. "Thanks, Jose."
P["p8"] = svg("#fff6d8", classroom() + person("jose", 170, 600, .5, "happy", over=f'<g transform="translate(110 -230)">{frosting(0, 0, 1, -10)}</g>')
    + person("mike", 450, 600, .5, "happy"))

# p9 The fall festival was here! Mike was carving a pumpkin, when—SPLASH! His elbow bumped his orange punch.
P["p9"] = svg("#ffe8b8", f'<rect width="600" height="600" fill="#ffe8b8"/>' + fallleaves() + person("mike", 330, 600, .5, "scared")
    + table(300, 600, 560, 160, "#8fd3ff") + pumpkin(150, 440, .8) + punch(440, 440, .8, 30, splash=True) + soundword(450, 200, "SPLASH", 46))

# p10 "Now you look like a pumpkin!" joked Dave. "I'll get my soccer shirt ... You can wear it." "Great! Thanks, Dave."
P["p10"] = svg("#e8d4f8", f'<rect width="600" height="600" fill="#e8d4f8"/><rect y="500" width="600" height="110" fill="#c9a0e0" {O}/>'
    + person("dave", 160, 600, .5, "excited") + soccershirt(232, 470, .6) + person("mike", 430, 600, .5, "happy", over=stain()))

# p11 That night, Mike told his mom all that went wrong that day. But he also told her how nice everyone had been.
P["p11"] = svg("#5a6aa0", nightroom() + mikeinbed(300, 560) + bust("mikemom", 430, 330, .55, "smile") + heart(300, 180, .5))

# p12 Just then, Mike heard a CRASH! His sister tripped over Tiger's bowl. "Need help, clumsy?" laughed Mike ... "Thanks," said his sleepy sister.
P["p12"] = svg("#fff1e0", kitchen() + stairs(20, 600) + person("mike", 180, 440, .36, "excited", over=f'<g transform="translate(110 -230)">{towel(0, 0, 1)}</g>')
    + f'<g transform="rotate(20 400 600)">{person("mikesis", 400, 600, .46, "sleepy")}</g>' + bowl(300, 580, .6, "#ef4b3c") + spill(230, 585, .6)
    + sitcat(540, 600, .4, TIGER) + soundword(470, 120, "CRASH", 46))

save("mikes-good-bad-day", P)

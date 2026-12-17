"""Hannah's Townspeople — new pictures for Picture books 11th part 1 (our own drawings, not the book's).
Hannah, Andy, Mom, Kate and little Lucy are new roster people with our own looks.
New: a table-top model town (fire station, pizza place, police station, school, ice cream store, trees),
a shelf of tiny dolls from around the world, a stool, a pot on the stove, two big baby dolls, an art box with glue,
crayons, yarn, buttons and googly eyes, popsicle sticks, and the finished popsicle-stick townspeople.
Borrowed, unchanged: scissors from make5_hair.py (through borrow11file).
From the shared library: person, bust, room, kitchen_bg, table, pot, think, sparkle, stars.
Moving parts: eyes blink, steam bobs, sparkles and stars twinkle.  The sun never moves (there is none)."""
from b11lib import *

scissors = borrow11file("make5_hair.py", ["scissors"])["scissors"]

ROSTER.update({
    "hannah": (KD.P(style="bun", hair="#8a4a24", shirt="#5a2f9a"), SKINS["light"], dict(shirt="#5a2f9a", pants="#3f6fb5", shoes="#ff8fb1")),
    "andy": (KD.P(style="short", hair="#6b4a33", shirt="#3fae49"), SKINS["light"], dict(shirt="#3fae49", pants="#7cc7ff", shoes="#2b2b2b")),
    "hmom": (KD.P(style="bun", hair="#8a5a34", shirt="#ff8fb1"), SKINS["light"], dict(shirt="#ff8fb1", pants="#3d4b5c", shoes="#5a3a24")),
    "kate": (KD.P(style="long", hair="#e8c050", shirt="#ff8a1f"), SKINS["light"], dict(shirt="#ff8a1f", pants="#3f6fb5", shoes="#ffffff")),
    "lucy": (KD.P(style="braids", hair="#e8c050", bow="#ffd23f", shirt="#ffd23f"), SKINS["light"], dict(shirt="#ffd23f", pants="#7cc7ff", shoes="#3f6fb5")),
})


def block(x, y, w, h, c, roof, label="", lc=K):
    lab = f'<rect x="{x + 8}" y="{y - h + 10}" width="{w - 16}" height="26" rx="4" fill="#fff" {O4}/><text x="{x + w / 2}" y="{y - h + 30}" text-anchor="middle" {FONT} font-size="18" fill="{lc}">{label}</text>' if label else ""
    wins = "".join(f'<rect x="{x + 12 + i * 30}" y="{y - h + 44}" width="20" height="22" fill="#fff3b0" {O4}/>' for i in range(int((w - 16) // 30)))
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{c}" {O}/><rect x="{x - 6}" y="{y - h - 14}" width="{w + 12}" height="16" fill="{roof}" {O4}/>'
            + lab + (wins if h > 90 else ""))


def town(x, y, s=1, people=""):
    """a model town on a green board; people: popsicle-stick people drawn in front of the buildings"""
    trees = "".join(f'<path d="M{tx} {ty} v-20" stroke="#7a4a22" stroke-width="6"/><circle cx="{tx}" cy="{ty - 32}" r="18" fill="#3f9f4a" {O4}/>' for tx, ty in ((20, 160), (290, 150), (440, 165)))
    body = (f'<path d="M-30 180 L470 180 L440 100 L0 100 Z" fill="#8bd46a" {O}/><path d="M30 140 H420" stroke="#9aa5b1" stroke-width="14"/>'
            + block(10, 130, 90, 110, "#ef3b2c", "#a01e18", "FIRE") + block(110, 130, 90, 90, "#ff8a1f", "#c0601e", "PIZZA")
            + block(210, 130, 100, 120, "#2f6fd0", "#1f4fa0", "POLICE") + block(320, 130, 120, 100, "#ffd23f", "#c9a024", "SCHOOL")
            + f'<rect x="150" y="150" width="130" height="60" fill="#7c4dff" {O}/><path d="M146 150 h138 l-10 -18 h-118 Z" fill="#ff5fa2" {O4}/>'
            + f'<text x="215" y="188" text-anchor="middle" {FONT} font-size="18" fill="#fff">ICE CREAM</text>' + trees + people)
    return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'


def stickfolk(x, y, s=1, c="#2f6fd0", hat="", face="#f2c49a"):
    """a popsicle-stick person: a stick body, a round paper face with googly eyes, a cloth shirt with arms"""
    hats = {"fire": '<path d="M-26 -84 Q0 -110 26 -84 L34 -78 H-34 Z" fill="#ef3b2c" stroke="#2b2118" stroke-width="3"/>',
            "police": '<path d="M-24 -84 H24 L20 -100 H-20 Z" fill="#24407a" stroke="#2b2118" stroke-width="3"/>',
            "chef": '<path d="M-18 -84 V-100 Q-30 -120 -10 -118 Q0 -132 10 -118 Q30 -120 18 -100 V-84 Z" fill="#fff" stroke="#2b2118" stroke-width="3"/>',
            "": ""}[hat]
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-8" y="-40" width="16" height="90" rx="8" fill="#e8c27a" {O4}/>'
            f'<path d="M-46 -40 H46 L34 0 H-34 Z" fill="{c}" {O4}/><rect x="-60" y="-40" width="120" height="14" rx="7" fill="#e8c27a" {O4}/>'
            f'<circle cx="0" cy="-64" r="24" fill="{face}" {O4}/>' + "".join(f'<circle cx="{ex}" cy="-68" r="8" fill="#fff" {O4}/><circle cx="{ex + 2}" cy="-66" r="4" fill="{K}"/>' for ex in (-9, 9))
            + hats + '</g>')


def crowd(x, y, s=1):
    folk = (("#ef3b2c", "fire"), ("#24407a", "police"), ("#ffffff", "chef"), ("#7c4dff", ""), ("#ff8fb1", ""), ("#3fbf7f", ""), ("#2f9be1", ""))
    return "".join(stickfolk(x + (k % 4) * 120 * s, y + (k // 4) * 150 * s, s, c, h) for k, (c, h) in enumerate(folk))


def dollshelf(x, y):
    shelves = "".join(f'<rect x="{x}" y="{y + k * 110}" width="240" height="14" fill="#a0683a" {O4}/>' for k in range(3))
    dolls = "".join(f'<g transform="translate({x + 30 + i * 60} {y + k * 110})"><path d="M-16 0 L-10 -40 H10 L16 0 Z" fill="{c}" {O4}/><circle cx="0" cy="-50" r="12" fill="#f2c49a" {O4}/></g>'
                    for k in range(3) for i, c in enumerate(("#ef3b2c", "#2f9be1", "#ffd23f", "#3fbf7f")))
    return f'<rect x="{x - 10}" y="{y - 110}" width="260" height="360" fill="#c98a4b" {O}/>{shelves}{dolls}'


def stool(x, y):
    return f'<rect x="{x - 50}" y="{y - 90}" width="100" height="20" rx="8" fill="#2fb5c9" {O}/><path d="M{x - 40} {y - 70} L{x - 50} {y} M{x + 40} {y - 70} L{x + 50} {y}" stroke="{K}" stroke-width="10"/>'


def babydoll(x, y, s=1, c="#ff8fb1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 L-24 -70 H24 L30 0 Z" fill="{c}" {O}/>'
            f'<circle cx="0" cy="-96" r="30" fill="#f6d6b8" {O}/><circle cx="-10" cy="-100" r="4" fill="{K}"/><circle cx="10" cy="-100" r="4" fill="{K}"/>'
            f'<path d="M-30 -110 Q0 -140 30 -110" fill="none" stroke="#e8c050" stroke-width="10"/></g>')


def artbox(x, y, s=1):
    crayons = "".join(f'<rect x="{-90 + k * 24}" y="-110" width="16" height="70" rx="4" fill="{c}" {O4}/>' for k, c in enumerate(("#ef3b2c", "#ff8a1f", "#ffd23f", "#3fbf7f", "#2f9be1", "#7c4dff")))
    glue = f'<rect x="60" y="-120" width="40" height="80" rx="10" fill="#fff6e0" {O4}/><rect x="70" y="-140" width="20" height="22" fill="#ff8a1f" {O4}/>'
    return (f'<g transform="translate({x} {y}) scale({s})">{crayons}{glue}<rect x="-120" y="-60" width="240" height="60" rx="8" fill="#ef4b3c" {O}/>'
            f'<text x="0" y="-20" text-anchor="middle" {FONT} font-size="28" fill="#fff">ART</text></g>')


def supplies(x, y, s=1):
    sticks = "".join(f'<rect x="{-100 + k * 18}" y="-8" width="90" height="14" rx="7" transform="rotate({-20 + k * 10} {-100 + k * 18} 0)" fill="#e8c27a" {O4}/>' for k in range(4))
    yarn = f'<circle cx="80" cy="-10" r="26" fill="#ff5fa2" {O4}/><path d="M60 -20 q20 -10 40 4 M58 0 q24 -10 44 6" fill="none" stroke="#d93a80" stroke-width="3"/>'
    eyes_ = "".join(f'<circle cx="{ex}" cy="20" r="9" fill="#fff" {O4}/><circle cx="{ex + 2}" cy="22" r="4" fill="{K}"/>' for ex in (-40, -16, 8))
    cloth = f'<path d="M-160 30 l60 -30 l40 40 l-70 20 Z" fill="#2fb5c9" {O4}/>'
    return f'<g transform="translate({x} {y}) scale({s})">{cloth}{sticks}{yarn}{eyes_}</g>'


def tabletop(y=440, c="#e8b468"):
    return f'<rect x="-10" y="{y}" width="620" height="200" fill="{c}" {O}/>'


def home(wall="#dff3ff"):
    return room(wall, "#a0522d", 470)


P = {}
# cover: Hannah with her finished townspeople
P["cover"] = svg("#dff3ff", home() + person("hannah", 160, 600, .6, "excited", wave=True) + table(420, 600, 280, 140) + stickfolk(360, 414, .9, "#ef3b2c", "fire") + stickfolk(480, 414, .9, "#24407a", "police"))

# p3 "I'm building the fire station!" said Hannah. "I'm building the pizza place," said Andy. The project was almost done.
P["p3"] = svg("#dff3ff", home() + cut_below(person("andy", 150, 600, .55, "happy") + person("hannah", 450, 600, .55, "happy"), 470, "c1") + tabletop(470) + town(120, 440, .8))

# p4 The friends looked at their town: a police station, a school, an ice cream store. "Now we need some people."
P["p4"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/>' + town(70, 360, 1.05))

# p5 "Mom, can you take us to the store to buy people for our town?" "Not now, sweetie. I'm making dinner."
P["p5"] = svg("#dff7d8", kitchen_bg("#dff7d8", 470) + person("hmom", 430, 600, .6, "smile") + table(500, 600, 200, 150) + pot(500, 450, .55) + person("hannah", 180, 600, .55, "excited", wave=True))

# p6 "Ugghhh!" Hannah groaned. "We need people!"
P["p6"] = svg("#9fd08a", f'<rect width="600" height="600" fill="#9fd08a"/>' + cut_below(bust("hannah", 300, 280, 1.3, "mad"), 520, "c2") + tabletop(520, "#a0683a") + soundword(470, 120, "Ugh!", 50))

# p7 Hannah went into Kate's room. Kate was playing outside. Hannah stood on a stool to reach the tiny dolls.
P["p7"] = svg("#ffd9b0", room("#ffd9b0", "#a0683a", 470, (40, 80)) + dollshelf(330, 200) + stool(260, 600) + person("hannah", 260, 510, .5, "excited", wave=True))

# p8 Then Hannah quickly walked past the kitchen. "You can't play with Kate's dolls without asking her first."
P["p8"] = svg("#dff7d8", kitchen_bg("#dff7d8", 470) + person("hmom", 430, 600, .6, "mad") + table(500, 600, 200, 150) + pot(500, 450, .55) + person("hannah", 190, 600, .55, "shy"))

# p9 "But we need people!" cried Hannah. "You can use my baby dolls," offered Lucy.
P["p9"] = svg("#bfe9e0", home("#bfe9e0") + person("hannah", 380, 600, .58, "sad") + person("lucy", 160, 600, .38, "happy"))

# p10 Lucy, three, held out two baby dolls. "Those dolls are too big for our town. But thanks anyway."
P["p10"] = svg("#bfe9e0", home("#bfe9e0") + person("hannah", 400, 600, .58, "sorry") + person("lucy", 170, 600, .38, "happy")
               + babydoll(124, 540, .6) + babydoll(216, 540, .6, "#ffd23f"))

# p11 Then Hannah smiled a big smile. She ran to her room to get her art box.
P["p11"] = svg("#a0e0d8", f'<rect width="600" height="600" fill="#a0e0d8"/>' + person("hannah", 180, 640, .62, "excited")
               + think(420, 180, 280, 220, artbox(420, 250, .9), (250, 300)))

# p12 "Let's MAKE the people!" she shouted. "Yeah!" agreed Andy. "I'll make the workers." "I'll make the shoppers."
P["p12"] = svg("#a0e0d8", home("#a0e0d8") + person("hannah", 200, 600, .6, "excited", wave=True) + person("andy", 400, 600, .6, "excited", wave=True)
               + sparkle([(300, 120, 1), (120, 200, .8), (500, 180, .9)]))

# p13 The friends colored and cut. They glued, and they taped.
P["p13"] = svg("#ffe9a0", f'<rect width="600" height="600" fill="#ffe9a0"/>' + cut_below(bust("hannah", 170, 300, .95, "happy") + bust("andy", 430, 300, .95, "happy"), 470, "c3")
               + tabletop(470, "#c98a4b") + supplies(300, 530, 1.0) + scissors(150, 520, 1.2, -20) + artbox(470, 560, .6))

# p14 Glitter, yarn, paper, and cloth made popsicle sticks become . . .
P["p14"] = svg("#c98a4b", tabletop(0, "#c98a4b") + supplies(300, 300, 1.8) + sparkle([(120, 120, 1), (480, 140, .9), (300, 480, .8)]))

# p15 . . . firefighters, teachers, police officers, pizza makers, and ice cream scoopers!
P["p15"] = svg("#c98a4b", tabletop(0, "#c98a4b") + crowd(120, 210, .95))

# p16 "Neat!" said Lucy. "Wow!" said Mom. "Cool!" said Kate. "Tomorrow, let's build a zoo," said Andy. "Great idea!"
FOLK = "".join(stickfolk(fx, fy, .3, c, h) for fx, fy, c, h in ((60, 140, "#ef3b2c", "fire"), (130, 158, "#ffffff", "chef"), (300, 145, "#24407a", "police"), (400, 150, "#3fbf7f", "")))
P["p16"] = svg("#ffd9b0", home("#ffd9b0") + cut_below(person("lucy", 70, 520, .32, "excited") + person("hmom", 200, 600, .5, "excited", wave=True) + person("kate", 320, 600, .48, "excited")
                                                  + person("hannah", 430, 600, .46, "excited") + person("andy", 535, 600, .46, "excited"), 470, "c4")
               + tabletop(470) + town(110, 440, .82, FOLK))

save("hannahs-townspeople", P)

"""Broken Arm Blues — new pictures for Picture books 11th part 1 (our own drawings, not the book's).
Kyle and Carrie are new roster kids with our own looks; their dad, the doctor and the teacher are roster people.
New: an arm cast with friends' marks on it (armcast), a sling, a marker, spilled milk, a falling pile of books,
a game controller, a jump rope, an itch scribble, stink lines, a bouncy castle, glasses of lemonade, karate belts.
Borrowed, unchanged: ball, benchseat and field from make10_soccer.py.  From the shared library: person, coat,
room, board, sitcat, sun, cloud, stars.
Moving parts: eyes blink, the ball bobs, stars and stink lines twinkle, clouds drift.  The sun never moves."""
from b11lib import *

_S = borrow11("make10_soccer.py", ["ball", "benchseat", "field"])
ball, benchseat, field = _S["ball"], _S["benchseat"], _S["field"]

ROSTER.update({
    "kyle": (KD.P(style="messy", hair="#c0601e", shirt="#2fa6a0"), SKINS["light"], dict(shirt="#2fa6a0", pants="#3d4b5c", shoes="#2f6fd0")),
    "carrie": (KD.P(style="long", hair="#c0601e", shirt="#ffd23f"), SKINS["light"], dict(shirt="#ffd23f", pants="#3f6fb5", shoes="#ff5fa2")),
    "kdad": (KD.P(style="short", hair="#8a3a14", shirt="#6b8f3a", beard=True), SKINS["light"], dict(shirt="#6b8f3a", pants="#6b5a4a", shoes="#3d2a1a")),
    "drmo": (KD.P(style="short", hair="#1f1a17", shirt="#2f6fd0"), SKINS["dark"], dict(shirt="#2f6fd0", pants="#3d4b5c", shoes="#2b2b2b")),
})


def armcast(side=1, marks=True):
    """a white cast on one forearm, hand down at the side (body coordinates); side 1 = the arm on the picture's right"""
    x = 96 * side
    m = (f'<path d="M{x - 10} -290 q6 -6 12 0 q6 6 12 0" fill="none" stroke="#ef4b3c" stroke-width="4"/>'
         f'<path d="M{x - 6} -262 l10 8" stroke="#2f6fd0" stroke-width="4"/><circle cx="{x + 8}" cy="-246" r="5" fill="none" stroke="#3fbf7f" stroke-width="3"/>') if marks else ""
    return f'<rect x="{x - 26}" y="-318" width="52" height="96" rx="22" fill="#ffffff" {O}/>{m}'


def sling(side=1):
    """a blue sling holding a cast arm across the chest (body coordinates); use with armcast-free arms"""
    x = 60 * side
    return (f'<path d="M{-50 * side} -420 L{x + 50 * side} -300" stroke="#2f9be1" stroke-width="16"/>'
            f'<rect x="{min(x, -20 * side) - 40}" y="-330" width="{abs(x + 20 * side) + 80}" height="62" rx="26" fill="#ffffff" {O}/>'
            f'<path d="M{min(x, -20 * side) - 30} -300 h{abs(x + 20 * side) + 60}" stroke="#2f9be1" stroke-width="20" opacity=".6"/>')


def marker(x, y, s=1, rot=30, c="#2f6fd0"):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-8" y="-50" width="16" height="70" rx="6" fill="{c}" {O4}/><path d="M-6 20 L0 34 L6 20 Z" fill="{K}"/></g>'


def milkspill(x, y):
    return (f'<path d="M{x - 80} {y} q20 -20 50 -6 q30 -18 60 -2 q30 10 10 22 q-60 14 -120 -14 Z" fill="#ffffff" {O4}/>'
            f'<g transform="translate({x + 40} {y - 30}) rotate(70)"><rect x="-26" y="-50" width="52" height="90" rx="6" fill="#cfeaff" {O}/></g>')


def books(x, y, rot=-20):
    cols = ("#ef4b3c", "#2f9be1", "#3fbf7f", "#ffd23f")
    return "".join(f'<g transform="translate({x + i * 18} {y - i * 30}) rotate({rot + i * 12})"><rect x="-60" y="-14" width="120" height="28" rx="4" fill="{c}" {O}/></g>' for i, c in enumerate(cols))


def controller(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-60 -20 Q-70 30 -40 30 Q-24 20 0 20 Q24 20 40 30 Q70 30 60 -20 Z" fill="#3d4b5c" {O}/>'
            f'<circle cx="30" cy="-4" r="7" fill="#ef4b3c"/><circle cx="44" cy="8" r="7" fill="#3fbf7f"/><path d="M-40 0 h22 M-29 -11 v22" stroke="#fff" stroke-width="6"/></g>')


def rope_on_floor(x, y):
    return (f'<path d="M{x - 120} {y} q40 -30 80 0 q40 30 80 0 q40 -30 80 0" fill="none" stroke="#a0683a" stroke-width="7"/>'
            f'<rect x="{x - 140}" y="{y - 14}" width="34" height="16" rx="6" fill="#ffd23f" {O4}/><rect x="{x + 112}" y="{y - 14}" width="34" height="16" rx="6" fill="#ffd23f" {O4}/>')


def itch(x, y):
    return part("twinkle", f'<path d="M{x} {y} l12 -14 l12 14 l12 -14 l12 14" fill="none" stroke="#ef4b3c" stroke-width="5"/>')


def stink(x, y):
    return part("twinkle", "".join(f'<path d="M{x + dx} {y} q-14 -20 0 -40 q14 -20 0 -40" fill="none" stroke="#7fae3a" stroke-width="6" stroke-linecap="round"/>' for dx in (-24, 0, 24)))


def nosehold(shirt, skin):
    """a sleeve and hand coming up to pinch the nose (body coordinates; the right arm, drawn over the body)"""
    d = "M74 -380 Q118 -410 28 -428"
    return (f'<path d="{d}" fill="none" stroke="{K}" stroke-width="44" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{shirt}" stroke-width="32" stroke-linecap="round"/>'
            f'<circle cx="14" cy="-428" r="24" fill="{skin}" {O4}/>')


def bouncycastle(x, y, s=1):
    towers = "".join(f'<rect x="{tx - 30}" y="-220" width="60" height="220" rx="20" fill="{c}" {O}/><circle cx="{tx}" cy="-226" r="30" fill="{c}" {O}/>'
                     for tx, c in ((-130, "#ef4b3c"), (130, "#2f9be1")))
    return (f'<g transform="translate({x} {y}) scale({s})">{towers}<rect x="-110" y="-150" width="220" height="150" rx="18" fill="#ffd23f" {O}/>'
            f'<path d="M-50 0 V-60 Q0 -110 50 -60 V0 Z" fill="#7c4dff" {O}/></g>')


def lemonade(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M20 -90 L6 -50" stroke="#ef4b3c" stroke-width="6"/>'
            f'<path d="M-24 -60 H24 L20 0 H-20 Z" fill="#fff36b" {O}/><path d="M-24 -60 H24" stroke="{K}" stroke-width="4"/></g>')


def patio_table(x, y):
    return f'<ellipse cx="{x}" cy="{y - 100}" rx="150" ry="26" fill="#e8eef4" {O}/><rect x="{x - 12}" y="{y - 96}" width="24" height="96" fill="#c9d1d9" {O4}/>'


def belt(c="#ffd23f"):
    return f'<rect x="-70" y="-250" width="140" height="18" rx="6" fill="{c}" {O4}/><path d="M-6 -236 l-18 40 M6 -236 l18 40" stroke="{c}" stroke-width="12"/>'


GI = dict(shirt="#ffffff", pants="#ffffff", shoes="#ffffff")


def kyle(x, y=590, s=.55, expr="happy", cast=True, over="", wave=False, colors=None):
    return person("kyle", x, y, s, expr, over=(armcast(1) if cast else "") + over, wave=wave, colors=colors)


def carrie(x, y=590, s=.55, expr="happy", cast=True, over="", wave=False, colors=None):
    return person("carrie", x, y, s, expr, over=(armcast(-1) if cast else "") + over, wave=wave, colors=colors)


def home(wall="#fff1d6"):
    return room(wall, "#d9a066", 470, (420, 70))


def sky():
    return field(440)


P = {}
# cover: Kyle and Carrie with the broken arm blues
P["cover"] = svg("#fff1d6", home("#dfe8ff") + carrie(190, s=.6, expr="sad") + kyle(410, s=.6, expr="sad"))

# p3 Kyle and Carrie did everything together ... "You're like two peas in a pod," their father liked to say.
P["p3"] = svg("#bfe9ff", sky() + person("kdad", 90, 560, .5, "happy", wave=True) + kyle(260, cast=False, s=.55)
              + carrie(450, cast=False, s=.55) + ball(350, 570, 28, True))

# p4 Kyle broke his arm; three days later, Carrie broke hers. The same doctor put casts on both.
P["p4"] = svg("#e8fbf6", room("#e8fbf6", "#cfd6de", 470) + person("drmo", 470, 590, .62, "happy", over=coat())
              + kyle(140, s=.5, expr="sorry") + carrie(300, s=.5, expr="sorry"))

# p5 "Cool. We get to have broken arms together." "Let's get everyone to sign our casts."
P["p5"] = svg("#bfe9ff", sky() + kyle(200, s=.58, expr="excited") + carrie(400, s=.58, expr="excited", over=marker(-140, -250, 1.1)))

# p6 The first week was exciting ... Everyone signed their casts, even their teachers.
P["p6"] = svg("#fff4e0", room("#fff4e0", "#d9a066", 470) + board(160, 50, 280, 150, "12+4")
              + person("teacher", 500, 590, .55, "happy", over=marker(-120, -240, 1, 20)) + kyle(300, s=.52, expr="excited")
              + person("lola", 110, 590, .45, "happy", over=marker(120, -240, .9, -20)))

# p7 The second week ... broken arm blues. So many things were hard to do with one arm in a bulky cast.
P["p7"] = svg("#fff1d6", home() + carrie(170, s=.54, expr="sorry") + milkspill(170, 580) + kyle(430, s=.54, expr="scared") + books(500, 560))

# p8 Carrie couldn't put her hair in a ponytail; Kyle couldn't play video games; neither could jump rope.
P["p8"] = svg("#dff3ff", home("#dff3ff") + carrie(160, s=.54, expr="mad") + kyle(420, s=.54, expr="sorry") + controller(474, 470, .6, 10)
              + rope_on_floor(300, 580))

# p9 "We can't do anything fun!" yelled Carrie. "I'm so bored," Kyle said. "I feel so blue."
P["p9"] = svg("#fff1d6", home() + f'<rect x="0" y="500" width="600" height="100" fill="#c9b8a8" {O}/>' + carrie(200, s=.55, expr="sad")
              + kyle(400, s=.55, expr="sad") + sitcat(300, 590, .45))

# p10 They had to watch their soccer team play without them. They couldn't even clap their hands.
P["p10"] = svg("#bfe9ff", sky() + person("finn", 400, 430, .3) + person("leo", 520, 430, .3) + ball(470, 420, 12)
               + benchseat(300, 560, 440) + kyle(220, 600, .45, "sad") + carrie(380, 600, .45, "sad"))

# p11 The third week they were angry. A birthday party with a jumping castle at the pool. They couldn't jump or swim.
P["p11"] = svg("#bfe9ff", sky() + bouncycastle(450, 330, .6) + f'<ellipse cx="200" cy="390" rx="190" ry="40" fill="#5ab8f0" {O}/>'
               + patio_table(300, 600) + lemonade(250, 500) + lemonade(350, 500) + kyle(120, s=.5, expr="mad") + carrie(480, s=.5, expr="mad"))

# p12 "I'm sick of having a broken arm!" yelled Carrie. "My arm is so itchy!" Kyle howled.
P["p12"] = svg("#bfe9ff", sky() + carrie(180, s=.58, expr="mad") + kyle(420, s=.58, expr="mad") + itch(500, 260) + itch(490, 300))

# p13 "Mine, too. And your cast is starting to smell." "Your cast stinks," Kyle said, holding his nose.
P["p13"] = svg("#bfe9ff", sky() + carrie(180, s=.58, expr="mad") + stink(124, 410) + person("kyle", 420, 590, .58, "sad", over=armcast(-1) + nosehold("#2fa6a0", SKINS["light"])))

# p14 The fourth week, they team up: together they jump rope; each uses one hand to clap. "Two peas in a pod."
ROPE = '<path d="M150 445 Q300 80 451 445" fill="none" stroke="#a0683a" stroke-width="7"/>'
P["p14"] = svg("#bfe9ff", sky() + ROPE + kyle(200, 570, .55, "excited") + carrie(400, 570, .55, "excited")
               + person("kdad", 530, 590, .5, "happy", wave=True))

# p15 After six weeks, their casts were off! Swim, play soccer, karate class. No one had the broken arm blues!
P["p15"] = svg("#f0e6ff", room("#f0e6ff", "#d9b98a", 470) + person("carrie", 200, 590, .56, "excited", over=belt(), colors=GI, wave=True)
               + person("kyle", 400, 590, .56, "excited", over=belt(), colors=GI, wave=True) + stars([(300, 120, 1), (110, 160, .8), (490, 160, .8)]))

save("broken-arm-blues", P)

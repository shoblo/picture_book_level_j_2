"""Goats Are Great! — new pictures for Picture books 9th (the book is photos; these are new cartoon drawings).
New here: goat9(), a goat drawn side-on with a choice of coat colour and patches, horns (none, short, long,
curly), beard, upright or long floppy ears, a woolly coat, kid (baby) size, grazing (head down) or laughing
(mouth open showing only lower teeth).  Also a wooden fence, a jug of milk with cheese, a weedy yard, a
pumpkin and apples, a rocky climbing heap.  Roster kids Ben and Zoe appear with the goats.  Moving parts: eyes
blink, tails wag, ears twitch, flowers tilt, clouds drift.  The sun never moves."""
from b9lib import *

def goat9(x, y, s=1, c="#f4efe6", patch=None, horns="short", beard=False, ears="up", wool=False, kid=False, flip=False, graze=False, laugh=False):
    """a goat facing right, feet at x,y (about 300 tall at s=1)"""
    f = -1 if flip else 1
    k = .7 if kid else 1
    hoof = "#3d2a1a"
    legs = "".join(f'<rect x="{lx}" y="-120" width="20" height="116" rx="8" fill="{c}" {O4}/><rect x="{lx}" y="-16" width="20" height="16" fill="{hoof}" {O4}/>' for lx in (-74, -44, 46, 74))
    tail = part("wag", f'<path d="M-100 -170 l-24 -24 l8 30 Z" fill="{c}" {O4}/>', "100% 100%")
    body = f'<ellipse cx="0" cy="-160" rx="110" ry="58" fill="{c}" {O}/>'
    if wool:
        body = blob([(-80, -170, 40), (-30, -190, 46), (30, -190, 46), (80, -170, 40), (-50, -130, 40), (20, -130, 42), (80, -134, 34)], c, w=6)
    if patch:
        body += f'<path d="M-70 -200 Q-20 -220 20 -196 Q0 -150 -60 -150 Z" fill="{patch}"/><path d="M40 -140 Q70 -150 90 -130 Q70 -110 40 -116 Z" fill="{patch}"/>'
    hd = (f'<path d="M70 -190 Q90 -250 120 -264 Q170 -270 184 -214 Q188 -190 168 -184 Q140 -180 116 -192 Z" fill="{c}" {O}/>'
          f'<ellipse cx="176" cy="-206" rx="10" ry="8" fill="#e8a0a8" {O4}/>')
    if patch:
        hd += f'<path d="M118 -262 Q150 -250 172 -220 L184 -214 Q170 -200 150 -214 Q130 -236 112 -246 Z" fill="{patch}"/>'
    if ears == "floppy":
        hd += part("wag", f'<path d="M108 -246 Q60 -230 50 -170 Q70 -180 96 -224 Z" fill="{c}" {O4}/>', "100% 0%")
    else:
        hd += part("wag", f'<path d="M104 -248 l-44 -10 l36 26 Z" fill="{c}" {O4}/>', "100% 50%")
    if horns == "short":
        hd += f'<path d="M126 -262 q-6 -26 -22 -34 M142 -262 q2 -24 -10 -36" fill="none" stroke="{K}" stroke-width="14" stroke-linecap="round"/><path d="M126 -262 q-6 -26 -22 -34 M142 -262 q2 -24 -10 -36" fill="none" stroke="#c9b8a6" stroke-width="7" stroke-linecap="round"/>'
    elif horns == "long":
        hd += f'<path d="M128 -262 Q110 -330 50 -340" fill="none" stroke="{K}" stroke-width="20" stroke-linecap="round"/><path d="M128 -262 Q110 -330 50 -340" fill="none" stroke="#c9b8a6" stroke-width="11" stroke-linecap="round"/>'
    elif horns == "curly":
        hd += f'<path d="M126 -258 Q80 -310 60 -260 Q50 -220 90 -226" fill="none" stroke="{K}" stroke-width="20" stroke-linecap="round"/><path d="M126 -258 Q80 -310 60 -260 Q50 -220 90 -226" fill="none" stroke="#c9b8a6" stroke-width="11" stroke-linecap="round"/>'
    if beard:
        hd += f'<path d="M150 -186 l-10 50 l-14 -46 Z" fill="#e8e0d0" {O4}/>'
    if laugh:
        hd += f'<path d="M150 -196 Q166 -172 184 -196 Z" fill="#e05050" {O4}/><path d="M156 -186 h22" stroke="#fff" stroke-width="5"/>' + f'<path d="M134 -236 q8 -8 16 0" fill="none" stroke="{K}" stroke-width="5"/>'
    else:
        hd += f'<path d="M158 -192 q8 6 16 0" fill="none" stroke="{K}" stroke-width="4"/>' + part("blink", f'<circle cx="142" cy="-234" r="6" fill="{K}"/><circle cx="144" cy="-236" r="2" fill="#fff"/>')
    head = f'<g transform="rotate(50 90 -190)">{hd}</g>' if graze else hd     # grazing: the head bends down to the grass
    return f'<g transform="translate({x} {y}) scale({s * k * f} {s * k})">{tail}{legs}{body}{head}</g>'

def field(sky="#c8ecff", gc="#8bd46a", gy=430, sun_at=(520, 80), flowers=False):
    g = f'<rect width="600" height="600" fill="{sky}"/>' + (sun(*sun_at, 38) if sun_at else "") + part("drift", cloud(130 if not sun_at or sun_at[0] > 300 else 430, 90, .5))
    g += f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="{gc}" {O}/>'
    if flowers:
        g += part("tilt", "".join(f'<circle cx="{fx}" cy="{fy}" r="8" fill="#ffd23f" stroke="{K}" stroke-width="3"/>' for fx, fy in ((40, 520), (120, 580), (510, 540), (560, 590), (80, 470), (300, 590))), "50% 100%")
    return g

def fence(y, x0=-10, x1=610, c="#c9a070"):
    posts = "".join(f'<rect x="{px}" y="{y - 150}" width="26" height="160" rx="5" fill="{c}" {O4}/>' for px in range(int(x0) + 20, int(x1), 110))
    return posts + f'<rect x="{x0}" y="{y - 130}" width="{x1 - x0}" height="30" fill="{c}" {O}/><rect x="{x0}" y="{y - 60}" width="{x1 - x0}" height="30" fill="{c}" {O}/>'

def milkcheese(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 0 V-170 Q-60 -200 -30 -210 H30 Q60 -200 60 -170 V0 Z" fill="#ffffff" {O}/><path d="M60 -160 Q100 -150 90 -100 Q80 -70 60 -76" fill="none" stroke="{K}" stroke-width="10"/>'
            f'<path d="M-58 -120 H58" stroke="#dfe6ee" stroke-width="6"/><path d="M80 0 L220 0 L220 -70 L80 -40 Z" fill="#fff3c0" {O}/><circle cx="140" cy="-24" r="10" fill="#ffe08a"/><circle cx="190" cy="-40" r="8" fill="#ffe08a"/></g>')

def weeds(pts):
    return part("tilt", "".join(f'<path d="M{x} {y} q-14 -40 -30 -60 M{x} {y} q4 -50 0 -80 M{x} {y} q16 -40 34 -56" fill="none" stroke="#5a9a3a" stroke-width="8" stroke-linecap="round"/><circle cx="{x}" cy="{y - 84}" r="9" fill="#ffd23f" stroke="{K}" stroke-width="3"/>' for x, y in pts), "50% 100%")

def pumpkin(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="-30" cy="-50" rx="50" ry="50" fill="#ff8a1f" {O}/><ellipse cx="30" cy="-50" rx="50" ry="50" fill="#ff8a1f" {O}/>'
            f'<ellipse cx="0" cy="-52" rx="40" ry="52" fill="#ffa040" {O}/><path d="M0 -100 q6 -24 20 -30" fill="none" stroke="#3f8f3a" stroke-width="10" stroke-linecap="round"/></g>')

def apple(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-22" r="22" fill="#ef3b2c" {O4}/><path d="M0 -44 v-10" stroke="#5a3a24" stroke-width="5"/><path d="M2 -50 q14 -10 22 0 q-12 8 -22 0 Z" fill="#5bbf4a"/></g>'

def rocks(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-230 0 Q-220 -140 -100 -150 Q-60 -260 60 -250 Q140 -240 160 -150 Q240 -130 240 0 Z" fill="#b8b8c4" {O}/>'
            f'<path d="M-100 -150 Q-20 -130 60 -150 M60 -250 Q90 -200 70 -150" fill="none" stroke="#9a9aa8" stroke-width="7"/></g>')

P = {}
# cover: two goats look over a wooden fence
P["cover"] = svg("#c8ecff", field() + goat9(220, 520, 1.0, "#f4efe6", "#8a5626", "long", beard=True) + fence(520) + goat9(430, 500, .8, "#8a6a4a", horns="short", ears="floppy", flip=True))

# p3 what's so great about goats?  They give us food, help us, play with us, and make great pets
P["p3"] = svg("#d8f2ff", field("#d8f2ff", flowers=True) + goat9(130, 450, .45, "#ffffff", horns="none") + goat9(240, 460, .32, "#ffffff", horns="none", kid=True)
    + person("ben", 380, 590, .72, "excited") + goat9(250, 590, .65, "#8a5626", "#ffffff", horns="none", ears="floppy"))

# p4 goats provide food: goat milk, goat cheese
P["p4"] = svg("#e8e0ff", field("#e8e0ff", "#a8d86a", 380, None) + "".join(f'<circle cx="{fx}" cy="{fy}" r="7" fill="#c77ee0" stroke="{K}" stroke-width="2"/>' for fx in range(30, 600, 70) for fy in (400, 440))
    + goat9(500, 420, .4, "#ffffff", horns="short", flip=True) + f'<rect x="0" y="480" width="600" height="120" fill="#c98a4b"/><path d="M0 480 H600" stroke="{K}" stroke-width="6"/>' + milkcheese(200, 560, 1.1))

# p5 goats help us: they eat weeds in people's yards; we make wool cloth from soft goat hair
P["p5"] = svg("#d8f2ff", field("#d8f2ff", gy=420) + fence(430, -10, 610, "#ffffff") + weeds([(90, 560), (150, 590), (230, 570)]) + goat9(170, 580, .62, "#ffffff", horns="short", graze=True)
    + goat9(480, 590, .68, "#f4f4f8", horns="curly", wool=True, flip=True))

# p6 goats make great pets: they come when you call their name and are easy to take care of
babyheld = f'<g transform="translate(-50 -232) scale(.75)">{goat9(0, 0, 1, "#2b2b2b", "#ffffff", horns="none", kid=True)}</g>'
P["p6"] = svg("#e8d8c8", f'<rect width="600" height="600" fill="#c9a070"/>' + "".join(f'<path d="M{bx} 0 V600" stroke="#a87a4a" stroke-width="6"/>' for bx in range(60, 600, 90))
    + person("zoe", 300, 600, .95, "happy", over=babyheld))

# p7 goats like to be outdoors on sunny days, playing and eating all day
P["p7"] = svg("#c8ecff", field("#c8ecff", flowers=True) + goat9(250, 570, 1.05, "#e0e0e0", "#6e6e78", "long", beard=True, graze=True) + goat9(480, 470, .4, "#ffffff", horns="none", kid=True, flip=True))

# p8 goats are great to look at: long floppy ears, only lower teeth, two hard toes on each foot
P["p8"] = svg("#bfe0ff", field("#bfe0ff", gy=470, sun_at=None) + goat9(300, 590, 1.2, "#c0703a", "#f4efe6", "none", ears="floppy", laugh=True) + goat9(130, 590, .5, "#c0703a", horns="none", ears="floppy", kid=True))

# p9 both boy and girl goats can have long beards; some baby goats are born with tiny horns; goat hair is soft
barn = f'<rect x="0" y="80" width="260" height="380" fill="#c0392b" {O}/>' + "".join(f'<path d="M{bx} 80 V460" stroke="#a02a1a" stroke-width="6"/>' for bx in range(30, 260, 40))
P["p9"] = svg("#e8f6ff", field("#e8f6ff", gy=460, sun_at=(520, 80)) + barn + goat9(200, 590, .9, "#f4efe6", horns="long", beard=True) + goat9(440, 590, .6, "#ffffff", horns="short", kid=True, flip=True))

# p10 goats eat healthy foods: long grass, flowers and apples - anything yummy (a pumpkin, too)
P["p10"] = svg("#d8f2ff", field("#d8f2ff", "#a8c86a") + pumpkin(300, 590, 1.0) + apple(420, 590, 1.1) + apple(470, 580, .9)
    + goat9(170, 590, .75, "#ffffff", "#2b2b2b", "short", graze=True) + goat9(500, 520, .55, "#2b2b2b", "#ffffff", "short", flip=True, graze=True))

# p11 goats are strong and quick; they like to climb and jump; they play king of the mountain!
P["p11"] = svg("#c8ecff", field("#c8ecff", "#c9a070", 470, (90, 80)) + rocks(300, 590, 1.1)
    + goat9(300, 320, .5, "#ffffff", horns="none", kid=True) + goat9(150, 450, .45, "#d9b88a", horns="none", kid=True) + goat9(460, 450, .45, "#2b2b2b", "#ffffff", "none", kid=True, flip=True))

# p12 goats are smart, playful, gentle and helpful, fun and friendly: that's why goats are great!
P["p12"] = svg("#ffe9c8", field("#ffe9c8", gy=460, sun_at=(520, 80)) + goat9(270, 600, 1.3, "#2b2b36", "#ffffff", "long", beard=True, ears="floppy"))

save("goats-are-great", P)

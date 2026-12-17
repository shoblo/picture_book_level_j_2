"""Alistair's Night — new pictures for Picture books 10th part 1.
Alistair is a charcoal-black cat: b4lib's sitcat (as make5_halloween.py's blackcat, borrowed), sidecat, curlcat
and b5lib's lily_leap, all in the same dark colours.  Becky and Dan are new roster grown-ups in pyjamas (our own
looks, not the book's).  Borrowed, unchanged: blackcat (make5_halloween.py), bed8 (make8_baddream.py),
fireplace (make6_sweettale.py), vase (make9_anna.py), toymouse (make7_bestfriends.py).
New: a night house (blue walls, wooden floor), a grandfather clock at 2 o'clock with a swinging pendulum, a
mantel shelf, a broken vase, curtains, a cat-sized hero cape and mask, an armchair to sit in, a back door.
Moving parts: eyes blink, the pendulum swings (wag), tails wag, stars twinkle, the thought cloud bobs, zzz
drift.  No sun in this book (it is night)."""
from b10lib import *

blackcat = borrow10("make5_halloween.py", ["blackcat"])["blackcat"]
bed8 = borrow10("make8_baddream.py", ["bed8"])["bed8"]
fireplace = borrow10("make6_sweettale.py", ["fireplace"])["fireplace"]
vase = borrow10("make9_anna.py", ["vase"])["vase"]
toymouse = borrow10("make7_bestfriends.py", ["toymouse"])["toymouse"]
CAT = dict(c="#3d3a44", belly="#5a5662", dark="#2b2830")
WALL, FLOOR = "#5f74a8", "#a8743f"

ROSTER.update({
    "becky": (KD.P(style="long", hair="#c0782b", shirt="#ffb3cf"), SKINS["light"], dict(shirt="#ffb3cf", pants="#ffb3cf", shoes="#ff8fb1")),
    "dan": (KD.P(style="short", hair="#5a3a1c", shirt="#9fd0f0"), SKINS["light"], dict(shirt="#9fd0f0", pants="#9fd0f0", shoes="#5a3a24")),
})

def house(wall=WALL, window=True):
    g = f'<rect width="600" height="600" fill="{wall}"/><rect y="470" width="600" height="140" fill="{FLOOR}" {O}/>'
    g += "".join(f'<path d="M{x} 470 L{x - 30} 600" stroke="#8a5a2a" stroke-width="4"/>' for x in range(60, 640, 90))
    if window:
        g += (f'<rect x="400" y="60" width="160" height="150" rx="8" fill="#1e2650" {O}/>' + moon(510, 110, 24) + stars([(440, 100, .35), (450, 180, .3)], "#fff6b0")
              + f'<path d="M480 60 V210 M400 135 H560" stroke="#a0683a" stroke-width="8"/><rect x="400" y="60" width="160" height="150" rx="8" fill="none" {O}/>')
    return g

def gclock(x, y, s=1):
    """a grandfather clock at 2 o'clock; the pendulum swings"""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-420" width="120" height="420" rx="10" fill="#6a3e1c" {O}/>'
            f'<path d="M-70 -420 Q0 -470 70 -420 Z" fill="#6a3e1c" {O}/><circle cx="0" cy="-350" r="46" fill="#fff6d8" {O}/>'
            f'<path d="M0 -350 V-382 M0 -350 L26 -364" stroke="{K}" stroke-width="7" stroke-linecap="round"/>'
            f'<rect x="-34" y="-280" width="68" height="200" rx="8" fill="#3a2414" {O4}/>'
            + part("wag", f'<path d="M0 -276 V-130" stroke="#ffd23f" stroke-width="6"/><circle cx="0" cy="-124" r="20" fill="#ffd23f" {O4}/>', "50% 0%") + '</g>')

def sleepers(bx=300, by=560, w=400, awake=None, cat=""):
    """Becky and Dan asleep in bed; awake: 'becky' to open her eyes a little"""
    cid = f"bedclip{bx}"
    heads = (f'<clipPath id="{cid}"><rect x="0" y="0" width="600" height="{by - 60}"/></clipPath><g clip-path="url(#{cid})">'
             + bust("dan", bx - 60, by - 190, .42, "sleepy") + bust("becky", bx + 60, by - 190, .42, "sorry" if awake == "becky" else "sleepy") + '</g>')
    return bed8(bx, by, w, "#3fbf7f", "#2f9f6a", front=False) + heads + cat + bed8(bx, by, w, "#3fbf7f", "#2f9f6a")

def bedroom():
    return house(WALL) + f'<rect x="40" y="60" width="140" height="100" fill="#ffd23f" {O}/><rect x="56" y="74" width="108" height="72" fill="#7cc7ff"/>'

def mantel(x=300, y=330, w=360):
    return (fireplace(x, 470, 300, 230) + f'<rect x="{x - w / 2}" y="{y - 10}" width="{w}" height="26" rx="6" fill="#ffb3a0" {O}/>')

def brokenvase(x, y, s=1):
    sh = [(-60, 0, -20), (-20, 6, 30), (30, -2, -40), (64, 8, 15)]
    bits = "".join(f'<path transform="translate({sx} {sy}) rotate({r})" d="M-20 0 L0 -26 L22 -4 Z" fill="#7cc7ff" {O4}/>' for sx, sy, r in sh)
    fl = "".join(f'<circle cx="{fx}" cy="{fy}" r="16" fill="{c}" {O4}/><circle cx="{fx}" cy="{fy}" r="6" fill="#ffd23f"/>' for fx, fy, c in ((-90, -10, "#ff8fc0"), (100, -6, "#ffd23f"), (10, -20, "#ffffff")))
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="6" rx="110" ry="16" fill="#7ccbd8" opacity=".6"/>{bits}{fl}</g>' + part("twinkle", stars([(x - 120, y - 60, .6), (x + 120, y - 70, .5)], "#fff6b0"))

def curtain(x, y, h=420, c="#d9443a"):
    return f'<path d="M{x - 50} {y} H{x + 50} Q{x + 30} {y + h / 2} {x + 60} {y + h} H{x - 40} Q{x - 70} {y + h / 2} {x - 50} {y} Z" fill="{c}" {O}/>' + "".join(f'<path d="M{x + dx} {y + 10} Q{x + dx - 10} {y + h / 2} {x + dx + 6} {y + h - 10}" fill="none" stroke="#a82a22" stroke-width="4"/>' for dx in (-20, 10))

def hero(x, y, s=1):
    """Alistair as Kitty Super Hero: a red cape behind him and a blue eye mask (sitting cat, feet at x,y)"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 -126 Q-120 -60 -110 0 H110 Q120 -60 50 -126 Z" fill="#ef3b2c" {O}/></g>'
            + blackcat(x, y, s) + f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 -196 Q0 -210 60 -196 L58 -170 Q30 -178 0 -170 Q-30 -178 -58 -170 Z" fill="#2f9be1" {O4}/>'
            + f'<circle cx="-24" cy="-182" r="7" fill="#ffffff"/><circle cx="24" cy="-182" r="7" fill="#ffffff"/></g>')

def chairback(x, y, c="#8bd34a", c2="#6cae32"):
    return f'<rect x="{x - 110}" y="{y - 300}" width="220" height="220" rx="50" fill="{c2}" {O}/>'

def chairfront(x, y, c="#8bd34a"):
    return (f'<rect x="{x - 120}" y="{y - 120}" width="240" height="70" rx="20" fill="{c}" {O}/><rect x="{x - 140}" y="{y - 190}" width="50" height="150" rx="22" fill="{c}" {O}/>'
            f'<rect x="{x + 90}" y="{y - 190}" width="50" height="150" rx="22" fill="{c}" {O}/><rect x="{x - 110}" y="{y - 50}" width="20" height="50" fill="#a0683a" {O4}/><rect x="{x + 90}" y="{y - 50}" width="20" height="50" fill="#a0683a" {O4}/>')

def seated(who, x, y, s, expr, cut=470):
    """a roster person sitting in the armchair: a bust clipped at the seat"""
    return f'<clipPath id="seat{x}"><rect x="0" y="0" width="600" height="{cut}"/></clipPath><g clip-path="url(#seat{x})">{bust(who, x, y, s, expr)}</g>'

def lamp(x, y):
    return f'<path d="M{x} {y} V{y - 300}" stroke="{K}" stroke-width="8"/><path d="M{x - 60} {y - 300} H{x + 60} L{x + 40} {y - 380} H{x - 40} Z" fill="#ffd23f" {O}/><ellipse cx="{x}" cy="{y}" rx="40" ry="10" fill="{K}"/>'

def opendoor(x=60, y=470):
    return f'<rect x="{x}" y="{y - 330}" width="170" height="330" fill="#ffe9a8" {O}/><path d="M{x + 170} {y - 330} L{x + 230} {y - 300} V{y + 20} L{x + 170} {y}" fill="#a0683a" {O}/>'

P = {}
# cover: Alistair lies on his cushion near the grandfather clock
P["cover"] = svg(WALL, house() + gclock(130, 470, .9) + f'<ellipse cx="330" cy="500" rx="170" ry="36" fill="#ff8fb1" {O}/>' + curlcat(330, 505, 1.1, sleep=False, **CAT))

# p3 Dong! Dong! There goes the grandfather clock. It's 2 a.m. Time to get up.
P["p3"] = svg(WALL, house() + gclock(130, 470, .9) + f'<ellipse cx="350" cy="510" rx="170" ry="36" fill="#ff8fb1" {O}/>' + blackcat(350, 520, .8)
    + soundword(330, 130, "DONG!", 48, "#ffd23f", -8, "#ff8a1f"))

# p4 Look at this! They're sound asleep. Lazy people! It's time to get up. I want to play.
P["p4"] = svg(WALL, bedroom() + sleepers(330, 540) + sidecat(110, 590, .9, collar="#ff8a1f", **CAT) + zzz(200, 160))

# p5 Come on! Wake up! Where's my mouse? I want to play with my mouse. "Go away, Alistair," says Becky.
P["p5"] = svg(WALL, bedroom() + sleepers(300, 560, awake="becky", cat=blackcat(450, 420, .55)))

# p6 Oh, you'd rather play What's Under the Blanket? Pounce! Pounce! Pounce! "Stop it, Alistair!" says Dan.
P["p6"] = svg(WALL, bedroom() + sleepers(300, 560) + lily_leap(330, 330, .8, **CAT, collar="#ff8a1f") + soundword(140, 120, "POUNCE!", 40, "#ffd23f", -8, "#ff8a1f"))

# p7 Hey! You just pushed me off the bed. ... Let's play something else, something that isn't so rough.
P["p7"] = svg(WALL, bedroom() + sleepers(360, 560) + f'<g transform="rotate(-40 110 470)">{sidecat(110, 500, .8, collar="#ff8a1f", **CAT)}</g>'
    + part("twinkle", stars([(60, 360, .6), (190, 330, .5)], "#fff6b0")))

# p8 "Okay, Alistair! Out you go." What? You can't put me out. I want to be with you!
P["p8"] = svg(WALL, house(window=False) + opendoor(380) + person("becky", 240, 590, .72, "mad", over=blackcat(0, -200, .7)))

# p9 It's lonely out here. Come on. Let me in! If you don't let me in, I'll find another way to entertain myself.
P["p9"] = svg("#1e2650", nightsky() + moon(500, 90, 34) + f'<rect x="80" y="120" width="280" height="420" fill="#c9b08a" {O}/><rect x="140" y="180" width="160" height="360" fill="#7a4a24" {O}/><circle cx="280" cy="370" r="10" fill="#ffd23f" {O4}/>'
    + f'<rect y="540" width="600" height="70" fill="#5a6a7a" {O}/>' + blackcat(420, 580, .9))

# p10 Don't say I didn't warn you. I know I'm not supposed to be up here. But you're not entertaining me.
P["p10"] = svg(WALL, house() + mantel() + vase(380, 320, .7) + sidecat(230, 320, .7, collar="#ff8a1f", **CAT))

# p11 Oops. Don't worry, I'm okay. As for that vase, well . . . It was kind of ugly, don't you think?
P["p11"] = svg(WALL, house() + mantel() + blackcat(380, 320, .6) + brokenvase(300, 560, 1))

# p12 Now I'll find something else to do. Something that isn't so dangerous. I'll play Kitty Super Hero!
P["p12"] = svg(WALL, house() + blackcat(150, 590, .9) + think(390, 220, 340, 300, hero(390, 330, .75) + part("twinkle", stars([(280, 140, .6), (500, 150, .6)])), (200, 350)))

# p13 I'm watching for burglars. All clear to the east, but there's trouble to the west.
P["p13"] = svg(WALL, house() + curtain(360, 40) + f'<g transform="rotate(-70 360 300)">{sidecat(360, 330, .6, collar="#ff8a1f", **CAT)}</g>')

# p14 Oh. It's you. "Honey? Where are you going?" "I can't sleep. I'm going to read."
P["p14"] = svg(WALL, bedroom() + sleepers(420, 560, 300) + person("becky", 150, 590, .72, "smile") + blackcat(290, 590, .55))

# p15 "Come on, Alistair. You can come with me." Well, okay ... But no love stories. I hate love stories.
P["p15"] = svg("#5f74a8", house() + lamp(90, 560) + chairback(320, 560) + seated("becky", 320, 280, .55, "smile") + chairfront(320, 560)
    + bigbook(320, 380, .45, "#2f9be1") + blackcat(500, 590, .6))

# p16 "Hey! Look what I found." My mouse. How nice. But I've had a tough night. I'm ready to sleep.
P["p16"] = svg("#5f74a8", house() + lamp(90, 560) + chairback(320, 560) + seated("becky", 320, 280, .55, "happy") + chairfront(320, 560)
    + curlcat(320, 460, .8, **CAT) + toymouse(450, 300, 1, string_to=(400, 390)) + zzz(480, 420, .6))

save("alistairs-night", P)

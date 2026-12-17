"""Billy Gets Lost — new pictures for Picture books 8th.
Billy is a tan pup with brown ears and a blue collar; Emmy is roster Nina (blonde, light-blue top).  He chases
a grey striped cat down the street, through a farm and into the forest, then asks Fox, Cow and a sleepy barn Owl
the way home; Owl flies him back to the big house with the blue roof.
Moving parts: eyes blink, tails wag, the ball and the owl's wings bob/flap, Zzz drifts."""
from b8lib import *
import animals as A

_o = borrow8("make_birdcolors.py", ["owl"]); owl = _o["owl"]
_f = borrow8("make6_farms.py", ["barn"]); barn = _f["barn"]

def billy(x, y, s=.7, flip=False):
    """Billy, side view facing right (flip: left), feet at y, with a blue collar"""
    g = A.baby(0, 0, 1, "pup", flip=flip)
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s})">{g}'
            f'<path d="M{f * 52} -122 Q{f * 74} -100 {f * 96} -118" fill="none" stroke="{K}" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M{f * 52} -122 Q{f * 74} -100 {f * 96} -118" fill="none" stroke="#2f9be1" stroke-width="9" stroke-linecap="round"/><circle cx="{f * 74}" cy="-104" r="8" fill="#ffd23f" {O4}/></g>')

def cat(x, y, s=.6, pose="run", flip=False):
    g = sidecat(0, 0, 1, "#9aa3ad", "#e9edf1", "#5d6670", "#ff5fa2", pose, flip)
    stripes = "".join(f'<path d="M{dx} -96 q8 16 0 30" fill="none" stroke="#5d6670" stroke-width="7" stroke-linecap="round"/>' for dx in (-40, -16, 8))
    return f'<g transform="translate({x} {y}) scale({s})">{g}<g transform="scale({-1 if flip else 1} 1)">{stripes}</g></g>'

def emmy(x, y, s=.55, expr="happy", over="", wave=False):
    return person("nina", x, y, s, expr=expr, over=over, wave=wave)

def bighouse(x, y, s=1):
    """the big house with the blue roof, bottom-left at x,y"""
    win = lambda wx, wy: f'<rect x="{wx}" y="{wy}" width="50" height="50" fill="#cfeaff" {O4}/><path d="M{wx + 25} {wy} V{wy + 50} M{wx} {wy + 25} H{wx + 50}" stroke="{K}" stroke-width="4"/>'
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="0" y="-220" width="300" height="220" fill="#ffe08a" {O}/>'
            f'<path d="M-24 -220 L150 -330 L324 -220 Z" fill="#2f7de1" {O}/><path d="M20 -236 L150 -318 L280 -236" fill="none" stroke="#7cc7ff" stroke-width="8"/>'
            + win(30, -190) + win(220, -190) + win(30, -100) + f'<rect x="120" y="-110" width="60" height="110" fill="#ef4b3c" {O4}/><circle cx="168" cy="-56" r="5" fill="#ffd23f"/>'
            + win(220, -100) + '</g>')

def ball(x, y, r=18):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#c8f03a" {O4}/><path d="M{x - r} {y} q{r} {-r * .6:.0f} {2 * r} 0" fill="none" stroke="#fff" stroke-width="4"/>'

def field(sky="#cfeeff", gc="#8bd46a"):
    return f'<rect width="600" height="600" fill="{sky}"/>' + cloud(110, 80, .8) + cloud(470, 60, .7) + f'<path d="M-10 400 Q300 370 610 400 V610 H-10 Z" fill="{gc}" {O}/>'

def woods(sky="#e3f6d8"):
    trunks = "".join(f'<rect x="{tx}" y="120" width="40" height="320" fill="#8a5626" {O}/>' for tx in (40, 250, 520))
    tops = "".join(f'<circle cx="{tx + 20}" cy="{ty}" r="{r}" fill="{c}" {O}/>' for tx, ty, r, c in ((40, 110, 100, "#3f9a3a"), (250, 90, 110, "#4fae46"), (520, 100, 100, "#3f9a3a")))
    return (f'<rect width="600" height="600" fill="{sky}"/>' + trunks + tops + f'<path d="M-10 430 Q300 410 610 430 V610 H-10 Z" fill="#7cc35a" {O}/>'
            + f'<path d="M200 610 Q260 520 330 470 Q380 440 420 430" fill="none" stroke="#d9b47a" stroke-width="60" stroke-linecap="round"/>')

def fence(y=420, x0=-10, x1=610):
    return (f'<path d="M{x0} {y - 40} H{x1} M{x0} {y - 10} H{x1}" stroke="{K}" stroke-width="14"/><path d="M{x0} {y - 40} H{x1} M{x0} {y - 10} H{x1}" stroke="#fff" stroke-width="7"/>'
            + "".join(f'<rect x="{px}" y="{y - 60}" width="16" height="66" fill="#fff" {O4}/>' for px in range(x0 + 20, x1, 90)))

def barn_inside():
    planks = "".join(f'<path d="M{px} 0 V600" stroke="#8a5626" stroke-width="4"/>' for px in range(40, 600, 60))
    return (f'<rect width="600" height="600" fill="#c98a4b"/>' + planks + f'<rect x="60" y="80" width="200" height="130" fill="#cfeaff" stroke="#6e3f22" stroke-width="14"/>'
            f'<rect y="470" width="600" height="130" fill="#e8c46a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<path d="M{hx} 600 l8 -30 l8 30" fill="none" stroke="#c9a03a" stroke-width="4"/>' for hx in range(10, 600, 34))
            + f'<rect x="300" y="300" width="320" height="26" fill="#8a5626" {O}/>')

def sleepy_eyes():
    """eyelids over the owl's eyes (owl coordinates)"""
    return "".join(f'<circle cx="{ex}" cy="-70" r="31" fill="#c48a52" stroke="{K}" stroke-width="6"/><path d="M{ex - 20} -68 q20 14 40 0" fill="none" stroke="{K}" stroke-width="5"/>' for ex in (-36, 36))

def owl_sleep(x, y, s):
    return f'{owl(x, y, s)}<g transform="translate({x} {y}) scale({s})">{sleepy_eyes()}</g>'

def owl_fly(x, y, s):
    wings = (part("flap", f'<path d="M-80 -60 Q-200 -140 -220 -40 Q-160 -40 -80 0 Z" fill="#8a5a33" {O}/>', "100% 50%")
             + part("flapR", f'<path d="M80 -60 Q200 -140 220 -40 Q160 -40 80 0 Z" fill="#8a5a33" {O}/>', "0% 50%"))
    return f'<g transform="translate({x} {y}) scale({s})">{wings}</g>' + owl(x, y, s)

P = {}
# cover: Emmy and Billy in front of the big house with the blue roof
P["cover"] = svg("#cfeeff", field() + bighouse(40, 410, .9) + tree(520, 420, .8) + emmy(440, 590, .6, wave=True) + billy(200, 590, .72) + ball(330, 585))

# p3 Billy is a puppy who lives in the big house; Emmy plays fetch with him
P["p3"] = svg("#d8f2ff", field("#d8f2ff") + bighouse(300, 410, .85) + emmy(100, 590, .55) + billy(320, 590, .68, flip=True) + part("bob", ball(215, 400)))

# p4 Emmy throws the ball, then Billy sees Cat, drops the ball and chases Cat
P["p4"] = svg("#cfeeff", field() + bush(80, 420, .8) + ball(140, 560) + billy(260, 580, .7) + cat(470, 560, .6, "run")
    + soundword(330, 140, "Cat!", 44, "#fff36b", -8, "#ff6b5b"))

# p5 down the street, through the farm and into the forest (one long road), Emmy calls "Come back, Billy!"
strip = (f'<rect width="600" height="600" fill="#cfeeff"/><rect x="0" y="0" width="200" height="420" fill="#ffe9c8"/>' + building(20, 420, 150, 220, "#ffb8a0", rows=3, cols=2)
         + barn(300, 420, .6) + tree(470, 420, .7) + tree(560, 430, .6)
         + f'<path d="M-10 420 H610 V610 H-10 Z" fill="#8bd46a" {O}/><path d="M-10 500 Q300 470 610 520" fill="none" stroke="#c9ced6" stroke-width="70"/>')
P["p5"] = svg("#cfeeff", strip + emmy(60, 470, .32, wave=True) + bubble(170, 120, "Come back, Billy!", 30) + billy(300, 520, .55) + cat(490, 520, .5, "run"))

# p6 Cat climbs up a tree; Billy turns to go home but cannot see his house: "Oh, no, I am lost"
bigtree = (f'<rect x="380" y="90" width="80" height="400" fill="#8a5626" {O}/><path d="M440 260 L560 200" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M440 260 L560 200" stroke="#8a5626" stroke-width="22" stroke-linecap="round"/>'
           f'<circle cx="420" cy="90" r="160" fill="#4fae46" {O}/>')
P["p6"] = svg("#e3f6d8", woods() + bigtree + cat(510, 222, .45, "crouch", flip=True) + billy(200, 560, .75, flip=True) + bubble(140, 260, "Oh, no!", 40, "right"))

# p7 Billy runs down a path and meets Fox: "How can I get home?"
P["p7"] = svg("#e3f6d8", woods() + fox(420, 520, .75, flip=True, sit=True) + billy(170, 560, .7) + bubble(170, 260, "How can I get home?", 30))

# p8 Fox has never been out of the forest: "Ask Cow in the farmer's field" — Billy runs off to the field
P["p8"] = svg("#d8f2ff", field("#d8f2ff") + barn(470, 400, .55) + A.baby(150, 425, .35, "cow") + A.baby(300, 420, .3, "cow") + fence(430)
    + f'<path d="M260 610 Q320 520 420 470" fill="none" stroke="#d9b47a" stroke-width="50" stroke-linecap="round"/>' + billy(330, 560, .6) + fox(110, 590, .55, sit=True))

# p9 Billy talks to Cow: "I am lost. Do you know the way to my house?" - "Ask Owl."
P["p9"] = svg("#cfeeff", field() + barn(480, 400, .6) + fence(440, -10, 360) + A.baby(150, 560, .9, "cow") + billy(470, 585, .62, flip=True)
    + bubble(360, 160, "Ask Owl!", 36, "left"))

# p10 in the barn: "Please wake up, Owl. I need your help. I am lost!"
P["p10"] = svg("#c98a4b", barn_inside() + owl_sleep(470, 215, .8) + part("drift", text(320, 120, "Z z z", 44, "#7c4dff")) + billy(180, 590, .75)
    + soundword(240, 300, "Wake up!", 34, "#fff36b", -8, "#ff6b5b"))

# p11 "Yes, I do," Owl says.  Owl flies, and Billy chases her
P["p11"] = svg("#d8f2ff", field("#d8f2ff") + owl_fly(400, 230, .6) + billy(200, 580, .7) + '<path d="M120 520 h-60 M110 560 h-70" stroke="#7aa0c0" stroke-width="6" stroke-linecap="round"/>')

# p12 home! Billy sees Emmy at the big house with the blue roof; "Thank you, Owl"
P["p12"] = svg("#cfeeff", field() + bighouse(260, 410, .9) + owl_fly(130, 140, .4) + emmy(140, 590, .55, expr="happy", wave=True) + billy(350, 590, .66, flip=True)
    + heart(250, 300, .6))

save("billy-gets-lost", P)

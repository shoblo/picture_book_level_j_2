"""Monsters' Stormy Day — new pictures for Picture books 8th.
Pink Bonk, green Lurk and teal Uzzle (mon8 from make8_loosetooth.py) play inside on a stormy day: cowboys
(hats and stick horses borrowed from make8_monhalloween.py), a circus (ringmaster hat, juggling, a big ball),
cardboard-box race cars on an oval rug, watching the rain, Lurk's loud song, a sheet over two chairs, the
lights going out and shadow puppets in the flashlight beam.  The darkness is a dark layer with the beam cut out
of it (an SVG mask).  Moving parts: eyes blink, tails wag, rain and music notes drift, lightning and the
idea bulb twinkle, juggled balls and the shadow bunny bob, the box cars' wheels spin."""
import random
from b8lib import *

_s = borrow8("make6_snag.py", ["MON"]); MON = _s["MON"]
mon8 = borrow8("make8_loosetooth.py", ["mon8"], MON=MON)["mon8"]
_c = borrow8("make8_monhalloween.py", ["cowboyhat", "stickhorse"])
cowboyhat, stickhorse = _c["cowboyhat"], _c["stickhorse"]
rain = borrow8("make7_weather.py", ["rain"], random=random)["rain"]

UP_R = ((-80, -100), (80, -300))
UP_2 = ((-80, -300), (80, -300))
EARS = ((-84, -276), (84, -276))

def bolt(x, y, s=1):
    return part("twinkle", f'<path d="M{x} {y} l-40 {90 * s:.0f} h30 l-30 {80 * s:.0f} l70 -110 h-32 l32 -60 Z" fill="#ffe14d" {O4}/>')

def storm(flash=False):
    sky = "#9aa8c8" if flash else "#4a5878"
    return (f'<rect x="300" y="40" width="300" height="260" fill="{sky}"/>' + cloud(400, 90, .9, "#3d4660") + cloud(520, 110, .8, "#3d4660")
            + rain(330, 560, 120, 250, 18, 7) + (bolt(470, 120, 1.1) if flash else ""))

def playroom(flash=False, wall="#fff1d6", floor="#7cc7ff"):
    """a playroom with a big window on the storm (window x 330-550, y 60-260)"""
    return (f'<rect width="600" height="600" fill="{wall}"/><rect x="330" y="60" width="220" height="200" rx="8" fill="#4a5878" {O}/>'
            f'<clipPath id="wst"><rect x="334" y="64" width="212" height="192"/></clipPath><g clip-path="url(#wst)">{storm(flash)}</g>'
            f'<path d="M440 60 V260 M330 160 H550" stroke="{K}" stroke-width="6"/><rect x="320" y="256" width="240" height="16" rx="4" fill="#c98a4b" {O4}/>'
            f'<rect y="470" width="600" height="130" fill="{floor}"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>')

def tophat(c="#2b2b2b"):
    return f'<rect x="-50" y="-450" width="100" height="100" fill="{c}" {O}/><rect x="-80" y="-358" width="160" height="16" rx="6" fill="{c}" {O}/><rect x="-50" y="-376" width="100" height="16" fill="#ef3b2c"/>'

def bigball(x, y, r=70):
    """a striped circus ball resting on the floor at y"""
    stripes = "".join(f'<path d="M{x + dx} {y - r * 2 + 6} Q{x + dx * 1.8:.0f} {y - r} {x + dx} {y - 6}" fill="none" stroke="{c}" stroke-width="14"/>' for dx, c in ((-34, "#ffd23f"), (0, "#2f9be1"), (34, "#ffd23f")))
    return f'<circle cx="{x}" cy="{y - r}" r="{r}" fill="#ef4b3c" {O}/>' + stripes + f'<circle cx="{x}" cy="{y - r}" r="{r}" fill="none" {O}/>'

def juggle(x, y):
    return "".join(part("bob", f'<circle cx="{x + dx}" cy="{y + dy}" r="16" fill="{c}" {O4}/>') for dx, dy, c in ((-50, 0, "#ffd23f"), (0, -50, "#3fbf7f"), (50, 0, "#ff5fa2")))

def boxcar(c="#d9a066", num="1"):
    wheel = lambda wx: part("spin", f'<circle cx="{wx}" cy="-24" r="30" fill="#3d4651" {O4}/><path d="M{wx - 22} -24 H{wx + 22} M{wx} -46 V-2" stroke="#b8c0ca" stroke-width="5"/>', "50% 50%")
    return (f'<rect x="-130" y="-170" width="260" height="130" fill="{c}" {O}/><path d="M-130 -170 L-110 -196 H110 L130 -170" fill="#c98a4b" {O4}/>'
            + text(0, -88, num, 56, "#ef3b2c") + wheel(-80) + wheel(80))

def track():
    return f'<ellipse cx="300" cy="530" rx="290" ry="66" fill="#3d4651" {O}/><ellipse cx="300" cy="530" rx="200" ry="34" fill="#8bd46a" {O4}/><ellipse cx="300" cy="530" rx="245" ry="50" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="20 16"/>'

def mess():
    return (f'<circle cx="80" cy="540" r="26" fill="#ffd23f" {O4}/><rect x="470" y="510" width="60" height="44" fill="#3fbf7f" {O4}/><path d="M140 580 L230 520" stroke="{K}" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M140 580 L230 520" stroke="#e0b070" stroke-width="9" stroke-linecap="round"/><rect x="380" y="540" width="70" height="40" fill="#ef4b3c" {O4}/><circle cx="560" cy="560" r="20" fill="#7c4dff" {O4}/>'
            f'<path d="M40 470 l40 -60 l40 60 Z" fill="#ff8fb1" {O4}/>')

def notes_(x, y, n=3, big=False):
    sz = 64 if big else 44
    return part("drift", "".join(text(x + k * 56, y - (k % 2) * 40, "♪♫"[k % 2], sz, "#7c4dff") for k in range(n)))

def bulb(x, y):
    return part("twinkle", f'<circle cx="{x}" cy="{y}" r="34" fill="#fff36b" {O4}/><rect x="{x - 16}" y="{y + 30}" width="32" height="22" fill="#b8c0ca" {O4}/>'
                + "".join(f'<path d="M{x + 50 * c:.0f} {y + 50 * s_:.0f} l{14 * c:.0f} {14 * s_:.0f}" stroke="#ffb627" stroke-width="6" stroke-linecap="round"/>' for c, s_ in ((1, 0), (-1, 0), (0, -1), (.7, -.7), (-.7, -.7))))

def flashlight(hx, hy, rot=0):
    return f'<g transform="translate({hx} {hy}) rotate({rot})"><rect x="-14" y="-20" width="70" height="40" rx="8" fill="#ffb627" {O4}/><path d="M56 -20 L80 -32 V32 L56 20 Z" fill="#ffd23f" {O4}/></g>'

def chairs_sheet(x=400, y=470):
    """two chairs (seen from the side) with a white sheet across their backs, hanging like a screen"""
    chair = lambda cx: f'<rect x="{cx - 8}" y="{y - 210}" width="16" height="210" fill="#a0683a" {O4}/><rect x="{cx - 40}" y="{y - 90}" width="60" height="14" fill="#a0683a" {O4}/><rect x="{cx - 40}" y="{y - 76}" width="12" height="76" fill="#a0683a" {O4}/>'
    sheet = f'<path d="M{x - 130} {y - 220} H{x + 130} L{x + 140} {y - 40} Q{x} {y - 60} {x - 140} {y - 40} Z" fill="#fff" {O}/>'
    return chair(x - 120) + chair(x + 130) + sheet

def dark(beam=None, extra=""):
    """the room after the lights go off: a dark layer, with the flashlight beam (a polygon) cut out of it"""
    hole = f'<polygon points="{beam}" fill="#000"/>' if beam else ""
    glow = f'<polygon points="{beam}" fill="#fff6b0" opacity=".35"/>' if beam else ""
    return (f'<mask id="lights"><rect width="600" height="600" fill="#fff"/>{hole}</mask>'
            f'<rect width="600" height="600" fill="#0f1230" opacity=".82" mask="url(#lights)"/>' + glow + extra)

def shadow_bird(x, y, s=1):
    return f'<path transform="translate({x} {y}) scale({s})" d="M-90 0 Q-40 -60 0 -10 Q40 -60 90 0 Q40 -24 10 10 Q0 30 -10 10 Q-40 -24 -90 0 Z" fill="#2b2f45"/>'

def shadow_bunny(x, y, s=1):
    """the classic hand-shadow bunny: a round head with two tall ears and a nose"""
    return (f'<g transform="translate({x} {y}) scale({s})" fill="#2b2f45"><ellipse cx="0" cy="20" rx="66" ry="50"/>'
            f'<ellipse cx="-24" cy="-60" rx="18" ry="62" transform="rotate(-12 -24 -60)"/><ellipse cx="22" cy="-60" rx="18" ry="62" transform="rotate(14 22 -60)"/>'
            f'<path d="M60 20 L90 34 L60 46 Z"/></g>')

P = {}
# cover: the three friends at the window while the storm flashes outside
P["cover"] = svg("#fff1d6", playroom(True) + mon8("lurk", 110, 580, .46, "surprised") + mon8("bonk", 260, 580, .52, "look") + mon8("uzzle", 420, 580, .46, "surprised"))

# p3 a stormy day, the monsters play inside; first they pretend to be cowboys
P["p3"] = svg("#fff1d6", playroom() + "".join(mon8(w, x, 580, .44, "happy", held=cowboyhat() + stickhorse(-80, -100)) for w, x in (("bonk", 110), ("lurk", 300), ("uzzle", 480))))

# p4 next they pretend to work in a circus: ringmaster Bonk, juggling Uzzle, Lurk balancing on a big ball
P["p4"] = svg("#fff1d6", playroom() + mon8("bonk", 100, 580, .46, "proud", hands=UP_R, held=tophat()) + bigball(470, 580, 72)
    + mon8("lurk", 470, 440, .36, "happy", hands=UP_2) + mon8("uzzle", 280, 580, .44, "happy", hands=UP_2) + juggle(280, 400))

# p5 then they race cars around an oval track (cardboard-box cars on a rug)
P["p5"] = svg("#fff1d6", playroom(floor="#c9a77a") + track() + mon8("lurk", 160, 560, .4, "proud", held=boxcar("#d9a066", "2"))
    + mon8("bonk", 330, 590, .44, "happy", held=boxcar("#e8b468", "1")) + mon8("uzzle", 490, 560, .4, "happy", held=boxcar("#c98a4b", "3")))

# p6 "My room is a mess," says Bonk. "Let's play quietly for a while."
P["p6"] = svg("#fff1d6", playroom() + mess() + mon8("bonk", 300, 560, .55, "upset", hands=EARS) + mon8("uzzle", 470, 560, .4, "look"))

# p7 "Watching the rain is quiet," says Uzzle; they watch the storm out of the window
P["p7"] = svg("#fff1d6", playroom() + mon8("uzzle", 360, 580, .42, "look") + mon8("bonk", 470, 580, .44, "look") + mon8("lurk", 140, 580, .44, "happy"))

# p8 "Some monsters sing while it rains," says Lurk. "I will sing for you."
P["p8"] = svg("#fff1d6", playroom() + mon8("lurk", 200, 580, .55, "proud", hands=UP_2) + notes_(270, 200) + mon8("bonk", 410, 580, .42, "look") + mon8("uzzle", 530, 580, .4, "happy"))

# p9 Lurk sings in his loudest voice; Bonk and Uzzle cover their ears
P["p9"] = svg("#fff1d6", playroom() + mon8("lurk", 170, 580, .58, "surprised", hands=UP_2) + notes_(250, 180, 4, True)
    + mon8("bonk", 400, 580, .42, "upset", hands=EARS) + mon8("uzzle", 530, 580, .38, "upset", hands=EARS))

# p10 then Bonk has an idea: "I know what we can do! Let's make shadow puppets!"
P["p10"] = svg("#fff1d6", playroom() + mon8("bonk", 220, 580, .6, "proud", hands=UP_R) + bulb(220, 150) + mon8("uzzle", 460, 580, .42, "surprised"))

# p11 Uzzle finds a bright flashlight; Lurk covers two chairs with a white sheet; "We need one more thing"
P["p11"] = svg("#fff1d6", playroom() + chairs_sheet() + mon8("uzzle", 100, 580, .44, "happy", held=flashlight(80, -100)) + mon8("lurk", 400, 580, .38, "happy", hands=UP_2)
    + mon8("bonk", 230, 580, .44, "look"))

# p12 "Do you need me to sing?" asks Lurk. "No, not that," says Bonk.  Just then, lightning flashes outside
P["p12"] = svg("#fff1d6", playroom(True) + chairs_sheet() + mon8("lurk", 110, 580, .46, "happy", hands=UP_2) + mon8("bonk", 250, 580, .46, "surprised", hands=EARS)
    + mon8("uzzle", 545, 590, .3, "surprised", held=flashlight(80, -100)))

# p13 thunder rattles the house; the lights go off and the room is dark — "Perfect!" says Bonk
P["p13"] = svg("#fff1d6", playroom(True) + chairs_sheet() + mon8("bonk", 160, 580, .5, "proud", hands=UP_2) + mon8("uzzle", 560, 590, .32, "surprised")
    + dark() + soundword(170, 130, "BOOM!", 56))

# p14 Uzzle turns on the flashlight; it lights up the dark room
beam = "180,527 520,240 545,440"   # from the flashlight's tip to the sheet
P["p14"] = svg("#fff1d6", playroom() + chairs_sheet() + mon8("uzzle", 110, 580, .44, "proud", held=flashlight(80, -100, -14)) + mon8("bonk", 270, 580, .4, "happy")
    + dark(beam))

# p15 then Bonk holds his hands in front of the light to make shapes
beam2 = "160,527 540,200 560,460"
P["p15"] = svg("#fff1d6", playroom() + chairs_sheet() + mon8("uzzle", 90, 580, .4, "happy", held=flashlight(80, -100, -14))
    + dark(beam2, shadow_bird(440, 360, .7)) + mon8("bonk", 250, 580, .44, "proud", hands=UP_2))

# p16 "Shadow puppets!" says Uzzle. "Just right for a stormy day," says Bonk
P["p16"] = svg("#fff1d6", playroom() + chairs_sheet() + mon8("uzzle", 90, 580, .4, "happy", held=flashlight(80, -100, -14))
    + mon8("lurk", 560, 600, .3, "happy") + dark(beam2, part("bob", shadow_bunny(440, 370, .6))) + mon8("bonk", 240, 580, .42, "happy", hands=UP_2))

save("monsters-stormy-day", P)

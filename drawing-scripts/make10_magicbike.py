"""The Magic Bike — new pictures for Picture books 10th part 2 (our own drawings, not the book's).
Jayden and Pat are new roster kids with our own looks; Jayden's grey cat is the library sitcat/sidecat.
Borrowed, unchanged: bike (and the rider head it uses) from vehicles.py..
From the shared library: person, room, sofa, house, sidewalk, yard, sparkle, lines, stars.
New: a front door with a mail slot, a falling envelope, the prize letter (cereal box, juice box and bike
icons), the instruction card, a big BIG WOW box, a glow burst, tyre tracks on walls and ceiling, a bucket and
sponge, a RETURN TO SENDER box.
Moving parts: eyes blink, wheels spin, the glow and sparkles twinkle, the cat's tail wags. The sun never moves."""
from b10lib import *

_V = borrow10("vehicles.py", ["bike", "head"], kid=KD.kid)
bike = _V["bike"]

ROSTER.update({
    "jayden": (KD.P(style="short", hair="#1f1a17", shirt="#2b2b2b"), SKINS["dark"], dict(shirt="#2b2b2b", pants="#a8743a", shoes="#2f6fd0")),
    "pat": (KD.P(style="long", hair="#e8c050", shirt="#ff8fb8"), SKINS["light"], dict(shirt="#ff8fb8", pants="#3f6fb5", shoes="#ffffff")),
})


def ten():
    """the orange 10 on Jayden's black shirt (person over=..., body coordinates)"""
    return f'<text x="0" y="-280" text-anchor="middle" {FONT} font-size="64" fill="#ff8a1f">10</text>'


def jayden(x, y, s=.5, expr="happy", wave=False, over=""):
    return person("jayden", x, y, s, expr, over=ten() + over, wave=wave)


def rider():
    p, skin, cols = ROSTER["jayden"]
    return (p, skin, cols["shirt"])


def door(x, y, w=180, h=330, slot=True):
    """a front door, bottom-left x, y, with a brass mail slot"""
    sl = f'<rect x="{x + 40}" y="{y - h + 90}" width="{w - 80}" height="20" rx="6" fill="#d9a830" {O4}/>' if slot else ""
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="#e88a6a" {O}/><rect x="{x + 24}" y="{y - h + 140}" width="{w - 48}" height="{h - 170}" fill="#d9775a" {O4}/>'
            + sl + f'<circle cx="{x + w - 30}" cy="{y - h / 2}" r="12" fill="#d9a830" {O4}/>')


def envelope(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-60" y="-40" width="120" height="80" rx="6" fill="#c8f0a8" {O4}/>'
            f'<path d="M-60 -40 L0 6 L60 -40" fill="none" stroke="{K}" stroke-width="4"/></g>')


def cereal(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-30" y="-80" width="60" height="80" rx="4" fill="#ffd23f" {O4}/><circle cx="0" cy="-44" r="16" fill="#ef4b3c"/></g>'


def juice(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-24" y="-60" width="48" height="60" rx="4" fill="#ff8a1f" {O4}/><path d="M10 -60 L20 -90" stroke="#ff5fa2" stroke-width="6"/><circle cx="0" cy="-30" r="12" fill="#ffd23f"/></g>'


def letter():
    """the prize letter, filling the page"""
    t = lambda x, y, txt, size=34, c=K: f'<text x="{x}" y="{y}" text-anchor="middle" {FONT} font-size="{size}" fill="{c}">{txt}</text>'
    return (f'<rect width="600" height="600" fill="#ffe3ec"/><rect x="40" y="40" width="520" height="520" rx="16" fill="#fff6fa" {O}/>'
            + t(300, 110, "You are a winner of the") + t(300, 160, "Big Wow Contest!", 46, "#ef4b3c")
            + t(160, 250, "1st", 30) + t(300, 250, "2nd", 30) + t(440, 250, "3rd", 30)
            + cereal(160, 360, 1) + juice(300, 350, 1.1) + bike(440, 340, .45, "#ff8fb8")
            + t(300, 460, "Your prize is on its way!", 32, "#2f6fd0") + sparkle([(100, 480, 1), (500, 480, 1)]))


def card():
    t = lambda y, txt, size=34, c=K: f'<text x="300" y="{y}" text-anchor="middle" {FONT} font-size="{size}" fill="{c}">{txt}</text>'
    return (f'<rect width="600" height="600" fill="#cfe3f2"/><g transform="rotate(-6 300 300)"><rect x="80" y="80" width="440" height="440" rx="10" fill="#fff1b0" {O}/>'
            + t(180, "To turn on", 44) + t(236, "magic bike:", 44) + t(330, "Say the magic word", 34) + t(390, "A-bra-ca-da-bra", 40, "#7c4dff") + t(450, "backward.", 34) + '</g>')


def bigbox(x, y, s=1, open_=False, label="BIG WOW"):
    flaps = f'<path d="M-160 -180 L-190 -230 L-10 -220 L0 -180 Z M160 -180 L190 -230 L10 -220 L0 -180 Z" fill="#c8e07a" {O4}/>' if open_ else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-160" y="-180" width="320" height="180" fill="#d9ec8a" {O}/>' + flaps
            + f'<text x="0" y="-70" text-anchor="middle" {FONT} font-size="52" fill="{K}">{label}</text></g>')


def glow(x, y, s=1):
    pts = " ".join(f'{x + (190 if k % 2 == 0 else 120) * s * math.cos(k * math.pi / 10):.0f},{y + (190 if k % 2 == 0 else 120) * s * math.sin(k * math.pi / 10):.0f}' for k in range(20))
    return part("twinkle", f'<polygon points="{pts}" fill="#e3c8ff" stroke="#b07ce8" stroke-width="6"/>')


def tracks(d):
    """tyre tracks along a path"""
    return f'<path d="{d}" fill="none" stroke="#6b5a4a" stroke-width="18" stroke-dasharray="6 10" opacity=".7"/>'


def livingroom(gy=470):
    return (room("#e8eef8", "#e0a860", gy) + f'<rect x="420" y="80" width="140" height="120" fill="#bfe9ff" {O}/><path d="M490 80 V200 M420 140 H560" stroke="{K}" stroke-width="5"/>'
            + sofa(200, gy + 10, 300, "#9be08a", "#7cc96a"))


def bucket(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 -80 L-40 0 H40 L50 -80 Z" fill="#9be08a" {O}/><path d="M-50 -80 Q0 -130 50 -80" fill="none" stroke="{K}" stroke-width="5"/>'
            f'<rect x="-30" y="-100" width="50" height="26" rx="8" fill="#ffd23f" {O4}/></g>')


def sponge(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-34" y="-20" width="68" height="40" rx="10" fill="#ffd23f" {O4}/></g>'


P = {}

# cover: Jayden on his bike in front of the house
P["cover"] = svg("#bfe9ff", yard("#bfe9ff", 460) + house(330, 460, 220, 170, "#d9b07a", "#8a5a34", "#e88a6a") + sidewalk(470, 40)
    + bike(260, 560, .9, "#ff8fb8", rider()) + person("pat", 520, 600, .42, "happy", wave=True))

# p3 Click, plop! A letter fell through the mail slot. Jayden looked up ... early Sunday morning ... "We don't usually get mail on Sunday."
P["p3"] = svg("#f2c9b8", room("#f2c9b8", "#6a8ad9", 470) + door(330, 470) + envelope(420, 300, .7, 20) + lines(470, 230, 3, -60, 24)
    + jayden(180, 600, .5, "excited") + sitcat(300, 600, .45))

# p4 Jayden picked up the envelope. His name was on it, so he opened it.
P["p4"] = svg("#f2c9b8", room("#f2c9b8", "#6a8ad9", 470) + door(380, 470) + jayden(250, 600, .55, "happy", over=envelope(100, -250, .9, -10)) + sitcat(90, 600, .45))

# p4 side box, the letter: You are a winner of the Big Wow Contest! 1st prize: a box of cereal. 2nd prize: a juice box. 3rd prize: a magic bike.
P["p5"] = svg("#ffe3ec", letter())

# PDF p5 "That's strange," Jayden said to the cat. "I didn't enter a contest." He wondered which prize he would get.
P["p6"] = svg("#f2c9b8", room("#f2c9b8", "#c98a4b", 470) + "".join(f'<rect x="{420 - 30 * k}" y="{470 - 40 * (k + 1)}" width="{180 + 30 * k}" height="40" fill="#a8743a" {O4}/>' for k in range(6))
    + jayden(260, 600, .52, "excited", over=f'<g transform="translate(110 -250)"><rect x="-50" y="-36" width="100" height="72" fill="#ffe3ec" {O4}/></g>')
    + sitcat(440, 600, .45) + think(180, 120, 200, 120, cereal(120, 150, .6) + juice(180, 146, .6) + bike(250, 150, .25, "#ff8fb8"), (240, 250)))

# p6 Two days later, a big box was waiting for Jayden when he got home. He opened it.
P["p7"] = svg("#bfe9ff", yard("#bfe9ff", 440)
    + bigbox(320, 580, 1, open_=True) + jayden(150, 600, .5, "excited", wave=True))

# p7 "This must be the magic bike," Jayden said. He got on and began to pedal.
P["p8"] = svg("#bfe9ff", yard("#bfe9ff", 450) + house(40, 450, 240, 180, "#d9b07a", "#8a5a34", "#e88a6a") + sidewalk(470, 50)
    + bike(330, 560, .9, "#ff8fb8", rider()) + person("pat", 530, 600, .4, "happy"))

# p8 "It's a nice bike, but what's so magic about it?" Jayden wondered. He took the bike and the box inside.
P["p9"] = svg("#e8eef8", livingroom() + bigbox(200, 590, .6, open_=True) + bike(450, 560, .6, "#ff8fb8") + jayden(310, 600, .5, "smile") + sitcat(80, 600, .4))

# p9 Then he saw that there were instructions in the box.
P["p10"] = svg("#e8eef8", livingroom() + bigbox(300, 600, .9, open_=True) + f'<g transform="rotate(-10 300 400)"><rect x="250" y="350" width="100" height="70" fill="#fff1b0" {O4}/></g>'
    + jayden(500, 600, .5, "excited"))

# p9 instruction card: To turn on magic bike: Say the magic word A-bra-ca-da-bra backward.
P["p11"] = svg("#cfe3f2", card())

# p10 "Arb-ad-ac-arb-a," Jayden said slowly. The bike started to glow. It began to move by itself. Jayden quickly jumped on.
P["p12"] = svg("#e8eef8", livingroom() + glow(230, 470, 1) + bike(230, 560, .75, "#ff8fb8") + jayden(470, 600, .5, "excited", over=f'<g transform="translate(100 -240)"><rect x="-40" y="-30" width="80" height="56" fill="#fff1b0" {O4}/></g>')
    + sparkle([(120, 300, 1), (340, 290, .8), (230, 250, .9)]))

# p11 The bike took off like a rocket ... rode upside-down on the ceiling ... down one wall and up another.
P["p13"] = svg("#e8eef8", room("#e8eef8", "#e0a860", 470) + tracks("M40 470 Q20 300 60 60 H540 Q580 300 560 470")
    + f'<g transform="rotate(180 300 150)">{bike(300, 130, .75, "#ff8fb8", rider())}</g>' + lines(470, 110, 3, 0, 30))

# p12 Finally the bike stopped. Tire prints everywhere. "Uh-oh ... I'm going to be in big trouble."
P["p14"] = svg("#e8eef8", livingroom() + tracks("M20 100 L580 330 M40 360 L560 60 M100 40 Q300 260 520 40") + bike(170, 560, .65, "#ff8fb8")
    + jayden(430, 600, .52, "scared"))

# p13 Jayden cleaned up.
P["p15"] = svg("#e8eef8", room("#e8eef8", "#e0a860", 470) + tracks("M380 60 L590 260") + jayden(300, 600, .55, "happy", wave=True, over=sponge(128, -478, 1.2))
    + bucket(470, 600, .9) + sitcat(110, 600, .45))

# p14 He put the magic bike back into its box.
P["p16"] = svg("#e8eef8", livingroom() + bigbox(320, 600, 1) + jayden(500, 600, .5, "happy")
    + sitcat(110, 600, .45))

# p15 "Hey, Jayden," called Pat. "Do you want to ride your bike with me?" "No thanks ... I think I'll stick with walking."
P["p17"] = svg("#bfe9ff", yard("#bfe9ff", 460) + door(40, 470, 160, 280, True) + bigbox(240, 600, .7, label="RETURN") + jayden(400, 600, .5, "happy", wave=True)
    + sidecat(500, 600, .45))

save("the-magic-bike", P)

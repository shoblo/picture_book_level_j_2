"""Feliz Navidad, Carlos! — new pictures for Picture books 11th part 1 (our own drawings, not the book's).
Carlos, Selena, Mama and Papa are the roster family of the earlier Carlos books (sam, mia, mom, dad); Mateo, the
uncle (otero) and the aunt (abuela's sister: tia) and cousins are roster people with our own looks.
New: an airplane window with mountains, a WELCOME sign, paper-bag candle lanterns (lantern), string lights, a
star piñata, a blindfold, candy pieces, a mug of hot chocolate, a quiet candle-lit room with arched windows, a
food table, bunk beds, a calendar with a star in December.
Borrowed, unchanged: suitcase from make_trip.py, firework from make9b_sam.py, candy from make7_taste.py
inbed from make10_healthy.py (through borrow11file).  From the shared library: person, kid, house, room, table, plate, pine, stars, moon, think.
Moving parts: eyes blink, lights and fireworks and candle flames twinkle, the piñata wags, steam bobs.
The sun never moves (there is none: most pages are at night)."""
from b11lib import *

suitcase = borrow11file("make_trip.py", ["suitcase"])["suitcase"]
firework = borrow11file("make9b_sam.py", ["firework"])["firework"]
candy = borrow11file("make7_taste.py", ["candy"])["candy"]
inbed = borrow11file("make10_healthy.py", ["inbed"])["inbed"]

ROSTER.update({
    "tio": (KD.P(style="short", hair="#1f1a17", shirt="#ffb020", beard=True), SKINS["tan"], dict(shirt="#ffb020", pants="#6b6b6b", shoes="#3d2a1a")),
    "tia": (KD.P(style="bun", hair="#1f1a17", shirt="#7c4dff"), SKINS["tan"], dict(shirt="#7c4dff", pants="#7c4dff", shoes="#5a3a24")),
    "prima": (KD.P(style="long", hair="#1f1a17", bow="#ff5fa2", shirt="#3fbf7f"), SKINS["tan"], dict(shirt="#3fbf7f", pants="#a0683a", shoes="#2b2b2b")),
    "primo": (KD.P(style="messy", hair="#1f1a17", shirt="#ef4b3c"), SKINS["brown"], dict(shirt="#ef4b3c", pants="#3d4b5c", shoes="#ffffff")),
})
CARLOS, SELENA, MATEO = "sam", "mia", "mateo"


def lantern(x, y, s=1):
    """a paper-bag lantern with a candle glowing inside, bottom at x,y"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-22 0 L-20 -46 H20 L22 0 Z" fill="#f2d7a0" {O4}/>'
            f'<path d="M-20 -46 l6 -8 l6 8 l6 -8 l6 8 l6 -8 l6 8" fill="#f2d7a0" stroke="{K}" stroke-width="3"/>'
            + part("twinkle", '<ellipse cx="0" cy="-22" rx="9" ry="13" fill="#ffd23f" opacity=".9"/>') + '</g>')


def lights(y=40, x0=-10, x1=610):
    cols = ("#ef4b3c", "#3fbf7f", "#2f9be1", "#ffd23f")
    wire = f'<path d="M{x0} {y} Q150 {y + 40} 300 {y} T{x1} {y}" fill="none" stroke="{K}" stroke-width="4"/>'
    bulbs = "".join(f'<ellipse cx="{bx}" cy="{y + 14 + 18 * abs(((bx - x0) % 300) / 150 - 1) * -1 + 18:.0f}" rx="8" ry="12" fill="{cols[k % 4]}" {O4}/>'
                    for k, bx in enumerate(range(x0 + 30, x1, 50)))
    return wire + part("twinkle", bulbs)


def pinata(x, y, s=1):
    """a five-pointed star piñata with streamers, hanging from a rope to the top of the picture"""
    import math
    pts = " ".join(f"{(70 if k % 2 == 0 else 30) * math.cos(math.radians(-90 + 36 * k)):.0f},{(70 if k % 2 == 0 else 30) * math.sin(math.radians(-90 + 36 * k)):.0f}" for k in range(10))
    tails = "".join(f'<path d="M{tx} {ty} q{6} 30 {-4} 60" fill="none" stroke="{c}" stroke-width="8" stroke-linecap="round"/>'
                    for tx, ty, c in ((-66, 22, "#ef4b3c"), (66, 22, "#2f9be1"), (-40, 56, "#3fbf7f"), (40, 56, "#ff5fa2")))
    body = f'<path d="M0 -70 V{-y}" stroke="{K}" stroke-width="4"/>{tails}<polygon points="{pts}" fill="#ffd23f" {O}/><circle r="16" fill="#ff8a1f" {O4}/>'
    return part("wag", f'<g transform="translate({x} {y}) scale({s})">{body}</g>', f"{x}px 0px")


def blindfold():
    """a white cloth over a roster kid's eyes (head coordinates, head radius 98)"""
    return f'<path d="M-100 -30 Q0 -50 100 -30 L98 10 Q0 -10 -98 10 Z" fill="#ffffff" {O}/><path d="M96 -14 l34 20 M96 -6 l30 34" stroke="{K}" stroke-width="8"/>'


def stick(x1, y1, x2, y2):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{K}" stroke-width="18" stroke-linecap="round"/><path d="M{x1} {y1} L{x2} {y2}" stroke="#a0683a" stroke-width="10" stroke-linecap="round"/>'


def candies(pts):
    cols = ("#ef4b3c", "#3fbf7f", "#2f9be1", "#ffd23f", "#ff5fa2", "#7c4dff")
    return "".join(candy(cx, cy, .45, cols[k % 6]) for k, (cx, cy) in enumerate(pts))


def cocoa(x, y, s=1):
    steam = part("bob", '<path d="M-12 -60 q-8 -16 0 -30 M10 -60 q8 -16 0 -30" fill="none" stroke="#c9b8a8" stroke-width="5" stroke-linecap="round"/>')
    return (f'<g transform="translate({x} {y}) scale({s})">{steam}<rect x="-30" y="-52" width="60" height="52" rx="8" fill="#ff8a1f" {O}/>'
            f'<ellipse cx="0" cy="-52" rx="30" ry="8" fill="#7a4a22" {O4}/><path d="M30 -40 q20 0 18 16 q-2 12 -18 10" fill="none" stroke="{K}" stroke-width="6"/></g>')


def planewindow(x, y, w=260, h=300):
    inner = (f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" fill="#9fd8ff"/>'
             + cloud(x - 40, y - 80, .5) + part("drift", cloud(x + 60, y - 30, .35))
             + f'<path d="M{x - w / 2} {y + 90} L{x - 60} {y + 10} L{x} {y + 60} L{x + 70} {y - 10} L{x + w / 2} {y + 80} V{y + h / 2} H{x - w / 2} Z" fill="#8a9bb5" {O4}/>')
    clip = f'<clipPath id="pw"><rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="{w / 2}"/></clipPath>'
    return (f'<rect x="{x - w / 2 - 22}" y="{y - h / 2 - 22}" width="{w + 44}" height="{h + 44}" rx="{w / 2 + 22}" fill="#e8eef4" {O}/>'
            f'{clip}<g clip-path="url(#pw)">{inner}</g><rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="{w / 2}" fill="none" {O}/>')


def seatback(x, y, c="#2f6fd0"):
    return f'<rect x="{x - 90}" y="{y}" width="180" height="300" rx="40" fill="{c}" {O}/><rect x="{x - 70}" y="{y + 16}" width="140" height="40" rx="14" fill="#ffd23f" {O4}/>'


def candleroom():
    arches = "".join(f'<path d="M{ax - 50} 300 V180 Q{ax} 110 {ax + 50} 180 V300 Z" fill="#3f4fa0" {O}/><path d="M{ax} 130 V300 M{ax - 50} 220 H{ax + 50}" stroke="#ffd23f" stroke-width="5" opacity=".7"/>' for ax in (110, 490))
    shelf = "".join(lantern(cx, 380, .9) for cx in (200, 250, 300, 350, 400))
    return (f'<rect width="600" height="600" fill="#5a3a5a"/><rect y="470" width="600" height="130" fill="#7a4a3a"/><path d="M0 470 H600" stroke="{K}" stroke-width="5"/>'
            + arches + f'<rect x="170" y="380" width="260" height="20" rx="6" fill="#a0683a" {O}/>' + shelf)


def bunks():
    bed = lambda y: (f'<rect x="30" y="{y - 30}" width="300" height="60" rx="10" fill="#ffd23f" {O}/><rect x="30" y="{y + 30}" width="300" height="18" fill="#a0683a" {O4}/>')
    return (f'<rect x="20" y="80" width="20" height="500" fill="#a0683a" {O}/><rect x="320" y="80" width="20" height="500" fill="#a0683a" {O}/>'
            + bed(250) + bed(500))


def calendar_dec(x, y, s=1):
    days = "".join(f'<rect x="{-66 + i * 28}" y="{-36 + j * 28}" width="20" height="20" fill="#e8eef4"/>' for i in range(5) for j in range(4))
    star = stars([(-66 + 3 * 28 + 10, -36 + 3 * 28 + 10, .9)], "#ffd23f")
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-80" y="-90" width="160" height="180" fill="#fff" {O4}/><rect x="-80" y="-90" width="160" height="40" fill="#ef4b3c"/>'
            f'<text x="0" y="-62" text-anchor="middle" {FONT} font-size="20" fill="#fff">DECEMBER</text>{days}{star}</g>')


def night(gy=470):
    return (f'<rect width="600" height="600" fill="#2f2a6b"/>' + stars([(80, 60, .7), (220, 110, .5), (420, 70, .6), (540, 140, .5)])
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#c9b8a8"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>')


def home(wall="#ffe9c4"):
    return room(wall, "#c9783a", 470)


P = {}
# cover: the fiesta: Carlos with hot chocolate, the star piñata and lights
P["cover"] = svg("#ffe9c4", home() + lights(40) + pinata(440, 190, .9) + person(SELENA, 300, 590, .5) + person(CARLOS, 160, 590, .55, over=cocoa(-92, -226, .7))
                 + person("primo", 470, 590, .5, wave=True))

# p3 School was out for winter break. Carlos and his family packed to go to Monterrey, Mexico.
P["p3"] = svg("#fff1d6", home("#fff1d6") + person("dad", 290, 590, .58, wave=True) + suitcase(410, 600, .75, "#3fbf7f")
              + person(SELENA, 150, 590, .45) + person(CARLOS, 520, 590, .48, "excited"))

# p4 Carlos sat by the window on the airplane. He saw clouds, blue sky, then the mountains. "We're almost there!"
P["p4"] = svg("#dfe8f4", f'<rect width="600" height="600" fill="#dfe8f4"/>' + planewindow(170, 280) + seatback(440, 300)
              + person(CARLOS, 400, 700, .6, "excited", wave=True))

# p5 Carlos's aunt, uncle, and cousins met them at the airport. "Feliz Navidad!" said his uncle.
SIGN = f'<rect x="80" y="70" width="440" height="80" rx="16" fill="#fff" {O}/><text x="300" y="126" text-anchor="middle" {FONT} font-size="46" fill="#ef4b3c">Monterrey</text>'
P["p5"] = svg("#f2f6fa", room("#f2f6fa", "#c9d1d9", 470) + SIGN + person("tia", 90, 590, .52, wave=True) + person("tio", 220, 590, .56, "excited", wave=True)
              + person("prima", 340, 590, .44, "excited", wave=True) + person(CARLOS, 450, 590, .46, "excited") + person(SELENA, 545, 590, .42, "excited"))

# p6 Las Posadas: candles in paper bags lined the sidewalks; children acted out the journey.
P["p6"] = svg("#2f2a6b", night(430) + house(60, 430, 200, 160, "#ffd27a", "#a0683a", "#7c4dff") + house(340, 430, 200, 160, "#ffb6a0", "#a0683a", "#2f9be1")
              + lights(260, 40, 560) + "".join(lantern(lx, 600, .9) for lx in range(30, 600, 70))
              + "".join(person(w, x, 560, .36) for w, x in (("prima", 130), (SELENA, 220), (CARLOS, 300), (MATEO, 380), ("primo", 470))))

# p7 They knocked on the first door, sang, and asked, "May we stay?" They were told "No."
DOOR = f'<rect x="420" y="200" width="150" height="270" fill="#a0683a" {O}/><circle cx="440" cy="340" r="8" fill="#ffd23f"/>'
P["p7"] = svg("#2f2a6b", night() + f'<rect x="380" y="130" width="230" height="340" fill="#ffd27a" {O}/>' + DOOR + lights(120, 380, 620)
              + person("tia", 510, 470, .38, "sorry") + notes([(90, 200, 1), (180, 160, .9)], "#ffd23f")
              + "".join(person(w, x, 590, .42) for w, x in ((SELENA, 80), (CARLOS, 190), (MATEO, 300))) + lantern(380, 600, .9))

# p8 They knocked on the second door: "No" again. The third door: "Come in!" the neighbors said.
P["p8"] = svg("#2f2a6b", night() + f'<rect x="380" y="130" width="230" height="340" fill="#ffd27a" {O}/>' + f'<rect x="420" y="200" width="150" height="270" fill="#ffe9a0" {O}/>'
              + lights(120, 380, 620) + person("tio", 500, 470, .4, "excited", wave=True)
              + "".join(person(w, x, 590, .42, "excited") for w, x in ((SELENA, 80), (CARLOS, 190), (MATEO, 300))) + lantern(380, 600, .9))

# p9 A fiesta was inside! Sweets and hot chocolate for everyone. There was even a piñata!
P["p9"] = svg("#ffe9c4", home() + lights(40) + pinata(470, 200, .9) + table(160, 600, 260, 140)
              + cocoa(100, 450, .7) + cocoa(170, 452, .7) + candies([(220, 450), (250, 444)])
              + person(CARLOS, 330, 590, .5, "excited", over=cocoa(-92, -226, .7)) + person("prima", 460, 590, .46, wave=True))

# p10 "May I try to break the piñata?" Carlos asked. "I play baseball at my school. I can swing hard."
P["p10"] = svg("#ffe9c4", home() + lights(40) + pinata(470, 190, .9) + stick(118, 463, 60, 290)
               + person(CARLOS, 170, 590, .56, "excited") + person("tio", 400, 590, .58, "happy") + person(SELENA, 540, 590, .44))

# p11 Carlos was blindfolded. He hit the piñata and it split open! Treats and toys spilled out everywhere.
P["p11"] = svg("#ffe9c4", home() + lights(40) + candies([(330, 330), (380, 380), (430, 420), (300, 450), (470, 520), (520, 560), (360, 560), (410, 500)])
               + pinata(400, 200, .8) + soundword(500, 280, "POP!", 46) + stick(212, 463, 330, 250)
               + person(CARLOS, 160, 590, .56, "excited", hat=blindfold()) + person("prima", 540, 590, .4, "excited"))

# p12 They heard a boom and pop pop. "Fireworks!" Red, green, and blue lights filled the night sky.
WIN = (f'<rect x="80" y="60" width="440" height="300" rx="10" fill="#1f1a4a" {O}/>'
       + firework(180, 160, 70, "#ef4b3c") + firework(330, 120, 60, "#3fbf7f") + firework(440, 210, 70, "#2f9be1")
       + f'<path d="M300 60 V360 M80 210 H520" stroke="#a0683a" stroke-width="12"/><rect x="80" y="60" width="440" height="300" rx="10" fill="none" {O}/>')
P["p12"] = svg("#ffe9c4", home() + WIN + person(MATEO, 140, 590, .5, "excited", wave=True) + person(CARLOS, 300, 590, .52, "excited") + person("prima", 450, 590, .48, "excited"))

# p13 At midnight, the family walked to the old church. Inside, the dark church glowed from the candles.
P["p13"] = svg("#5a3a5a", candleroom() + person("mom", 430, 600, .55, "smile") + person(CARLOS, 300, 600, .45, "smile") + person(SELENA, 180, 600, .42, "smile"))

# p14 Back at their uncle's home: more food and treats. "This Navidad has been the best! We are lucky."
FOOD = (f'<ellipse cx="200" cy="480" rx="70" ry="16" fill="#fff" {O4}/>' + "".join(f'<circle cx="{cx}" cy="470" r="14" fill="#c9783a" {O4}/>' for cx in (175, 200, 225))
        + f'<ellipse cx="400" cy="480" rx="70" ry="16" fill="#fff" {O4}/><path d="M350 476 q50 -40 100 0 Z" fill="#3fbf7f" {O4}/>'
        + f'<path d="M270 480 L280 420 H320 L330 480 Z" fill="#fff6d8" {O}/><ellipse cx="300" cy="420" rx="20" ry="6" fill="#ff8fb1" {O4}/>')
P["p14"] = svg("#ffe9c4", home() + lights(40) + person("tia", 90, 520, .5) + person(CARLOS, 230, 520, .45, "excited") + person(SELENA, 380, 520, .42)
               + person("tio", 520, 520, .5) + table(300, 600, 520, 110) + FOOD)

# p15 Carlos, Selena, and Mateo were ready for sleep. "Papa, when will we open our presents?"
P["p15"] = svg("#2f2a6b", room("#4a4a8a", "#6a5a8a", 500) + bunks() + cut_below(bust(CARLOS, 110, 210, .4, "sleepy"), 236, "bk1") + cut_below(bust(SELENA, 110, 460, .38, "happy"), 486, "bk2")
               + f'<rect x="40" y="220" width="280" height="50" rx="10" fill="#ff8a1f" {O}/><rect x="40" y="470" width="280" height="50" rx="10" fill="#3fbf7f" {O}/>'
               + person("dad", 470, 600, .58, "smile") + moon(500, 90, 34))

# p16 "I hope I get a calendar," Carlos said to Mama. "I'll put a star in December."
P["p16"] = svg("#2f2a6b", room("#4a4a8a", "#6a5a8a", 500) + inbed(CARLOS, 220, 580, 380, "#2f6fd0") + person("mom", 470, 600, .58, "smile")
               + think(200, 130, 220, 170, calendar_dec(200, 130, .7), (282, 352)))

save("feliz-navidad-carlos", P)

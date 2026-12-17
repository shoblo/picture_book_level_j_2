"""Riding with Rosa Parks — new pictures for Picture books 11th part 2 (our own drawings, not the book's).
Rosa Parks was a real person, so she is not drawn: the pictures stay with Marissa and her mother (new roster people
with our own looks) and show the bus, the seats and the people around them.  Other riders, the driver and the
walkers are roster people.
New: an old rounded city bus with a bus stop, a bus inside (rows of seats seen down the aisle), a police car beside
the stopped bus, an empty bus going by, a long walk past houses, a crowd walking together, children holding hands.
Gentle on purpose: the arrest is not shown - only the police car parked by the bus and Marissa's worried face.
Borrowed, unchanged: policecar from make6_police.py (through borrow11file).
From the shared library: person, bust, cut_below, think, house, tree, wheel4, cloud, sun, text.
Moving parts: eyes blink, mouths talk, bus wheels spin, clouds drift.  The sun never moves."""
from b11lib import *

policecar = borrow11file("make6_police.py", ["policecar"])["policecar"]

ROSTER.update({
    "marissa": (KD.P(style="braids", hair="#1f1a17", bow="#ffd23f", shirt="#ff8fb1"), SKINS["dark"], dict(shirt="#ff8fb1", pants="#7c4dff", shoes="#ffffff")),
    "marmom": (KD.P(style="bun", hair="#1f1a17", shirt="#3fae49"), SKINS["dark"], dict(shirt="#3fae49", pants="#3fae49", shoes="#5a3a24")),
    "rider1": (KD.P(style="short", hair="#c0582b", shirt="#7cc7ff"), SKINS["light"], dict(shirt="#7cc7ff", pants="#5a6f9a", shoes="#2b2b2b")),
    "rider2": (KD.P(style="long", hair="#f0c64a", shirt="#ffd23f"), SKINS["light"], dict(shirt="#ffd23f", pants="#ffd23f", shoes="#2b2b2b")),
    "rider3": (KD.P(style="short", hair="#1f1a17", shirt="#c98a4b", moustache=True), SKINS["brown"], dict(shirt="#c98a4b", pants="#5a3a24", shoes="#2b2b2b")),
})
GIRL, MOM = "marissa", "marmom"


def street(gy=470):
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(130, 80, .5)) + sun(520, 80, 34)
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#c9d1d9"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>'
            f'<rect y="{gy + 60}" width="600" height="70" fill="#7d8794"/>')


def oldbus(x, y, s=1, faces=(), flip=False):
    """an old rounded city bus, side view facing right, wheels on y; faces: (roster name, expression) in the windows"""
    f = -1 if flip else 1
    win = "".join(f'<rect x="{-230 + 80 * k}" y="-200" width="64" height="60" rx="8" fill="#cfeaff" {O4}/>' for k in range(5))
    people = (f'<clipPath id="bw{x}"><rect x="-260" y="-200" width="440" height="60"/></clipPath><g clip-path="url(#bw{x})">'
              + "".join(bust(w, -198 + 80 * k, -164, .2, e) for k, (w, e) in enumerate(faces)) + '</g>')
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><path d="M-260 -40 V-200 Q-260 -240 -210 -240 H180 Q260 -240 270 -140 L276 -40 Z" fill="#3fae49" {O}/>'
            f'<path d="M-260 -110 H274" stroke="#fff36b" stroke-width="14"/>{win}{people}<rect x="190" y="-200" width="56" height="150" rx="8" fill="#cfeaff" {O4}/>'
            + "".join(wheel4(wx, -36, 34) for wx in (-170, 160)) + '</g>')


def busstop(x, y):
    return (f'<path d="M{x} {y} V{y - 220}" stroke="{K}" stroke-width="10"/><circle cx="{x}" cy="{y - 240}" r="34" fill="#2f9be1" {O}/>'
            f'<path d="M{x - 16} {y - 252} h32 v22 h-32 Z" fill="#fff" {O4}/>')


def businside(sitters=(), standers=""):
    """inside the bus seen from the side: the back of the bus on the left, the driver's seat and front window on the
    right; sitters: (seat 0-4 from the back, roster name, expression) - each sits on a bench facing us;
    standers: svg drawn in the aisle (in front of the benches)"""
    wall = (f'<rect width="600" height="600" fill="#e8dcc4"/><rect y="0" width="600" height="60" fill="#c9d1d9"/><path d="M0 60 H600" stroke="#ffd23f" stroke-width="10"/>'
            + "".join(f'<rect x="{wx}" y="90" width="90" height="110" rx="10" fill="#bfe9ff" {O4}/>' for wx in (20, 130, 240, 350))
            + f'<rect x="470" y="80" width="130" height="200" rx="10" fill="#bfe9ff" {O}/>'
            + f'<rect y="500" width="600" height="100" fill="#9aa3ad"/><path d="M0 500 H600" stroke="{K}" stroke-width="5"/>')
    benches = ""
    for k in range(4):
        bx = 65 + 110 * k
        benches += f'<rect x="{bx - 45}" y="250" width="90" height="170" rx="12" fill="#2f6fd0" {O}/>'
    people = "".join(bust(w, 65 + 110 * k, 330, .3, e) for k, w, e in sitters)
    cushions = "".join(f'<rect x="{65 + 110 * k - 50}" y="400" width="100" height="40" rx="10" fill="#2577c0" {O}/><path d="M{65 + 110 * k - 40} 440 V500 M{65 + 110 * k + 40} 440 V500" stroke="{K}" stroke-width="8"/>' for k in range(4))
    driver = (cut_below(bust("rider3", 545, 330, .3, "happy", hat=f'<rect x="-80" y="-130" width="160" height="60" rx="20" fill="#24407a" {O4}/><path d="M-100 -76 H100" stroke="{K}" stroke-width="10"/>'), 430, "drv")
              + f'<path d="M500 420 V480" stroke="{K}" stroke-width="10"/><ellipse cx="500" cy="410" rx="34" ry="12" fill="none" stroke="{K}" stroke-width="10"/>')
    return wall + benches + cut_below(people, 430, "sit") + cushions + driver + standers


def walkway(gy=480):
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(130, 80, .5)) + sun(520, 80, 34)
            + house(80, gy - 10, 130, 110, "#ffd27a", "#ef6f6c") + house(250, gy - 10, 130, 110, "#bfe3ff", "#3fae49") + tree(470, gy, .6)
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#d7dde3"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>')


P = {}
# cover: Marissa and her mother wait at the bus stop as an old green bus comes
P["cover"] = svg("#bfe9ff", street() + oldbus(250, 530, .85, (("rider1", "happy"), ("rider2", "happy"), ("rider3", "happy"))) + busstop(510, 600)
                 + person(MOM, 470, 600, .44, "happy") + person(GIRL, 560, 600, .32, "happy"))

# p3 On the Bus. Marissa and her mother were riding the bus ... They had to sit in the back seats. Marissa didn't like the back seats.
P["p3"] = svg("#e8dcc4", businside(((0, MOM, "happy"), (1, GIRL, "sorry"), (3, "rider1", "happy"))))

# p4 There was a law that black people had to sit at the back of the bus. Her mother said it was unfair.
P["p4"] = svg("#e8dcc4", businside(((0, GIRL, "sad"), (1, MOM, "sorry"), (3, "rider2", "happy"))))

# p5 Some white people came on the bus. So some of the black people stood up and gave them their seats ...
P["p5"] = svg("#e8dcc4", businside(((0, MOM, "sorry"), (2, "rider2", "happy"), (3, "rider1", "happy")),
                                   person("rider3", 250, 600, .46, "sorry") + person(GIRL, 130, 600, .32, "sorry")))

# p6 Refusing to Stand. But one black woman didn't stand up. Her name was Rosa Parks. She didn't want to move from her seat.
P["p6"] = svg("#e8dcc4", businside(((0, MOM, "scared"), (1, GIRL, "scared"))))

# p7 The driver told Rosa she had to move, but she said, "No." Then the driver called the police! ...
P["p7"] = svg("#bfe9ff", street() + oldbus(260, 530, .9, ((GIRL, "scared"), (MOM, "sorry"))) + policecar(480, 560, .6))

# p8 Marissa was very confused. Why didn't Rosa Parks get up? Everybody knew the law, even if it wasn't fair.
P["p8"] = svg("#bfe9ff", walkway() + person(GIRL, 300, 600, .5, "sorry")
              + think(300, 140, 230, 150, oldbus(300, 190, .3) + text(380, 150, "?", 70, "#ef4b3c"), (300, 296)))

# p9 Taking Steps. When other people heard what happened to Rosa, they got very upset. They decided to stop riding the city buses!
P["p9"] = svg("#bfe9ff", street() + busstop(560, 600) + oldbus(440, 500, .5) + person("rider3", 90, 600, .44, "mad")
              + person(MOM, 190, 600, .44, "sorry") + person("aunt", 290, 600, .44, "mad"))

# p10 Marissa asked her mom why they had to walk. Her mother said people stopped riding the buses to show that the law was unfair.
P["p10"] = svg("#bfe9ff", walkway() + person(MOM, 240, 600, .56, "happy") + person(GIRL, 370, 600, .4, "sorry"))

# p11 For a long time they walked everywhere. Marissa's legs were sometimes very tired. Still, they didn't ride the bus.
P["p11"] = svg("#bfe9ff", walkway() + person(MOM, 180, 600, .52, "happy") + person(GIRL, 290, 600, .38, "sleepy")
               + person("rider3", 420, 600, .5, "happy") + person("aunt", 520, 600, .5, "happy"))

# p12 Making a Difference. Finally, an amazing thing happened. The law was changed! Marissa and her mom could now sit at the front of the bus.
P["p12"] = svg("#e8dcc4", businside(((0, "rider1", "happy"), (2, MOM, "excited"), (3, GIRL, "excited"))))

# p13 Marissa learned that one person could make a difference. She learned people could join together to change things.
P["p13"] = svg("#bfe9ff", walkway() + person("rider1", 80, 600, .46) + person(MOM, 190, 600, .48, "excited") + person(GIRL, 300, 600, .38, "excited", wave=True)
               + person("rider2", 410, 600, .46) + person("rider3", 520, 600, .48))

# p14 Today, people of all colors in the United States have the same rights. It all started with one woman saying no ...
P["p14"] = svg("#bfe9ff", walkway() + "".join(person(w, 70 + 115 * k, 600, .4, "happy", wave=(k % 2 == 0)) for k, w in enumerate((GIRL, "nina", "kai", "zoe", "leo"))))

save("riding-with-rosa-parks", P)

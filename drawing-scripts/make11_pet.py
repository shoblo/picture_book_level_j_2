"""What Pet Should You Get? — new pictures for Picture books 11th part 2 (our own drawings, not the book's).
The kids with opinions are roster children (a different child for each opinion).
New: a ball for catch, a snowy walk with a leash and a little poop bag, a lizard on a hand, a small lizard box with
crickets, a bored face by the fish bowl, a parrot on an arm with music notes, a messy floor of seeds, fruit, water
and feathers, a broom, hearts, a good-and-bad chart (ticks and crosses), a pet book.
Borrowed, unchanged: lizard from make10_birds.py, parrot from make10_robins.py, leash from make11_newbike.py
(through borrow11file).
From the shared library: person, standdog, fishbowl, fish, notes, scarf, think, room, yard, sun, cloud.
Moving parts: eyes blink, the dog's tail wags, fish swim (drift), notes, hearts and snowflakes twinkle,
the thought cloud bobs.  The sun never moves."""
from b11lib import *

lizard = borrow11file("make10_birds.py", ["lizard"])["lizard"]
parrot = borrow11file("make10_robins.py", ["parrot"])["parrot"]
leash = borrow11file("make11_newbike.py", ["leash"])["leash"]

FONT = 'font-family="Arial, sans-serif" font-weight="700"'


def dog(x, y, s=.6, flip=False, up=False):
    return standdog(x, y, s, flip, head_dy=-30 if up else 0)


def ball(x, y, r=22):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ef4b3c" {O4}/><path d="M{x - r} {y} Q{x} {y - r * .6:.0f} {x + r} {y}" fill="none" stroke="#fff" stroke-width="4"/>'


def bowlfish(x, y, s=1):
    """the fish bowl with three bright fish"""
    cx, cy = x, y - 130 * s
    inner = "".join(part("drift", fish(cx + dx * s, cy + dy * s, .4 * s, c, c2, flip)) for dx, dy, c, c2, flip in
                    ((-40, -30, "#ff7a1a", "#ffd23f", False), (40, 20, "#2f9be1", "#9fe3ff", True), (-20, 60, "#ff5fa2", "#ffd1e6", False)))
    return fishbowl(x, y, s, inner)


def stand(x, y, w=260):
    """a low cupboard to stand a bowl or box on (top at y)"""
    return f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="{470 - y + 10}" fill="#c98a4b" {O}/><path d="M{x - w / 2 + 20} {y + 40} H{x + w / 2 - 20}" stroke="#8a5a33" stroke-width="5"/>'


def lizardbox(x, y, w=150, h=100, inner=""):
    """a small glass box (bottom-left x, y)"""
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" rx="6" fill="#e6f6ff" {O}/>'
            f'<rect x="{x + 5}" y="{y - 24}" width="{w - 10}" height="19" fill="#d9b77a"/>{inner}'
            f'<rect x="{x - 6}" y="{y - h - 10}" width="{w + 12}" height="14" rx="4" fill="#9aa3ad" {O4}/>')


def cricket(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="16" ry="8" fill="#5a3a24" {O4}/>'
            f'<path d="M-6 4 l-12 10 M6 4 l12 10 M14 -4 q12 -18 22 -14" fill="none" stroke="{K}" stroke-width="3"/></g>')


def snow():
    return part("twinkle", "".join(f'<circle cx="{sx}" cy="{sy}" r="7" fill="#fff" {O4}/>' for sx, sy in
                                   ((60, 80), (180, 140), (300, 60), (420, 120), (540, 70), (110, 250), (480, 260), (250, 210), (560, 330), (40, 380))))


def poopbag(x, y):
    return f'<path d="M{x - 18} {y} Q{x - 22} {y + 36} {x} {y + 40} Q{x + 22} {y + 36} {x + 18} {y} Z" fill="#3fbf7f" {O4}/><path d="M{x - 10} {y} l-4 -12 M{x + 10} {y} l4 -12" stroke="{K}" stroke-width="3"/>'


def mess():
    seeds = "".join(f'<ellipse cx="{sx}" cy="{sy}" rx="6" ry="4" fill="#d9a066" {O4}/>' for sx, sy in ((120, 520), (160, 540), (200, 515), (240, 560), (300, 530), (350, 555), (400, 520)))
    fruit = (f'<circle cx="260" cy="510" r="16" fill="#ff8a1f" {O4}/><path d="M440 560 q30 -30 60 0 Z" fill="#ffd23f" {O4}/>')
    water = f'<ellipse cx="480" cy="520" rx="70" ry="18" fill="#7fd0f2" {O4}/>'
    feathers = "".join(f'<path transform="translate({fx} {fy}) rotate({r})" d="M0 0 q12 -24 0 -48 q-12 24 0 48 Z" fill="{c}" {O4}/>'
                       for fx, fy, r, c in ((90, 560, 60, "#3fae49"), (330, 580, -40, "#ef4b3c"), (540, 570, 20, "#3fae49")))
    return water + seeds + fruit + feathers


def broom():
    """a broom held in the right hand (person body coordinates)"""
    return (f'<path d="M92 -226 L150 -20" stroke="#a0683a" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M120 -40 L190 -30 L196 30 L110 30 Z" fill="#f2c46a" {O}/>')


def chart(x, y):
    """a good-and-bad chart: a tick column and a cross column with little pet pictures"""
    rows = [(lambda a, b: dog(a, b + 22, .16)), (lambda a, b: lizard(a, b + 6, .35)), (lambda a, b: f'<g transform="translate({a} {b}) scale(.4)">{fish(0, 0, 1)}</g>'),
            (lambda a, b: parrot(a, b + 22, .3))]
    g = (f'<rect x="{x}" y="{y}" width="300" height="300" rx="10" fill="#fff" {O}/>'
         f'<path d="M{x + 160} {y + 50} L{x + 180} {y + 72} L{x + 210} {y + 30}" fill="none" stroke="#3fae49" stroke-width="10" stroke-linecap="round"/>'
         f'<path d="M{x + 236} {y + 30} L{x + 276} {y + 70} M{x + 276} {y + 30} L{x + 236} {y + 70}" stroke="#ef4b3c" stroke-width="10" stroke-linecap="round"/>'
         f'<path d="M{x} {y + 90} H{x + 300} M{x + 140} {y} V{y + 300} M{x + 222} {y} V{y + 300}" stroke="{K}" stroke-width="4"/>')
    for k, f in enumerate(rows):
        ry = y + 120 + 48 * k
        g += f(x + 70, ry) + f'<circle cx="{x + 181}" cy="{ry}" r="9" fill="#3fae49"/><circle cx="{x + 261}" cy="{ry}" r="9" fill="#ef4b3c"/>'
    return g


def hearts(pts):
    return "".join(part("twinkle", f'<path transform="translate({hx} {hy}) scale({s})" d="M0 14 C-30 -6 -18 -30 0 -16 C18 -30 30 -6 0 14 Z" fill="#ff5fa2" {O4}/>') for hx, hy, s in pts)


def home():
    return room("#fff1d6", "#c9a77a", 470, (430, 60))


def outdoors(gy=470):
    return yard("#bfe9ff", gy) + sun(520, 70, 32)


P = {}
# cover: a dog, a lizard, a fish bowl and a parrot, with a girl wondering which to choose
P["cover"] = svg("#fff1d6", home() + stand(470, 330, 200) + bowlfish(470, 330, .7) + parrot(140, 200, .8)
                 + f'<rect x="60" y="200" width="160" height="14" rx="6" fill="#a0683a" {O4}/>'
                 + person("mia", 300, 600, .52, "excited") + dog(130, 600, .5) + lizard(500, 560, .9))

# p3 Introduction. Almost every kid has wanted a pet. Pets can make good friends. But which kind of pet?
P["p3"] = svg("#bfe9ff", outdoors() + person("sam", 180, 600, .56, "lookup")
              + think(400, 270, 240, 160, dog(350, 300, .26) + f'<g transform="translate(450 250) scale(.45)">{fish(0, 0, 1)}</g>' + lizard(410, 320, .4),
                      head=(210, 280)))

# p4 Here are some kids who have some opinions about pets. Read what they say, then decide.
P["p4"] = svg("#fff1d6", home() + "".join(person(w, 90 + 140 * k, 600, .42, e) for k, (w, e) in
                                          enumerate((("leo", "happy"), ("zoe", "mad"), ("kai", "excited"), ("nina", "sleepy")))))

# p5 Dogs as Pets. Every kid should own a dog: it comes when you call it, wags its tail, plays chase and catch.
P["p5"] = svg("#bfe9ff", outdoors() + person("leo", 150, 600, .54, "excited", wave=True) + ball(330, 190) + dog(450, 600, .62, True, True))

# p6 Dogs are hard pets: they need space, walks even in the cold, and you have to clean up after them. Yuck!
P["p6"] = svg("#e6f2ff", yard("#cfe0f0", 470, "#ffffff", False) + snow()
              + person("zoe", 180, 600, .54, "mad", over=scarf("#2f9be1")) + poopbag(232, 480)
              + dog(420, 600, .55, True) + leash((130, 478), (335, 470)))

# p7 Lizards as Pets. Lizards make the coolest pets: quiet, no walks, easy to hold and pet, cheap food.
P["p7"] = svg("#fff1d6", home() + person("kai", 260, 600, .58, "excited") + lizard(330, 470, .7)
              + stand(480, 380, 180) + lizardbox(410, 380, 140, 90))

# p8 It is mean to keep lizards: a tiny box their whole life, live crickets, and it feels weird to pet them.
P["p8"] = svg("#fff1d6", home() + stand(380, 380, 300) + lizardbox(270, 380, 220, 140, lizard(380, 340, .6) + cricket(300, 350, .8) + cricket(450, 345, .8))
              + person("mia", 120, 600, .5, "sorry"))

# p9 Fish as Pets. Fish make awesome pets: pretty colours, fun to watch, funny mouths, fed once a day.
P["p9"] = svg("#fff1d6", home() + stand(380, 380, 260) + bowlfish(380, 380, .9) + person("ben", 140, 600, .56, "excited"))

# p10 Fish should be left in the oceans and rivers. They don't come when called, can't do tricks, don't like touching. Boring!
P["p10"] = svg("#fff1d6", home() + stand(400, 380, 260) + bowlfish(400, 380, .9) + person("nina", 140, 600, .54, "sleepy"))

# p11 Parrots as Pets. Beautiful birds; often no cage; my parrot says "hello"; some whistle. Teach it to talk!
P["p11"] = svg("#bfe9ff", home() + person("sam", 260, 600, .6, "excited", wave=True) + parrot(338, 300, .7) + notes([(440, 300, .8), (500, 260, .6)]))

# p12 Parrots are messy: seeds and fruit everywhere, water on the floor, feathers fall out. Only if you like cleaning!
P["p12"] = svg("#fff1d6", home() + mess() + parrot(470, 330, .7) + stand(470, 330, 140) + person("zoe", 200, 600, .54, "mad", over=broom()))

# p13 Conclusion. There are good things and bad things about each pet. You have to decide.
P["p13"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470) + chart(260, 120) + person("leo", 130, 600, .5, "lookup"))

# p14 Do research to see whether your house is good for a pet. Think hard. The right pet can be your best friend!
P["p14"] = svg("#bfe9ff", outdoors() + person("kai", 230, 600, .56, "excited")
               + f'<g transform="translate(170 470) rotate(-8)"><rect x="-50" y="-34" width="100" height="68" rx="6" fill="#2f9be1" {O}/><path d="M0 -34 V34" stroke="{K}" stroke-width="4"/></g>'
               + dog(410, 600, .62, True, True) + hearts([(330, 300, 1), (370, 262, .7)]))

save("what-pet-should-you-get", P)

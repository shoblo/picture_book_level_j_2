"""Soup and a Sandwish — new pictures for Picture books 10th part 2 (our own drawings, not the book's).
The very special boy is a new roster kid ("souper") with our own look, in striped shirt and blue overalls.
From the shared library: person, bust, cut_below, table, chair, think, thought, sparkle, lines.
New: a bowl of alphabet soup with a spoon, a glass of milk, a peanut-butter-and-jelly sandwich, a loaf with a
saw, cheese slices and a cheese-spread jar, meats, lettuce, tomato, pickles and an onion slice, a ladder, a
crane hook dropping the top slice, and the growing tower sandwich (sandwich_tower) built from those layers.
Moving parts: eyes blink, steam bobs, wish sparkles twinkle, the crane hook bobs. There is no sun in this book."""
from b10lib import *

ROSTER.update({
    "souper": (KD.P(style="messy", hair="#d9b04a", shirt="#ef6f6c"), SKINS["light"], dict(shirt="#ef6f6c", pants="#3f6fb5", shoes="#c98a4b")),
})
BREAD, CRUST = "#f2d08a", "#b8743a"


def overalls():
    """blue overall bib and straps over the striped shirt (person over=..., body coordinates)"""
    return (f'<path d="M-60 -330 H60 V-230 H-60 Z" fill="#3f6fb5" {O4}/><path d="M-60 -330 L-80 -400 M60 -330 L80 -400" stroke="#3f6fb5" stroke-width="16"/>'
            + "".join(f'<path d="M-90 {yy} H90" stroke="#fff" stroke-width="6" opacity=".8"/>' for yy in (-380, -300)))


def boy(x, y, s=.5, expr="happy", over="", wave=False):
    return person("souper", x, y, s, expr, over=overalls() + over, wave=wave)


def soupbowl(x, y, s=1):
    letters = "".join(f'<text x="{lx}" y="{ly}" text-anchor="middle" {FONT} font-size="20" fill="#c0601e">{ch}</text>' for lx, ly, ch in ((-50, -48, "A"), (-10, -40, "B"), (30, -50, "C"), (60, -40, "D")))
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-50" rx="100" ry="26" fill="#f7e0a8" {O4}/>' + letters
            + f'<path d="M-100 -50 Q-90 20 0 24 Q90 20 100 -50" fill="#7cd65a" {O}/><path d="M60 -60 L130 -110" stroke="#9aa3ad" stroke-width="10" stroke-linecap="round"/>'
            + part("bob", f'<path d="M-30 -90 q-10 -20 0 -40 M10 -90 q-10 -20 0 -40" fill="none" stroke="#c9ced6" stroke-width="5"/>') + '</g>')


def milk(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-24 -90 L-20 0 H20 L24 -90 Z" fill="#fff" {O4}/><path d="M-24 -90 H24" stroke="{K}" stroke-width="4"/></g>'


def pbj(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-34" width="120" height="16" rx="6" fill="{BREAD}" {O4}/>'
            f'<rect x="-56" y="-18" width="112" height="10" fill="#7a3a8a"/><rect x="-60" y="-10" width="120" height="16" rx="6" fill="{BREAD}" {O4}/></g>')


LAYERS = {   # name: (height, svg drawer at centre-x 0, top-y 0, width w)
    "bread": lambda w: f'<rect x="{-w / 2}" y="0" width="{w}" height="40" rx="14" fill="{BREAD}" stroke="{CRUST}" stroke-width="10"/>',
    "cheese": lambda w: f'<path d="M{-w / 2 - 10} 0 H{w / 2 + 10} L{w / 2} 22 L{w / 4} 30 L0 20 L{-w / 4} 32 L{-w / 2} 20 Z" fill="#ffd23f" {O4}/>',
    "meat": lambda w: f'<rect x="{-w / 2}" y="0" width="{w}" height="26" rx="12" fill="#e88a8a" {O4}/>',
    "lettuce": lambda w: f'<path d="M{-w / 2 - 20} 10 Q{-w / 4} -10 0 10 Q{w / 4} -10 {w / 2 + 20} 10 Q{w / 4} 30 0 18 Q{-w / 4} 30 {-w / 2 - 20} 10 Z" fill="#7cd65a" {O4}/>',
    "tomato": lambda w: f'<ellipse cx="0" cy="16" rx="{w * .35:.0f}" ry="18" fill="#ef4b3c" {O4}/>',
    "onion": lambda w: f'<ellipse cx="0" cy="10" rx="{w * .4:.0f}" ry="12" fill="#f4eef8" {O4}/><ellipse cx="0" cy="10" rx="{w * .25:.0f}" ry="7" fill="none" stroke="#c9a0d8" stroke-width="3"/>',
    "pickle": lambda w: f'<ellipse cx="{-w * .2:.0f}" cy="10" rx="30" ry="10" fill="#6aa83a" {O4}/><ellipse cx="{w * .2:.0f}" cy="12" rx="30" ry="10" fill="#6aa83a" {O4}/>',
}
HEIGHT = {"bread": 40, "cheese": 26, "meat": 24, "lettuce": 20, "tomato": 30, "onion": 20, "pickle": 20}


def tower(x, y, layers, w=300, s=1):
    """a sandwich built bottom-up from layer names, bottom middle at x, y"""
    g, top = [], 0
    for name in layers:
        top -= HEIGHT[name]
        g.append(f'<g transform="translate(0 {top})">{LAYERS[name](w)}</g>')
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(g) + '</g>'


def loaf(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-120 0 V-150 Q-120 -230 0 -230 Q120 -230 120 -150 V0 Z" fill="{BREAD}" stroke="{CRUST}" stroke-width="14"/>'
            + part("bob", f'<path d="M-30 -250 q-10 -20 0 -40 M20 -250 q-10 -20 0 -40" fill="none" stroke="#c9ced6" stroke-width="5"/>') + '</g>')


def saw(x, y, s=1, rot=0):
    teeth = "".join(f'<path d="M{tx} 20 l8 12 l8 -12" fill="#c9ced6" stroke="{K}" stroke-width="2"/>' for tx in range(-110, 90, 16))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-110 -10 H100 L110 20 H-110 Z" fill="#c9ced6" {O4}/>{teeth}<rect x="100" y="-24" width="50" height="50" rx="12" fill="#3fae49" {O4}/></g>'


def cheesejar(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-40" y="-90" width="80" height="90" rx="12" fill="#e8f0d8" {O4}/>'
            f'<text x="0" y="-38" text-anchor="middle" {FONT} font-size="18" fill="#3f8f3a">CHEESE</text>'
            f'<path d="M30 -10 Q70 10 60 60" fill="none" stroke="#ffd23f" stroke-width="22" stroke-linecap="round"/></g>')


def ladder(x, y, h=300, s=1):
    rungs = "".join(f'<path d="M-30 {-k} H30" stroke="#c98a4b" stroke-width="8"/>' for k in range(30, h, 45))
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-34 0 L-26 {-h} M34 0 L26 {-h}" stroke="{K}" stroke-width="12"/><path d="M-34 0 L-26 {-h} M34 0 L26 {-h}" stroke="#e8b468" stroke-width="6"/>{rungs}</g>'


def crane(x, ytop, ybot):
    """a crane arm coming from the top-right with a hook carrying the top slice of bread"""
    return (f'<path d="M600 40 L{x - 40} 40" stroke="{K}" stroke-width="30"/><path d="M600 40 L{x - 40} 40" stroke="#ffd23f" stroke-width="20" stroke-dasharray="20 20"/>'
            f'<path d="M{x} 40 V{ytop}" stroke="{K}" stroke-width="5"/>'
            + part("bob", f'<path d="M{x - 6} {ytop} q-8 14 6 18" fill="none" stroke="{K}" stroke-width="6"/>' + f'<g transform="translate({x} {ytop + 16})">{LAYERS["bread"](220)}</g>'))


def wishcloud():
    """the big dream cloud on the white page"""
    return f'<rect width="600" height="600" fill="#ffffff"/>'


P = {}

# cover: the boy dreams of a giant sandwich
P["cover"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + boy(510, 600, .5, "sleepy")
    + think(250, 210, 320, 260, tower(250, 300, ["bread", "lettuce", "meat", "cheese", "tomato", "cheese", "meat", "onion", "bread"], 300, .9), (470, 290)))

# p3 A very special boy, very hungry ... a bowl of alphabet soup wouldn't do. He pushed it away. No soup for him.
P["p3"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + chair(300, 520, 1.1, "#c98a4b") + cut_below(bust("souper", 300, 250, .75, "sad"), 440, "soupb")
    + table(300, 600, 600, 160, "#c9b8f0") + soupbowl(330, 430, 1) + milk(120, 440, .9) + lines(460, 400, 3, 0, 30))

# p4 This special boy wanted a special sandwich ... not peanut butter and jiggly jelly-jam ... a gigantic, mountain-high sandwich.
P["p4"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + cut_below(bust("souper", 300, 250, .75, "mad"), 440, "soupc")
    + table(300, 600, 600, 160, "#c9b8f0") + pbj(180, 440, 1) + soupbowl(420, 430, .9) + milk(70, 440, .8))

# p5 And so this boy closed his eyes and made a very special wish. He made a sandwich sandwish.
P["p5"] = svg("#ffffff", wishcloud() + boy(510, 600, .52, "sleepy")
    + think(250, 200, 320, 260, tower(250, 290, ["bread", "lettuce", "cheese", "meat", "tomato", "meat", "cheese", "bread"], 280, .85), (470, 290))
    + sparkle([(420, 120, 1), (80, 420, .8), (330, 430, .7)]))

# p6 First he sandwished a loaf of bread, hot from the oven. He cut off a slice so big, he had to use a saw instead of a knife.
P["p6"] = svg("#ffffff", wishcloud() + loaf(380, 470, 1) + tower(380, 560, ["bread"], 260) + boy(150, 600, .5, "happy") + saw(330, 480, .9, 180))

# p7 Cheese was next ... cheddar, Swiss, and Monterey jack ... a big glob of cheese spread.
P["p7"] = svg("#ffffff", wishcloud() + tower(400, 560, ["bread", "cheese", "cheese", "cheese"], 300) + boy(150, 600, .5, "happy") + cheesejar(225, 470, .8, -40)
    + f'<ellipse cx="380" cy="462" rx="80" ry="18" fill="#ffd23f" {O4}/>')

# p8 Then he wished for meat—roast beef, ham, chicken, and turkey ... stop in the middle and sandwish for a ladder ... pile on more.
P["p8"] = svg("#ffffff", wishcloud() + tower(300, 580, ["bread", "cheese", "cheese", "meat", "cheese", "meat", "meat", "cheese", "meat"], 320)
    + ladder(500, 580, 330) + boy(500, 360, .3, "excited"))

# p9 He slapped on lettuce, a fresh tomato, and pickles. He added relish and a slice of eye-watering onion.
P["p9"] = svg("#ffffff", wishcloud() + tower(280, 590, ["bread", "cheese", "meat", "cheese", "meat", "cheese", "meat", "lettuce", "pickle", "tomato", "lettuce", "onion"], 320)
    + ladder(510, 590, 360) + boy(510, 330, .3, "happy"))

# p10 Up and down the ladder of wishes he climbed ... He finally had to sandwish a crane to drop on the last slice of bread.
P["p10"] = svg("#ffffff", wishcloud() + tower(260, 590, ["bread", "cheese", "meat", "cheese", "meat", "lettuce", "pickle", "tomato", "lettuce", "onion"], 300)
    + crane(260, 170, 300) + boy(500, 600, .4, "excited", wave=True))

# p11 There it was! It was a mile-high monster meal. A sandwished sandwich like no other sandwich wished for before.
P["p11"] = svg("#ffffff", wishcloud() + tower(300, 590, ["bread", "cheese", "meat", "lettuce", "cheese", "tomato", "meat", "cheese", "onion", "lettuce", "meat", "cheese", "pickle", "tomato", "lettuce", "cheese", "meat", "onion", "bread"], 200, 1.1)
    + ladder(430, 590, 200, .8) + loaf(120, 590, .5) + saw(500, 570, .5, 0) + sparkle([(120, 160, 1), (480, 140, .9)]))

# p12 This special boy was ready to eat. But where could he start? ... no way to start eating ... no way to end.
P["p12"] = svg("#ffffff", wishcloud() + tower(250, 590, ["bread", "cheese", "meat", "lettuce", "cheese", "meat", "tomato", "cheese", "onion", "lettuce", "meat", "cheese", "bread"], 320)
    + boy(500, 600, .5, "scared") + think(500, 120, 120, 80, f'<text x="500" y="134" text-anchor="middle" {FONT} font-size="46" fill="{K}">?</text>', (500, 220)))

# p13 The very special boy leaned up against the sandwich. He closed his eyes and made yet another sandwish.
P["p13"] = svg("#ffffff", wishcloud() + tower(210, 590, ["bread", "cheese", "meat", "lettuce", "cheese", "meat", "tomato", "cheese", "onion", "lettuce", "meat", "bread"], 360)
    + f'<g transform="rotate(-8 430 600)">{boy(430, 600, .5, "sleepy")}</g>' + sparkle([(520, 140, 1), (380, 110, .7)]))

# p14 He wished for alphabet soup, please, and a sandwich of peanut butter and jiggly jelly-jam ... "Thanks—that was yummy."
P["p14"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + chair(300, 520, 1.1, "#c98a4b") + cut_below(bust("souper", 300, 250, .75, "happy"), 440, "soupd")
    + table(300, 600, 600, 160, "#c9b8f0") + soupbowl(250, 430, 1) + pbj(450, 440, 1) + milk(90, 440, .8) + heart(300, 90, .6))

save("soup-and-a-sandwish", P)

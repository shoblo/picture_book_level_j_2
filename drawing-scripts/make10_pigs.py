"""The Three Little Pigs — new pictures for Picture books 10th part 2 (our own drawings, not the book's).
Borrowed, unchanged from make7_threepigs.py (Picture books 7th): the three pigs (straw pig in a sun hat, stick
pig in a beanie, brick pig in a hard hat), the wolf, the straw hut, stick cabin and brick house, the wind gust
and the field. From the shared library: room, table, bowl, plate, cake-free pie, lines, soundword, stars.
New: a lunch table with soup and bread, a haystack, a stove with a pie, flying straw and sticks, a door seen
from inside with knock lines, a knocked-out wolf with dizzy stars.
Moving parts: eyes blink, the wind drifts, flying bits and knock lines twinkle, steam bobs. The sun never moves."""
from b10lib import *

_P = borrow10("make7_threepigs.py", ["pig", "wolf", "pighead", "wolfhead", "PIG", "WOLF", "SUNHAT", "HARDHAT", "BEANIE",
                                     "strawhut", "stickhouse", "brickhouse", "gust", "field"])
pig, wolf, strawhut, stickhouse, brickhouse, gust, field = (_P[n] for n in ("pig", "wolf", "strawhut", "stickhouse", "brickhouse", "gust", "field"))


def lunch(x, y, s=1):
    """a little table with a bowl of soup and a loaf of bread, top at y"""
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="170" ry="40" fill="#b8b0e0" {O}/><path d="M-120 20 V130 M120 20 V130" stroke="{K}" stroke-width="12"/>'
            f'<ellipse cx="-50" cy="-10" rx="60" ry="18" fill="#8ad06a" {O4}/><path d="M-110 -10 Q-100 30 -50 30 Q0 30 10 -10" fill="#c9ced6" {O4}/>'
            f'<path d="M40 -10 Q40 -60 90 -60 Q140 -60 140 -10 Z" fill="#e8b468" {O4}/>'
            + part("bob", f'<path d="M-60 -40 q-8 -16 0 -32 M-36 -40 q-8 -16 0 -32" fill="none" stroke="#c9ced6" stroke-width="5"/>') + '</g>')


def haystack(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-160 0 Q-150 -170 0 -180 Q150 -170 160 0 Z" fill="#e8b84a" {O}/>'
            + "".join(f'<path d="M{dx} -10 L{dx * .7:.0f} -150" stroke="#c9a03a" stroke-width="4"/>' for dx in range(-130, 131, 26)) + '</g>')


def inside(wall="#f2cf5a", stripes="#c9a03a"):
    """inside a hut: wall with straw or stick stripes, wood floor"""
    return f'<rect width="600" height="470" fill="{wall}"/>' + "".join(f'<path d="M{x} 0 V470" stroke="{stripes}" stroke-width="6"/>' for x in range(20, 600, 34)) + f'<rect y="470" width="600" height="140" fill="#b88a5a" {O}/>'


def doorknock(x, y, w=150, h=280):
    """a door seen from inside, with knock lines"""
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="#8a5a33" {O}/><circle cx="{x + w - 24}" cy="{y - h / 2}" r="10" fill="#ffd23f" {O4}/>'
            + part("twinkle", f'<path d="M{x + 20} {y - h + 60} l-50 -20 M{x + 10} {y - h + 100} l-60 0 M{x + 20} {y - h + 140} l-50 20" stroke="{K}" stroke-width="7" stroke-linecap="round"/>'))


def stovepie(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-100" y="-170" width="200" height="170" fill="#f4f4f4" {O}/><rect x="-80" y="-120" width="160" height="80" rx="8" fill="#3d3d3d" {O4}/>'
            f'<ellipse cx="0" cy="-180" rx="70" ry="20" fill="#d9a060" {O4}/><ellipse cx="0" cy="-186" rx="56" ry="12" fill="#c0601e"/>'
            + part("bob", f'<path d="M-20 -210 q-8 -16 0 -32 M14 -210 q-8 -16 0 -32" fill="none" stroke="#c9ced6" stroke-width="5"/>') + '</g>')


def flying(x, y, s=1, bits="straw"):
    c = "#e8b84a" if bits == "straw" else "#a8692f"
    w = 6 if bits == "straw" else 14
    return part("twinkle", f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<path d="M{dx} {dy} l40 {-16 + (dx % 3) * 10}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>' for dx, dy in ((0, 0), (60, -60), (120, 20), (40, 80), (150, -40), (-40, -50), (90, 100))) + '</g>')


def bust_pig(x, y, s=.3):
    """the straw pig's face peeking out of a window (head centre x, y)"""
    return f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="0" r="68" fill="#ffb3c1" {O}/>{_P["pighead"](_P["SUNHAT"])}<circle cx="-24" cy="-12" r="8" fill="{K}"/><circle cx="24" cy="-12" r="8" fill="{K}"/></g>'


def dizzy(x, y):
    return stars([(x - 40, y, .6), (x, y - 26, .7), (x + 40, y, .6)])


P = {}

# cover: the wolf blows the straw house in; the first pig tumbles
P["cover"] = svg("#cfeaff", field() + haystack(220, 520, .9) + flying(260, 200, 1.2) + gust(280, 260, .9)
    + wolf(500, 590, .62, "mean", puff=True, flip=True) + f'<g transform="rotate(-20 200 590)">{pig(200, 590, .6, 1, "scared", ((-130, -330), (130, -330)))}</g>')

# p3 Once upon a time, there lived three little pigs. One day the pigs left home to build homes of their own.
P["p3"] = svg("#cfeaff", field() + house(220, 470, 200, 150, "#fff1d6", "#8a5a33", "#2f9be1") + sidewalk(470, 30)
    + pig(130, 600, .55, 1, "happy", ((-80, -100), (100, -340))) + pig(300, 600, .55, 2) + pig(470, 600, .55, 3, "happy", ((-100, -340), (80, -100))))

# p4 The first little pig built a straw house. He sat down to eat lunch. He happily slurped and chewed until . . .
P["p4"] = svg("#f2cf5a", inside() + pig(300, 560, .6, 1, "chew", ((-60, -160), (60, -160))) + lunch(300, 480, 1.1))

# p5 Suddenly, he heard a knock on the door. It was a wolf!
P["p5"] = svg("#cfeaff", field() + strawhut(220, 480, .9) + wolf(470, 600, .7, "mean", ((-150, -230), (80, -100)), flip=True)
    + part("twinkle", f'<path d="M370 300 l-30 -14 M366 330 h-34 M370 360 l-30 14" stroke="{K}" stroke-width="6" stroke-linecap="round"/>'))

# p6 "Little pig, little pig, let me come in." "Not by the hair of my chinny, chin, chin!" "Then I'll huff, and I'll puff ..."
P["p6"] = svg("#cfeaff", field() + strawhut(200, 480, .9) + f'<rect x="120" y="330" width="70" height="60" fill="#cfeaff" {O4}/>'
    + bust_pig(155, 365) + wolf(450, 600, .72, "mean", ((-80, -100), (-150, -230)), flip=True))

# p7 The wolf huffed and puffed and blew the house in. Whoosh! The house became a haystack. The little pig ran to his brother's house.
P["p7"] = svg("#cfeaff", field() + haystack(200, 480, .9) + gust(260, 320, 1) + flying(240, 220, 1.1)
    + wolf(480, 600, .65, "mean", puff=True, flip=True) + pig(110, 600, .5, 1, "scared", ((-130, -330), (130, -330))))

# p8 The second little pig built his house out of sticks. The first pig told his brother about the wolf. "Sticks are stronger than straw."
P["p8"] = svg("#e8d4b0", inside("#d9b07a", "#a8692f") + pig(180, 600, .62, 1, "scared", ((-130, -330), (130, -330))) + pig(420, 600, .62, 2, "happy", ((-150, -210), (80, -100))))

# p9 That's when they heard a knock on the door.
P["p9"] = svg("#e8d4b0", inside("#d9b07a", "#a8692f") + doorknock(420, 470) + pig(150, 600, .55, 1, "scared") + pig(300, 600, .55, 2, "scared"))

# p10 "Little pigs, little pigs, let me come in." "Not by the hairs of our chinny, chin, chins!" "Then I'll huff, and I'll puff ..."
P["p10"] = svg("#cfeaff", field() + stickhouse(220, 480, .9) + wolf(470, 600, .72, "mean", ((-80, -100), (-150, -230)), flip=True))

# p11 The wolf huffed and puffed and blew the house in. The little pigs ran all the way to their brother's house.
P["p11"] = svg("#cfeaff", field() + gust(200, 300, 1, "sticks") + flying(220, 200, 1.1, "sticks") + wolf(500, 600, .62, "mean", puff=True, flip=True)
    + pig(110, 600, .48, 1, "scared", ((-130, -330), (130, -330))) + pig(240, 600, .48, 2, "scared", ((-130, -330), (130, -330))) + lines(320, 520, 3, 0, 30))

# p12 The third little pig built a brick house. He was baking pies when his brothers burst in ... "Let's see the wolf blow down this house."
P["p12"] = svg("#f2d8c8", inside("#e8b8a0", "#c97a5a") + stovepie(140, 600, .9) + pig(310, 600, .58, 3, "happy", ((-150, -210), (80, -100)))
    + pig(430, 600, .46, 1, "scared", ((-130, -330), (130, -330))) + pig(530, 600, .42, 2, "scared"))

# p13 Knock. Knock. Knock. The three little pigs looked at the door.
P["p13"] = svg("#f2d8c8", inside("#e8b8a0", "#c97a5a") + doorknock(430, 470) + pig(110, 600, .5, 1, "scared") + pig(230, 600, .5, 2, "scared") + pig(350, 600, .5, 3, "scared"))

# p14 "Little pigs, little pigs, let me come in," yelled the wolf. "Not by the hairs of our chinny, chin, chins!" shouted the little pigs.
P["p14"] = svg("#cfeaff", field() + brickhouse(230, 480, .85) + wolf(480, 600, .72, "mean", ((-80, -100), (-150, -230)), flip=True))

# p15 The wolf huffed and puffed and puffed and huffed and—
P["p15"] = svg("#cfeaff", field() + brickhouse(170, 480, .8) + gust(250, 330, .8) + wolf(450, 600, .85, "mean", puff=True, flip=True))

# p16 —fell over. The wolf lay on the ground, out of breath. The three little pigs lived happily ever after—baking pies in the brick house.
P["p16"] = svg("#cfeaff", field() + brickhouse(170, 480, .8) + f'<g transform="rotate(-90 440 520)">{wolf(440, 520, .55, "sleepy")}</g>' + dizzy(286, 450)
    + pig(110, 600, .36, 3, "happy", ((-100, -340), (80, -100))))

save("the-three-little-pigs", P)

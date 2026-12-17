"""The Food We Eat — new pictures for Picture books 8th (the book uses photos; these are new drawings).
Every page puts a food on the left and where it comes from on the right, joined by a curved "comes from"
arrow: orange juice <- an orange tree, milk <- a cow, bagels <- wheat, an omelet <- a hen, French fries <- a
potato plant (its potatoes drawn under the ground, on the stem), a burger <- a brown steer, popcorn <- a corn
plant, cheese <- a cow, and pizza <- wheat, tomatoes, a cow and a pig.  New here: cow8 (a side-view cow,
black-and-white or brown), bagels, an omelet plate, fries in a carton, a burger and an orange tree.
Borrowed: glass and cheese (make6_farms), popcorn (make6_grandpa), wheat (make6_countryanimals), pig8
(make8_camel).  Moving parts: eyes blink, tails wag, the arrow and steam drift, leaves sway."""
from b8lib import *

_f = borrow8("make6_farms.py", ["glass", "cheese"]); glass, cheese = _f["glass"], _f["cheese"]
popcorn = borrow8("make6_grandpa.py", ["popcorn"])["popcorn"]
wheat = borrow8("make6_countryanimals.py", ["wheat"])["wheat"]
pig8 = borrow8("make8_camel.py", ["pig8"], PINK="#ffb8c6", PINK2="#e88aa0")["pig8"]

def cow8(x, y, s=.6, kind="dairy", flip=False):
    """a cow facing left, feet at x,y (about 300 tall at s=1); kind dairy = black and white, beef = brown"""
    c, patch = ("#ffffff", "#2b2b2b") if kind == "dairy" else ("#b0623a", "#8a4a2a")
    legs = "".join(f'<rect x="{lx}" y="-130" width="30" height="126" rx="10" fill="{c}" {O}/><rect x="{lx}" y="-22" width="30" height="20" fill="#3d2a1a" {O4}/>' for lx in (-110, -70, 60, 96))
    tail = part("wag", f'<path d="M130 -200 Q160 -150 150 -90" fill="none" stroke="{K}" stroke-width="8"/><path d="M144 -96 q6 20 14 0 Z" fill="#3d2a1a" {O4}/>', "0% 0%")
    spots = (f'<path d="M-40 -230 q40 -20 70 10 q-10 40 -50 30 Q-60 -200 -40 -230 Z M60 -170 q30 -10 50 20 q-30 20 -50 -20 Z" fill="{patch}"/>' if kind == "dairy" else "")
    udder = f'<ellipse cx="40" cy="-110" rx="26" ry="16" fill="#ffb8c6" {O4}/>' if kind == "dairy" else ""
    body = f'<path d="M-130 -230 Q-130 -260 -90 -260 H110 Q150 -260 150 -220 V-150 Q150 -120 110 -120 H-100 Q-130 -120 -130 -150 Z" fill="{c}" {O}/>' + spots + udder
    head = (f'<path d="M-130 -240 L-180 -260 Q-210 -250 -214 -200 Q-218 -150 -190 -140 Q-160 -140 -150 -170 L-120 -200 Z" fill="{c}" {O}/>'
            f'<ellipse cx="-196" cy="-150" rx="30" ry="20" fill="#ffb8c6" {O4}/><circle cx="-206" cy="-150" r="4" fill="{K}"/><circle cx="-186" cy="-150" r="4" fill="{K}"/>'
            f'<path d="M-170 -262 q-10 -30 10 -36 M-150 -256 q10 -30 26 -26" fill="none" stroke="#e8d8b0" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M-140 -240 l30 -10 l-14 24 Z" fill="{c}" {O4}/>' + part("blink", f'<circle cx="-178" cy="-210" r="7" fill="{K}"/>'))
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{tail}{legs}{body}{head}</g>'

def arrow(x0, x1, y=170):
    mid = (x0 + x1) / 2
    return part("drift", f'<path d="M{x1} {y} Q{mid} {y - 70} {x0 + 20} {y}" fill="none" stroke="#7c4dff" stroke-width="10" stroke-linecap="round" stroke-dasharray="2 22"/>'
                f'<path d="M{x0} {y + 4} l30 -8 l-8 28 Z" fill="#7c4dff"/>')

def kitchenbg(c="#fff6e6"):
    return f'<rect width="600" height="600" fill="{c}"/>'

def farm(c="#d8f2ff", x0=290):
    """the right half: sky and grass behind the food source"""
    return (f'<rect x="{x0}" width="{600 - x0}" height="600" fill="{c}"/>' + sun(540, 70, 28)
            + f'<rect x="{x0}" y="470" width="{600 - x0}" height="130" fill="#8bd46a"/><path d="M{x0} 470 H600" stroke="{K}" stroke-width="5"/>')

def table_left(x1=290):
    return f'<rect x="0" y="470" width="{x1}" height="130" fill="#e0b47a"/><path d="M0 470 H{x1}" stroke="{K}" stroke-width="5"/><path d="M{x1} 0 V600" stroke="#c8b8a0" stroke-width="4"/>'

def orangejuice(x, y, s=1):
    return glass(x, y, s, "#ffb627") + f'<g transform="translate({x} {y}) scale({s})"><circle cx="40" cy="-150" r="26" fill="#ffb627" {O4}/><path d="M40 -176 V-124 M14 -150 H66" stroke="#ffe08a" stroke-width="4"/></g>'

def orangetree(x, y, s=1):
    oranges = "".join(f'<circle cx="{ox}" cy="{oy}" r="18" fill="#ff8a1f" {O4}/><path d="M{ox} {oy - 18} l4 -8" stroke="{K}" stroke-width="3"/>' for ox, oy in ((-60, -220), (30, -260), (70, -180), (-20, -170), (-80, -280), (20, -320)))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-22 0 L-14 -150 H14 L22 0 Z" fill="#9a6235" {O}/>'
            + part("tilt", f'<path d="M-130 -170 Q-150 -260 -70 -290 Q-40 -360 30 -330 Q120 -330 120 -250 Q160 -180 100 -140 Q40 -110 -20 -130 Q-110 -110 -130 -170 Z" fill="#3fae49" {O}/>' + oranges, "50% 100%") + "</g>")

def bagels(x, y, s=1):
    one = lambda bx, by, c: f'<ellipse cx="{bx}" cy="{by}" rx="56" ry="40" fill="{c}" {O}/><ellipse cx="{bx}" cy="{by - 4}" rx="16" ry="10" fill="#e0b47a" {O4}/>' + "".join(f'<circle cx="{bx + dx}" cy="{by + dy}" r="2.5" fill="#fff8dc"/>' for dx, dy in ((-30, -14), (20, -20), (34, 6), (-20, 14), (4, 22)))
    return f'<g transform="translate({x} {y}) scale({s})">{one(-40, -40, "#d99a4a")}{one(40, -30, "#8a5226")}{one(0, -90, "#e8b064")}</g>'

def omelet(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-30" rx="110" ry="40" fill="#fff" {O}/>'
            f'<path d="M-80 -40 Q-80 -96 0 -96 Q80 -96 80 -40 Q0 -20 -80 -40 Z" fill="#ffe14d" {O}/><path d="M-40 -70 l10 6 M10 -80 l8 8 M40 -60 l8 6" stroke="#3fae49" stroke-width="6" stroke-linecap="round"/>'
            + part("drift", f'<path d="M-20 -120 q10 -20 0 -40 M20 -116 q10 -20 0 -40" fill="none" stroke="#c8d4df" stroke-width="6" stroke-linecap="round"/>') + "</g>")

def fries(x, y, s=1):
    sticks = "".join(f'<rect x="{fx}" y="{-150 + abs(fx) // 3}" width="16" height="100" rx="4" fill="#ffd23f" {O4} transform="rotate({fx // 6} {fx} -100)"/>' for fx in (-50, -30, -10, 10, 30))
    return f'<g transform="translate({x} {y}) scale({s})">{sticks}<path d="M-60 -90 L-44 0 H44 L60 -90 Q0 -70 -60 -90 Z" fill="#ef3b2c" {O}/><path d="M-18 -50 h36" stroke="#fff" stroke-width="8"/></g>'

def potatoplant(x, y):
    """a potato plant: leaves above the ground line y, stem and potatoes in the soil below (cut-away)"""
    pots = "".join(f'<ellipse cx="{x + dx}" cy="{y + dy}" rx="30" ry="22" fill="#c9a06a" {O4}/><circle cx="{x + dx - 8}" cy="{y + dy - 4}" r="2.5" fill="#8a6a3a"/><circle cx="{x + dx + 10}" cy="{y + dy + 6}" r="2.5" fill="#8a6a3a"/>' for dx, dy in ((-60, 60), (50, 80), (-10, 100)))
    leaves = part("tilt", "".join(f'<ellipse cx="{x + dx}" cy="{y - dy}" rx="30" ry="16" fill="#4fae46" {O4} transform="rotate({ang} {x + dx} {y - dy})"/>' for dx, dy, ang in ((-50, 60, -30), (50, 70, 30), (-30, 120, -20), (34, 130, 20), (0, 170, 0))), "50% 100%")
    return (f'<rect x="290" y="{y}" width="310" height="{600 - y}" fill="#8a5a33"/><path d="M290 {y} H600" stroke="{K}" stroke-width="5"/>'
            + f'<path d="M{x} {y - 170} V{y + 80} M{x} {y + 30} L{x - 60} {y + 60} M{x} {y + 50} L{x + 50} {y + 80} M{x} {y + 80} L{x - 10} {y + 100}" stroke="#6b8a3a" stroke-width="8"/>' + pots + leaves)

def burger(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 -20 Q-80 0 -60 0 H60 Q80 0 80 -20 Z" fill="#e8a050" {O}/>'
            f'<rect x="-86" y="-50" width="172" height="30" rx="14" fill="#7a3a1a" {O}/><path d="M-90 -54 Q-60 -40 -30 -56 Q0 -40 30 -56 Q60 -40 90 -54" fill="#5bbf4a" {O4}/>'
            f'<rect x="-80" y="-68" width="160" height="14" rx="5" fill="#ef3b2c" {O4}/><path d="M-80 -70 Q-80 -140 0 -140 Q80 -140 80 -70 Z" fill="#e8a050" {O}/>'
            + "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="5" ry="3" fill="#fff8dc"/>' for dx, dy in ((-40, -110), (0, -124), (36, -108), (-14, -96), (20, -90))) + "</g>")

def cornplant(x, y, h=330):
    leaves = part("tilt", "".join(f'<path d="M{x} {y - k} q{d * 70} -10 {d * 100} 40" fill="none" stroke="#3f9a3a" stroke-width="14" stroke-linecap="round"/>' for k, d in ((80, -1), (140, 1), (200, -1), (260, 1))), "50% 100%")
    cob = f'<g transform="rotate(20 {x + 30} {y - 170})"><ellipse cx="{x + 30}" cy="{y - 170}" rx="22" ry="52" fill="#ffd23f" {O4}/>' + "".join(f'<path d="M{x + 14} {y - 200 + k * 14} h32" stroke="#e0b020" stroke-width="3"/>' for k in range(5)) + f'<path d="M{x + 8} {y - 140} Q{x + 30} {y - 100} {x + 52} {y - 140} L{x + 44} {y - 196} Q{x + 30} {y - 130} {x + 16} {y - 196} Z" fill="#8bd46a" {O4}/></g>'
    return f'<path d="M{x} {y} V{y - h}" stroke="{K}" stroke-width="18"/><path d="M{x} {y} V{y - h}" stroke="#6fbf55" stroke-width="10"/><path d="M{x} {y - h} l-20 -40 M{x} {y - h} l20 -40 M{x} {y - h} v-50" stroke="#d9a84a" stroke-width="6"/>' + leaves + cob

def tomato(x, y, r=26):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ef3b2c" {O4}/><path d="M{x - 12} {y - r + 2} l12 8 l12 -8 l-12 -6 Z" fill="#3fae49" {O4}/>'

def page(food, source, sky="#d8f2ff"):
    return kitchenbg() + farm(sky) + table_left() + food + source + arrow(160, 420)

P = {}
# cover: a fried-egg plate and a hen
eggs = f'<ellipse cx="160" cy="430" rx="120" ry="40" fill="#fff" {O}/>' + "".join(f'<path d="M{ex - 44} 420 q-10 -40 30 -40 q50 -10 50 30 q0 30 -40 26 q-40 4 -40 -16 Z" fill="#fff" {O4}/><circle cx="{ex}" cy="412" r="18" fill="#ffb627" {O4}/>' for ex in (120, 210))
P["cover"] = svg("#fff6e6", page(eggs, hen(450, 470, .9, c="#b0562a")))

# p3 there are many kinds of food; where does food come from?  It all comes from plants and animals
P["p3"] = svg("#fff6e6", kitchenbg() + f'<rect y="440" width="600" height="160" fill="#e0b47a"/><path d="M0 440 H600" stroke="{K}" stroke-width="5"/>'
    + orangejuice(90, 470, .8) + burger(250, 470, .8) + glass(400, 470, .8, "#ffffff") + bagels(520, 470, .6)
    + f'<rect x="60" y="60" width="480" height="230" rx="20" fill="#d8f2ff" {O}/>' + wheat(150, 270, 180) + wheat(180, 270, 160, 10) + cow8(330, 280, .42) + hen(470, 280, .5, c="#b0562a"))

# p4 where does orange juice come from?  From oranges, which grow on orange trees
P["p4"] = svg("#fff6e6", page(orangejuice(140, 520, 1.0), orangetree(450, 520, .9)))

# p5 where does milk come from?  From cows; cows are animals
P["p5"] = svg("#fff6e6", page(glass(140, 520, 1.1, "#ffffff"), cow8(450, 540, .56)))

# p6 where do bagels come from?  From wheat; wheat grows from the seeds of a wheat plant
P["p6"] = svg("#fff6e6", page(bagels(140, 520, 1.0), wheat(400, 560, 330) + wheat(450, 560, 360, 6) + wheat(500, 560, 320, -6)))

# p7 where do omelets come from?  Omelets are made from eggs; eggs come from chickens
P["p7"] = svg("#fff6e6", page(omelet(140, 510, 1.0), hen(450, 540, 1.1, c="#b0562a") + f'<ellipse cx="340" cy="530" rx="22" ry="28" fill="#fff3d6" {O4}/>'))

# p8 where do French fries come from?  Potatoes — part of the potato plant's stem that grows below the ground
P["p8"] = svg("#fff6e6", kitchenbg() + farm() + table_left() + fries(140, 520, 1.2) + potatoplant(450, 400) + arrow(160, 400, 160))

# p9 where does hamburger meat come from?  Hamburger meat is made from beef; beef comes from cattle
P["p9"] = svg("#fff6e6", page(burger(140, 520, 1.0), cow8(450, 540, .56, "beef")))

# p10 where does popcorn come from?  From corn; corn is a seed from a corn plant
P["p10"] = svg("#fff6e6", page(popcorn(140, 520, 1.3), cornplant(440, 560)))

# p11 where does cheese come from?  Cheese is made from milk; milk comes from cows
P["p11"] = svg("#fff6e6", page(cheese(140, 500, 1.1), cow8(460, 540, .54) + glass(330, 540, .45, "#ffffff")))

# p12 pizza: the crust from wheat, the sauce from tomatoes, the cheese from milk, the pepperoni from a pig
P["p12"] = svg("#fff6e6", page(pizza(140, 450, .9), f'<path d="M290 350 Q450 310 610 350 V470 H290 Z" fill="#a8d88a" {O4}/>' + wheat(330, 350, 200) + wheat(350, 350, 180, 8) + f'<path d="M420 350 V250 M420 300 l-30 -20 M420 280 l30 -24" stroke="#3fae49" stroke-width="7"/>' + tomato(392, 284, 20) + tomato(448, 262, 20) + cow8(540, 350, .3) + pig8(460, 560, .6, "happy")))

save("the-food-we-eat", P)

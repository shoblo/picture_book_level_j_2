"""Needs and Wants — new pictures for Picture books 7th.
Erin (roster nina) and Jacob (roster kai) show the difference between a need and a want: on each page the
need is drawn large and the want floats in a thought cloud - water and lemonade, bread and pasta, a warm
puffy coat and a long red coat, fresh air and a kite, shelter from the storm and hiding under the bed, the
school bus and a shiny new bike, a school book and a funny book.  The last page is a shop full of things.
The bus is borrowed from make5_getaround.py; the bike is the vehicles.py bike (through V).
Moving parts: eyes blink, thought clouds bob, rain drifts, the kite sways, wheels spin."""
from b7lib import *

_g = borrow7("make5_getaround.py", ["citybus"])
citybus = _g["citybus"]

def erin(x, y, s=.6, expr="happy", wave=False, over="", coat=None):
    wear = ("shirt", "pants", "shoes") + (("jacket",) if coat else ())
    cols = dict(shirt="#7cc7ff", pants="#3f6fb5", shoes="#ef4b3c")
    if coat:
        cols.update(jacket=coat)
    return person("nina", x, y, s, expr, wave=wave, over=over, wear=wear, colors=cols)

def jacob(x, y, s=.6, expr="happy", wave=False, over=""):
    return person("kai", x, y, s, expr, wave=wave, over=over, colors=dict(shirt="#ff8a1f", pants="#3d4b5c", shoes="#3fbf7f"))

def glass_(x, y, fill="#bfe6ff", lemon=False, s=1):
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 -90 H30 L24 0 H-24 Z" fill="#fff" fill-opacity=".6" {O4}/><path d="M-27 -60 H27 L24 -4 H-24 Z" fill="{fill}"/>'
    if lemon:
        g += f'<circle cx="26" cy="-86" r="20" fill="#fff36b" {O4}/><path d="M26 -86 L26 -104 M26 -86 L42 -80 M26 -86 L12 -74" stroke="#e8c020" stroke-width="3"/><path d="M8 -110 L-6 -20" stroke="#ff5fa2" stroke-width="6"/>'
    return g + '</g>'

def bread(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 30 V-20 Q-46 -50 -14 -50 Q0 -62 14 -50 Q46 -50 40 -20 V30 Z" fill="#e8b468" {O4}/><path d="M-30 24 V-16 Q-34 -40 -10 -40 Q0 -48 10 -40 Q34 -40 30 -16 V24" fill="#f6dcb0"/></g>'

def pasta(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="80" ry="22" fill="#fff" {O4}/>'
            + "".join(f'<path d="M{dx} -6 q10 -30 20 0 t20 0" fill="none" stroke="#f2c96a" stroke-width="7"/>' for dx in (-50, -30, -10, 10))
            + f'<circle cx="-10" cy="-26" r="14" fill="#ef3b2c" {O4}/><circle cx="16" cy="-20" r="11" fill="#ef3b2c" {O4}/><path d="M40 -50 L70 10" stroke="#9aa8b8" stroke-width="6"/></g>')

def redcoat_girl(x, y, s=.6):
    longcoat = f'<path d="M-70 -380 H70 L110 -60 H-110 Z" fill="#ef3b2c" {O}/>' + "".join(f'<circle cx="0" cy="{cy}" r="8" fill="#ffd23f" {O4}/>' for cy in (-330, -270, -210, -150))
    return erin(x, y, s, "excited", over=longcoat)

def kite(x, y, s=1):
    return part("tilt", f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -60 L44 0 L0 70 L-44 0 Z" fill="#2ec4b6" {O}/><path d="M0 -60 V70 M-44 0 H44" stroke="{K}" stroke-width="4"/>'
                f'<path d="M0 70 q16 24 0 48 q-16 24 0 48" fill="none" stroke="{K}" stroke-width="3"/></g>', "50% 100%")

def storm(sky="#6b7a99"):
    r = random.Random(4)
    drops = [(r.randint(0, 600), r.randint(80, 420)) for _ in range(24)]
    return (f'<rect width="600" height="600" fill="{sky}"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#4a5468" {O4}/>' for x, y, rr in ((80, 60, 60), (180, 40, 70), (300, 50, 60), (430, 40, 70), (540, 60, 60)))
            + part("twinkle", f'<path d="M260 100 l-30 70 h30 l-24 70 l70 -96 h-32 l26 -44 Z" fill="#ffd23f" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>')
            + part("drift", "".join(f'<path d="M{x} {y} l-8 22" stroke="#9fd9f5" stroke-width="5" stroke-linecap="round"/>' for x, y in drops)))

def bedhide(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-120" y="-90" width="240" height="40" fill="#ff8fb1" {O}/><rect x="-130" y="-120" width="24" height="120" fill="#a8692f" {O4}/><rect x="106" y="-100" width="24" height="100" fill="#a8692f" {O4}/>'
            + "".join(f'<circle cx="{dx}" cy="-70" r="7" fill="#fff"/>' for dx in (-90, -50, -10, 30, 70)) + f'<ellipse cx="0" cy="-28" rx="40" ry="22" fill="#3d3330"/><circle cx="-12" cy="-30" r="5" fill="#fff"/><circle cx="12" cy="-30" r="5" fill="#fff"/></g>')

def book_(x, y, c="#2f9be1", s=1, label=""):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-80" width="120" height="160" rx="8" fill="{c}" {O}/><rect x="-50" y="-80" width="10" height="160" fill="#fff" opacity=".6"/>' + (text(8, 0, label, 22, "#fff") if label else "") + '</g>'

def funnybook(x, y, s=1):
    return book_(x, y, "#ffd23f", s) + f'<g transform="translate({x + 8} {y - 10}) scale({s})"><circle r="34" fill="#fff" {O4}/><circle cx="-12" cy="-8" r="5" fill="{K}"/><circle cx="12" cy="-8" r="5" fill="{K}"/><path d="M-16 8 Q0 26 16 8" fill="#ef3b2c" stroke="{K}" stroke-width="4"/></g>'

def shopshelves():
    g = f'<rect width="600" height="600" fill="#fff4e0"/>'
    for y in (170, 300, 430):
        g += f'<rect x="10" y="{y}" width="580" height="14" fill="#a8692f" {O4}/>'
    items = [(60, 170, "#ef3b2c"), (130, 170, "#2f9be1"), (460, 170, "#ffd23f"), (530, 170, "#3fbf7f"), (70, 300, "#b06cff"), (520, 300, "#ff8a1f"), (60, 430, "#2ec4b6"), (530, 430, "#ff5fa2")]
    g += "".join(f'<rect x="{x - 26}" y="{y - 64}" width="52" height="64" rx="8" fill="{c}" {O4}/>' for x, y, c in items)
    g += teddy(130, 300, .35) + ball_simple(460, 280) + f'<rect y="470" width="600" height="130" fill="#d9c09a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    return g

def ball_simple(x, y, r=22):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ef3b2c" {O4}/><path d="M{x - r} {y} Q{x} {y - 12} {x + r} {y}" fill="none" stroke="#fff" stroke-width="5"/>'

def scene(bg, ground="#9ad66a", gy=470):
    return f'<rect width="600" height="600" fill="{bg}"/><rect y="{gy}" width="600" height="{600 - gy}" fill="{ground}"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="6"/>'

P = {}
# cover: Erin and Jacob, each dreaming of a want (lemonade, a bike)
P["cover"] = svg("#fff4e0", scene("#fff4e0", "#c9a77a") + thought(140, 110, 170, 120, glass_(140, 160, "#fff36b", True, .8), (170, 240)) + thought(460, 110, 190, 120, V.bike(460, 160, .4, "#ef3b2c"), (430, 240))
    + erin(170, 590, .56, "excited") + jacob(430, 590, .58, "happy", wave=True))

# p3 we all need food, water, air, a home and clothes: the two at lunch by the window
win = f'<rect x="140" y="60" width="320" height="200" rx="10" fill="#bfe6ff" {O}/><path d="M300 60 V260" stroke="{K}" stroke-width="6"/>' + smallcloud(220, 130, .6) + tree(400, 250, .35)
P["p3"] = svg("#fff4e0", scene("#fff4e0", "#c9a77a") + win + cut_below(erin(170, 640, .55, "happy"), 485, "e3") + cut_below(jacob(430, 640, .55, "happy"), 485, "j3")
    + table(300, 600, 520, 120, "#e8b468", "#e8f6ff") + glass_(240, 475, s=.6) + glass_(360, 475, s=.6) + bread(300, 470, .7))

# p4 we all want things that make us happy and are fun: Erin runs to Jacob, who has an ice cream and a toy plane
icecream = f'<path d="M110 -250 L128 -190 L146 -250 Z" fill="#e8b468" {O4}/><circle cx="128" cy="-262" r="22" fill="#ff8fb1" {O4}/>'
plane = f'<g transform="translate(-130 -240) scale(.3)"><path d="M-160 0 Q-120 -30 100 -24 Q150 -20 160 0 Q150 16 100 18 L-140 16 Z" fill="#2f9be1" {O}/><path d="M-20 -10 L-80 -90 H-40 L40 -10 Z" fill="#ffd23f" {O4}/></g>'
P["p4"] = svg("#e6f7e0", scene("#e6f7e0") + bush(80, 470, .6, "#4fae4a") + bush(520, 470, .7, "#4fae4a") + runkid("nina", 200, 590, .55) + jacob(430, 590, .58, "excited", over=icecream + plane))

# p5 Erin needs water - she wants lemonade
P["p5"] = svg("#e8f6ff", scene("#e8f6ff", "#c9a77a") + erin(170, 590, .6, "happy", over=glass_(100, -226, s=.9)) + thought(405, 180, 230, 200, glass_(405, 250, "#fff36b", True, 1.1), (260, 330)))

# p6 Jacob needs food - he wants pasta for dinner
P["p6"] = svg("#fff4e0", scene("#fff4e0", "#c9a77a") + jacob(170, 590, .6, "happy", over=bread(100, -230, .8)) + thought(405, 180, 230, 200, pasta(405, 220, 1.1), (260, 330)))

# p7 Erin needs a warm coat for winter - she wants a long red coat
P["p7"] = svg("#e3f0ff", scene("#e3f0ff", "#fff") + erin(170, 590, .6, "smile", coat="#7a8a6a") + thought(405, 200, 220, 290, redcoat_girl(405, 330, .3), (270, 340)))

# p8 Jacob needs air to breathe - he wants wind for his kite
P["p8"] = svg("#dff3ff", scene("#dff3ff") + tree(80, 470, .5) + jacob(200, 590, .6, "happy") + thought(420, 180, 230, 210, kite(420, 170, .8) + f'<path d="M420 230 Q430 260 460 270" fill="none" stroke="{K}" stroke-width="3"/>', (300, 330)))

# p9 Erin needs to be safe from the storm - she wants to hide under her bed
P["p9"] = svg("#6b7a99", storm() + f'<rect y="470" width="600" height="130" fill="#5a8f3a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + runkid("nina", 180, 590, .55) + thought(430, 300, 250, 190, bedhide(430, 360, .8), (290, 400)))

# p10 Jacob needs a way to get to school (the bus) - he wants a new bike
P["p10"] = svg("#dff3ff", street("#dff3ff", 470) + citybus(200, 560, .9, (), "#ffd23f", "#fff") + jacob(420, 590, .5, "happy") + thought(450, 140, 220, 150, V.bike(450, 200, .5, "#ef3b2c"), (430, 260)))

# p11 Erin needs to read a book for school - she wants a funny book
P["p11"] = svg("#fff4e0", scene("#fff4e0", "#c9a77a") + cut_below(erin(150, 640, .6, "lookdown"), 485, "e11") + table(200, 600, 380, 120, "#e8b468") + book_(300, 440, "#2f9be1", .5, "MATH")
    + thought(430, 200, 220, 220, funnybook(430, 210, 1), (320, 360)))

# p12 what do you want?  do you really need it?  Erin and Jacob look round a shop
P["p12"] = svg("#fff4e0", shopshelves() + erin(220, 590, .55, "lookup") + jacob(380, 590, .56, "lookup") + part("bob", text(300, 90, "?", 70, "#7c4dff")))

save("needs-and-wants", P)

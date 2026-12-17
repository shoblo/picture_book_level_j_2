"""Grasshopper's Gross Lunch — new pictures for Picture books 9th.
Grasshopper is new here: an upright green grasshopper with big round eyes, plain curly antennae, an orange
neckerchief, striped tummy, folded jumping legs and wings on his back (not the book's grasshopper).  His
friends at home are a red ant, a ladybug and a blue beetle, all with faces.
New props: leafy branches, tall grass blades, a forest path, green berries, gray nuts, a beehive dripping honey,
a napkin.  Moving parts: eyes blink, antennae wag, wings flap, bees buzz about, honey drips, leaves tilt.
The sun never moves."""
from b9lib import *

G, G2, G3 = "#6cd04a", "#bff07a", "#3f9a2a"

def hopper(x, y, s=1, expr="happy", hands=((-90, -200), (90, -200)), held="", flip=False, tilt=0, jump=False):
    """Grasshopper standing upright, feet at x,y (about 420 tall at s=1).  expr: happy, grin, gross, grumpy, munch, wow.
    hands: hand points in body coordinates (shoulders at (+-50, -250)); held is drawn after the arms."""
    f = -1 if flip else 1
    wings = part("flap", f'<path d="M-30 -270 Q-140 -250 -150 -120 Q-80 -150 -20 -200 Z" fill="#c9f2a8" fill-opacity=".85" {O4}/>', "100% 0%")
    back_legs = "".join(f'<path d="M{sx * 40} -110 L{sx * 110} -190 L{sx * 70} -20 L{sx * 96} -4" fill="none" stroke="{K}" stroke-width="26" stroke-linejoin="round" stroke-linecap="round"/>'
                        f'<path d="M{sx * 40} -110 L{sx * 110} -190 L{sx * 70} -20 L{sx * 96} -4" fill="none" stroke="{G3}" stroke-width="15" stroke-linejoin="round" stroke-linecap="round"/>' for sx in (-1, 1))
    if jump:
        back_legs = "".join(f'<path d="M{sx * 40} -110 L{sx * 70} -40 L{sx * 60} 30" fill="none" stroke="{K}" stroke-width="26" stroke-linecap="round"/><path d="M{sx * 40} -110 L{sx * 70} -40 L{sx * 60} 30" fill="none" stroke="{G3}" stroke-width="15" stroke-linecap="round"/>' for sx in (-1, 1))
    body = (f'<ellipse cx="0" cy="-150" rx="66" ry="96" fill="{G}" {O}/>' + "".join(f'<path d="M-50 {yy} Q0 {yy + 14} 50 {yy}" fill="none" stroke="{G3}" stroke-width="6"/>' for yy in (-180, -150, -120, -90))
            + f'<ellipse cx="0" cy="-130" rx="34" ry="62" fill="{G2}"/>')
    arms = "".join(f'<path d="M{sx * 50} -250 Q{(sx * 50 + hx) / 2} {(-250 + hy) / 2 + 20} {hx} {hy}" fill="none" stroke="{K}" stroke-width="20" stroke-linecap="round"/>'
                   f'<path d="M{sx * 50} -250 Q{(sx * 50 + hx) / 2} {(-250 + hy) / 2 + 20} {hx} {hy}" fill="none" stroke="{G}" stroke-width="10" stroke-linecap="round"/>'
                   f'<circle cx="{hx}" cy="{hy}" r="16" fill="{G2}" {O4}/>' for sx, (hx, hy) in zip((-1, 1), hands))
    scarf = f'<path d="M-50 -262 Q0 -236 50 -262 L46 -240 Q0 -214 -46 -240 Z" fill="#ff8a1f" {O4}/><path d="M10 -240 l26 40 l14 -40 Z" fill="#ff8a1f" {O4}/>'
    # head
    ant = part("wag", f'<path d="M-30 -400 Q-60 -480 -110 -480 Q-130 -470 -116 -456 M30 -400 Q60 -480 110 -480 Q130 -470 116 -456" fill="none" stroke="{K}" stroke-width="7" stroke-linecap="round"/>', "50% 100%")
    head = f'<ellipse cx="0" cy="-330" rx="74" ry="66" fill="{G}" {O}/>'
    whites = f'<circle cx="-34" cy="-382" r="30" fill="#fff" {O4}/><circle cx="34" cy="-382" r="30" fill="#fff" {O4}/>'
    if expr in ("gross", "grumpy"):
        eyes = whites + (f'<path d="M-62 -388 Q-34 -372 -6 -388 M6 -388 Q34 -372 62 -388" fill="{G}" stroke="{K}" stroke-width="5"/>'
                f'<circle cx="-30" cy="-372" r="9" fill="{K}"/><circle cx="30" cy="-372" r="9" fill="{K}"/>')
    else:
        eyes = whites + (part("blink", f'<circle cx="-30" cy="-378" r="11" fill="{K}"/><circle cx="38" cy="-378" r="11" fill="{K}"/><circle cx="-26" cy="-382" r="4" fill="#fff"/><circle cx="42" cy="-382" r="4" fill="#fff"/>'))
    mouth = {"happy": f'<path d="M-24 -310 Q0 -290 24 -310" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/>',
             "grin": f'<path d="M-34 -316 Q0 -276 34 -316 Z" fill="#fff" stroke="{K}" stroke-width="5"/>',
             "gross": f'<path d="M-24 -300 Q0 -316 24 -300" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/><path d="M4 -302 q10 30 22 4" fill="#ff7a9a" stroke="{K}" stroke-width="4"/>',
             "grumpy": f'<path d="M-24 -298 Q0 -314 24 -298" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/>',
             "munch": f'<ellipse cx="0" cy="-306" rx="14" ry="10" fill="#3d2a1a" {O4}/>',
             "wow": f'<ellipse cx="0" cy="-304" rx="12" ry="16" fill="#3d2a1a" {O4}/>'}[expr]
    cheeks = f'<circle cx="-50" cy="-320" r="10" fill="#ff9fb0" opacity=".6"/><circle cx="50" cy="-320" r="10" fill="#ff9fb0" opacity=".6"/>'
    face = f'<g transform="rotate({tilt} 0 -330)">{ant}{head}{eyes}{cheeks}{mouth}</g>'
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{wings}{back_legs}{body}{scarf}{face}{arms}{held}</g>'

def friend_face(x, y, r=1):
    return (f'<circle cx="{x - 10 * r}" cy="{y}" r="{6 * r}" fill="#fff" stroke="{K}" stroke-width="2"/><circle cx="{x + 10 * r}" cy="{y}" r="{6 * r}" fill="#fff" stroke="{K}" stroke-width="2"/>'
            + part("blink", f'<circle cx="{x - 9 * r}" cy="{y + 1}" r="{3 * r}" fill="{K}"/><circle cx="{x + 11 * r}" cy="{y + 1}" r="{3 * r}" fill="{K}"/>')
            + f'<path d="M{x - 8 * r} {y + 10 * r} q8 6 16 0" fill="none" stroke="{K}" stroke-width="{2.5 * r}"/>')

def ladyfriend(x, y, s=1):
    """a ladybug friend standing on its back legs, facing the viewer"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 -10 V0 M30 -10 V0" stroke="{K}" stroke-width="8"/><ellipse cx="0" cy="-90" rx="70" ry="84" fill="#ef3b2c" {O}/>'
            f'<path d="M0 -170 V-8" stroke="{K}" stroke-width="5"/>' + "".join(f'<circle cx="{dx}" cy="{dy}" r="12" fill="{K}"/>' for dx, dy in ((-36, -110), (34, -100), (-30, -50), (36, -46)))
            + f'<circle cx="0" cy="-196" r="44" fill="#2b2b2b" {O}/>' + friend_face(0, -200, 1.4)
            + f'<path d="M-20 -236 q-10 -30 -30 -36 M20 -236 q10 -30 30 -36" fill="none" stroke="{K}" stroke-width="5"/></g>')

def beetlefriend(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 -10 V0 M30 -10 V0" stroke="{K}" stroke-width="8"/><ellipse cx="0" cy="-90" rx="66" ry="84" fill="#2f6fd0" {O}/>'
            f'<path d="M0 -170 V-8" stroke="{K}" stroke-width="5"/><path d="M-40 -130 q20 -20 30 0" fill="none" stroke="#7cc7ff" stroke-width="6"/>'
            f'<circle cx="0" cy="-196" r="42" fill="#24407a" {O}/>' + friend_face(0, -200, 1.4) + f'<path d="M-10 -236 l-20 -40 M10 -236 l20 -40" stroke="{K}" stroke-width="6"/></g>')

def antfriend(x, y, s=1, c="#d9443a"):
    """a red ant friend standing upright: big round tummy, thin middle, round head with a face, six legs"""
    legs = "".join(f'<path d="M{sx * 20} {ly} L{sx * 70} {ly + dy} L{sx * 80} {ly + dy + 30}" fill="none" stroke="{K}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
                   for sx in (-1, 1) for ly, dy in ((-150, -10), (-130, 30)))
    feet = f'<path d="M-24 -40 L-30 0 M24 -40 L30 0" stroke="{K}" stroke-width="9" stroke-linecap="round"/>'
    return (f'<g transform="translate({x} {y}) scale({s})">{feet}<ellipse cx="0" cy="-70" rx="50" ry="56" fill="{c}" {O}/>{legs}'
            f'<ellipse cx="0" cy="-150" rx="30" ry="36" fill="{c}" {O}/><circle cx="0" cy="-226" r="46" fill="{c}" {O}/>' + friend_face(0, -230, 1.4)
            + part("wag", f'<path d="M-16 -268 Q-30 -320 -60 -320 M16 -268 Q30 -320 60 -320" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/>', "50% 100%") + '</g>')

def blades(x0, x1, y, n=10, seed=1, h=220):
    import random
    r = random.Random(seed)
    out = []
    for k in range(n):
        bx = x0 + (x1 - x0) * k / max(1, n - 1) + r.randint(-10, 10)
        hh = h + r.randint(-40, 40); lean = r.randint(-40, 40)
        out.append(f'<path d="M{bx - 14} {y} Q{bx + lean / 2:.0f} {y - hh / 2:.0f} {bx + lean} {y - hh} Q{bx + lean / 2 + 10:.0f} {y - hh / 2:.0f} {bx + 14} {y} Z" fill="{("#5bbf4a", "#7cd35a", "#4caa3a")[k % 3]}" {O4}/>')
    return part("tilt", "".join(out), "50% 100%")

def leaf(x, y, s=1, rot=0, bite=False):
    b = f'<circle cx="60" cy="-10" r="20" fill="#bfe9ff"/>' if bite else ""
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-90 0 Q0 -70 90 0 Q0 70 -90 0 Z" fill="#5bbf4a" {O}/>{b}<path d="M-80 0 H80 M-30 0 l20 -24 M20 0 l20 -24 M-30 0 l20 24 M20 0 l20 24" stroke="#3f8f3a" stroke-width="5" fill="none"/></g>'

def berries(x, y, s=1, c="#7cd35a"):
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<circle cx="{bx}" cy="{by}" r="16" fill="{c}" {O4}/><circle cx="{bx - 5}" cy="{by - 5}" r="4" fill="#fff" opacity=".7"/>' for bx, by in ((-20, 0), (14, -6), (0, 22), (-30, 26), (26, 24))) + '</g>'

def graynut(x, y, s=1, cracked=False):
    crack = f'<path d="M-10 -26 l8 14 l-6 10 l10 12" fill="none" stroke="{K}" stroke-width="4"/>' if cracked else ""
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="30" ry="36" fill="#8a8a96" {O4}/><path d="M-30 -10 Q0 -40 30 -10 Q0 -24 -30 -10 Z" fill="#6a6a76" {O4}/>{crack}</g>'

def honeyhive(x, y, s=1):
    drips = part("drift", f'<path d="M-20 0 q-8 30 0 44 q8 -14 0 -44 Z M30 0 q-6 22 0 32 q6 -10 0 -32 Z" fill="#ffb627" stroke="{K}" stroke-width="3"/>')
    return f'<g transform="translate({x} {y}) scale({s})">{hive(0, 0, 1)}{drips}</g>' + part("drift", bee(x + 100 * s, y - 160 * s, .4 * s) + bee(x - 110 * s, y - 120 * s, .35 * s, 20))

def forest(sky="#bfe9ff", path=True):
    trunks = "".join(f'<rect x="{tx}" y="120" width="44" height="320" fill="#8a5a34" {O}/>' for tx in (20, 140, 430, 530))
    canopy = blob([(40, 110, 90), (170, 80, 100), (320, 60, 90), (460, 90, 100), (570, 110, 90)], "#3f9a3a", w=6)
    g = f'<rect width="600" height="600" fill="{sky}"/>' + trunks + canopy + f'<path d="M-10 430 Q300 410 610 430 V610 H-10 Z" fill="#7cbf5a" {O}/>'
    if path:
        g += f'<path d="M180 610 Q260 500 300 430 L340 430 Q330 520 420 610 Z" fill="#d9b880" {O}/>'
    return g

def meadow(sky="#bfe9ff", gy=470, sun_at=(510, 80)):
    return f'<rect width="600" height="600" fill="{sky}"/>' + (sun(*sun_at, 38) if sun_at else "") + part("drift", cloud(140, 90, .55)) + f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="#8a6a3a" {O}/>'

def napkin():
    """a white napkin tied round Grasshopper's neck (body coordinates)"""
    return f'<path d="M-46 -246 L46 -246 L30 -150 L0 -130 L-30 -150 Z" fill="#ffffff" {O4}/><path d="M-50 -258 l-26 -12 l6 24 Z M50 -258 l26 -12 l-6 24 Z" fill="#ffffff" {O4}/>'

P = {}
# cover: Grasshopper holds a bitten green berry: gross!
P["cover"] = svg("#3fa8e8", f'<rect width="600" height="600" fill="#3fa8e8"/>' + blades(0, 600, 610, 9, 3, 200)
    + hopper(300, 600, 1.15, "gross", ((-80, -170), (110, -210)), held=berries(120, -230, .9)))

# p3 day after day the green grasshopper grazed; most of the time on green leaves
P["p3"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(140, 90, .6)) + f'<path d="M-10 520 Q300 470 610 400" fill="none" stroke="{K}" stroke-width="40"/><path d="M-10 520 Q300 470 610 400" fill="none" stroke="#8a5a34" stroke-width="28"/>'
    + leaf(130, 470, 1.1, -20) + leaf(500, 400, 1.0, 30) + hopper(320, 470, .85, "munch", ((-60, -190), (70, -200)), held=leaf(70, -200, .6, 10, bite=True)))

# p4 sometimes he grazed on grass
P["p4"] = svg("#d8f2ff", meadow("#d8f2ff") + blades(-20, 620, 600, 12, 7, 300) + hopper(300, 600, .9, "munch", ((-70, -260), (60, -280)), held=f'<path d="M60 -280 L80 -420" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M60 -280 L80 -420" stroke="#7cd35a" stroke-width="12" stroke-linecap="round"/>'))

# p5 but he was tired of leaves and grass: "I'm going to eat new food today!"  Then he hopped into the forest
P["p5"] = svg("#bfe9ff", forest() + part("drift", '<path d="M150 560 q40 -60 80 0" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-dasharray="4 14"/>')
    + hopper(330, 520, .62, "grin", ((-120, -280), (120, -280)), jump=True))

# p6 Grasshopper grinned when he saw all the new food to eat (berries, nuts, a beehive)
nuttree = f'<path d="M520 120 Q470 140 440 160" stroke="{K}" stroke-width="16"/>' + graynut(450, 190, .8) + graynut(490, 200, .7)
P["p6"] = svg("#bfe9ff", forest(path=False) + blob([(470, 520, 70), (540, 500, 60), (500, 470, 50)], "#3f9a3a", w=6) + berries(480, 500, .9) + berries(520, 470, .7)
    + honeyhive(120, 330, .6) + nuttree + hopper(280, 590, .8, "grin", ((-120, -280), (110, -220))))

# p7 "Maybe these green berries will taste great ... Gross!"  He hopped on to find something else
P["p7"] = svg("#bfe9ff", forest(path=False) + blob([(440, 500, 90), (540, 470, 80), (500, 420, 60)], "#3f9a3a", w=6)
    + berries(420, 480, .9) + berries(520, 440, .8) + berries(560, 520, .7)
    + hopper(230, 590, .85, "gross", ((-110, -200), (120, -240)), held=berries(130, -250, .6), tilt=-8))

# p8 "Maybe these gray nuts will taste great ... Gross!" he groaned, hopping on
P["p8"] = svg("#2f8fd0", f'<rect width="600" height="600" fill="#2f8fd0"/>' + blades(-20, 140, 610, 4, 9, 360) + blades(470, 620, 610, 4, 11, 360)
    + hopper(300, 600, 1.15, "gross", ((-100, -180), (100, -200)), held=graynut(100, -220, 1.4, cracked=True) + graynut(-100, -200, 1.2)))

# p9 "Maybe this sweet honey will taste great ... Gross!  I'm hopping home to graze on green leaves and grass."
sticky = f'<path d="M-130 -190 Q-100 -150 -60 -160 L-40 -110 Q-60 -80 -90 -120 Z" fill="#ffc93c" {O4}/><path d="M80 -200 Q100 -160 130 -170 L120 -110 Q100 -90 90 -130 Z" fill="#ffc93c" {O4}/>'
P["p9"] = svg("#3fa8e8", f'<rect width="600" height="600" fill="#3fa8e8"/>' + honeyhive(510, 260, .6)
    + hopper(280, 600, 1.1, "grumpy", ((-100, -180), (100, -190)), held=sticky + part("drift", f'<path d="M-90 -110 q-6 20 0 30 q6 -10 0 -30 Z" fill="#ffb627" stroke="{K}" stroke-width="3"/>')))

# p10 at home Grasshopper greets his friends: "I just ate berries, nuts and honey.  They're gross!"
P["p10"] = svg("#c8e8ff", meadow("#c8e8ff", 450, None) + blades(-20, 120, 460, 3, 5, 200) + blades(500, 620, 460, 3, 6, 200)
    + antfriend(90, 600, .8) + ladyfriend(220, 600, .7) + beetlefriend(535, 600, .62) + hopper(390, 600, .72, "grumpy", ((-120, -280), (110, -220))))

# p11 his friends say: "Green leaves and grass are the greatest foods for grasshoppers.  Be glad you are a grasshopper!"
P["p11"] = svg("#d8f2ff", meadow("#d8f2ff", 450) + blades(-20, 620, 470, 8, 8, 160)
    + ladyfriend(130, 600, .8) + hopper(320, 600, .8, "happy", ((-110, -230), (100, -200))) + antfriend(490, 600, .85))

# p12 now Grasshopper always grins as he grazes on green leaves and grass (a napkin tied on)
P["p12"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + leaf(120, 160, 1.2, -40) + leaf(500, 200, 1.1, 40) + leaf(470, 500, 1.3, -20) + leaf(110, 520, 1.2, 25)
    + hopper(300, 600, 1.1, "grin", ((-90, -180), (100, -200)), held=napkin() + leaf(110, -210, .55, -20, bite=True)))

save("grasshoppers-gross-lunch", P)

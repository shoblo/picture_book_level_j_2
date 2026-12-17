"""How the Mice Beat the Men — new pictures for Picture books 9th.
A folktale told long ago, so everything is simple and timeless: a log house with a low bench table, baskets of
corn and beans, clay pots and a woven mat.  The men are roster grown-ups (Dad, Uncle, Papa) in plain tunics;
the mice are new little grey mice with pink ears, drawn here, some standing on their back legs.
New props: hunting bows (strung, or with the string chewed through), arrows (with feathers, or bare),
slings and a pile of rocks, a mouse hole in the wall, a campfire for the dance.
Moving parts: eyes blink, mouse tails wag, the fire flickers (twinkle), Zzz drift, sparkles twinkle.
No sun appears in this book."""
from b9lib import *

campfire = borrow9("make7_camping.py", ["campfire"])["campfire"]
bubble_say = borrow9("make5_swamp.py", ["bubble_say"])["bubble_say"]

TUNICS = {"dad": ("#b5793f", "#7a4a24"), "uncle": ("#8a9a4a", "#5a4a30"), "papa": ("#c45a3a", "#6a4a2a")}
WALL, WALL2, FLOOR = "#c9935a", "#a8743f", "#e2c08a"

def man(who, x, y, s=.62, expr="happy", over="", wave=False, hat=""):
    shirt, pants = TUNICS[who]
    return person(who, x, y, s, expr, hat=hat, over=over, wave=wave, colors=dict(shirt=shirt, pants=pants, shoes="#7a5230"))

def mousey(x, y, s=1, flip=False, stand=False, expr="happy", arms="down", held=""):
    """a little grey mouse, feet at x,y (about 120 tall on all fours, 170 standing, at s=1).
    expr: happy, grin, mad, sneaky, yell.  arms (standing only): down, up, fist.  held: drawn in its hands (body coords)"""
    f = -1 if flip else 1
    tail = part("wag", f'<path d="M40 -20 Q120 -10 130 -70 Q134 -100 116 -110" fill="none" stroke="{K}" stroke-width="9" stroke-linecap="round"/>'
                f'<path d="M40 -20 Q120 -10 130 -70 Q134 -100 116 -110" fill="none" stroke="#f4b6c2" stroke-width="4" stroke-linecap="round"/>', "10% 90%")
    if stand:
        body = f'<ellipse cx="0" cy="-70" rx="44" ry="62" fill="#aab4c0" {O}/><ellipse cx="0" cy="-60" rx="26" ry="40" fill="#e3e8ee"/>'
        feet = f'<ellipse cx="-22" cy="-6" rx="22" ry="9" fill="#f4b6c2" {O4}/><ellipse cx="22" cy="-6" rx="22" ry="9" fill="#f4b6c2" {O4}/>'
        hx, hy = 0, -150
        hand = {"down": [(-40, -70), (40, -70)], "up": [(-60, -170), (60, -170)], "fist": [(-50, -120), (60, -160)]}[arms]
        arm = "".join(f'<path d="M{sx * 30} -100 L{px} {py}" stroke="{K}" stroke-width="12" stroke-linecap="round"/><path d="M{sx * 30} -100 L{px} {py}" stroke="#aab4c0" stroke-width="6" stroke-linecap="round"/>'
                      f'<circle cx="{px}" cy="{py}" r="9" fill="#f4b6c2" {O4}/>' for sx, (px, py) in zip((-1, 1), hand))
    else:
        body = f'<ellipse cx="0" cy="-42" rx="62" ry="42" fill="#aab4c0" {O}/>'
        feet = f'<ellipse cx="-34" cy="-4" rx="16" ry="8" fill="#f4b6c2" {O4}/><ellipse cx="26" cy="-4" rx="16" ry="8" fill="#f4b6c2" {O4}/>'
        hx, hy = -62, -70
        arm = ""
    ears = f'<circle cx="{hx - 30}" cy="{hy - 34}" r="22" fill="#aab4c0" {O4}/><circle cx="{hx - 30}" cy="{hy - 34}" r="12" fill="#f4b6c2"/>' \
           f'<circle cx="{hx + 30}" cy="{hy - 34}" r="22" fill="#aab4c0" {O4}/><circle cx="{hx + 30}" cy="{hy - 34}" r="12" fill="#f4b6c2"/>'
    head = f'<ellipse cx="{hx}" cy="{hy}" rx="40" ry="34" fill="#aab4c0" {O}/>'
    nose = f'<circle cx="{hx}" cy="{hy + 10}" r="8" fill="#ff7a9a" {O4}/>' + f'<path d="M{hx - 14} {hy + 10} l-28 -6 M{hx - 14} {hy + 14} l-28 6 M{hx + 14} {hy + 10} l28 -6 M{hx + 14} {hy + 14} l28 6" stroke="{K}" stroke-width="2"/>'
    if expr in ("mad", "sneaky"):
        brow = f'<path d="M{hx - 26} {hy - 20} L{hx - 6} {hy - 12} M{hx + 26} {hy - 20} L{hx + 6} {hy - 12}" stroke="{K}" stroke-width="5" stroke-linecap="round"/>' if expr == "mad" else \
               f'<path d="M{hx - 26} {hy - 10} h18 M{hx + 8} {hy - 10} h18" stroke="{K}" stroke-width="4"/>'
        eyes = brow + f'<circle cx="{hx - 15}" cy="{hy - 4}" r="6" fill="{K}"/><circle cx="{hx + 15}" cy="{hy - 4}" r="6" fill="{K}"/>'
    else:
        eyes = part("blink", f'<circle cx="{hx - 15}" cy="{hy - 6}" r="7" fill="{K}"/><circle cx="{hx + 15}" cy="{hy - 6}" r="7" fill="{K}"/>'
                    f'<circle cx="{hx - 13}" cy="{hy - 8}" r="2.5" fill="#fff"/><circle cx="{hx + 17}" cy="{hy - 8}" r="2.5" fill="#fff"/>')
    mouth = {"happy": f'<path d="M{hx - 8} {hy + 20} q8 7 16 0" fill="none" stroke="{K}" stroke-width="3"/>',
             "grin": f'<path d="M{hx - 12} {hy + 18} q12 14 24 0 Z" fill="#fff" stroke="{K}" stroke-width="3"/>',
             "mad": f'<path d="M{hx - 8} {hy + 24} q8 -6 16 0" fill="none" stroke="{K}" stroke-width="3"/>',
             "sneaky": f'<path d="M{hx - 10} {hy + 20} q10 4 20 -3" fill="none" stroke="{K}" stroke-width="3"/>',
             "yell": f'<ellipse cx="{hx}" cy="{hy + 22}" rx="9" ry="8" fill="#c0392b" {O4}/>'}[expr]
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{tail}{feet}{body}{ears}{head}{eyes}{nose}{mouth}{arm}{held}</g>'

def huntbow(x, y, s=1, rot=0, string=True):
    """a hunting bow, centre x,y, about 260 tall at s=1; string=False shows the string chewed through"""
    st = (f'<path d="M-30 -120 L-30 120" stroke="#f6efe0" stroke-width="4"/>' if string else
          f'<path d="M-30 -120 L-26 -60 M-30 120 L-24 70" stroke="#f6efe0" stroke-width="4"/><path d="M-26 -60 l6 6 l-4 4 M-24 70 l6 -6" stroke="#f6efe0" stroke-width="3" fill="none"/>')
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-30 -120 Q60 0 -30 120" fill="none" stroke="{K}" stroke-width="18" stroke-linecap="round"/>'
            f'<path d="M-30 -120 Q60 0 -30 120" fill="none" stroke="#9a6a3a" stroke-width="10" stroke-linecap="round"/><rect x="2" y="-20" width="14" height="40" rx="5" fill="#ef4b3c" {O4}/>{st}</g>')

def arrow_f(x, y, s=1, rot=0, feathers=True):
    """an arrow, centre x,y, 200 long, pointing right before rotation"""
    fe = f'<path d="M-100 0 l-18 -16 h26 l12 16 l-12 16 h-26 Z" fill="#ff8a1f" {O4}/>' if feathers else f'<path d="M-100 -3 v6" stroke="{K}" stroke-width="3"/>'
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-100 0 H90" stroke="{K}" stroke-width="9"/><path d="M-100 0 H90" stroke="#c9935a" stroke-width="4"/>'
            f'<path d="M86 -12 L116 0 L86 12 Z" fill="#8a96a0" {O4}/>{fe}</g>')

def sling(x, y, s=1, broken=False):
    """a sling: two cords and a leather pouch hanging from x,y; broken=True: lying on the floor at x,y with its cords bitten off"""
    if broken:
        # lying on the floor at x,y: the pouch in the middle, both cords bitten off short
        return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-36 -4 Q-70 -14 -96 -2 M36 -4 Q64 -16 84 -6" fill="none" stroke="{K}" stroke-width="5"/>'
                f'<path d="M-96 -2 l-10 -8 M-96 -2 l-10 6 M84 -6 l10 -8 M84 -6 l12 4" stroke="{K}" stroke-width="3"/><path d="M-40 -4 Q0 16 40 -4 Q0 -22 -40 -4 Z" fill="#8a5a34" {O4}/></g>')
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-20 0 Q-40 60 -30 100 M20 0 Q40 60 30 100" fill="none" stroke="{K}" stroke-width="5"/>'
            f'<path d="M-40 96 Q0 130 40 96 Q0 110 -40 96 Z" fill="#8a5a34" {O4}/></g>')

def rocks(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="18" ry="14" fill="#9aa3ad" {O4}/>' for dx, dy in ((-30, 0), (0, -6), (30, 0), (-14, -22), (16, -24))) + '</g>'

def corn(x, y, s=1, rot=0, eaten=False):
    k = "".join(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#ffd23f" stroke="#c98a1a" stroke-width="2"/>' for cx in (-8, 8) for cy in range(-36, 40, 14) if not (eaten and cy > 0))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><ellipse cx="0" cy="0" rx="20" ry="48" fill="#ffe08a" {O4}/>{k}<path d="M-18 30 Q-30 60 -10 70 M18 30 Q30 60 10 70" fill="#7cbf5a" stroke="{K}" stroke-width="4"/></g>'

def basket(x, y, s=1, fill="corn"):
    top = "".join(f'<ellipse cx="{dx}" cy="-60" rx="16" ry="30" fill="#ffd23f" {O4} transform="rotate({dx // 3} {dx} -60)"/>' for dx in (-40, -14, 14, 40)) if fill == "corn" else \
          "".join(f'<circle cx="{dx}" cy="{dy}" r="10" fill="#8a3a2a" {O4}/>' for dx, dy in ((-30, -50), (-8, -56), (14, -52), (34, -48), (0, -40), (-20, -40), (24, -38)))
    weave = "".join(f'<path d="M-56 {yy} H56" stroke="#8a5a2a" stroke-width="4"/>' for yy in (-30, -15))
    return f'<g transform="translate({x} {y}) scale({s})">{top}<path d="M-60 -40 L-46 0 H46 L60 -40 Z" fill="#d9a35a" {O}/>{weave}</g>'

def pot(x, y, s=1, c="#c4703a"):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 -90 H30 L24 -76 Q70 -50 50 -10 Q30 6 0 6 Q-30 6 -50 -10 Q-70 -50 -24 -76 Z" fill="{c}" {O}/><path d="M-50 -40 H50" stroke="#fff3c9" stroke-width="6" stroke-dasharray="12 8"/></g>'

def lodge(floor_y=470, hole=None):
    """inside the log house: log wall, woven mat floor, optional mouse hole (x, y bottom-centre)"""
    logs = "".join(f'<rect x="-10" y="{yy}" width="620" height="44" rx="20" fill="{WALL if k % 2 else WALL2}" {O}/>' for k, yy in enumerate(range(0, floor_y, 44)))
    g = f'<rect width="600" height="600" fill="{WALL}"/>' + logs + f'<rect x="0" y="{floor_y}" width="600" height="140" fill="{FLOOR}" {O}/>'
    g += "".join(f'<path d="M0 {yy} H600" stroke="#c9a06a" stroke-width="5"/>' for yy in range(floor_y + 30, 600, 30))
    if hole:
        hx, hy = hole
        g += f'<path d="M{hx - 34} {hy} V{hy - 30} A34 34 0 0 1 {hx + 34} {hy - 30} V{hy} Z" fill="#2b1a10" {O}/>'
    return g

def table(x, y, w=300, items=""):
    """a low wooden bench table, top at y"""
    return (f'<rect x="{x - w / 2 + 20}" y="{y + 20}" width="22" height="60" fill="#5a3418" {O4}/><rect x="{x + w / 2 - 42}" y="{y + 20}" width="22" height="60" fill="#5a3418" {O4}/>'
            f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="26" rx="6" fill="#6a3e1e" {O}/><path d="M{x - w / 2 + 8} {y + 8} H{x + w / 2 - 8}" stroke="#a8743f" stroke-width="5"/>{items}')

def sleeper(who, x, y, s=.5):
    """a man lying asleep on the mat under a blanket, head at the left; x = where his feet end, y = the floor"""
    shirt, pants = TUNICS[who]
    body = person(who, 0, 0, 1, "sleepy", colors=dict(shirt=shirt, pants=pants, shoes="#7a5230"))
    blanket = f'<path d="M-360 -112 H10 Q40 -112 40 -80 V80 Q40 112 10 112 H-360 Z" fill="#7c4dff" {O}/><path d="M-360 -112 V112" stroke="#ffd23f" stroke-width="14"/>'
    return (f'<g transform="translate({x} {y - 104 * s}) scale({s}) rotate(-90)">{body}</g>'
            f'<g transform="translate({x} {y - 104 * s}) scale({s})">{blanket}</g>' + zzz(x - 470 * s, y - 300 * s, .7))

def dusk():
    return (f'<rect width="600" height="600" fill="#3a2f6a"/><rect y="300" width="600" height="160" fill="#7a4a8a"/>' + part("twinkle", stars([(80, 70, .6), (240, 110, .5), (420, 60, .6), (530, 150, .5)], "#fff36b"))
            + moon(500, 90, 34) + f'<path d="M-10 440 Q300 420 610 440 V610 H-10 Z" fill="#5a7a3a" {O}/>')

P = {}
# cover: three mice cheer on a pile of chewed bows, bare arrows and broken slings
P["cover"] = svg(WALL, lodge(470, (540, 470)) + mousey(150, 510, 1.0, stand=True, expr="grin", arms="up") + mousey(300, 500, 1.1, stand=True, expr="yell", arms="fist") + mousey(450, 510, .95, flip=True, stand=True, expr="grin", arms="up")
    + huntbow(300, 555, 1.1, 90, string=False) + arrow_f(170, 580, .9, -6, feathers=False) + arrow_f(440, 584, .9, 8, feathers=False) + sling(500, 540, .8, broken=True))

# p3 the mice and the men ate the same foods, lived in the same houses, but did not like each other at all
P["p3"] = svg(WALL, lodge() + basket(70, 470, .9) + pot(540, 470, .9)
    + man("dad", 160, 590, .6, "mad", over=corn(92, -230, 1.1, 20)) + table(400, 470, 300, mousey(330, 470, .55, flip=True, expr="mad") + corn(420, 444, .7, 70, eaten=True) + mousey(500, 470, .5, expr="mad")))

# p4 the mice said the men ate too much food; the men said the mice gnawed the walls; they decided to go to war
P["p4"] = svg(WALL, lodge(470, (480, 470)) + man("uncle", 220, 590, .66, "mad", wave=True)
    + f'<path d="M455 430 l-10 -12 M505 428 l10 -14 M480 420 v-14" stroke="{K}" stroke-width="4"/>'
    + basket(80, 480, .9, "beans") + mousey(370, 570, .9, flip=True, stand=True, expr="mad", arms="fist") + mousey(530, 570, .8, flip=True, stand=True, expr="mad", arms="fist"))

# p5 the men were sure they would win; they were so much bigger than the mice
P["p5"] = svg("#cfeaff", f'<rect width="600" height="600" fill="#cfeaff"/>' + part("drift", cloud(120, 90, .55) + cloud(470, 70, .45)) + f'<path d="M-10 470 Q300 450 610 470 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + man("papa", 150, 590, .72, "excited", wave=True) + man("dad", 320, 590, .7, "happy") + man("uncle", 480, 590, .7, "excited", wave=True)
    + mousey(560, 580, .45, flip=True, stand=True, expr="mad", arms="fist") + mousey(240, 585, .4, stand=True, expr="mad", arms="fist"))

# p6 they put new strings on their bows, feathers on their arrows, and made slings to throw rocks
P["p6"] = svg(WALL, lodge() + table(300, 470, 440, rocks(410, 462, 1) + arrow_f(220, 455, .8, -4) + arrow_f(240, 440, .8, 6) + sling(120, 380, .8))
    + man("uncle", 120, 590, .62, "happy", over=huntbow(92, -300, .9, 0)) + man("papa", 480, 590, .62, "smile", over=arrow_f(-40, -230, .8, -20)))

# p7 before the war the men had a big war dance; the dancing made them very tired; they all fell asleep
P["p7"] = svg("#3a2f6a", dusk() + campfire(300, 520, 1.1)
    + man("uncle", 200, 445, .3, "excited", wave=True) + man("dad", 410, 445, .3, "sleepy")
    + man("dad", 100, 590, .55, "excited", wave=True) + man("papa", 500, 590, .55, "sleepy", wave=True))

# p8 then the little mice crept into the room; they gnawed the strings of the bows and cut the feathers from the arrows
night_lodge = lodge(470, (90, 470)) + '<rect width="600" height="600" fill="#1c1640" opacity=".45"/>'
P["p8"] = svg(WALL, night_lodge + sleeper("dad", 560, 580, .5) + huntbow(220, 520, .9, 70, string=False)
    + mousey(160, 520, .7, stand=True, expr="sneaky", arms="fist") + arrow_f(390, 476, .8, 0, feathers=False) + mousey(500, 480, .5, flip=True, expr="sneaky")
    + part("twinkle", '<path d="M290 446 l-14 -20 M306 450 l6 -24" stroke="#ff8a1f" stroke-width="6" stroke-linecap="round"/>'))

# p9 they broke the slings with their sharp teeth; then they gave a great war yell: "Squeak!"
P["p9"] = svg(WALL, night_lodge + mousey(300, 500, 1.1, stand=True, expr="yell", arms="up") + mousey(130, 500, .8, stand=True, expr="grin", arms="fist") + mousey(480, 500, .8, flip=True, stand=True, expr="grin", arms="up")
    + sling(170, 560, 1, broken=True) + sling(440, 570, 1, broken=True)
    + bubble_say(300, 120, "Squeak!", 52, 260))

# p10 the men woke up and saw the mice; they reached for their bows, but the strings were gnawed
P["p10"] = svg(WALL, lodge() + man("dad", 160, 590, .64, "scared", over=huntbow(92, -300, .9, 0, string=False))
    + man("papa", 440, 590, .62, "scared", over=huntbow(-92, -290, .85, 180, string=False)) + mousey(300, 580, .8, stand=True, expr="grin", arms="up"))

# p11 the arrows' feathers were all cut; every sling was broken
P["p11"] = svg(WALL, lodge() + rocks(500, 590, 1) + man("uncle", 260, 590, .7, "sad", over=arrow_f(-70, -250, 1.1, -60, feathers=False) + arrow_f(-50, -250, 1.1, -72, feathers=False) + sling(92, -226, .8, broken=True))
    + mousey(470, 520, .6, flip=True, expr="grin"))

# p12 the mice won the war, even though they were smaller; mice have been in men's houses ever since
P["p12"] = svg(WALL, lodge(470, (430, 470)) + basket(530, 480, .8) + man("dad", 150, 590, .6, "sorry")
    + mousey(330, 570, .8, stand=True, expr="grin", arms="up") + mousey(450, 470, .45, flip=True, expr="happy") + mousey(520, 418, .45, flip=True, expr="grin")
    + part("twinkle", stars([(330, 360, .5), (430, 330, .4)], "#ffd23f")))

save("how-the-mice-beat-the-men", P)

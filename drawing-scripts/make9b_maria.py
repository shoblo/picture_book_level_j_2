"""Maria's Thanksgiving — new pictures for Picture books 9th part 2.
Maria is roster girl Lola, her mom is Lola's mom, her grandmother is Abuela; Aunt Carla (Aunt), Aunt Liz (Mom)
and Uncle Carlos (Uncle) bring food; the cousins are Nina, Ben and Kai.  The neighbours are Mr. Lee (Grandpa),
Mrs. Florio (Mama) and Ms. White (Ms. Nolan).  The scenes are new and differ from part 1's Carlos book: Maria's
own house with a wreath, relatives arriving up the path with dishes, a long food table, a living room with a
football game on TV and a board game on the rug, a snowstorm seen through the window, the neighbours at their own
snowy front doors holding what they made (sticky rice, pasta and bread, pumpkin pie), a light-bulb idea, a big
shared dinner and a thankful hug.  Food and winter helpers are borrowed from part-1 scripts.
Moving parts: eyes blink, snow twinkles, steam bobs, the TV picture twinkles, the bulb twinkles, hearts bob,
leaves drift.  The sun never moves."""
from b9blib import *

_T = borrow9("make9_thanksgiving.py", ["turkey", "tamales", "beanpot", "snowfall", "beanie", "earmuffs", "scarf", "at_table", "WINTER"])
turkey, tamales, beanpot, snowfall, beanie, earmuffs, scarf, at_table = (_T[k] for k in ("turkey", "tamales", "beanpot", "snowfall", "beanie", "earmuffs", "scarf", "at_table"))
WINTER = ("shirt", "pants", "shoes", "jacket")
pie = borrow9("make5_clouds.py", ["pie"])["pie"]
pasta = borrow9("make7_needs.py", ["pasta"])["pasta"]
loaf = borrow9("make6_sweettale.py", ["loaf"])["loaf"]
bulb = borrow9("make7_lessenergy.py", ["bulb"])["bulb"]

MARIA, MOM_, ABUELA = "lola", "lolamom", "abuela"
COATS = {MARIA: "#ff5fa2", MOM_: "#7c4dff", "dad": "#2f6fd0", "grandpa": "#3f7a5a", "mama": "#c0392b", "nolan": "#ff8a1f"}

def coat(who, x, y, s=.6, expr="happy", hat="", over="", wave=False):
    return person(who, x, y, s, expr, hat=hat, over=over, wave=wave, wear=WINTER, colors=dict(jacket=COATS[who]))

def stuffing(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 -40 H80 L66 0 H-66 Z" fill="#ffffff" {O}/>'
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="16" fill="{c}" {O4}/>' for cx, cy, c in ((-50, -50, "#c98a4b"), (-20, -58, "#a8743f"), (10, -52, "#c98a4b"), (40, -56, "#a8743f"), (0, -66, "#7cbf5a"))) + '</g>')

def ricebowl(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 -30 Q0 -110 70 -30 Z" fill="#ffffff" {O}/>' + "".join(f'<ellipse cx="{rx}" cy="{ry}" rx="6" ry="3" fill="#e8eef4"/>' for rx, ry in ((-30, -50), (0, -62), (24, -46), (-10, -40), (40, -38)))
            + f'<path d="M-80 -30 H80 Q70 30 0 34 Q-70 30 -80 -30 Z" fill="#2f9be1" {O}/><path d="M-60 -10 H60" stroke="#ffd23f" stroke-width="6"/>'
            + part("bob", '<path d="M-20 -110 q-10 -20 0 -40 M20 -110 q10 -20 0 -40" fill="none" stroke="#ffffff" stroke-width="6" opacity=".9"/>') + '</g>')

def wreath(x, y, r=40):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{K}" stroke-width="{r * .55 + 6:.0f}"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#3f8a3a" stroke-width="{r * .55:.0f}"/>'
            + "".join(f'<circle cx="{x + r * math.cos(a):.0f}" cy="{y + r * math.sin(a):.0f}" r="6" fill="#ef3b2c"/>' for a in (0.3, 1.5, 2.6, 3.8, 5.0))
            + f'<path d="M{x - 14} {y + r + 4} l14 -10 l14 10 l-14 22 Z" fill="#ff8a1f" {O4}/>')

def frontdoor(x, y, w=150, h=280, c="#3f7a5a", wall="#f2c98a", snowy=False, wr=True):
    """a house front with its door, porch step and lamp; (x, y) = bottom centre of the door"""
    g = (f'<rect x="{x - w / 2 - 90}" y="{y - h - 60}" width="{w + 180}" height="{h + 60}" fill="{wall}" {O}/>'
         f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" rx="6" fill="{c}" {O}/><rect x="{x - w / 2 + 22}" y="{y - h + 22}" width="{w - 44}" height="{h * .38:.0f}" rx="4" fill="none" stroke="{K}" stroke-width="4"/>'
         f'<circle cx="{x + w / 2 - 24}" cy="{y - h / 2}" r="9" fill="#ffd23f" {O4}/><rect x="{x - w / 2 - 30}" y="{y}" width="{w + 60}" height="24" fill="#bdb8a8" {O4}/>'
         + part("twinkle", f'<rect x="{x + w / 2 + 30}" y="{y - h + 10}" width="34" height="50" rx="8" fill="#ffe27a" {O4}/>'))
    if wr:
        g += wreath(x, y - h * .7, 34)
    if snowy:
        g += f'<path d="M{x - w / 2 - 34} {y + 2} Q{x} {y - 22} {x + w / 2 + 34} {y + 2} Z" fill="#ffffff" {O4}/>'
    return g

def snowyground(sky="#c8d4e4", gy=470, seed=4):
    return f'<rect width="600" height="600" fill="{sky}"/>' + f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="#ffffff" {O}/>' + snowfall(seed, 30, gy)

def livingroom(wall="#ffe9c8", floor="#c98a4b", fy=460):
    rug = f'<ellipse cx="300" cy="560" rx="250" ry="50" fill="#e2725b" {O}/><ellipse cx="300" cy="560" rx="200" ry="34" fill="none" stroke="#ffd27a" stroke-width="6"/>'
    return f'<rect width="600" height="600" fill="{wall}"/><rect y="{fy}" width="600" height="150" fill="{floor}" {O}/>' + rug

def footballtv(x, y, w=200, h=140):
    screen = part("twinkle", f'<rect x="{x - w / 2 + 14}" y="{y - h + 14}" width="{w - 28}" height="{h - 28}" rx="6" fill="#4caa3a"/>'
                  f'<path d="M{x} {y - h + 14} V{y - 14} M{x - 40} {y - h + 14} V{y - 14} M{x + 40} {y - h + 14} V{y - 14}" stroke="#fff" stroke-width="3"/>'
                  f'<ellipse cx="{x - 16}" cy="{y - h / 2}" rx="16" ry="10" fill="#8a4a24" stroke="#fff" stroke-width="2"/>')
    return f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" rx="12" fill="#2b2b3b" {O}/>{screen}<rect x="{x - 30}" y="{y}" width="60" height="26" fill="#2b2b3b" {O4}/>'

def boardgame(x, y, s=1):
    sq = "".join(f'<rect x="{-90 + i * 30}" y="{-30 + j * 30}" width="30" height="30" fill="{("#ffd23f", "#2f9be1", "#ef4b3c", "#3fbf7f")[(i + j) % 4]}"/>' for i in range(6) for j in range(2))
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-100" y="-40" width="200" height="80" rx="6" fill="#fff" {O}/>{sq}<circle cx="-50" cy="-14" r="10" fill="#7c4dff" {O4}/><circle cx="40" cy="16" r="10" fill="#ff5fa2" {O4}/></g>'

def sofa_with(x, y, w, sitters, c="#7c9ad8", c2="#5f7fc0", cid="sf"):
    """a sofa with people sitting on it: their busts are clipped at the seat cushion"""
    back = f'<rect x="{x - w / 2}" y="{y - 200}" width="{w}" height="150" rx="40" fill="{c}" {O}/>'
    seat = (f'<rect x="{x - w / 2 - 20}" y="{y - 70}" width="{w + 40}" height="70" rx="26" fill="{c2}" {O}/>'
            f'<rect x="{x - w / 2 - 40}" y="{y - 120}" width="60" height="120" rx="24" fill="{c}" {O}/><rect x="{x + w / 2 - 20}" y="{y - 120}" width="60" height="120" rx="24" fill="{c}" {O}/>')
    return back + f'<clipPath id="{cid}"><rect x="0" y="0" width="600" height="{y - 60}"/></clipPath><g clip-path="url(#{cid})">{sitters}</g>' + seat

def windowsnow(x, y, w, h, heavy=True):
    return (f'<rect x="{x - 12}" y="{y - 12}" width="{w + 24}" height="{h + 24}" rx="8" fill="#ffffff" {O}/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#8a9ab8"/>'
            f'<clipPath id="ws{x}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#ws{x})">'
            f'<path d="M{x} {y + h * .75} Q{x + w / 2} {y + h * .6} {x + w} {y + h * .75} V{y + h} H{x} Z" fill="#ffffff"/>' + snowfall(9, 40 if heavy else 14, y + h) + '</g>'
            f'<path d="M{x + w / 2} {y} V{y + h} M{x} {y + h / 2} H{x + w}" stroke="#ffffff" stroke-width="12"/><path d="M{x} {y} h{w} v{h} h-{w} Z" fill="none" stroke="{K}" stroke-width="6"/>')

P = {}
# cover: Maria at her front door with a pumpkin pie while snow falls
P["cover"] = svg("#c8d4e4", snowyground("#c8d4e4", 520, 2) + frontdoor(300, 520, 150, 300, "#c0392b", "#f2c98a", snowy=True)
    + coat(MARIA, 220, 590, .56, "excited", hat=beanie("#ff5fa2", "#ffffff"), over=pie(92, -200, 1.4)))

# p3 Thanksgiving was Maria's favourite holiday: her whole family came to visit, with lots of good food
leaves = part("drift", "".join(f'<path d="M{lx} {ly} q10 -16 20 0 q-10 16 -20 0 Z" fill="{c}" {O4}/>' for lx, ly, c in ((80, 120, "#ff8a1f"), (500, 90, "#ef4b3c"), (420, 200, "#ffd23f"), (150, 230, "#c0392b"))))
P["p3"] = svg("#ffe2b0", f'<rect width="600" height="600" fill="#ffe2b0"/>' + house(360, 470, 220, 190, "#f2c98a", "#8a3a2a", "#c0392b") + f'<path d="M-10 470 H610 V610 H-10 Z" fill="#c9a24a" {O}/><path d="M520 470 L420 610 H560 Z" fill="#d7c4a0"/>'
    + leaves + person(MARIA, 470, 470, .32, "excited", wave="both") + person("uncle", 330, 590, .5, "happy", over=pie(-92, -210, 1.3)) + person("aunt", 200, 590, .5, "smile") + person("ben", 90, 590, .36, "excited", wave=True))

# p4 Mom and grandmother made turkey and tamales; Aunt Carla brought stuffing, Aunt Liz black beans, Uncle Carlos sweet potato pie
P["p4"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/>' + at_table(bust(ABUELA, 110, 290, .42, "happy") + bust(MOM_, 240, 280, .44, "smile") + bust("aunt", 370, 290, .42, "happy") + bust("mom", 490, 280, .42, "happy"), 390, 10, 590, "t4", "#ffd27a")
    + tamales(80, 450, .45) + beanpot(185, 470, .45) + turkey(320, 470, .55) + stuffing(450, 465, .5) + pie(545, 455, .7))

# p5 after dinner the women talked, the men watched football and the kids played games
P["p5"] = svg("#ffe9c8", livingroom() + footballtv(480, 300, 220, 150)
    + sofa_with(190, 470, 280, bust(ABUELA, 120, 330, .38, "happy") + bust(MOM_, 260, 320, .4, "smile"), cid="s5")
    + person("dad", 420, 600, .42, "excited", wave=True) + person("uncle", 540, 600, .42, "happy") + boardgame(200, 560, .8) + person(MARIA, 70, 600, .36, "happy") + person("nina", 320, 600, .34, "excited"))

# p6 but this Thanksgiving there was a snowstorm; nobody could come: "Thanksgiving is ruined," said Maria
P["p6"] = svg("#ffe9c8", f'<rect width="600" height="600" fill="#ffe9c8"/><rect y="470" width="600" height="140" fill="#c98a4b" {O}/>' + windowsnow(130, 60, 340, 300)
    + table(300, 520, 320, 60, "#e8b468") + person(MARIA, 300, 600, .62, "sad"))

# p7 Maria and her family went outside; their neighbours were unhappy, too
P["p7"] = svg("#c8d4e4", f'<rect width="600" height="600" fill="#c8d4e4"/>' + house(20, 430, 170, 150, "#c96a4a", "#5a6a8a", "#3f7a5a") + house(410, 430, 170, 150, "#9ab0d0", "#5a3a5a", "#ffd23f")
    + f'<path d="M10 290 Q105 240 200 290 Z M400 290 Q495 240 590 290 Z" fill="#ffffff" {O4}/><path d="M-10 430 Q300 410 610 430 V610 H-10 Z" fill="#ffffff" {O}/>' + snowfall(5, 30, 600)
    + coat("grandpa", 90, 470, .3, "sorry") + coat("nolan", 520, 470, .3, "sorry")
    + coat(MOM_, 220, 600, .6, "sorry", hat=earmuffs()) + coat(MARIA, 330, 600, .46, "sorry", hat=beanie("#ff5fa2", "#ffffff")) + coat("dad", 450, 600, .64, "sorry", hat=beanie("#2f3f8a", "#ffd23f")))

# p8 "I was going to go to my son's house," said Mr. Lee. "I made sticky rice, but no turkey."
P["p8"] = svg("#c8d4e4", snowyground("#c8d4e4", 500, 6) + frontdoor(440, 500, 130, 260, "#2f6fd0", "#e0e6ee", snowy=True, wr=False)
    + coat("grandpa", 220, 600, .78, "sorry", hat=beanie("#3f7a5a", "#ffffff"), over=ricebowl(92, -200, 1.1)))

# p9 "I was going to go to my sister's house," said Mrs. Florio. "I made my special pasta and homemade bread. But no turkey."
P["p9"] = svg("#d0dbe8", snowyground("#d0dbe8", 500, 7) + frontdoor(150, 500, 130, 260, "#7c4dff", "#f6d7b0", snowy=True)
    + coat("mama", 380, 600, .8, "sorry", hat=earmuffs("#ffd23f"), over=pasta(-92, -210, 1.0) + loaf(100, -200, 1.0)))

# p10 "I don't have turkey, either," said Ms. White. "My mother was going to bring it. All I have is pumpkin pie."
P["p10"] = svg("#c8d4e4", snowyground("#c8d4e4", 500, 8) + frontdoor(470, 500, 130, 260, "#ffb627", "#d9e8d0", snowy=True, wr=False)
    + coat("nolan", 230, 600, .8, "sorry", hat=beanie("#3fbf7f", "#ffffff"), over=pie(92, -200, 1.5)))

# p11 suddenly Maria got an idea; she whispered it to Mom: "What a wonderful idea," said Mom
P["p11"] = svg("#c8d4e4", snowyground("#c8d4e4", 470, 10) + coat(MOM_, 380, 600, .85, "excited", hat=earmuffs())
    + coat(MARIA, 200, 600, .6, "excited", hat=beanie("#ff5fa2", "#ffffff")) + bulb(150, 140, .9))

# p12 "We have turkey," Maria told the neighbours. "Please come to our home for Thanksgiving dinner," said Mom
P["p12"] = svg("#c8d4e4", snowyground("#c8d4e4", 470, 11) + coat("grandpa", 80, 530, .42, "happy") + coat("mama", 200, 530, .44, "excited") + coat("nolan", 520, 530, .44, "happy", wave=True)
    + coat(MOM_, 380, 600, .64, "happy", hat=earmuffs(), wave=True) + coat(MARIA, 270, 600, .46, "excited", hat=beanie("#ff5fa2", "#ffffff"), wave="both"))

# p13 so they did: there was lots of good food to eat
diners = bust("grandpa", 70, 300, .36, "happy") + bust("mama", 180, 290, .36, "excited") + bust(MARIA, 300, 320, .34, "excited") + bust("nolan", 420, 290, .36, "happy") + bust(MOM_, 530, 300, .36, "smile")
P["p13"] = svg("#ffe9c8", f'<rect width="600" height="600" fill="#ffe9c8"/>' + windowsnow(220, 30, 160, 110, heavy=False) + at_table(diners, 380, 10, 590, "t13", "#ffffff")
    + ricebowl(70, 460, .45) + loaf(170, 465, .55) + turkey(300, 470, .55) + pasta(430, 455, .45) + pie(540, 455, .7))

# p14 Maria felt thankful for her family, for good food and for good neighbours
P["p14"] = svg("#ffd9b8", f'<rect width="600" height="600" fill="#ffd9b8"/><rect y="470" width="600" height="140" fill="#c98a4b" {O}/>' + windowsnow(380, 60, 180, 160, heavy=False)
    + person(MOM_, 220, 600, .78, "happy") + person(ABUELA, 90, 600, .7, "smile") + person(MARIA, 330, 600, .55, "excited", wave="both")
    + heart(460, 330, .9) + heart(150, 120, .7, "#ff8a1f"))

save("marias-thanksgiving", P)

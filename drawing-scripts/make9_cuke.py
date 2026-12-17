"""Cool as a Cuke — new pictures for Picture books 9th.
The monsters of the earlier sites (mon() from make6_snag.py: pink Bonk, teal Uzzle, green Lurk, orange Snag)
meet Uzzle's cousin Cuke, new here: a blue monster with curly yellow horns like Uzzle's and sunglasses pushed
up on his head (not the book's Cuke).  New props: a yo-yo, a picnic blanket with watermelon, a comb, bike helmets,
bikes with monsters riding them (vehicles.bike drawn over the monster's legs), a street of little houses, Bonk's
front door.  Moving parts: eyes blink, tails wag, bike wheels spin, the yo-yo bobs, music notes drift.
The sun never moves."""
from b9lib import *
import vehicles as V

mon = borrow9("make6_snag.py", ["mon", "MON"])["mon"]
bikehelmet_ = bikehelmet

DOWN, OUT, UP = ((-80, -100), (80, -100)), ((-150, -210), (150, -210)), ((-100, -360), (100, -360))
CUKE = ("#6fa8ff", "#d6e6ff", "#3f6fd0")

def shades():
    """sunglasses pushed up on the forehead (biped head coordinates: centre 0,0, radius 68)"""
    return (f'<path d="M-56 -50 H56" stroke="{K}" stroke-width="6"/><rect x="-54" y="-66" width="44" height="28" rx="12" fill="#2b2b2b" {O4}/>'
            f'<rect x="10" y="-66" width="44" height="28" rx="12" fill="#2b2b2b" {O4}/><path d="M-44 -60 l12 -2 M20 -60 l12 -2" stroke="#fff" stroke-width="4"/>')

def cuke(x, y, s=.5, hands=DOWN, expr="happy", held="", flip=False, tilt=0, helmet=False):
    hat = horns("#ffd23f", "curly") + (helmet9("#ff8a1f") if helmet else shades())
    return biped(x, y, s, "monster", hands, expr, hat=hat, held=held, flip=flip, tilt=tilt, colors=CUKE)

def helmet9(c="#2f9be1"):
    """a bike helmet sized for a biped head (radius 68)"""
    return f'<g transform="scale(.7)">{bikehelmet_(c)}</g>'

def copycat(who, x, y, s, hands=DOWN, expr="happy", held=""):
    """a monster dressed like Cuke: sunglasses pushed up on the head"""
    from_mon = mon(who, x, y, s, hands, expr, held=held)
    return from_mon + f'<g transform="translate({x} {y - 280 * s}) scale({s})">{shades()}</g>'

def rider(who, x, y, s=.5, bike_c="#ef4b3c", helmet_c="#2f9be1", expr="happy", flip=False):
    """a monster riding a bike: the monster (or Cuke) with hands on the handlebars, the bike drawn over its legs"""
    hands = ((40, -160), (110, -170))
    if who == "cuke":
        m = cuke(x - 6 * s / .5, y - 30 * s / .5, s * .8, hands, expr, helmet=True)
    else:
        m = mon(who, x - 6 * s / .5, y - 30 * s / .5, s * .8, hands, expr) + f'<g transform="translate({x - 6 * s / .5} {y - 30 * s / .5 - 280 * s * .8}) scale({s * .8})">{helmet9(helmet_c)}</g>'
    b = V.bike(x, y - 56 * s, s * .9, bike_c)
    g = m + b
    return f'<g transform="translate({2 * x} 0) scale(-1 1)">{g}</g>' if flip else g

def yoyo(x, y, s=1):
    return f'<path d="M{x} {y - 80 * s} V{y}" stroke="{K}" stroke-width="3"/>' + part("bob", f'<circle cx="{x}" cy="{y}" r="{20 * s}" fill="#ef3b2c" {O4}/><circle cx="{x}" cy="{y}" r="{7 * s}" fill="#fff"/>')

def park(sky="#c8ecff", gy=430, sun_at=(520, 80)):
    g = f'<rect width="600" height="600" fill="{sky}"/>' + (sun(*sun_at, 38) if sun_at else "") + part("drift", cloud(140 if not sun_at or sun_at[0] > 300 else 420, 90, .5))
    return g + f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="#8bd46a" {O}/>'

def blanket(x, y, w=420):
    sq = "".join(f'<rect x="{x - w / 2 + k * 42}" y="{y - 30}" width="21" height="60" fill="#ef4b3c" opacity=".55"/>' for k in range(int(w // 42)))
    return f'<rect x="{x - w / 2}" y="{y - 30}" width="{w}" height="60" fill="#fff6f0" {O}/>{sq}'

def melon(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 A50 50 0 0 0 50 0 Z" fill="#3fae49" {O}/><path d="M-42 0 A42 42 0 0 0 42 0 Z" fill="#ff5f6f"/>'
            + "".join(f'<ellipse cx="{sx}" cy="{sy}" rx="3" ry="5" fill="{K}"/>' for sx, sy in ((-20, 12), (0, 22), (20, 12), (-8, 8), (12, 6))) + '</g>')

def seeds(pts):
    return part("drift", "".join(f'<ellipse cx="{x}" cy="{y}" rx="4" ry="6" fill="{K}"/>' for x, y in pts))

def comb(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-40" y="-10" width="80" height="16" rx="5" fill="#ff5fa2" {O4}/>' + "".join(f'<path d="M{cx} 6 v16" stroke="{K}" stroke-width="5"/>' for cx in range(-32, 40, 10)) + '</g>'

def street(sky="#d8f2ff", gy=420, sun_at=(90, 80)):
    houses = "".join(house(hx, gy, w, h, c, r) for hx, w, h, c, r in ((60, 110, 100, "#ffd27a", "#ef6f6c"), (190, 100, 90, "#b9e0a8", "#3f6fb5"), (350, 110, 100, "#c9a2e8", "#7c4dff"), (480, 100, 90, "#ffb86a", "#a0683a")))
    return (f'<rect width="600" height="600" fill="{sky}"/>' + (sun(*sun_at, 36) if sun_at else "") + houses
            + f'<path d="M-10 {gy} Q300 {gy - 16} 610 {gy} V610 H-10 Z" fill="#8bd46a" {O}/><path d="M-10 {gy + 70} Q300 {gy + 50} 610 {gy + 70} V{gy + 150} Q300 {gy + 130} -10 {gy + 150} Z" fill="#c9ced6" {O}/>')

def frontdoor(x, y, open_=True):
    return (f'<rect x="{x - 90}" y="{y - 330}" width="180" height="330" fill="#5a3a24" {O}/>' if open_ else "") + (
        f'<path d="M{x + 90} {y - 330} L{x + 150} {y - 300} V{y + 20} L{x + 90} {y}" fill="#ef6f6c" {O}/>' if open_ else
        f'<rect x="{x - 90}" y="{y - 330}" width="180" height="330" fill="#ef6f6c" {O}/><circle cx="{x + 60}" cy="{y - 160}" r="10" fill="#ffd23f" {O4}/>')

def qmark(x, y, s=1):
    return part("bob", f'<text x="{x}" y="{y}" text-anchor="middle" {FONT} font-size="{70 * s:.0f}" fill="#ef4b3c" stroke="{K}" stroke-width="2">?</text>')

def notes_cuke(pts):
    """Cuke's whistle: drifting music notes"""
    return notes([(x, y, .8) for x, y in pts], "#3f6fd0")

def call(x, y, text="CUKE!", s=1):
    return part("bob", f'<text x="{x}" y="{y}" text-anchor="middle" {FONT} font-size="{44 * s:.0f}" fill="#ffd23f" stroke="{K}" stroke-width="3">{text}</text>')

P = {}
# cover: Cuke pops a wheelie on his bike; Bonk, Uzzle and Snag watch
P["cover"] = svg("#c8ecff", park() + rider("cuke", 330, 560, .55, "#3fbf7f") + mon("uzzle", 110, 590, .42, OUT, "happy") + mon("bonk", 520, 590, .42, DOWN, "upset"))

# p3 "My cousin Cuke is coming to visit," says Uzzle; Cuke can yo-yo and do tricks on his bike
P["p3"] = svg("#d8f2ff", park("#d8f2ff") + mon("snag", 70, 600, .38, DOWN, "look") + mon("uzzle", 190, 590, .45, ((-150, -210), (60, -120)), "happy")
    + cuke(330, 590, .5, ((-80, -100), (110, -170)), "happy", held=yoyo(110, -60, 1)) + mon("lurk", 480, 590, .52, DOWN, "happy"))

# p4 "Cuke is very cool," says Uzzle.  "I don't think I like Cuke," says Bonk.  "You will when you get to know him."
P["p4"] = svg("#e8f6ff", park("#e8f6ff", 430, (90, 80)) + cuke(130, 590, .48, UP, "happy") + mon("uzzle", 280, 600, .42, ((-80, -100), (150, -210)), "happy")
    + mon("bonk", 460, 590, .55, ((-34, -150), (34, -150)), "mean"))

# p5 a picnic: Cuke spits watermelon seeds, whistles like a bird, races and wins every time
P["p5"] = svg("#d8f2ff", park("#d8f2ff") + tree(80, 430, .8) + blanket(300, 540, 460) + melon(200, 545, .8) + melon(400, 545, .7)
    + mon("lurk", 120, 600, .42, ((-34, -150), (34, -150)), "chew") + cuke(300, 590, .46, DOWN, "happy") + seeds([(340, 440), (370, 430), (400, 445)])
    + notes_cuke([(250, 300), (210, 270)]) + mon("snag", 480, 600, .4, OUT, "surprised"))

# p6 Uzzle, Lurk and Snag dress like Cuke: shoes like Cuke's, fur combed like Cuke's (sunglasses on their heads too)
P["p6"] = svg("#ffe9f0", park("#ffe9f0", 440, None) + copycat("lurk", 110, 590, .48, ((-80, -100), (60, -300)), "proud", held=comb(60, -300, .9, -20))
    + cuke(250, 590, .48, DOWN, "happy") + copycat("uzzle", 380, 600, .42, OUT, "happy") + copycat("snag", 500, 600, .4, DOWN, "happy"))

# p7 Bonk does not.  He does not want to play.  "Who needs Cuke?" he says
P["p7"] = svg("#e8f0ff", street("#e8f0ff", 420, None) + tree(130, 430, 1.0) + mon("bonk", 330, 600, .62, ((-34, -150), (34, -150)), "mean") + A.bird(500, 452, .3, "#7c4dff", "#e2d6ff", "#5a3ab8", "#ffb627"))

# p8 one morning Cuke goes for a bike ride; he rides and rides, far from Uzzle's house: "Where am I?"
P["p8"] = svg("#ffe9c8", street("#ffe9c8", 400, (520, 80)) + rider("cuke", 310, 540, .55, "#3fbf7f") + qmark(400, 330))

# p9 at home, everyone looks for Cuke: "I think Cuke is lost."  "Who can help us find him?"
P["p9"] = svg("#d8f2ff", park("#d8f2ff", 430, None) + house(400, 430, 180, 170, "#c9a2e8", "#7c4dff", "#ffd23f")
    + mon("uzzle", 120, 590, .45, ((-34, -150), (34, -150)), "upset") + mon("snag", 240, 600, .4, OUT, "surprised") + mon("lurk", 370, 590, .52, DOWN, "look"))

# p10 the monsters think: "Bonk knows all the streets ... He always knows the way."
mapthink = (f'<rect x="-70" y="-46" width="140" height="92" rx="8" fill="#f6e2b4" {O4}/><path d="M-60 0 H60 M-10 -40 V40 M30 -40 V40" stroke="#c9ced6" stroke-width="8"/>'
            f'<circle cx="30" cy="0" r="12" fill="#ff7a8a" {O4}/>')
P["p10"] = svg("#e8f6ff", park("#e8f6ff", 440, None) + think(300, 140, 240, 150, f'<g transform="translate(300 140)">{mapthink}</g>', (300, 350))
    + mon("snag", 150, 600, .42, ((-80, -100), (160, -230)), "happy") + mon("uzzle", 300, 600, .42, DOWN, "look") + mon("lurk", 450, 590, .5, ((-150, -230), (80, -100)), "happy"))

# p11 the monsters knock on Bonk's door: "Please help us find Cuke ... We really need you."
P["p11"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#ffd27a"/><rect y="470" width="600" height="130" fill="#c9ced6"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + frontdoor(130, 470) + mon("bonk", 130, 560, .5, ((-80, -100), (80, -300)), "look")
    + mon("uzzle", 300, 590, .42, ((-80, -100), (-150, -230)), "upset") + mon("snag", 410, 600, .38, OUT, "upset") + mon("lurk", 520, 590, .45, ((-150, -230), (80, -100)), "upset"))

# p12 "Well," says Bonk, "I will help you."  Helmet on, he hops on his bike; they ride all around: "CUKE!"
P["p12"] = svg("#d8f2ff", street("#d8f2ff", 400, None) + rider("snag", 110, 560, .4, "#7c4dff", "#ffd23f") + rider("uzzle", 260, 570, .4, "#ff8a1f", "#3fbf7f")
    + rider("bonk", 440, 550, .5, "#ef4b3c", "#2f9be1") + call(330, 120))

# p13 suddenly Bonk sees Cuke: "There he is!"  Cuke runs over to Bonk and gives him a monster hug
P["p13"] = svg("#c8ecff", park() + tree(520, 430, .8) + V.bike(90, 560, .4, "#3fbf7f")
    + mon("bonk", 240, 590, .58, ((40, -200), (140, -190)), "happy") + cuke(360, 590, .52, ((-130, -200), (-40, -190)), "happy"))

# p14 "Thank you, Bonk!  How can I thank you?"  "You could stay for another week.  I'm just getting to know you."
P["p14"] = svg("#ffe9c8", park("#ffe9c8", 440, (520, 80)) + mon("bonk", 210, 590, .6, ((-80, -100), (140, -200)), "happy")
    + cuke(380, 590, .55, ((-120, -200), (80, -100)), "happy"))

save("cool-as-a-cuke", P)

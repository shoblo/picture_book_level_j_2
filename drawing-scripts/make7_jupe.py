"""A Pet for Jupe — new pictures for Picture books 7th.
The same five monster friends as "Happy Birthday, Snag!" on the 6th site (our own b6lib monster bipeds,
borrowed from make6_snag.py): lilac Jupe, green Lurk, teal Uzzle, pink Bonk and orange Snag.  The friends
suggest pets in thought clouds (a dinosaur, an ant, a snake, an alien), Jupe draws pets, and at her birthday
party a box with air holes turns out to hold a fluffy white kitten with ginger patches.
Moving parts: eyes blink, tails wag, thought clouds and balloons bob, the kitten's tail wags."""
from b7lib import *

_s = borrow7("make6_snag.py", ["mon", "party", "partytable", "present_pile"])
mon, party, partytable, present_pile = _s["mon"], _s["party"], _s["partytable"], _s["present_pile"]

def kitten(x, y, s=1, flip=False, sleepy=False):
    """a fluffy white kitten with ginger patches, sitting, feet at x,y, about 130 tall at s=1"""
    f = -1 if flip else 1
    eyes = (f'<path d="M-24 -96 q8 8 16 0 M8 -96 q8 8 16 0" fill="none" stroke="{K}" stroke-width="4"/>' if sleepy else
            part("blink", f'<circle cx="-16" cy="-96" r="7" fill="{K}"/><circle cx="16" cy="-96" r="7" fill="{K}"/><circle cx="-14" cy="-99" r="2.5" fill="#fff"/><circle cx="18" cy="-99" r="2.5" fill="#fff"/>', "50% 50%"))
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">'
            + part("wag", f'<path d="M30 -20 Q80 -20 76 -70" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M30 -20 Q80 -20 76 -70" fill="none" stroke="#f6a04d" stroke-width="12" stroke-linecap="round"/>', "0% 100%")
            + f'<ellipse cx="0" cy="-34" rx="42" ry="36" fill="#fff" stroke="{K}" stroke-width="5"/><ellipse cx="-18" cy="-6" rx="14" ry="9" fill="#fff" stroke="{K}" stroke-width="4"/><ellipse cx="18" cy="-6" rx="14" ry="9" fill="#fff" stroke="{K}" stroke-width="4"/>'
            f'<path d="M-36 -126 L-30 -160 L-10 -134 Z M36 -126 L30 -160 L10 -134 Z" fill="#f6a04d" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="-96" rx="44" ry="38" fill="#fff" stroke="{K}" stroke-width="5"/><path d="M12 -132 Q40 -128 42 -100 Q30 -110 12 -112 Z" fill="#f6a04d"/>'
            + eyes + f'<path d="M-5 -84 h10 l-5 6 Z" fill="#ff8fa3"/><path d="M-10 -74 q5 5 10 0 q5 5 10 0" fill="none" stroke="{K}" stroke-width="3"/>'
            f'<path d="M-24 -80 h-26 M-24 -74 h-24 M24 -80 h26 M24 -74 h24" stroke="{K}" stroke-width="2.5"/></g>')

def dino(x, y, s=1):
    """a big friendly toy-like dinosaur for a thought cloud, feet at x,y"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 -40 Q-140 -30 -170 -70 Q-120 -50 -80 -80 Z" fill="#3fbf7f" {O4}/>'
            f'<ellipse cx="-20" cy="-70" rx="80" ry="54" fill="#3fbf7f" {O4}/><path d="M30 -100 Q50 -170 90 -170 Q130 -170 130 -140 Q130 -118 90 -118 L60 -80 Z" fill="#3fbf7f" {O4}/>'
            f'<circle cx="100" cy="-150" r="6" fill="{K}"/><rect x="-60" y="-30" width="26" height="30" fill="#3fbf7f" {O4}/><rect x="10" y="-30" width="26" height="30" fill="#3fbf7f" {O4}/>'
            + "".join(f'<path d="M{dx} {-118 + abs(dx) * .1} l12 -22 l12 22 Z" fill="#ffd23f" {O4}/>' for dx in (-70, -44, -18, 8)) + '</g>')

def alien(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 -110 L-30 -150 M14 -110 L30 -150" stroke="{K}" stroke-width="5"/><circle cx="-30" cy="-154" r="9" fill="#ffd23f" {O4}/><circle cx="30" cy="-154" r="9" fill="#ffd23f" {O4}/>'
            f'<rect x="-30" y="-50" width="60" height="50" rx="20" fill="#8ce05a" {O4}/><ellipse cx="0" cy="-80" rx="46" ry="38" fill="#8ce05a" {O4}/>'
            f'<ellipse cx="-16" cy="-84" rx="11" ry="15" fill="{K}"/><ellipse cx="16" cy="-84" rx="11" ry="15" fill="{K}"/><path d="M-10 -60 q10 8 20 0" fill="none" stroke="{K}" stroke-width="4"/></g>')

def nope(x, y, r=60):
    """a red 'no' circle with a slash"""
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#ef3b2c" stroke-width="10"/><path d="M{x - r * .7:.0f} {y + r * .7:.0f} L{x + r * .7:.0f} {y - r * .7:.0f}" stroke="#ef3b2c" stroke-width="10"/>'

def room(wall="#fff1d6"):
    return (f'<rect width="600" height="600" fill="{wall}"/>' + "".join(f'<path d="M0 {y} H600" stroke="#ffe0b0" stroke-width="16"/>' for y in range(60, 480, 70))
            + f'<rect y="480" width="600" height="120" fill="#a8d0e6"/><path d="M0 480 H600" stroke="{K}" stroke-width="6"/>')

def petbox(x, y, s=1, open_=False, c="#ff5fa2"):
    """the present box with air holes, bottom-centre x,y"""
    holes = "".join(f'<circle cx="{dx}" cy="{dy}" r="7" fill="{K}"/>' for dx, dy in ((-40, -60), (-10, -40), (24, -66), (44, -30), (-34, -24)))
    top = (f'<path d="M-76 -110 L-100 -170 L60 -190 L74 -116 Z" fill="{c}" {O}/>' if open_ else f'<rect x="-82" y="-130" width="164" height="30" rx="6" fill="{c}" {O}/><path d="M0 -130 Q-50 -180 -40 -134 Z M0 -130 Q50 -180 40 -134 Z" fill="#ffd23f" {O4}/>')
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-74" y="-104" width="148" height="104" rx="6" fill="{c}" {O}/><rect x="-12" y="-104" width="24" height="104" fill="#ffd23f" {O4}/>{holes}{top}</g>'

def petfood(s=1):
    """a bag of pet food (held, body coordinates)"""
    return (f'<g transform="translate(150 -300) scale({s})"><path d="M-40 -60 H40 L50 60 H-50 Z" fill="#ffd23f" {O4}/><path d="M-40 -60 l10 -12 h60 l10 12" fill="#ffd23f" {O4}/>'
            f'<ellipse cx="0" cy="10" rx="26" ry="22" fill="#fff" {O4}/><path d="M-12 4 q6 -12 12 0 q6 -12 12 0" fill="#c98a4b"/></g>')

def collar(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse rx="44" ry="30" fill="none" stroke="{K}" stroke-width="16"/><ellipse rx="44" ry="30" fill="none" stroke="#2f9be1" stroke-width="9"/><circle cx="0" cy="34" r="12" fill="#ffd23f" {O4}/></g>'

def toymouse(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 Q-70 10 -80 -10" fill="none" stroke="{K}" stroke-width="4"/><path d="M-44 4 Q-30 -40 20 -30 Q40 -24 44 0 Z" fill="#b9c3cf" {O4}/>'
            f'<circle cx="0" cy="-36" r="12" fill="#ff8fa3" {O4}/><circle cx="34" cy="-12" r="4" fill="{K}"/></g>')

def bowl(x, y, c="#2f9be1", fill="#7cc7ff"):
    return f'<path d="M{x - 50} {y - 34} H{x + 50} L{x + 38} {y} H{x - 38} Z" fill="{c}" {O4}/><ellipse cx="{x}" cy="{y - 34}" rx="50" ry="10" fill="{fill}" {O4}/>'

def picture_sheet(x, y, rot, inner, c="#fff"):
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-70" y="-60" width="140" height="120" fill="{c}" {O4}/><circle cx="0" cy="-64" r="7" fill="#ef4b3c" {O4}/>{inner}</g>'

P = {}
# cover: Jupe cuddles her new kitten; balloons and hearts bob around them
P["cover"] = svg("#fff1d6", party() + balloons([(90, 150, "#ef4b3c"), (510, 130, "#2f9be1")], None)
    + mon("jupe", 300, 590, .95, ((-40, -190), (40, -190)), "proud", held=kitten(0, -150, .9, sleepy=True)) + heart(120, 330, .6) + heart(480, 300, .5))

# p3 Lurk suggests a dinosaur (a huge one in his thought cloud); Jupe holds her hands far apart: too big
P["p3"] = svg("#e8f6ff", room("#e8f6ff") + thought(210, 140, 270, 180, dino(205, 225, .7), (230, 300))
    + mon("lurk", 190, 600, .8, ((-60, -110), (110, -230)), "happy") + mon("jupe", 450, 600, .78, ((-160, -260), (160, -260)), "look", flip=True)
    + text(482, 90, "Too big!", 36, "#ef4b3c"))

# p4 Uzzle suggests an ant, Bonk a snake; Jupe shakes her head between them
P["p4"] = svg("#fff4e0", room("#fff4e0") + thought(120, 120, 180, 130, ant(120, 140, 1.6), (130, 280)) + thought(480, 120, 190, 130, snake(480, 150, .45), (470, 280))
    + mon("uzzle", 110, 600, .55, ((-80, -100), (110, -230)), "happy") + mon("jupe", 300, 600, .7, ((-80, -100), (80, -100)), "upset", tilt=-8)
    + mon("bonk", 490, 600, .62, ((-110, -230), (80, -100)), "happy", flip=True))

# p5 Snag suggests an alien; Jupe crosses her arms: aliens are not pets
P["p5"] = svg("#efe7ff", room("#efe7ff") + thought(170, 140, 220, 170, alien(170, 220, .8) + nope(170, 150, 74), (210, 300))
    + mon("snag", 170, 600, .7, ((-80, -100), (120, -240)), "happy") + mon("jupe", 440, 600, .8, ((40, -170), (-40, -170)), "look", flip=True))

# p6 Jupe draws pets at her table; her pictures of a dog, a fish and a cat are pinned up
board = (f'<rect x="40" y="40" width="520" height="220" rx="10" fill="#c98a4b" {O}/><rect x="56" y="56" width="488" height="188" fill="#e9c27a"/>'
         + picture_sheet(150, 150, -6, f'<ellipse cx="0" cy="10" rx="36" ry="24" fill="#ff8a1f" {O4}/><path d="M34 10 L56 -6 V26 Z" fill="#ff8a1f" {O4}/><circle cx="-18" cy="4" r="4" fill="{K}"/>')
         + picture_sheet(300, 140, 4, kitten(0, 52, .6), "#fff8e0")
         + picture_sheet(450, 150, -3, f'<ellipse cx="0" cy="16" rx="40" ry="26" fill="#c98a4b" {O4}/><circle cx="-30" cy="-12" r="20" fill="#c98a4b" {O4}/><ellipse cx="-44" cy="-14" rx="8" ry="16" fill="#8a5626"/><circle cx="-34" cy="-16" r="3" fill="{K}"/>'))
P["p6"] = svg("#fff1d6", room() + board + f'<rect x="250" y="420" width="330" height="26" rx="6" fill="#ffd23f" {O}/><rect x="270" y="446" width="20" height="120" fill="#a8692f" {O4}/><rect x="540" y="446" width="20" height="120" fill="#a8692f" {O4}/>'
    + picture_sheet(420, 400, 80, f'<circle cx="0" cy="0" r="30" fill="#ff8fa3" {O4}/>') + f'<rect x="330" y="395" width="60" height="18" rx="4" fill="#3fbf7f" {O4}/><rect x="470" y="400" width="50" height="16" rx="4" fill="#2f9be1" {O4}/>'
    + mon("jupe", 170, 600, .82, ((-80, -100), (160, -200)), "happy", held=f'<rect x="150" y="-250" width="14" height="70" rx="4" fill="#ef4b3c" {O4} transform="rotate(30 157 -215)"/>')
    + thought(470, 260, 140, 90, kitten(470, 300, .45), (420, 340)))

# p7 birthday: Jupe holds up pet food from Lurk and a blue collar from Snag
P["p7"] = svg("#fff1d6", party() + balloons([(70, 140, "#3fbf7f"), (530, 130, "#ff5fa2")], None) + partytable(490, 600, 200) + cake(490, 470, .45)
    + mon("jupe", 250, 600, .85, ((-150, -300), (150, -300)), "proud", held=petfood(.9) + collar(-150, -320, 1))
    + mon("lurk", 80, 600, .5, ((-80, -100), (80, -100)), "happy") + mon("snag", 560, 600, .45, ((-80, -100), (80, -100)), "happy", flip=True))

# p8 a toy mouse from Uzzle; Bonk carries in the last present, a box with air holes
P["p8"] = svg("#fff1d6", party("#e8f6ff") + mon("jupe", 160, 600, .75, ((-150, -290), (80, -110)), "happy", held=toymouse(-150, -300, 1))
    + mon("uzzle", 50, 600, .45, ((-80, -100), (80, -100)), "happy") + mon("bonk", 440, 600, .78, ((-60, -170), (60, -170)), "proud", held=petbox(0, -110, .75))
    + bubble(390, 90, "Guess what it is!", 28, "right"))

# p9 not a dinosaur, not an ant, not a snake, not an alien: the friends shake their heads around the box
P["p9"] = svg("#fff1d6", party() + petbox(300, 560, .9)
    + mon("lurk", 70, 600, .5, ((-80, -100), (80, -100)), "happy", tilt=-10) + mon("uzzle", 180, 600, .45, ((-80, -100), (80, -100)), "happy", tilt=10)
    + mon("bonk", 420, 600, .5, ((-80, -100), (80, -100)), "happy", tilt=-10) + mon("snag", 530, 600, .45, ((-80, -100), (80, -100)), "happy", tilt=10)
    + "".join(f'<g transform="translate({x} 130)"><circle r="42" fill="#fff" {O4}/>{inner}{nope(0, 0, 32)}</g>' for x, inner in
              ((90, dino(-6, 18, .2)), (230, ant(0, 8, .35)), (370, snake(0, 6, .18)), (510, alien(0, 24, .3))))
    )

# p10 Jupe puts her ear to the box; a little sound comes out
P["p10"] = svg("#f3ecff", party("#f3ecff") + petbox(380, 560, 1.1) + mon("jupe", 190, 600, .85, ((120, -160), (160, -220)), "surprised", tilt=14)
    + part("bob", text(500, 280, "mew", 44, "#7c4dff")) + notes([(470, 330, .8), (540, 360, .6)]))

# p11 she reaches into the open box: something soft and fluffy
P["p11"] = svg("#e8f6ff", party("#e8f6ff") + petbox(360, 560, 1.15, True) + f'<path d="M430 420 Q480 380 470 330" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M430 420 Q480 380 470 330" fill="none" stroke="#f6a04d" stroke-width="12" stroke-linecap="round"/>'
    + mon("jupe", 170, 600, .85, ((180, -200), (120, -150)), "happy") + text(520, 200, "So fluffy!", 36, "#ff5fa2"))

# p12 a kitten! Jupe hugs it beside the open box and the cake
P["p12"] = svg("#fff1d6", party() + partytable(470, 600, 220) + cake(470, 470, .5) + petbox(110, 590, .7, True)
    + mon("jupe", 290, 600, .9, ((-40, -190), (40, -190)), "proud", held=kitten(0, -150, .9)) + heart(170, 200, .6) + heart(420, 180, .5))

# p13 the friends look after him: Lurk with food and water, Snag fixing the collar, Uzzle with the toy mouse
P["p13"] = svg("#e8f6ff", room("#e8f6ff") + bowl(250, 570, "#2f9be1", "#7cc7ff") + bowl(360, 575, "#ef4b3c", "#c98a4b")
    + kitten(300, 520, .9) + f'<path d="M266 470 Q300 486 334 470" fill="none" stroke="#2f9be1" stroke-width="10"/><circle cx="300" cy="484" r="7" fill="#ffd23f" {O4}/>'
    + mon("lurk", 100, 600, .62, ((60, -100), (120, -110)), "happy") + mon("snag", 480, 600, .55, ((-80, -100), (220, -230)), "happy", flip=True)
    + mon("uzzle", 560, 470, .35, ((-80, -100), (80, -100)), "happy", flip=True) + toymouse(420, 590, .6))

# p14 Bonk asks if she likes her new pet; Jupe smiles and hugs it, hearts all round
P["p14"] = svg("#ffe9f2", party("#ffe9f2") + mon("bonk", 150, 600, .78, ((-140, -260), (110, -120)), "happy")
    + mon("jupe", 430, 600, .85, ((-40, -190), (40, -190)), "proud", held=kitten(0, -150, .9), flip=True) + heart(300, 170, .7) + heart(520, 150, .5) + heart(260, 260, .4))

save("a-pet-for-jupe", P)

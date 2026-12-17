"""Club Monster — new pictures for Picture books 9th.
The monsters of the earlier sites (mon() from make6_snag.py: pink Bonk, teal Uzzle, green Lurk, orange Snag)
try one club after another.  New here: a garden plot with flattened flowers and sneeze puffs, an airport and a
rocking boat, a mountain trail with walking sticks, the club sign, a mirror and a bed to hide under, a
cardboard-box clubhouse (whole, then ripping), sweat drops, and the ice cream truck (make7_trucking.truck with a
pink box body) with a snow cone, a freeze pop, an ice-cream cone and a slush.  Thought clouds point at the
thinker's head.  Moving parts: eyes blink, tails wag, butterflies flap, music notes and sneeze puffs drift,
sweat drops drip, the truck's wheels spin.  The sun never moves."""
from b9lib import *

mon = borrow9("make6_snag.py", ["mon", "MON"])["mon"]
T7 = borrow9("make7_trucking.py", ["truck", "boxbody", "cab", "wheel"])
truck, boxbody = T7["truck"], T7["boxbody"]

DOWN, OUT, UP = ((-80, -100), (80, -100)), ((-150, -210), (150, -210)), ((-100, -360), (100, -360))

def yard(sky="#bfe9ff", gy=430, sun_at=(90, 80)):
    g = f'<rect width="600" height="600" fill="{sky}"/>' + (sun(*sun_at, 40) if sun_at else "")
    g += part("drift", cloud(420 if not sun_at or sun_at[0] < 300 else 140, 90, .55))
    return g + f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="#8bd46a" {O}/>'

def sweat(pts):
    return part("drift", "".join(f'<path d="M{x} {y} q-8 14 0 20 q8 -6 0 -20 Z" fill="#7cc7ff" stroke="{K}" stroke-width="3"/>' for x, y in pts))

def flower(x, y, s=1, c="#ff5fa2", flat=False):
    if flat:
        return f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 H40" stroke="#3f8f3a" stroke-width="7"/><ellipse cx="44" cy="-2" rx="22" ry="8" fill="{c}" {O4}/></g>'
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-80" stroke="#3f8f3a" stroke-width="7"/>'
            + part("tilt", "".join(f'<circle cx="{18 * dx}" cy="{-90 + 18 * dy}" r="14" fill="{c}" {O4}/>' for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1))) + f'<circle cx="0" cy="-90" r="10" fill="#ffd23f" {O4}/>', "50% 100%") + '</g>')

def puffs(x, y, s=1, left=False):
    """sneeze puffs blowing to the right of x (or to the left)"""
    return part("drift", f'<g transform="translate({x} {y}) scale({-s if left else s} {s})">' + blob([(0, 0, 22), (30, -16, 26), (60, 4, 20)], "#ffffff", w=4) + f'<path d="M80 -10 l20 -6 M82 6 l20 4" stroke="{K}" stroke-width="4"/></g>')

def suitcase(x, y, s=1, c="#ff8a1f"):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-50" y="-80" width="100" height="80" rx="10" fill="{c}" {O}/><path d="M-20 -80 v-16 h40 v16" fill="none" stroke="{K}" stroke-width="7"/><path d="M-50 -40 H50" stroke="#fff" stroke-width="6"/></g>'

def plane(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-120 0 Q-120 -26 -80 -26 H100 Q140 -20 140 0 Q140 20 100 20 H-80 Q-120 20 -120 0 Z" fill="#ffffff" {O}/>'
            f'<path d="M-10 0 L-60 70 H-30 L40 0 Z M-100 -20 L-130 -70 H-100 L-70 -20 Z" fill="#2f9be1" {O4}/>' + "".join(f'<circle cx="{wx}" cy="-6" r="7" fill="#7cc7ff" {O4}/>' for wx in (-40, -10, 20, 50, 80)) + '</g>')

def rowboat(x, y, s=1, inner=""):
    return part("tilt", f'<g transform="translate({x} {y}) scale({s})">{inner}<path d="M-170 -60 H170 Q150 30 0 30 Q-150 30 -170 -60 Z" fill="#c98a4b" {O}/><path d="M-160 -40 Q0 -20 160 -40" fill="none" stroke="#8a5626" stroke-width="7"/></g>', "50% 100%")

def stick(hand):
    """a walking stick held in a hand (body coordinates), resting on the ground"""
    hx, hy = hand
    return f'<path d="M{hx} {hy - 40} L{hx + 10} 0" stroke="{K}" stroke-width="16" stroke-linecap="round"/><path d="M{hx} {hy - 40} L{hx + 10} 0" stroke="#c98a4b" stroke-width="8" stroke-linecap="round"/>'

def mountains(gy=430):
    return (f'<path d="M-40 {gy} L150 150 L340 {gy} Z" fill="#9aa8c9" {O}/><path d="M250 {gy} L460 120 L660 {gy} Z" fill="#8a9ac0" {O}/>'
            f'<path d="M108 210 L150 150 L192 210 L170 200 L150 214 L130 200 Z M418 180 L460 120 L502 180 L480 170 L460 184 L440 170 Z" fill="#ffffff" {O4}/>'
            + "".join(pine(px, gy, .45) for px in (40, 540, 300)))

def clubsign(x, y, s=1, text=("THE VERY SCARY", "MONSTERS CLUB")):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-14" y="0" width="28" height="160" fill="#a0683a" {O}/><rect x="-170" y="-110" width="340" height="120" rx="12" fill="#3d2a5a" {O}/>'
            f'<text x="0" y="-62" text-anchor="middle" {FONT} font-size="30" fill="#ffd23f">{text[0]}</text><text x="0" y="-20" text-anchor="middle" {FONT} font-size="30" fill="#ffd23f">{text[1]}</text></g>')

def mirror(x, y, w=230, h=330, inner=""):
    return (f'<rect x="{x - w / 2 - 14}" y="{y - h - 14}" width="{w + 28}" height="{h + 28}" rx="30" fill="#c98a4b" {O}/><rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" rx="20" fill="#dff3ff" {O}/>'
            f'<clipPath id="mr"><rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" rx="20"/></clipPath><g clip-path="url(#mr)">{inner}</g>'
            f'<path d="M{x - w / 2 + 30} {y - h + 50} l50 -30 M{x - w / 2 + 30} {y - h + 90} l80 -50" stroke="#fff" stroke-width="10" stroke-linecap="round"/>')

def bigbox(x, y, w=300, h=260, ripped=False):
    if ripped:
        return (f'<path d="M{x - w / 2} {y} L{x - w / 2 - 40} {y - h * .6} L{x - w / 2 + 40} {y - h * .7} L{x - 20} {y - h * .5} L{x - 40} {y} Z" fill="#c98a4b" {O}/>'
                f'<path d="M{x + 10} {y} L{x + 30} {y - h * .55} L{x + w / 2 + 10} {y - h * .7} L{x + w / 2 + 50} {y - h * .3} L{x + w / 2} {y} Z" fill="#b8773a" {O}/>'
                f'<path d="M{x - w / 2 + 20} {y - h * .4} l30 10 M{x + w / 2 - 40} {y - h * .4} l-24 14" stroke="#8a5626" stroke-width="5"/>')
    return (f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="#c98a4b" {O}/><path d="M{x - w / 2} {y - h} L{x - w / 2 - 50} {y - h - 60} M{x + w / 2} {y - h} L{x + w / 2 + 50} {y - h - 60}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M{x - w / 2} {y - h} L{x - w / 2 - 50} {y - h - 60} L{x - 10} {y - h - 40} L{x} {y - h} Z M{x + w / 2} {y - h} L{x + w / 2 + 50} {y - h - 60} L{x + 10} {y - h - 40} L{x} {y - h} Z" fill="#d9a066" {O}/>'
            f'<rect x="{x - 40}" y="{y - 140}" width="80" height="140" rx="6" fill="#5a3a24" {O4}/><rect x="{x - w / 2 + 30}" y="{y - h + 40}" width="60" height="50" fill="#5a3a24" {O4}/>')

def bed(x, y, w=380):
    return (f'<rect x="{x - w / 2}" y="{y - 160}" width="{w}" height="60" rx="16" fill="#7c4dff" {O}/><rect x="{x - w / 2 - 20}" y="{y - 260}" width="40" height="260" rx="10" fill="#a0683a" {O}/>'
            f'<rect x="{x + w / 2 - 20}" y="{y - 200}" width="40" height="200" rx="10" fill="#a0683a" {O}/><rect x="{x - w / 2}" y="{y - 110}" width="{w}" height="30" fill="#a0683a" {O}/>')

def snowcone(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-24 0 L0 50 L24 0 Z" fill="#fff6d8" {O4}/><circle cx="0" cy="-10" r="28" fill="#4fb8ff" {O4}/><circle cx="-8" cy="-18" r="7" fill="#ff5fa2"/></g>'

def freezepop(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-14" y="-70" width="28" height="80" rx="6" fill="#c77ee0" {O4}/><path d="M-8 -50 h16 M-8 -30 h16" stroke="#fff" stroke-width="4" opacity=".6"/></g>'

def icecone(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-24 0 L0 60 L24 0 Z" fill="#e8b468" {O4}/><circle cx="0" cy="-14" r="24" fill="#ffd0e0" {O4}/><circle cx="0" cy="-44" r="20" fill="#fff6d8" {O4}/><circle cx="4" cy="-66" r="8" fill="#ef3b2c" {O4}/></g>'

def slush(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-26 -60 H26 L18 20 H-18 Z" fill="#ff8a1f" {O4}/><path d="M-26 -60 Q0 -84 26 -60 Z" fill="#ffb86a" {O4}/><path d="M6 -70 L20 -110" stroke="#ef3b2c" stroke-width="7"/></g>'

def notes_(pts, c="#7c4dff"):
    return notes([(x, y, 1) for x, y in pts], c)

def icetruck(x, y, s=1, flip=False):
    back = boxbody("#ff8fc0", 200, "ICE CREAM") + icecone(-140, -170, .8)
    return truck(x, y, s, "#ffd23f", back=back, flip=flip, puff=False)

P = {}
# cover: the four monsters in front of their cardboard-box clubhouse
P["cover"] = svg("#bfe9ff", yard() + bigbox(300, 470, 300, 230) + mon("bonk", 110, 580, .5, OUT, "proud") + mon("uzzle", 230, 590, .45, DOWN, "happy")
    + mon("snag", 380, 590, .45, OUT, "happy") + mon("lurk", 500, 580, .52, DOWN, "happy"))

# p3 it is summer; school is out; the sun is hot (butterflies, a bird in its nest; Snag melts in the heat)
nest = f'<path d="M420 220 Q520 200 600 230" fill="none" stroke="#8a5626" stroke-width="16"/><path d="M450 214 Q480 250 520 214 Z" fill="#c98a4b" {O4}/>' + A.bird(484, 196, .3, "#ef4b3c", "#ffd8c8", "#c0392b", "#ffb627")
P["p3"] = svg("#c8ecff", yard("#c8ecff", 430, (110, 100)) + nest + monarch(300, 140, .45, 15) + monarch(220, 260, .35, -20)
    + mon("snag", 300, 580, .62, DOWN, "sleepy", tilt=-6) + sweat([(250, 360), (360, 350)]))

# p4 "What should we do?" asks Lurk; Bonk has an idea: all the cool monsters have a club
P["p4"] = svg("#d8f2ff", yard("#d8f2ff") + tree(520, 430, .9) + mon("lurk", 130, 580, .58, OUT, "look")
    + think(390, 140, 230, 150, clubsign(390, 150, .45, ("COOL", "CLUB")), (330, 300)) + mon("bonk", 330, 590, .55, UP, "proud")
    + mon("uzzle", 500, 590, .42, DOWN, "happy"))

# p5 garden club: Lurk steps on the flowers; Snag sneezes and sneezes: "Gardens make me sneeze."
plot = f'<ellipse cx="300" cy="520" rx="260" ry="50" fill="#9a6a3a" {O}/>'
P["p5"] = svg("#e8f8ff", yard("#e8f8ff") + plot + "".join(flower(fx, 520, .8, c) for fx, c in ((90, "#ff5fa2"), (180, "#ffd23f"), (480, "#c77ee0")))
    + mon("lurk", 270, 560, .55, DOWN, "surprised") + flower(230, 575, .9, "#ff8a1f", flat=True) + mon("snag", 470, 590, .48, ((-34, -150), (34, -150)), "upset") + puffs(425, 430, .8, left=True))

# p6 travel club: Uzzle gets lost in the airport; Bonk is seasick on the boat
sea = f'<rect y="400" width="600" height="200" fill="#4fa6d8"/><path d="M0 400 H600" stroke="{K}" stroke-width="5"/>' + part("bob", "".join(f'<path d="M{x} {y} q20 -12 40 0 t40 0" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>' for x, y in ((40, 480), (300, 560), (480, 450))))
dock = f'<rect x="-10" y="370" width="200" height="40" fill="#a0683a" {O}/>'
P["p6"] = svg("#c8ecff", f'<rect width="600" height="600" fill="#c8ecff"/>' + part("drift", plane(420, 120, .8)) + sea + dock
    + mon("uzzle", 90, 380, .4, ((-150, -230), (60, -120)), "surprised") + suitcase(150, 380, .6)
    + rowboat(380, 520, .9, mon("bonk", 0, -40, .45, ((-34, -150), (150, -230)), "upset", tilt=8)))

# p7 hiking club: "Hiking is hard," says Snag.  "Are we there yet?" Uzzle asks
P["p7"] = svg("#d8f0ff", f'<rect width="600" height="600" fill="#d8f0ff"/>' + mountains() + f'<path d="M-10 430 Q300 400 610 430 V610 H-10 Z" fill="#a8d86a" {O}/>'
    + mon("lurk", 90, 560, .45, ((-80, -100), (90, -120)), "happy", held=stick((90, -120))) + mon("uzzle", 220, 590, .42, ((-80, -100), (90, -120)), "upset", held=stick((90, -120)))
    + mon("snag", 350, 600, .42, ((-80, -100), (90, -120)), "sleepy", held=stick((90, -120))) + mon("bonk", 490, 560, .48, ((-80, -100), (90, -120)), "proud", held=stick((90, -120))))

# p8 "Let's make our own club ... The Very Scary Monsters Club," says Bonk
P["p8"] = svg("#e8e0f8", yard("#e8e0f8", 440, None) + clubsign(300, 280, .9) + mon("bonk", 140, 590, .58, UP, "mean") + mon("lurk", 470, 590, .58, DOWN, "look"))

# p9 they practise scary faces in the mirror, then hide under the bed: "That was too scary!"
P["p9"] = svg("#ffe9d6", room("#ffe9d6", "#c9a77a", 470) + mirror(150, 430, 220, 320, mon("bonk", 110, 520, .5, OUT, "mean"))
    + mon("snag", 160, 600, .4, OUT, "mean") + bed(420, 560, 330)
    + f'<clipPath id="ub"><rect x="260" y="482" width="320" height="76"/></clipPath><g clip-path="url(#ub)">{mon("uzzle", 360, 650, .4, DOWN, "scared")}{mon("lurk", 480, 660, .42, DOWN, "scared")}</g>')

# p10 a secret password: "What about fluffy?"  "Or chicken?"  "Those are not scary passwords," says Bonk
fluffy = blob([(-30, 0, 30), (10, -14, 34), (44, 6, 26)], "#ffffff", w=4)
chick = f'<circle cx="0" cy="0" r="30" fill="#ffe14a" {O4}/><path d="M26 -2 l18 6 l-18 6 Z" fill="#ff8a1f" {O4}/><circle cx="10" cy="-8" r="4" fill="{K}"/>'
P["p10"] = svg("#d8f2ff", yard("#d8f2ff", 440, None)
    + think(150, 130, 210, 140, f'<g transform="translate(150 130)">{fluffy}</g>', (150, 330)) + think(440, 130, 210, 140, f'<g transform="translate(440 130)">{chick}</g>', (440, 340))
    + mon("lurk", 150, 590, .5, DOWN, "happy") + mon("snag", 440, 590, .45, DOWN, "happy") + mon("bonk", 300, 600, .45, ((-150, -230), (150, -230)), "upset"))

# p11 the monsters look for a clubhouse; Snag has a big box: "We can fit if we squeeze together"
P["p11"] = svg("#bfe9ff", yard() + bigbox(420, 480, 280, 250) + mon("snag", 150, 590, .5, ((-80, -100), (160, -230)), "proud") + mon("uzzle", 260, 600, .4, DOWN, "look"))

# p12 they squeeze into the box: squished! squashed!  The box rips and the monsters fall on the ground
P["p12"] = svg("#d8f2ff", yard("#d8f2ff") + bigbox(300, 500, 320, 220, ripped=True)
    + mon("bonk", 140, 590, .45, OUT, "surprised", tilt=-24) + mon("uzzle", 320, 470, .4, UP, "surprised", tilt=30) + mon("lurk", 470, 600, .5, OUT, "upset", tilt=18)
    + mon("snag", 250, 600, .38, UP, "surprised", tilt=-12))

# p13 "We do not have a clubhouse ... a secret password ... a name for our club"
P["p13"] = svg("#e8f0ff", yard("#e8f0ff", 440) + bigbox(510, 470, 160, 100, ripped=True) + mon("bonk", 90, 590, .48, DOWN, "upset") + mon("snag", 220, 600, .42, DOWN, "upset")
    + mon("uzzle", 340, 600, .42, DOWN, "upset") + mon("lurk", 470, 600, .5, DOWN, "sleepy"))

# p14 they sit in the hot sun, sweat dripping ... just then: music!  The ice cream truck is coming!
P["p14"] = svg("#fff0c8", yard("#fff0c8", 440, (300, 80)) + mon("lurk", 90, 590, .48, DOWN, "sleepy", tilt=-8) + mon("bonk", 210, 600, .42, UP, "surprised")
    + sweat([(60, 380), (130, 400), (220, 420)]) + icetruck(430, 540, .5, flip=True) + notes_([(400, 230), (470, 190), (540, 240)]))

# p15 Lurk buys a snow cone, Uzzle a freeze pop, Bonk an ice-cream cone, Snag a slush
P["p15"] = svg("#d8f2ff", yard("#d8f2ff", 440, None) + icetruck(470, 470, .45, flip=True)
    + mon("lurk", 70, 590, .45, ((-80, -100), (90, -170)), "happy", held=snowcone(90, -200, 1.1)) + mon("uzzle", 170, 600, .38, ((-80, -100), (90, -170)), "happy", held=freezepop(90, -180, 1.1))
    + mon("bonk", 270, 600, .42, ((-80, -100), (90, -170)), "happy", held=icecone(90, -190, 1.1)) + mon("snag", 370, 600, .38, ((-80, -100), (90, -170)), "happy", held=slush(90, -190, 1.1)))

# p16 "A club is not the only thing that can make us cool ... ice cream works even better!"  They all agree
P["p16"] = svg("#ffe9f0", yard("#ffe9f0", 440, (520, 80))
    + mon("bonk", 100, 590, .5, ((-80, -100), (90, -170)), "chew", held=icecone(90, -190, 1.1)) + mon("lurk", 240, 600, .5, ((-80, -100), (90, -170)), "happy", held=snowcone(90, -200, 1.1))
    + mon("uzzle", 370, 600, .42, ((-80, -100), (90, -170)), "chew", held=freezepop(90, -180, 1.1)) + mon("snag", 490, 600, .42, ((-80, -100), (90, -170)), "happy", held=slush(90, -190, 1.1)))

save("club-monster", P)

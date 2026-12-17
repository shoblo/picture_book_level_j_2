"""My Uncle Is a Firefighter — new pictures for Picture books 11th part 2 (our own drawings; the book has photographs).
Tillie and Uncle Jason are new roster people with our own looks (not the people in the photos); the captain and
the other firefighters are roster people in firefighter caps.
New: a fire-station kitchen with a shift chart (one day on, two days off), a station bedroom with a TV, a day room,
a garage with two trucks, ear-protector headphones, a hydrant-hose-truck-hose diagram, an open truck locker with a
snake bucket, a snake hook, a first-aid kit, bees, a hiking sign, a cat and a dog carried to safety, a cooking pot.
Gentle on purpose: the house in the call only has grey smoke; the snake is caught with a hook, nobody is bitten.
Borrowed, unchanged: firetruck from make_city.py, tanker and smoke from make7_firefighters.py, coilsnake from
make10_hibernation.py, tv from make6_fathersday.py (through borrow11file).
From the shared library: person, bust, cut_below, room, sofa, bed, firehelmet, bush, cloud, sun.
Moving parts: eyes blink, mouths talk, truck wheels spin, smoke, steam and clouds drift, bees bob, the dog's tail wags.  The sun never moves."""
from b11lib import *

firetruck = borrow11file("make_city.py", ["firetruck"])["firetruck"]
_F = borrow11file("make7_firefighters.py", ["tanker", "smoke"])
tanker, smoke = _F["tanker"], _F["smoke"]
coilsnake = borrow11file("make10_hibernation.py", ["coilsnake"])["coilsnake"]
tv = borrow11file("make6_fathersday.py", ["tv"])["tv"]

NAVY = dict(shirt="#24407a", pants="#24407a", shoes="#2b2b2b")
ROSTER.update({
    "tillie": (KD.P(style="braids", hair="#a0683a", bow="#3fbf7f", shirt="#ffd23f"), SKINS["light"], dict(shirt="#ffd23f", pants="#3fbf7f", shoes="#ff5fa2")),
    "jason": (KD.P(style="short", hair="#5a3a24", shirt="#24407a"), SKINS["light"], NAVY),
    "captain": (KD.P(style="short", hair="#c9c9c9", shirt="#24407a", moustache=True), SKINS["tan"], NAVY),
    "ffkim": (KD.P(style="bun", hair="#1f1a17", shirt="#24407a"), SKINS["brown"], NAVY),
})


def cap(c="#24407a"):
    """a firefighter's ball cap with a small badge (head coordinates, radius 98)"""
    return (f'<path d="M-96 -40 Q-100 -128 0 -132 Q100 -128 96 -40 Z" fill="{c}" {O}/><path d="M40 -50 Q130 -56 160 -30 Q100 -20 40 -34 Z" fill="{c}" {O}/>'
            f'<circle cx="0" cy="-90" r="16" fill="#ef3b2c" {O4}/>')


def tillie(x, y, s=.42, expr="happy", **k):
    return person("tillie", x, y, s, expr, **k)


def jason(x, y, s=.6, expr="happy", **k):
    return person("jason", x, y, s, expr, hat=cap(), **k)


def headphones():
    return (f'<path d="M-104 -10 Q-110 -150 0 -150 Q110 -150 104 -10" fill="none" stroke="{K}" stroke-width="18"/>'
            f'<rect x="-128" y="-40" width="44" height="80" rx="16" fill="#ffd23f" {O}/><rect x="84" y="-40" width="44" height="80" rx="16" fill="#ffd23f" {O}/>')


def bigcoat():
    """firefighter gear much too big for Tillie (body coordinates): a long tan coat with yellow stripes and an air tank"""
    return (f'<rect x="-150" y="-430" width="60" height="190" rx="26" fill="#c9ced6" {O}/>'
            f'<path d="M-140 -40 Q-150 -380 0 -400 Q150 -380 140 -40 Z" fill="#d9b26a" {O}/>'
            f'<path d="M-140 -120 H140 M-146 -200 H146" stroke="#fff36b" stroke-width="18"/><path d="M0 -390 V-50" stroke="{K}" stroke-width="5"/>')


def shiftchart(x, y):
    """three day squares: one day on (a red helmet), two days off (a house)"""
    cells = []
    for k in range(3):
        cx = x + k * 80
        inner = (f'<g transform="translate({cx + 35} {y + 50}) scale(.28)">{firehelmet()}</g>' if k == 0 else
                 f'<path d="M{cx + 15} {y + 55} L{cx + 35} {y + 35} L{cx + 55} {y + 55} V{y + 70} H{cx + 15} Z" fill="#ffd27a" {O4}/>')
        cells.append(f'<rect x="{cx}" y="{y}" width="70" height="80" fill="#fff" {O4}/>{inner}')
    return f'<rect x="{x - 10}" y="{y - 10}" width="250" height="100" rx="8" fill="#ffd23f" {O4}/>' + "".join(cells)


def kitchen():
    return (room("#e9f6ff", "#c9d1d9", 470) + f'<rect x="0" y="330" width="320" height="140" fill="#c98a4b" {O}/><rect x="-10" y="316" width="340" height="20" fill="#e8e8e8" {O4}/>'
            f'<rect x="60" y="250" width="70" height="66" rx="8" fill="#c9ced6" {O4}/>' + shiftchart(330, 80))


def garage():
    return (f'<rect width="600" height="600" fill="#d7dde3"/><rect x="0" y="0" width="600" height="60" fill="#ef3b2c" {O}/>'
            f'<rect y="470" width="600" height="130" fill="#9aa3ad"/><path d="M0 470 H600" stroke="{K}" stroke-width="5"/>'
            + "".join(f'<rect x="{dx}" y="90" width="260" height="380" fill="#eef2f6" {O4}/>' + "".join(f'<path d="M{dx} {gy} H{dx + 260}" stroke="#c9ced6" stroke-width="4"/>' for gy in range(130, 470, 40)) for dx in (20, 320)))


def outside(gy=470):
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(130, 80, .5)) + sun(520, 80, 34)
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#e8d4a0"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>')


def stationfront(x=300, y=470):
    return (f'<rect x="{x - 260}" y="{y - 300}" width="520" height="300" fill="#d9443a" {O}/><rect x="{x - 230}" y="{y - 220}" width="220" height="220" fill="#eef2f6" {O4}/>'
            f'<rect x="{x + 10}" y="{y - 220}" width="220" height="220" fill="#eef2f6" {O4}/><path d="M{x - 280} {y - 300} H{x + 280}" stroke="{K}" stroke-width="10"/>'
            f'<circle cx="{x}" cy="{y - 260}" r="26" fill="#fff" {O4}/><path d="M{x - 14} {y - 260} H{x + 14} M{x} {y - 274} V{y - 246}" stroke="#ef3b2c" stroke-width="8"/>')


def hydrant(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-30" y="-110" width="60" height="110" rx="10" fill="#ef3b2c" {O}/>'
            f'<path d="M-36 -110 Q0 -150 36 -110 Z" fill="#ef3b2c" {O}/><rect x="-50" y="-80" width="100" height="26" rx="8" fill="#ef3b2c" {O4}/>'
            f'<rect x="-44" y="-12" width="88" height="14" fill="#c9302c" {O4}/></g>')


def hose(d):
    return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="20" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#ffd23f" stroke-width="11" stroke-linecap="round"/>'


def bucket(x, y, s=1, lid=True):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 -110 H60 L50 0 H-50 Z" fill="#f4f4f4" {O}/>'
            + (f'<rect x="-68" y="-124" width="136" height="20" rx="8" fill="#ffd23f" {O4}/>' if lid else "")
            + f'<path d="M-60 -80 H60" stroke="#c9ced6" stroke-width="6"/></g>')


def locker(x, y):
    shelves = "".join(f'<rect x="{x + 20}" y="{y + 30 + 90 * k}" width="260" height="10" fill="#9aa3ad" {O4}/>' for k in range(3))
    stuff = (f'<rect x="{x + 40}" y="{y - 40 + 90}" width="60" height="70" rx="10" fill="#ffd23f" {O4}/><rect x="{x + 120}" y="{y + 70}" width="80" height="50" rx="6" fill="#2f9be1" {O4}/>'
             f'<circle cx="{x + 240}" cy="{y + 100}" r="24" fill="#ef3b2c" {O4}/>')
    return f'<rect x="{x}" y="{y}" width="300" height="300" fill="#c9ced6" {O}/>{shelves}{stuff}' + bucket(x + 160, y + 290, .9)


def snakehook(x1, y1, x2, y2):
    return (f'<path d="M{x1} {y1} L{x2} {y2} q20 0 20 20" fill="none" stroke="{K}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M{x1} {y1} L{x2} {y2} q20 0 20 20" fill="none" stroke="#c9ced6" stroke-width="6" stroke-linecap="round"/>')


def rattler(x, y, s=1):
    """a rattlesnake hanging over a hook, rattle at the bottom; (x, y) = where it hangs"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 Q-30 40 0 80 Q30 120 0 160" fill="none" stroke="{K}" stroke-width="26" stroke-linecap="round"/>'
            f'<path d="M0 0 Q-30 40 0 80 Q30 120 0 160" fill="none" stroke="#c9a060" stroke-width="16" stroke-linecap="round" stroke-dasharray="14 10"/>'
            f'<path d="M-10 0 Q40 -30 60 -10 Q50 10 20 6 Z" fill="#c9a060" {O4}/><circle cx="36" cy="-12" r="4" fill="{K}"/>'
            f'<path d="M-6 166 l12 10 l-12 10 l12 10" fill="none" stroke="#e8d4a0" stroke-width="10"/></g>')


def firstaid(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-50" y="-40" width="100" height="74" rx="10" fill="#fff" {O}/>'
            f'<path d="M-20 -3 H20 M0 -23 V17" stroke="#ef3b2c" stroke-width="14"/><path d="M-20 -40 Q0 -64 20 -40" fill="none" stroke="{K}" stroke-width="7"/></g>')


def bee(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="-6" cy="-16" rx="10" ry="14" fill="#fff" fill-opacity=".8" {O4}/>'
            f'<ellipse cx="0" cy="0" rx="18" ry="13" fill="#ffd23f" {O4}/><path d="M-4 -12 V12 M6 -12 V12" stroke="{K}" stroke-width="5"/></g>')


def littlecat(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="40" ry="30" fill="#ff9f43" {O}/>'
            f'<circle cx="34" cy="-30" r="24" fill="#ff9f43" {O}/><path d="M18 -48 l6 -20 l10 14 M38 -52 l10 -16 l4 18" fill="#ff9f43" stroke="{K}" stroke-width="4"/>'
            + part("blink", f'<circle cx="30" cy="-32" r="4" fill="{K}"/><circle cx="44" cy="-32" r="4" fill="{K}"/>') + '</g>')


def littledog(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("wag", f'<path d="M-40 -6 q-30 -10 -34 -36" fill="none" stroke="{K}" stroke-width="10" stroke-linecap="round"/>', "100% 100%")
            + f'<ellipse cx="0" cy="0" rx="44" ry="28" fill="#fff1d6" {O}/><circle cx="38" cy="-28" r="26" fill="#fff1d6" {O}/>'
            f'<ellipse cx="26" cy="-26" rx="10" ry="20" fill="#a0683a" {O4}/><circle cx="62" cy="-24" r="6" fill="{K}"/>'
            + part("blink", f'<circle cx="44" cy="-34" r="4" fill="{K}"/>') + '</g>')


def pot(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-70" width="120" height="70" rx="10" fill="#9aa3ad" {O}/>'
            f'<path d="M-76 -50 H-60 M60 -50 H76" stroke="{K}" stroke-width="10"/>'
            + part("drift", f'<path d="M-20 -80 q-10 -20 0 -40 M20 -80 q-10 -20 0 -40" fill="none" stroke="#fff" stroke-width="6" opacity=".9"/>') + '</g>')


P = {}
# cover: Tillie and Uncle Jason in front of the fire station
P["cover"] = svg("#bfe9ff", outside() + stationfront() + firetruck(360, 560, .75) + jason(110, 600, .55) + tillie(200, 600, .4, wave=True))

# p3 My name is Tillie, and my uncle is a firefighter. Today I get to visit him at the fire station.
P["p3"] = svg("#bfe9ff", outside() + stationfront() + jason(220, 600, .6, "happy") + tillie(380, 600, .42, "excited", wave=True))

# p4 Uncle Jason gives me a tour ... firefighters work long shifts. They're on one day, then off two.
P["p4"] = svg("#e9f6ff", kitchen() + jason(400, 600, .58, "happy", wave=True) + tillie(520, 600, .4))

# p5 Next stop on the tour is Uncle Jason's bedroom. It has a television, couch, and bed ... fresh sheets on the bed ...
P["p5"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470) + tv(470, 140, 180, 120) + bed(330, 560, .9)
              + jason(110, 600, .56, "happy", over=f'<rect x="60" y="-300" width="120" height="90" rx="10" fill="#fff" {O}/><path d="M70 -270 H170 M70 -240 H170" stroke="#c9ced6" stroke-width="5"/>')
              + tillie(540, 600, .36))

# p6 Next, Uncle Jason shows me the day room. This is where the firefighters hang out after chores are done.
P["p6"] = svg("#fff1d6", room("#fdf0dc", "#c9a77a", 470) + tv(150, 150, 200, 130) + sofa(330, 590, 420, "#2f9be1", "#2577c0")
              + cut_below(bust("captain", 230, 370, .4, "happy", hat=cap()) + bust("ffkim", 410, 370, .4, "happy", hat=cap()), 470, "d6")
              + tillie(560, 600, .36, "excited"))

# p7 The most exciting part of the fire station is the garage. Two fire trucks are waiting ... try out the headphones.
P["p7"] = svg("#d7dde3", garage() + firetruck(150, 470, .6) + firetruck(450, 470, .6) + jason(170, 600, .5) + tillie(380, 600, .4, "excited", hat=headphones()))

# p8 Uncle Jason usually drives the water truck. Its tank holds enough water to fill forty-eight bathtubs! ...
P["p8"] = svg("#bfe9ff", outside() + tanker(290, 560, 1) + cut_below(bust("jason", 405, 470, .3, "happy", hat=cap()), 500, "t8") + tillie(530, 600, .36))

# p9 How a Hydrant Works. Hooking up a fire hose to a fire hydrant is only the first step ... ready to do its job.
build = (f'<rect x="330" y="60" width="270" height="300" fill="#ef9f8a" {O}/>' + "".join(f'<rect x="{wx}" y="{wy}" width="44" height="54" fill="#cfeaff" {O4}/>' for wx in (360, 440, 520) for wy in (90, 190))
         + part("drift", smoke(470, 60, .6)))
P["p9"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + build + f'<rect y="360" width="600" height="240" fill="#c9d1d9"/><path d="M0 360 H600" stroke="{K}" stroke-width="5"/>'
              + hydrant(70, 560, .9) + hose("M110 500 Q170 560 220 520") + firetruck(300, 530, .6) + hose("M410 480 Q470 560 540 488")
              + person("ffkim", 520, 590, .42, "happy", hat=firehelmet())
              + f'<path d="M560 480 Q560 330 480 250" fill="none" stroke="#7cc7ff" stroke-width="12" stroke-linecap="round" stroke-dasharray="26 10"/>')

# p10 On the truck is everything that firefighters need, including a snake box ... calls from people with snakes in their yards.
P["p10"] = svg("#d7dde3", garage() + f'<rect x="20" y="140" width="380" height="330" fill="#ef3b2c" {O}/>' + locker(60, 160) + jason(470, 600, .56, "happy") + tillie(560, 600, .36))

# p11 Firefighters also: help people after a car crash, help a hiker ..., help someone stung by a swarm of bees, help someone who's sick or injured.
P["p11"] = svg("#bfe9ff", outside() + f'<rect x="400" y="300" width="20" height="170" fill="#a0683a" {O4}/><path d="M350 300 H470 L490 330 L470 360 H350 Z" fill="#3fae49" {O}/>'
               + person("ffkim", 160, 600, .58, "happy", hat=firehelmet(), over=firstaid(92, -226, 1.1))
               + part("bob", bee(330, 200, 1) + bee(390, 160, .8) + bee(300, 130, .7)) + bush(540, 480, .8))

# p12 If the snakes are dangerous, firefighters catch them ... Uncle Jason shows me a rattlesnake. It gives me the creeps, but it's cool, too.
P["p12"] = svg("#d7dde3", garage() + jason(230, 600, .6, "happy", over=snakehook(92, -226, 300, -380)) + rattler(432, 392, .8)
               + bucket(500, 600, .9, lid=False) + tillie(100, 600, .4, "scared"))

# p13 I get to put on the gear that firefighters wear in a fire ... heavy and hot.
P["p13"] = svg("#d7dde3", garage() + firetruck(450, 470, .6) + tillie(250, 600, .5, "excited", hat=f'<g transform="scale(1.15)">{firehelmet()}</g>', over=bigcoat())
               + jason(450, 600, .56, "happy"))

# p14 Suddenly, there's a call—it's a fire! Later, Uncle Jason tells me about the call. He carried pets out of a house ...
house14 = (f'<rect x="40" y="250" width="220" height="220" fill="#fff1c9" {O}/><path d="M20 260 L150 160 L280 260 Z" fill="#9aa3ad" {O}/>'
           + part("drift", smoke(170, 150, .6)))
P["p14"] = svg("#bfe9ff", outside() + house14 + person("jason", 400, 600, .6, "happy", hat=firehelmet(), over=littlecat(-60, -250, .9) + littledog(80, -230, .9))+ firetruck(520, 600, .4))

# p15 It's time for me to go home for dinner. The firefighters start cooking their dinner, too. They're like one big family!
P["p15"] = svg("#e9f6ff", kitchen() + pot(160, 316, 1) + person("captain", 120, 600, .52, "happy", hat=cap()) + person("ffkim", 260, 600, .5, "happy", hat=cap())
               + jason(400, 600, .56, "happy") + tillie(530, 600, .4, "happy", wave=True))

save("my-uncle-is-a-firefighter", P)

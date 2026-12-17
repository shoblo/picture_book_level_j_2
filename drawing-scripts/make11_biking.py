"""Safe Biking with Dad — new pictures for Picture books 11th part 2 (our own drawings, not the book's).
Jennie and Charlie are new roster kids with our own looks; Dad and Mom are new roster grown-ups.
New: a bike rider of our own with arm poses (hands on the handlebars, a signalling arm, no hands, a patting arm)
built on the shared bike, a road with a centre line and parked cars, a car door swinging open, a stop sign, a
left-turn arrow, a pothole, a park with a picnic blanket and basket, a safety-tips board with little pictures.
Gentle on purpose: Dad's crash is only a bump - he sits up on the road with his helmet on.
New: sound arcs for a car horn.
Borrowed, unchanged: stopsign from make8_laws.py (through borrow11file).
From the shared library: person, bust, cut_below, bikehelmet, V.bike, V.head, V.familycar, tree, bush, cloud, sun.
Moving parts: eyes blink, bike and car wheels spin, clouds drift.  The sun never moves."""
from b11lib import *

stopsign = borrow11file("make8_laws.py", ["stopsign"])["stopsign"]

ROSTER.update({
    "jennie": (KD.P(style="braids", hair="#5a2f1b", bow="#ff5fa2", shirt="#ff8fb1"), SKINS["tan"], dict(shirt="#ff8fb1", pants="#7c4dff", shoes="#ffffff")),
    "charlie": (KD.P(style="messy", hair="#5a2f1b", shirt="#ffd23f"), SKINS["tan"], dict(shirt="#ffd23f", pants="#2f6fd0", shoes="#ef4b3c")),
    "bikedad": (KD.P(style="short", hair="#2b2118", shirt="#ff8a1f", beard=True), SKINS["tan"], dict(shirt="#ff8a1f", pants="#3d4b5c", shoes="#2b2b2b")),
    "bikemom": (KD.P(style="long", hair="#2b2118", shirt="#3fbf7f"), SKINS["tan"], dict(shirt="#3fbf7f", pants="#2f6fd0", shoes="#5a3a24")),
})
HELMET = {"jennie": "#ff5fa2", "charlie": "#2f9be1", "bikedad": "#ef3b2c"}
BIKE = {"jennie": "#7c4dff", "charlie": "#3fae49", "bikedad": "#2f6fd0"}


def bikerider(who, x, y, s=.42, arms="bars", expr="happy"):
    """a roster person riding a bike, side view facing right, wheels on y, with a bike helmet.
    arms: bars (hands on the handlebars) | signal (one arm stretched out ahead to signal) | up (no hands) | pat (an arm
    reaching forward and up, to pat someone on the shoulder)"""
    p, skin, cols = ROSTER[who]
    shirt, pants = cols.get("shirt", "#ef4b3c"), cols.get("pants", "#3f6fb5")
    bs = s * 1.3
    leg = (f'<path d="M-40 -96 L0 -20 L-10 0" fill="none" stroke="{K}" stroke-width="40"/><path d="M-40 -96 L0 -20 L-10 0" fill="none" stroke="{pants}" stroke-width="28"/>')
    body = f'<path d="M-60 -200 Q-50 -140 -40 -96" fill="none" stroke="{K}" stroke-width="66"/><path d="M-60 -200 Q-50 -140 -40 -96" fill="none" stroke="{shirt}" stroke-width="54"/>'
    arm_d, hand = {"bars": ("M-50 -180 Q20 -150 74 -124", (80, -124)), "signal": ("M-50 -180 Q40 -190 130 -190", (138, -190)),
                   "up": ("M-50 -180 Q-30 -260 -10 -320", (-8, -326)), "pat": ("M-50 -180 Q40 -220 120 -260", (126, -264))}[arms]
    arm = (f'<path d="{arm_d}" fill="none" stroke="{K}" stroke-width="36"/><path d="{arm_d}" fill="none" stroke="{shirt}" stroke-width="24"/>'
           f'<circle cx="{hand[0]}" cy="{hand[1]}" r="16" fill="{skin}" {O}/>')
    rider = (f'<g transform="translate({x} {y}) scale({bs})">{leg}{body}{arm}{V.head(p, skin, -56, -270, .55, expr)}'
             f'<g transform="translate(-56 -270) scale(.55)">{bikehelmet(HELMET.get(who, "#2f9be1"))}</g></g>')
    return V.bike(x, y, bs, BIKE.get(who, "#ef4b3c")) + rider


def road(gy=360, sky="#bfe9ff"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + part("drift", cloud(130, 80, .5)) + sun(520, 80, 34)
            + tree(80, gy, .6) + bush(300, gy + 10, .7) + tree(520, gy, .5)
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#7d8794"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>'
            + "".join(f'<rect x="{dx}" y="{gy + 110}" width="70" height="12" fill="#ffd23f"/>' for dx in range(10, 600, 130)))


def doorcar(x, y, s=1, c="#ef4b3c", door_open=False):
    car = V.familycar(x, y, s, c)
    door = (f'<g transform="translate({x - 40 * s} {y - 112 * s}) scale({s})"><path d="M0 0 L-90 40 L-90 110 L0 100 Z" fill="{c}" {O}/>'
            f'<path d="M-10 6 L-80 36 L-80 70 L-10 60 Z" fill="#cfeaff" {O4}/></g>') if door_open else ""
    return car + door


def arrow_left(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M60 40 V0 Q60 -30 30 -30 H-20 V-60 L-80 -15 L-20 30 V0 H20 Q30 0 30 10 V40 Z" fill="#fff" {O}/></g>')


def honk(x, y):
    """sound arcs coming from a car horn at x, y"""
    return "".join(f'<path d="M{x + 18 * k} {y - 14 * k - 10} Q{x + 18 * k + 14} {y} {x + 18 * k} {y + 14 * k + 10}" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/>' for k in range(3))


def pothole(x, y, s=1):
    return f'<ellipse cx="{x}" cy="{y}" rx="{70 * s}" ry="{18 * s}" fill="#3d4b5c" {O}/><ellipse cx="{x}" cy="{y + 4 * s}" rx="{50 * s}" ry="{10 * s}" fill="#2b2b3a"/>'


def park(gy=420):
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(130, 80, .5)) + sun(520, 80, 34)
            + tree(90, gy, .8) + tree(520, gy, .7) + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#8bd46a"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>')


def blanket(x, y, w=300):
    checks = "".join(f'<path d="M{x - w / 2 + k * w / 6:.0f} {y - 40} L{x - w / 2 + k * w / 6 - 20:.0f} {y + 40}" stroke="#fff" stroke-width="10"/>' for k in range(1, 6))
    return (f'<path d="M{x - w / 2} {y - 40} H{x + w / 2} L{x + w / 2 + 30} {y + 40} H{x - w / 2 - 30} Z" fill="#ef4b3c" {O}/>{checks}'
            f'<rect x="{x + w / 2 - 100}" y="{y - 70}" width="70" height="50" rx="8" fill="#c98a4b" {O4}/><path d="M{x + w / 2 - 90} {y - 70} Q{x + w / 2 - 65} {y - 110} {x + w / 2 - 40} {y - 70}" fill="none" stroke="{K}" stroke-width="6"/>')


def tipsboard():
    """a safety-tips board: a helmet, a bright vest, a looking eye and a turn arrow, each with a line of 'text'"""
    tips = []
    icons = [
        f'<g transform="translate(110 150) scale(.45)">{bikehelmet("#2f9be1")}</g>',
        f'<rect x="80" y="210" width="60" height="70" rx="10" fill="#ffd23f" {O4}/><path d="M86 230 H134 M86 254 H134" stroke="#fff" stroke-width="8"/>',
        f'<g transform="translate(110 340)"><circle r="30" fill="#fff" {O4}/><circle cx="6" r="14" fill="{K}"/></g>',
        f'<g transform="translate(110 440) scale(.5)">{arrow_left(0, 0, 1)}</g>',
    ]
    for k, ic in enumerate(icons):
        tips.append(ic + f'<path d="M170 {150 + 98 * k} H{430 - 30 * (k % 2)}" stroke="#9aa3ad" stroke-width="12" stroke-linecap="round"/>')
    return (f'<rect width="600" height="600" fill="#e6f7ee"/><rect x="40" y="60" width="520" height="480" rx="20" fill="#fff" {O}/>'
            + "".join(tips) + bikerider("jennie", 450, 520, .3, "signal"))


P = {}
# cover: Dad, Jennie and Charlie ride their bikes in helmets
P["cover"] = svg("#bfe9ff", road() + bikerider("bikedad", 150, 560, .42) + bikerider("jennie", 330, 540, .34) + bikerider("charlie", 480, 560, .34))

# p3 Mom left to set up their picnic. Jennie and Charlie were excited to ride their bikes to the park. Dad was really nervous.
P["p3"] = svg("#bfe9ff", road() + person("bikedad", 120, 600, .55, "scared") + person("jennie", 300, 600, .4, "excited", wave=True)
              + person("charlie", 430, 600, .4, "excited") + person("bikemom", 550, 600, .5, "happy", wave=True))

# p4 "What's the first thing we do?" Dad asked. "Put on our helmets to protect our heads if we crash," Jennie and Charlie said.
P["p4"] = svg("#bfe9ff", road() + person("bikedad", 150, 600, .58, "happy", hat=f'<g transform="translate(0 -20) scale(1.05)">{bikehelmet("#ef3b2c")}</g>')
              + person("jennie", 330, 600, .42, "excited", hat=f'<g transform="translate(0 -20)">{bikehelmet(HELMET["jennie"])}</g>')
              + person("charlie", 470, 600, .42, "excited", hat=f'<g transform="translate(0 -20)">{bikehelmet(HELMET["charlie"])}</g>'))

# p5 Dad felt a little better, but then Jennie and Charlie pedaled away. "Wait for me!" Dad called.
P["p5"] = svg("#bfe9ff", road() + bikerider("jennie", 380, 540, .32) + bikerider("charlie", 520, 560, .32) + bikerider("bikedad", 120, 570, .42, "signal", "scared"))

# p6 First, Charlie was riding in the middle of the road ... "You should stay on the right side of the road," said Dad ...
P["p6"] = svg("#bfe9ff", road() + bikerider("charlie", 320, 480, .34) + bikerider("bikedad", 140, 570, .42, "bars", "scared") + V.familycar(-60, 560, .55, "#7c4dff"))

# p7 Next, Jennie was riding too close to the parked cars ... Jennie saw a car door opening. Dad had to swerve to miss it.
P["p7"] = svg("#bfe9ff", road() + doorcar(470, 470, .55, "#ef4b3c", True) + bikerider("jennie", 110, 570, .32, "bars", "scared")
              + f'<g transform="rotate(-12 260 580)">{bikerider("bikedad", 260, 580, .38, "bars", "scared")}</g>')

# p8 Then, Dad saw a stop sign ahead. "What do we do at a stop sign?" ... "We stop and look both ways for cars," ...
P["p8"] = svg("#bfe9ff", road() + stopsign(520, 520) + bikerider("charlie", 380, 560, .34) + bikerider("jennie", 230, 560, .34) + bikerider("bikedad", 80, 570, .4))

# p9 "What do we do if we need to make a left turn?" Dad asked. "We give a signal," Charlie and Jennie said.
P["p9"] = svg("#bfe9ff", road() + arrow_left(480, 220, 1.1) + bikerider("jennie", 330, 560, .34, "signal") + bikerider("charlie", 150, 560, .34, "signal"))

# p10 Dad watched them stop, look both ways, and signal a left turn ... He didn't see the car until it honked its horn at him.
P["p10"] = svg("#bfe9ff", road() + bikerider("jennie", 480, 480, .26, "signal") + bikerider("charlie", 560, 480, .26) + V.familycar(130, 560, .5, "#3fae49")
               + bikerider("bikedad", 380, 580, .4, "bars", "scared") + honk(270, 500))

# p11 Next, Charlie was trying to ride without holding on to the handlebars ... "Hold on to your handlebars or you might crash!"
P["p11"] = svg("#bfe9ff", road() + bikerider("charlie", 400, 560, .36, "up", "excited") + bikerider("bikedad", 150, 570, .42, "bars", "scared"))

# p12 Charlie put both of his hands on the handlebars. Dad lifted his hand to pat Charlie ... the pothole ... crashed.
P["p12"] = svg("#bfe9ff", road() + bikerider("charlie", 430, 560, .34) + bikerider("bikedad", 230, 570, .4, "pat", "scared") + pothole(330, 585, 1))

# p13 "Are you okay?" Jennie and Charlie asked. Dad nodded. "That's why you wear a helmet and never let go of the handlebars," ...
fallen = f'<g transform="rotate(-28 90 580)">{V.bike(150, 580, .45, BIKE["bikedad"])}</g>'
P["p13"] = svg("#bfe9ff", road() + fallen + cut_below(bust("bikedad", 300, 460, .4, "sorry", hat=f'<g transform="translate(0 -20)">{bikehelmet(HELMET["bikedad"])}</g>'), 560, "d13")
               + person("jennie", 430, 600, .4, "scared", hat=f'<g transform="translate(0 -20)">{bikehelmet(HELMET["jennie"])}</g>')
               + person("charlie", 530, 600, .4, "scared", hat=f'<g transform="translate(0 -20)">{bikehelmet(HELMET["charlie"])}</g>'))

# p14 Finally, they made it to the park. Jennie and Charlie ran and hugged Mom ... Dad walked up slowly and fell onto the picnic blanket.
P["p14"] = svg("#bfe9ff", park() + blanket(380, 530) + cut_below(bust("bikedad", 330, 470, .4, "sleepy"), 520, "d14")
               + person("bikemom", 140, 600, .52, "excited") + person("jennie", 60, 600, .38, "excited") + person("charlie", 230, 600, .38, "excited"))

# p15 "Come play!" Jennie and Charlie said. "Let him rest," Mom said. "He needs his energy for the ride home!" Dad looked nervous again.
P["p15"] = svg("#bfe9ff", park() + blanket(330, 540) + cut_below(bust("bikedad", 300, 480, .4, "scared"), 530, "d15")
               + person("bikemom", 470, 600, .52, "happy") + person("jennie", 110, 600, .38, "excited", wave=True) + person("charlie", 200, 600, .38, "excited"))

# p16 Bicycle Safety Tips! Wear a helmet that fits ... Keep your hands on the handlebars. Ride in single file.
P["p16"] = svg("#e6f7ee", tipsboard())

save("safe-biking-with-dad", P)

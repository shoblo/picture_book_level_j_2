"""Birds — new pictures for Picture books 10th part 1 (a photo book: every picture is a new drawing).
Borrowed, unchanged: sidebird, b_pelican, b_toucan, jungle and tubeflower from make9b_beaks.py, roadrunner from
make9_desert.py, puffin from make9b_hole.py, hummingbird and vulture from make8_bird.py, eagle from
make6_mountains.py; owl comes from the shared library.
New: a shaggy emu, white cockatoos with yellow crests, a seed-pod branch and a cracked nut, a desert with cacti,
a little lizard and a beetle, the sea seen above and below the water line, a dead tree, smell lines.
Moving parts: eyes blink, wings flap, hummingbird wings flap, fish and bubbles bob, leaves and smell lines
drift, stars twinkle.  The sun never moves."""
from b10lib import *

_B = borrow10("make9b_beaks.py", ["sidebird", "b_pelican", "b_toucan", "jungle", "tubeflower"])
sidebird, b_pelican, b_toucan, jungle, tubeflower = (_B[n] for n in ("sidebird", "b_pelican", "b_toucan", "jungle", "tubeflower"))
roadrunner = borrow10("make9_desert.py", ["roadrunner"])["roadrunner"]
puffin = borrow10("make9b_hole.py", ["puffin"])["puffin"]
_E = borrow10("make8_bird.py", ["hummingbird", "vulture"])
hummingbird, vulture = _E["hummingbird"], _E["vulture"]
eagle = borrow10("make6_mountains.py", ["eagle"])["eagle"]

def pelican(x, y, s=1):
    return sidebird(x, y, s, body="#8a6a4a", belly="#c9b29a", wing="#5a4632", head="#f2f2e8", beak=b_pelican(), tall=True)

def toucan(x, y, s=1):
    return sidebird(x, y, s, body="#2b2b3b", belly="#fff6c8", wing="#1d1d28", beak=b_toucan(), legs="#2f9be1")

def emu(x, y, s=1, run=True):
    legs = (f'<path d="M-10 -170 L-50 -80 L-30 0 M20 -170 L50 -90 L100 -40" fill="none" stroke="#6a5a4a" stroke-width="16" stroke-linejoin="round"/>' if run
            else f'<path d="M-20 -170 V0 M20 -170 V0" stroke="#6a5a4a" stroke-width="16"/>')
    feath = "".join(f'<path d="M{fx} {fy} q-10 26 -30 34" fill="none" stroke="#4a3a2a" stroke-width="5"/>' for fx, fy in ((-80, -230), (-40, -260), (0, -270), (40, -250), (-60, -190), (-10, -200), (40, -200)))
    return (f'<g transform="translate({x} {y}) scale({s})">{legs}'
            f'<path d="M-120 -200 Q-110 -300 0 -300 Q100 -296 110 -220 Q90 -160 0 -160 Q-100 -160 -120 -200 Z" fill="#7a6a58" {O}/>{feath}'
            + part("flap", f'<path d="M-20 -250 Q10 -230 0 -200" fill="none" stroke="#4a3a2a" stroke-width="10" stroke-linecap="round"/>', "50% 0%")
            + f'<path d="M80 -260 Q110 -360 120 -430" fill="none" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M80 -260 Q110 -360 120 -430" fill="none" stroke="#9aa6b2" stroke-width="20" stroke-linecap="round"/>'
            f'<ellipse cx="130" cy="-446" rx="32" ry="26" fill="#5a4a3a" {O}/><path d="M156 -452 L196 -444 L156 -436 Z" fill="#3a3a3a" {O4}/>'
            + part("blink", f'<circle cx="140" cy="-452" r="6" fill="#ff8a1f"/><circle cx="141" cy="-452" r="3" fill="{K}"/>') + '</g>')

def cockatoo(x, y, s=1, flip=False, loud=False):
    f = -1 if flip else 1
    crest = "".join(f'<path d="M-10 -40 Q{cx} {cy} {cx + 10} {cy - 10}" fill="none" stroke="#ffd23f" stroke-width="12" stroke-linecap="round"/>' for cx, cy in ((-40, -110), (-10, -120), (20, -110)))
    mouth = f'<path d="M30 6 L44 20" stroke="{K}" stroke-width="4"/>' if loud else ""
    return (f'<g transform="translate({x} {y}) scale({f * s} {s})"><path d="M-10 0 V-30 M14 0 V-30" stroke="#5a5a5a" stroke-width="8"/>'
            f'<path d="M-50 -60 L-80 30 L-40 20 Z" fill="#ffffff" {O}/><ellipse cx="0" cy="-90" rx="52" ry="76" fill="#ffffff" {O}/>'
            + part("flap", f'<path d="M-40 -120 Q-60 -60 -20 -30 Q0 -80 -10 -120 Z" fill="#f2f2ea" {O4}/>', "50% 0%")
            + f'<g transform="translate(10 -170)">{crest}<circle cx="0" cy="0" r="40" fill="#ffffff" {O}/><path d="M26 -14 Q60 -10 50 20 Q40 10 26 12 Z" fill="#3a3a3a" {O4}/>{mouth}'
            + part("blink", f'<circle cx="12" cy="-8" r="7" fill="{K}"/>') + '</g></g>')

def nutcracked(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-24 0 Q-26 -30 0 -34 L-4 -10 Z" fill="#a0683a" {O4}/><path d="M24 0 Q26 -30 2 -34 L6 -6 Z" fill="#a0683a" {O4}/><ellipse cx="0" cy="-8" rx="10" ry="12" fill="#f2e2b0"/></g>'

def desert():
    cac = lambda cx, h: (f'<rect x="{cx - 20}" y="{430 - h}" width="40" height="{h + 20}" rx="20" fill="#5bbf4a" {O}/><path d="M{cx - 20} {470 - h} h-30 v-50" fill="none" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M{cx - 20} {470 - h} h-30 v-50" fill="none" stroke="#5bbf4a" stroke-width="18" stroke-linecap="round"/>')
    return f'<rect width="600" height="600" fill="#ffe6b0"/>' + sun(510, 80, 40) + cac(90, 200) + cac(470, 140) + f'<path d="M-10 440 Q300 420 610 440 V610 H-10 Z" fill="#f2c87a" {O}/>'

def lizard(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 0 Q-40 -10 0 -6 Q40 -24 70 -10 Q50 6 0 6 Q-40 8 -80 0 Z" fill="#8bd34a" {O4}/>'
            f'<path d="M-20 4 l-10 14 M20 4 l10 14" stroke="{K}" stroke-width="5"/><circle cx="52" cy="-12" r="4" fill="{K}"/></g>')

def seawater(wl=300):
    return (f'<rect width="600" height="600" fill="#bfe9ff"/><rect y="{wl}" width="600" height="320" fill="#2f86d0" {O}/>'
            + "".join(f'<path d="M{x} {wl} q25 -14 50 0" fill="none" stroke="#ffffff" stroke-width="5"/>' for x in range(0, 600, 100)))

def fishie(x, y, s=1, c="#c9d1d9"):
    return part("bob", f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 Q0 -20 30 0 Q0 20 -30 0 Z M-30 0 L-46 -12 V12 Z" fill="{c}" {O4}/><circle cx="16" cy="-4" r="3" fill="{K}"/></g>')

def landwater():
    return (f'<rect width="600" height="600" fill="#9fd8ff"/>' + sun(520, 70, 32) + part("drift", cloud(140, 90, .5))
            + f'<path d="M-10 470 L120 380 L200 440 L290 400 L310 470 Z" fill="#8bd46a" {O}/><rect x="300" y="450" width="320" height="160" fill="#2f86d0" {O}/><rect x="-10" y="470" width="320" height="140" fill="#8bd46a" {O}/>')

def deadtree(x=300, y=520):
    return (f'<path d="M{x} {y} V{y - 320} M{x} {y - 220} L{x - 140} {y - 300} M{x} {y - 270} L{x + 150} {y - 340} M{x - 80} {y - 255} L{x - 120} {y - 340}" fill="none" stroke="{K}" stroke-width="34" stroke-linecap="round"/>'
            f'<path d="M{x} {y} V{y - 320} M{x} {y - 220} L{x - 140} {y - 300} M{x} {y - 270} L{x + 150} {y - 340} M{x - 80} {y - 255} L{x - 120} {y - 340}" fill="none" stroke="#9a7a5a" stroke-width="22" stroke-linecap="round"/>')

def smell(x, y):
    return part("drift", "".join(f'<path d="M{x + dx} {y} q-14 -16 0 -32 q14 -16 0 -32" fill="none" stroke="#7a9a5a" stroke-width="6" stroke-linecap="round" opacity=".8"/>' for dx in (0, 26)))

P = {}
# cover: a toucan on a rainforest branch
P["cover"] = svg("#d8f2ff", jungle() + f'<path d="M-10 470 L610 430" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M-10 470 L610 430" stroke="#8a5a34" stroke-width="22" stroke-linecap="round"/>'
    + toucan(270, 455, 1.15) + part("drift", f'<path d="M520 400 q20 -30 40 0 q-20 30 -40 0 Z" fill="#3fbf7f" {O4}/>'))

# p3 This pelican has a big, long beak ... a deep sac of skin ... holds fish that the pelican scoops up from the water.
P["p3"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(80, 80, 34) + f'<rect y="430" width="600" height="180" fill="#2f86d0" {O}/>'
    + "".join(f'<path d="M{x} 470 q25 -14 50 0" fill="none" stroke="#ffffff" stroke-width="5"/>' for x in range(20, 600, 120)) + f'<path d="M60 480 Q80 420 200 410 Q330 410 360 480 Z" fill="#b8b0a6" {O}/>' + pelican(220, 440, 1.05) + fishie(470, 540, .9))

# p4 This bird is a roadrunner. It lives in the desert ... eats fast lizards, snakes, and bugs ... runs very fast.
P["p4"] = svg("#ffe6b0", desert() + roadrunner(240, 500, 1.2) + lizard(470, 500, .9) + beetle(540, 530, .5, "#2f9be1"))

# p5 This toucan lives in the rainforest. It has a big, colorful beak. It uses its beak to pick fruit from trees.
P["p5"] = svg("#d8f2ff", jungle() + f'<path d="M-10 500 L610 460" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M-10 500 L610 460" stroke="#8a5a34" stroke-width="22" stroke-linecap="round"/>'
    + toucan(220, 485, 1.05) + "".join(f'<circle cx="{fx}" cy="{fy}" r="18" fill="#7c4dff" {O4}/>' for fx, fy in ((470, 360), (500, 390), (440, 395))) + f'<path d="M470 342 V300" stroke="{K}" stroke-width="5"/>')

# p6 This big bird is an emu. It cannot fly ... small wings ... very long, strong legs. It can run very fast.
P["p6"] = svg("#ffefc8", f'<rect width="600" height="600" fill="#ffefc8"/>' + sun(520, 80, 36) + f'<rect y="470" width="600" height="140" fill="#d9b86a" {O}/>'
    + emu(240, 560, 1.05) + "".join(f'<path d="M{60 - k * 10} {400 + k * 40} h-50" stroke="{K}" stroke-width="6" stroke-linecap="round" opacity=".5"/>' for k in range(3)))

# p7 This puffin eats small fish ... short and fat ... swim under the water with their wings.
P["p7"] = svg("#bfe9ff", seawater(330) + f'<path d="M-10 330 Q60 220 200 240 Q240 290 250 330 Z" fill="#9aa3ad" {O}/>' + puffin(130, 255, .8)
    + f'<g transform="rotate(20 420 470)">{puffin(420, 500, .8)}</g>' + fishie(540, 430, .8) + fishie(520, 520, .6) + bubbles([(380, 400, 10), (360, 370, 7)]))

# p8 Most owls come out at night. Big eyes ... soft feathers ... Many can fly without making a sound.
P["p8"] = svg("#1e2650", nightsky() + moon(470, 120, 60) + part("twinkle", stars([(90, 90, .5), (250, 60, .4), (150, 200, .4)], "#fff6b0"))
    + f'<path d="M-10 470 L610 430" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M-10 470 L610 430" stroke="#6a4a2a" stroke-width="22" stroke-linecap="round"/>' + owl(260, 455, 1.4))

# p9 Hummingbirds are the smallest birds ... stay in one place when they fly ... get food from flowers.
P["p9"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/>' + tubeflower(440, 300, 1.2, "#ff5fa2") + tubeflower(530, 360, .9, "#7c4dff")
    + hummingbird(220, 260, 2.2))

# p10 Eagles fly high above the ground. They spot snakes, mice, and fish ... sharp claws and sharp beaks.
P["p10"] = svg("#9fd8ff", landwater() + eagle(280, 220, 1.3, flapping=True) + fishie(450, 530, .8, "#ff8a1f") + mouse(150, 520, .4))

# p11 Cockatoos have thick, sharp beaks that can crack open hard nuts. They live in large groups. They can be very loud.
P["p11"] = svg("#cfeaff", f'<rect width="600" height="600" fill="#cfeaff"/>' + f'<path d="M-10 440 L610 400" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M-10 440 L610 400" stroke="#8a5a34" stroke-width="22" stroke-linecap="round"/>'
    + cockatoo(110, 425, .9) + cockatoo(290, 415, 1) + cockatoo(470, 400, .9, True, loud=True) + nutcracked(340, 250, 1) + soundword(480, 140, "SQUAWK!", 34, "#ffd23f", -8, "#ff8a1f"))

# p12 Vultures eat dead animals. Many have no feathers on their heads ... big holes in their beaks help them smell food.
P["p12"] = svg("#ffe6b0", f'<rect width="600" height="600" fill="#ffe6b0"/>' + f'<rect y="500" width="600" height="110" fill="#d9b86a" {O}/>'
    + deadtree(300, 520) + vulture(170, 236, .7) + vulture(440, 190, .55) + smell(500, 80))

save("birds", P)

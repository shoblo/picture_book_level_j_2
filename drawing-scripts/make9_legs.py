"""Legs, Wings, Fins, and Flippers — new pictures for Picture books 9th.
The book is photographs, so every page is a new bright cartoon: animals moving on land, in the air and in water.
Borrowed animals: dolphins, fox, ant, worm, snake, horse, frog, bat, monarch, dragonfly, bee, hen, fish, whale,
duck and monkey from the shared libraries; spider, centipede, seal, sea turtle, penguin, webbed foot,
elephant and squirrel from earlier books.  Drawn here: a bird soaring with spread wings, a flying squirrel gliding with its skin stretched out, a
fluffy chick, an owl in flight, a sea lion, round number badges (2, 4, 6, 8, many), and a thought cloud.
Captions and photo labels in the book are not read aloud, so the pictures carry no words.
Moving parts: eyes blink, wings flap, tails wag, fins and seaweed tilt, bubbles and clouds drift, the leaping
frog and gliding squirrel bob, the sun never moves."""
from b9lib import *

spider = borrow9("make5_halloween.py", ["spider"])["spider"]
centipede = borrow9("make_howmanylegs.py", ["centipede"])["centipede"]
seal = borrow9("make6_animals.py", ["seal"])["seal"]
sea_turtle = borrow9("make_ocean.py", ["sea_turtle"])["sea_turtle"]
penguin = borrow9("make9_water.py", ["penguin"])["penguin"]
webfoot = borrow9("make_feet.py", ["webfoot"])["webfoot"]
elephant = borrow9("make7_india.py", ["elephant"])["elephant"]

def glider(x, y, s=1, flip=False):
    """a flying squirrel gliding: legs spread with the furry skin stretched between them, big eyes, flat fluffy tail"""
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">'
            + part("wag", f'<path d="M60 10 Q150 30 190 0 Q160 50 70 40 Z" fill="#c9a07a" {O}/>', "0% 50%")
            + f'<path d="M-90 -50 L-40 -30 Q0 -40 40 -30 L90 -60 L80 40 L40 30 Q0 40 -40 30 L-80 50 Z" fill="#b08a64" {O}/>'
            f'<ellipse cx="0" cy="0" rx="46" ry="30" fill="#f2e6d6"/>' + "".join(f'<circle cx="{px}" cy="{py}" r="9" fill="#f4c6d0" {O4}/>' for px, py in ((-90, -50), (90, -60), (80, 40), (-80, 50)))
            + f'<circle cx="-70" cy="-10" r="34" fill="#b08a64" {O}/><path d="M-90 -40 l-6 -20 l16 10 Z M-60 -42 l4 -20 l10 16 Z" fill="#b08a64" {O4}/>'
            + part("blink", f'<circle cx="-84" cy="-14" r="9" fill="{K}"/><circle cx="-60" cy="-16" r="9" fill="{K}"/><circle cx="-82" cy="-17" r="3" fill="#fff"/><circle cx="-58" cy="-19" r="3" fill="#fff"/>')
            + f'<circle cx="-96" cy="0" r="5" fill="#ff7a9a"/></g>')

def chick(x, y, s=1, flip=False, flapping=False):
    """a fluffy yellow chick standing, feet at x,y (about 120 tall at s=1); flapping lifts its little wings"""
    f = -1 if flip else 1
    wing = part("flap" if flapping else "tilt", f'<path d="M20 -60 Q60 -60 56 -24 Q30 -30 14 -40 Z" fill="#ffc21f" {O4}/>', "0% 50%")
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><path d="M-12 -14 V0 l-10 6 M-12 0 l10 6 M12 -14 V0 l-10 6 M12 0 l10 6" stroke="#ff8a1f" stroke-width="5" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="-50" rx="44" ry="40" fill="#ffd84a" {O}/><circle cx="-24" cy="-96" r="30" fill="#ffd84a" {O}/><path d="M-24 -126 q4 -16 12 -10 q-2 -14 8 -8" fill="none" stroke="{K}" stroke-width="3"/>'
            + part("blink", f'<circle cx="-34" cy="-102" r="5" fill="{K}"/><circle cx="-14" cy="-102" r="5" fill="{K}"/>')
            + f'<path d="M-56 -94 L-40 -88 L-56 -82 Z" fill="#ff8a1f" stroke="{K}" stroke-width="3"/>{wing}</g>')

def owl_flying(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("flap", f'<path d="M-30 -10 Q-130 -60 -170 10 Q-110 0 -40 30 Z" fill="#a8743f" {O}/>', "100% 50%")
            + part("flapR", f'<path d="M30 -10 Q130 -60 170 10 Q110 0 40 30 Z" fill="#a8743f" {O}/>', "0% 50%")
            + f'<ellipse cx="0" cy="10" rx="46" ry="56" fill="#c9935a" {O}/><circle cx="-18" cy="-14" r="18" fill="#fff" {O4}/><circle cx="18" cy="-14" r="18" fill="#fff" {O4}/>'
            + part("blink", f'<circle cx="-18" cy="-14" r="8" fill="{K}"/><circle cx="18" cy="-14" r="8" fill="{K}"/>') + f'<path d="M-8 4 L0 18 L8 4 Z" fill="#ffb627" {O4}/></g>')

def sealion(x, y, s=1, flip=False):
    """a sea lion sitting up on its front flippers, facing left"""
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><path d="M60 0 Q140 -10 170 -40 Q150 10 60 20 Z" fill="#6a4a2a" {O}/>'
            f'<path d="M-40 0 Q-60 -120 -40 -200 Q-10 -240 30 -200 Q60 -100 90 0 Z" fill="#8a5a34" {O}/><path d="M-40 -10 l-50 10 l40 -40 Z" fill="#6a4a2a" {O}/>'
            f'<ellipse cx="-40" cy="-220" rx="42" ry="30" fill="#8a5a34" {O}/><ellipse cx="-78" cy="-212" rx="16" ry="12" fill="#6a4a2a"/>'
            + part("blink", f'<circle cx="-46" cy="-228" r="7" fill="{K}"/>') + '</g>')

def soarbird(x, y, s=1, c="#ffffff", wing="#9aa3ad", flip=False):
    """a bird flying with its wings spread (seen from below-front), head and beak turned to the left"""
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">' + part("flap", f'<path d="M-20 -6 Q-100 -90 -190 -60 Q-120 -30 -30 24 Z" fill="{wing}" {O}/>', "100% 50%")
            + part("flapR", f'<path d="M20 -6 Q100 -90 190 -60 Q120 -30 30 24 Z" fill="{wing}" {O}/>', "0% 50%")
            + f'<path d="M30 10 L90 0 L80 40 Z" fill="{wing}" {O4}/><ellipse cx="0" cy="10" rx="60" ry="30" fill="{c}" {O}/><circle cx="-56" cy="-10" r="26" fill="{c}" {O}/>'
            + part("blink", f'<circle cx="-62" cy="-16" r="6" fill="{K}"/>') + f'<path d="M-80 -12 L-108 -2 L-80 4 Z" fill="#ffb627" stroke="{K}" stroke-width="3"/></g>')

def ground(c="#8bd46a", gy=470, sky="#cfeeff", sun_at=(520, 80)):
    return f'<rect width="600" height="600" fill="{sky}"/>' + (sun(*sun_at, 36) if sun_at else "") + part("drift", cloud(130, 80, .5)) + f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="{c}" {O}/>'

def underwater(top="#5ac8f5", deep="#2f86d0"):
    rays = "".join(f'<path d="M{x} 0 L{x - 60} 600 H{x - 20} Z" fill="#fff" opacity=".12"/>' for x in (120, 300, 480))
    return (f'<rect width="600" height="600" fill="{deep}"/><rect width="600" height="260" fill="{top}" opacity=".6"/>' + rays
            + f'<path d="M-10 540 Q150 510 300 540 T610 530 V610 H-10 Z" fill="#f2d79a" {O}/>'
            + part("drift", "".join(f'<circle cx="{bx}" cy="{by}" r="{br}" fill="#fff" fill-opacity=".5" stroke="#fff" stroke-width="2"/>' for bx, by, br in ((90, 300, 8), (110, 260, 5), (500, 200, 9), (520, 160, 6)))))

def kelp(x, y, h=220):
    return part("tilt", f'<path d="M{x} {y} q-30 -{h / 4} 0 -{h / 2} q30 -{h / 4} 0 -{h / 2}" fill="none" stroke="#2f9f6a" stroke-width="16" stroke-linecap="round"/>', "50% 100%")

def nbadge(x, y, label, c="#7c4dff"):
    return f'<circle cx="{x}" cy="{y}" r="28" fill="{c}" {O4}/><text x="{x}" y="{y + 10}" text-anchor="middle" font-size="{30 if len(label) < 3 else 16}" fill="#fff" {FONT}>{label}</text>'

def soil(gy=300):
    return (f'<rect width="600" height="600" fill="#cfeeff"/>' + sun(520, 70, 32) + f'<rect y="{gy}" width="600" height="320" fill="#8a5a34" {O}/>'
            + f'<path d="M-10 {gy} Q300 {gy - 16} 610 {gy}" fill="none" stroke="#5bbf4a" stroke-width="22"/>' + "".join(f'<circle cx="{px}" cy="{py}" r="{pr}" fill="#6a4426"/>' for px, py, pr in ((80, 380, 10), (240, 520, 8), (420, 430, 12), (530, 560, 9), (330, 360, 7))))

P = {}
# cover: legs (crab on the sand), wings (a gull flying), fins (fish in the water) and flippers (a seal on a rock)
P["cover"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(510, 80, 36) + f'<rect y="300" width="600" height="300" fill="#3f9ae0"/>' + waves(300)
    + f'<path d="M-10 470 Q200 440 360 600 H-10 Z" fill="#f2d79a" {O}/>' + f'<path d="M380 470 Q470 420 560 470 L580 520 H370 Z" fill="#9aa3ad" {O}/>'
    + seal(470, 470, .55, flip=True) + part("tilt", fish(300, 400, .45, "#ffb627", "#ff7a1a"), "50% 50%") + ant(130, 540, 1.3)
    + soarbird(250, 150, .7))

# p3 Introduction: animals move in many ways, with different body parts to help them move (dolphins swimming)
P["p3"] = svg("#2f86d0", underwater() + kelp(70, 560, 260) + kelp(540, 560, 220)
    + part("tilt", A.dolphin(300, 260, .8), "50% 50%") + part("tilt", A.dolphin(250, 420, .6, flip=True), "50% 50%"))

# p4 On Land: most land animals have legs, and different numbers of legs (2, 4, 6, 8, many)
P["p4"] = svg("#e9f7e0", ground("#a8dc7a", 440, "#e9f7e0", None) + person("zoe", 90, 590, .4, "excited", wave="both") + fox(260, 580, .55)
    + ant(410, 560, 1.2) + spider(520, 460, .6) + centipede(330, 360, .5)
    + nbadge(90, 330, "2") + nbadge(260, 420, "4", "#ef4b3c") + nbadge(420, 470, "6", "#3fbf7f") + nbadge(540, 360, "8", "#2f9be1") + nbadge(200, 300, "many", "#ff8a1f"))

# p5 horses have long legs to run fast; frogs have long back legs to leap
P["p5"] = svg("#d8f2ff", ground("#8bd46a", 430, "#d8f2ff") + f'<ellipse cx="460" cy="560" rx="150" ry="40" fill="#5ab8e6" {O}/>'
    + horse(170, 450, .65) + part("bob", frog(480, 340, .6, arms="up"), "50% 50%") + f'<path d="M380 560 Q420 400 465 360" fill="none" stroke="#fff" stroke-width="6" stroke-dasharray="4 14" stroke-linecap="round"/>')

# p6 some animals have no legs; they slide their bodies to move (worms in the soil, a snake on top)
P["p6"] = svg("#cfeeff", soil(300) + snake(320, 290, .7) + worm(140, 430, .9) + worm(420, 500, .8, "#ff9fb0") + worm(230, 560, .7))

# p7 In the Air: birds, bats and many insects use wings to fly; two wings or four wings
P["p7"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(520, 80, 34) + part("drift", cloud(140, 110, .55) + cloud(430, 420, .5))
    + soarbird(280, 250, .9, "#7a4a24", "#5a3418") + flybat(120, 430, .7) + monarch(470, 300, .7, 10) + dragonfly(430, 520, .6))

# p8 Do You Know? Flying squirrels do not really fly; they glide, or fall slowly
P["p8"] = svg("#2a3a6a", f'<rect width="600" height="600" fill="#2a3a6a"/>' + moon(300, 90, 36) + part("twinkle", stars([(80, 80, .5), (520, 60, .6), (450, 160, .4)], "#fff36b"))
    + f'<rect x="20" y="120" width="60" height="500" fill="#7a4a24" {O}/><rect x="520" y="200" width="60" height="420" fill="#7a4a24" {O}/>'
    + blob([(50, 120, 80), (110, 160, 60)], "#3f8a3a", w=6) + blob([(550, 200, 80), (490, 230, 60)], "#3f8a3a", w=6)
    + f'<path d="M110 220 Q300 260 470 400" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="4 14" stroke-linecap="round" opacity=".7"/>'
    + part("bob", glider(300, 300, 1.1, flip=True), "50% 50%"))

# p9 chicks can't fly until they grow strong feathers
P["p9"] = svg("#fff6c8", ground("#8bd46a", 450, "#fff6c8") + hen(140, 520, .8) + chick(330, 560, 1, flip=True, flapping=True) + chick(450, 570, .8) + chick(540, 560, .7, flip=True))

# p10 animal wings come in many shapes and sizes
P["p10"] = svg("#e8f6ff", f'<rect width="600" height="600" fill="#e8f6ff"/>' + part("drift", cloud(300, 80, .5))
    + flybat(150, 200, .8) + monarch(450, 200, .8) + owl_flying(160, 440, .8) + bee(450, 450, 1.2))

# p11 In Water: fish use fins and tails to move through the water
P["p11"] = svg("#2f86d0", underwater() + kelp(80, 560, 240) + kelp(520, 560, 280)
    + part("tilt", fish(300, 300, 1.1, "#ffb627", "#ff7a1a"), "50% 50%") + part("tilt", fish(170, 460, .5, "#ff5fa2", "#ffd23f", flip=True), "50% 50%") + part("tilt", fish(450, 470, .45, "#3fbf7f", "#bff07a"), "50% 50%"))

# p12 whales have fins and flippers; seals, sea lions and sea turtles only have flippers
P["p12"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + f'<rect y="200" width="600" height="400" fill="#2f86d0"/>' + waves(200)
    + whale(320, 330, .7) + f'<path d="M-10 600 L-10 470 Q120 440 220 480 L250 600 Z" fill="#9aa3ad" {O}/>' + seal(110, 500, .45) + sealion(230, 560, .4)
    + part("tilt", sea_turtle(470, 500, .7), "50% 50%"))

# p13 penguins have flippers instead of wings; they swim to hunt fish; on land they walk or slide on their bellies
P["p13"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/><rect y="380" width="600" height="230" fill="#2f86d0"/>' + waves(380)
    + f'<path d="M-10 380 L-10 260 Q200 230 360 300 L400 380 Z" fill="#ffffff" {O}/>' + penguin(80, 280, .5) + f'<g transform="rotate(25 230 300)">{penguin(230, 300, .45)}</g>'
    + part("tilt", f'<g transform="rotate(-70 420 500)">{penguin(420, 500, .45)}</g>', "50% 50%") + part("tilt", fish(530, 480, .3, "#c9d3df", "#ffffff", flip=True), "50% 50%"))

# p14 some water animals have webbed feet; webbed feet help animals swim better
P["p14"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/><rect y="260" width="600" height="340" fill="#5ab8e6"/>' + waves(260)
    + webfoot(240, 375, .35) + webfoot(290, 380, .35) + duck(260, 300, .9) + duck(470, 330, .45, baby=True) + duck(80, 350, .45, flip=True, baby=True)
    + part("drift", f'<path d="M300 520 q30 -14 60 0 M470 560 q30 -14 60 0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'))

# p15 Conclusion: watch how animals move; think about how you move, too!
P["p15"] = svg("#e9f7e0", ground("#8bd46a", 450, "#e9f7e0") + tree(540, 460, .6)
    + soarbird(400, 150, .45, "#2f9be1", "#1f6fb0") + duck(470, 590, .4, flip=True)
    + person("ben", 140, 590, .52, "excited", wave="both") + person("mia", 300, 590, .48, "happy", wave=True))

# p16 Do You Know? Monkeys are great climbers; other land animals are not; can you imagine an elephant in a tree?
little_eleph = f'<g transform="translate(450 140) scale(.22)">{elephant(0, 0, 1, spray=False)}</g><path d="M380 150 H520" stroke="#7a4a24" stroke-width="10" stroke-linecap="round"/>'
P["p16"] = svg("#e9f7e0", ground("#c9e8a0", 470, "#e9f7e0", None) + f'<rect x="80" y="160" width="60" height="330" fill="#7a4a24" {O}/><path d="M140 250 L280 210" stroke="{K}" stroke-width="26" stroke-linecap="round"/><path d="M140 250 L280 210" stroke="#7a4a24" stroke-width="16" stroke-linecap="round"/>'
    + blob([(110, 140, 90), (220, 170, 70), (40, 200, 60)], "#4caa3a", w=6) + monkey(250, 300, .6, arms="up")
    + think(450, 140, 200, 140, little_eleph, head=(400, 330)) + elephant(400, 590, .6, spray=False))

save("legs-wings-fins-and-flippers", P)

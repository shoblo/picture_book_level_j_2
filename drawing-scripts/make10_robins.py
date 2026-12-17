"""Why Robins Hop — new pictures for Picture books 10th part 2 (our own drawings, not the book's).
From the shared library: owl, hen, fox, birdie (recoloured as the robin, crow, sparrow, woodpecker and parrot),
worm, tree, bush, hills, sun, cloud, flower, sparkle, heart.
New: a hummingbird hovering at a long orange flower, a red woodpecker cap, a tree stump, three-toed walking
tracks and paired hopping tracks, an owl's cave in the rocks.
Moving parts: eyes blink, wings flap, tails wag, leaves drift. The sun never moves."""
from b10lib import *

_BILLY = borrow10("make8_billy.py", ["owl_sleep", "sleepy_eyes"], owl=owl)
owl_sleep = _BILLY["owl_sleep"]


def robin(x, y, s=1, flip=False, fly=False):
    return birdie(x, y, s, "#3d4a6a", "#e8503a", flip=flip, fly=fly, beak="#ffd23f")


def crow(x, y, s=1, flip=False):
    return birdie(x, y, s, "#2b2b30", "#4a4a55", flip=flip, beak="#3d3d3d")


def sparrow(x, y, s=1, flip=False):
    return birdie(x, y, s, "#a8784a", "#e8d4b0", flip=flip, beak="#6b4a33")


def parrot(x, y, s=1, flip=False):
    return birdie(x, y, s, "#3fae49", "#ef4b3c", flip=flip, beak="#ffd23f")


def woodpecker(x, y, s=1, flip=False):
    cap = f'<path d="M-30 -50 Q0 -80 30 -50 Q0 -40 -30 -50 Z" fill="#d9302a" {O4}/>'
    return birdie(x, y, s, "#2b2b30", "#fbfbf6", flip=flip, beak="#6b6b6b", hat=cap)


def hummingbird(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">'
            + part("flap", f'<path d="M-10 -20 Q-60 -110 -20 -120 Q10 -70 6 -20 Z" fill="#9be08a" {O4}/>', "100% 100%")
            + f'<ellipse cx="0" cy="0" rx="40" ry="26" fill="#9a5ad9" {O}/><path d="M-36 0 L-80 20 L-70 -4 Z" fill="#3fae49" {O4}/>'
            f'<circle cx="34" cy="-20" r="20" fill="#3fae49" {O4}/><path d="M50 -22 L110 -14" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'
            + part("blink", f'<circle cx="40" cy="-24" r="4" fill="{K}"/>') + '</g>')


def trumpetflower(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 Q-20 80 -10 160" fill="none" stroke="#3f8f3a" stroke-width="8"/>'
            f'<path d="M0 0 L60 -30 L70 10 Z" fill="#ff8a1f" {O4}/><path d="M60 -30 Q90 -40 80 -10 Q90 20 70 10 Z" fill="#ffb347" {O4}/></g>')


def walktracks(pts, c="#6b4a33"):
    """three-toed tracks one after the other"""
    return "".join(f'<path d="M{x} {y} l-12 -18 M{x} {y} l0 -22 M{x} {y} l12 -18 M{x} {y} l0 8" stroke="{c}" stroke-width="4" stroke-linecap="round"/>' for x, y in pts)


def hoptracks(pts, c="#6b4a33"):
    """pairs of tracks side by side (a hopping bird)"""
    return walktracks([(x, y - 14) for x, y in pts] + [(x, y + 14) for x, y in pts], c)


def meadow(gy=440, sun_=True):
    return (f'<rect width="600" height="600" fill="#cfeaff"/>' + (sun(510, 90, 40) if sun_ else "") + cloud(160, 80, .8)
            + hills(gy) + f'<rect y="{gy + 40}" width="600" height="{600 - gy - 40}" fill="#8bd46a"/>')


def woodsedge(gy=450):
    return (f'<rect width="600" height="600" fill="#cfeaff"/>' + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#8bd46a" {O}/>'
            + f'<rect x="70" y="120" width="70" height="{gy - 110}" fill="#8a5a34" {O}/>' + bush(240, gy + 10, 1.1, "#3f9a3f"))


def stump(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 L-40 -260 L-10 -280 L10 -250 L40 -270 L50 0 Z" fill="#8a6a4a" {O}/></g>'


def cave():
    return (f'<rect width="600" height="600" fill="#cfeaff"/>' + sun(530, 90, 44) + f'<path d="M0 600 V120 Q200 40 420 100 Q480 300 460 600 Z" fill="#9aa3ad" {O}/>'
            + f'<ellipse cx="250" cy="330" rx="150" ry="120" fill="#4a4a50" {O}/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="50" ry="30" fill="#b8c0c8" {O4}/>' for x, y in ((90, 520), (230, 500), (380, 520), (150, 470))))


P = {}

# cover: the fox peeks at a robin and its tracks
P["cover"] = svg("#cfeaff", woodsedge() + fox(130, 520, .55, sit=True) + robin(470, 560, 1) + walktracks([(100, 590), (180, 575), (260, 590), (340, 575), (410, 585)]))

# p3 Once, many years ago, all the birds of the world met together. They had a problem ... foxes began to chase robins.
P["p3"] = svg("#cfeaff", meadow() + owl(300, 470, .8) + hen(150, 560, .7) + crow(80, 470, .6) + parrot(460, 470, .6, flip=True) + robin(420, 570, .7)
    + sparrow(230, 580, .5) + woodpecker(540, 560, .55, flip=True))

# p4 One day, a fox followed the tracks of a chicken. Or so it thought. The tracks really belonged to a robin.
P["p4"] = svg("#cfeaff", woodsedge() + fox(150, 520, .55, sit=True) + robin(480, 560, 1) + walktracks([(140, 590), (220, 575), (300, 590), (380, 575)]))

# p5 Chickens knew to run from foxes. Robins did not. So the fox easily chased the robins. The robins were tired of being chased.
P["p5"] = svg("#cfeaff", woodsedge() + hen(500, 580, 1, flip=False) + lines(380, 520, 3, 180, 40) + fox(260, 560, .45, flip=True) + robin(90, 560, .7, flip=True))

# p6 All the birds met. They wanted to protect robins from foxes. They needed a plan. Owl asked, "What can be done?"
P["p6"] = svg("#cfeaff", woodsedge() + owl(200, 480, 1.1) + robin(460, 560, 1, flip=True))

# p7 Woodpecker said, "Let robins fly all the time. Or make them stay in the trees."
P["p7"] = svg("#cfeaff", f'<rect width="600" height="600" fill="#cfeaff"/>' + stump(150, 600, 1.4) + woodpecker(260, 360, 1.4) + robin(480, 220, .6, fly=True))

# p8 Crow did not like this plan. He knew that robins ate worms from the dirt. "Robins must walk on the ground."
P["p8"] = svg("#cfeaff", meadow(sun_=False) + parrot(110, 400, .9) + f'<rect x="-20" y="150" width="50" height="340" fill="#8a5a34" {O}/><rect x="20" y="400" width="200" height="20" rx="8" fill="#8a5a34" {O4}/>' + crow(400, 560, 1.4, flip=True) + worm(180, 560, 1))

# p9 Hummingbird said, "Let robins eat from flowers." "That won't work either," said Sparrow. "Robins don't have the proper beaks."
P["p9"] = svg("#cfeaff", f'<rect width="600" height="600" fill="#cfeaff"/>' + trumpetflower(80, 260, 1.4) + hummingbird(300, 270, 1.5, flip=True) + sparrow(480, 560, 1.1, flip=True))

# p10 The birds thought. They talked, and they thought some more.
P["p10"] = svg("#cfeaff", f'<rect width="600" height="600" fill="#cfeaff"/><rect y="500" width="600" height="110" fill="#8bd46a" {O}/>' + owl(300, 420, .8)
    + hen(70, 580, .7) + crow(180, 580, .6) + robin(300, 590, .55) + sparrow(420, 590, .55, flip=True) + parrot(530, 575, .6, flip=True))

# p11 Finally, Owl said, "Let robins hop on both feet."
P["p11"] = svg("#cfeaff", woodsedge() + owl(330, 450, 1.25) + robin(530, 580, .7, flip=True))

# p12 "Robins' tracks will not look like chickens' tracks if they hop," Owl said.
P["p12"] = svg("#cfeaff", f'<rect width="600" height="600" fill="#cfeaff"/><rect y="420" width="600" height="190" fill="#c9a06a" {O}/>' + owl(130, 400, .9)
    + walktracks([(280, 470), (360, 490), (440, 470), (520, 490)]) + hoptracks([(300, 560), (390, 560), (480, 560)]))

# p13 "Good, good!" cried all the birds. They flapped their wings with joy.
P["p13"] = svg("#cfeaff", meadow() + owl(300, 460, .8) + robin(200, 300, .8, fly=True) + hen(140, 590, .8) + crow(90, 430, .6, flip=False)
    + hummingbird(500, 230, .9, flip=True) + parrot(490, 500, .7, flip=True))

# p14 Chickens would walk with one foot after the other. Robins would hop. Foxes would not get confused.
P["p14"] = svg("#cfeaff", meadow() + hen(250, 520, 1) + walktracks([(60, 520), (130, 540), (200, 520)]) + robin(380, 590, .8) + hoptracks([(300, 590), (220, 590)]))

# p15 Owl was glad she could help the robins. Now, she could sleep.
P["p15"] = svg("#cfeaff", cave() + owl_sleep(250, 430, .9) + zzz(400, 220, .9))

# p16 From that day on, foxes only chased chickens. Robins could search the dirt for worms in peace.
P["p16"] = svg("#cfeaff", meadow() + robin(250, 560, 1.3) + worm(410, 570, 1) + hoptracks([(80, 580), (150, 580)]) + flower(90, 470, .8, "#ff8a1f"))

save("why-robins-hop", P)

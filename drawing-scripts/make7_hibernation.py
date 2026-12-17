"""Hibernation — new pictures for Picture books 7th.
Winter and the animals that sleep through it: a deer nibbling a bare twig in the snow, a hedgehog curled up in
a leafy hollow, a brown bear breathing slowly in its den (a slow heart beats beside it), a raccoon feasting in
autumn, a snake and a lizard tucked into a burrow, a dormouse in its grass nest safe from the cold and from a
hungry fox, a chart of hibernating animals, and a bear, a raccoon and a skunk waking up in spring.
The raccoon is borrowed from make_woodsyband.py and the brown lizard from make5_nolily.py.
Moving parts: eyes blink, snow twinkles, Zzz drifts, the heart pulses (bob), tails wag."""
from b7lib import *

raccoon = borrow7("make_woodsyband.py", ["raccoon"])["raccoon"]
lizard = borrow7("make5_nolily.py", ["lizard"])["lizard"]

BEAR = ("#7a4f30", "#a8784f", "#4a2f1c")

def sleepbear(x, y, s=1, sleep=True):
    """a brown bear curled up asleep, bottom at y (round ears and a big muzzle, so it reads as a bear)"""
    c, soft, dark = BEAR
    eyes = (f'<path d="M-30 -96 q10 8 20 0 M14 -96 q10 8 20 0" fill="none" stroke="{K}" stroke-width="5"/>' if sleep else
            part("blink", f'<circle cx="-20" cy="-98" r="7" fill="{K}"/><circle cx="24" cy="-98" r="7" fill="{K}"/>', "50% 50%"))
    return (f'<g transform="translate({x} {y}) scale({s})">' + shadow(0, 2, 150)
            + f'<ellipse cx="20" cy="-60" rx="150" ry="62" fill="{c}" {O}/><ellipse cx="110" cy="-20" rx="44" ry="22" fill="{c}" {O4}/><ellipse cx="-40" cy="-16" rx="50" ry="20" fill="{c}" {O4}/>'
            + f'<circle cx="-60" cy="-140" r="22" fill="{c}" {O}/><circle cx="40" cy="-140" r="22" fill="{c}" {O}/><circle cx="-60" cy="-140" r="10" fill="{soft}"/><circle cx="40" cy="-140" r="10" fill="{soft}"/>'
            + f'<ellipse cx="-10" cy="-96" rx="70" ry="58" fill="{c}" {O}/><ellipse cx="0" cy="-70" rx="34" ry="24" fill="{soft}" {O4}/><ellipse cx="0" cy="-80" rx="12" ry="8" fill="{K}"/>' + eyes + '</g>')

def snowscape(gy=430, sky="#dbe8f6"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" stroke="{K}" stroke-width="2"/>' for x, y in ((60, 80), (200, 50), (340, 110), (480, 60), (560, 170), (130, 200), (420, 230))))
            + f'<path d="M-10 {gy} Q300 {gy - 30} 610 {gy} V610 H-10 Z" fill="#fff" {O}/>')

def bare(x, y, s=1):
    br = "M0 0 V-220 M0 -120 L-100 -200 M0 -160 L110 -250 M0 -220 L-30 -300 M0 -220 L40 -310"
    return f'<g transform="translate({x} {y}) scale({s})"><path d="{br}" stroke="{K}" stroke-width="30" fill="none" stroke-linecap="round"/><path d="{br}" stroke="#6b4a30" stroke-width="18" fill="none" stroke-linecap="round"/></g>'

def underground(top=300):
    """a cut-away view: snowy ground above, brown soil below"""
    return (f'<rect width="600" height="600" fill="#dbe8f6"/><rect y="{top}" width="600" height="{600 - top}" fill="#8a5a33"/><path d="M-10 {top} Q300 {top - 20} 610 {top} V{top + 30} Q300 {top + 10} -10 {top + 30} Z" fill="#fff" {O}/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#7a4a28"/>' for x, y, r in ((60, 380, 12), (520, 400, 16), (300, 560, 14), (100, 540, 10), (560, 540, 12))))

def den(x, y, rx=200, ry=110):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#5a3a20" {O}/><ellipse cx="{x}" cy="{y + ry * .5:.0f}" rx="{rx * .8:.0f}" ry="{ry * .35:.0f}" fill="#c9a24a"/>'

def zz(x, y, s=1):
    return part("drift", text(x, y, "Z z z", 40 * s, "#7c4dff"))

def heartbeat(x, y):
    return part("bob", heart(x, y, .6, cls="")) + f'<path d="M{x - 80} {y + 70} h40 l10 -20 l14 40 l10 -20 h46" fill="none" stroke="#ef3b2c" stroke-width="5"/>'

def calendar(x, y):
    return (f'<g transform="translate({x} {y})"><rect x="-70" y="-60" width="140" height="120" rx="8" fill="#fff" {O4}/><rect x="-70" y="-60" width="140" height="30" rx="8" fill="#ef4b3c" {O4}/>'
            + "".join(f'<path d="M{-50 + c * 24} {-14 + r * 22} l8 8 l12 -14" fill="none" stroke="#3fbf7f" stroke-width="4"/>' for r in range(3) for c in range(5)) + '</g>')

def feast(x, y):
    return (f'<ellipse cx="{x}" cy="{y}" rx="110" ry="24" fill="#c98a4b" {O4}/>' + "".join(f'<circle cx="{x + dx}" cy="{y - 14 + dy}" r="14" fill="{c}" {O4}/>' for dx, dy, c in ((-70, 0, "#7c2a8a"), (-44, -10, "#7c2a8a"), (-20, 0, "#ef3b2c"), (60, -4, "#ffd23f"), (80, 4, "#ef3b2c")))
            + fish(x + 10, y - 20, .35, "#9fb3c8", "#dfe8f0"))

def dormouse(x, y, s=1):
    return curlcat(x, y, s, "#d9a35a", "#f6dcb0", "#a8692f", sleep=True)

def grassnest(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="120" ry="70" fill="#c9b45a" {O}/>' + "".join(f'<path d="M{dx} 40 Q{dx + 20} -10 {dx + 40} -50" fill="none" stroke="#9a8a3a" stroke-width="5"/>' for dx in range(-110, 90, 30)) + '</g>'

def skunk(x, y, s=1, flip=False):
    """a black skunk with a white stripe, sitting, front view (A.critter cat recoloured), feet at x,y"""
    g = A.critter(0, 0, 1, "cat", [("#ff9f43", "#2b2b38"), ("#ffe0bd", "#4a4a58"), ("#d9782a", "#1a1a24")])
    return (f'<g transform="translate({x} {y}) scale({s * (-1 if flip else 1)} {s})">' + part("wag", f'<path d="M50 -40 Q170 -60 150 -200 Q120 -150 60 -90 Z" fill="#2b2b38" {O}/><path d="M80 -60 Q150 -90 140 -180" fill="none" stroke="#fff" stroke-width="16"/>', "0% 100%")
            + g + f'<path d="M0 -276 Q-4 -250 0 -226" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/></g>')

def panel(x, y, w, h, bg, inner, cid):
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16"/></clipPath><g clip-path="url(#{cid})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>{inner}</g>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="none" {O}/>')

P = {}
# cover: a brown bear asleep in its snug den under the snow
P["cover"] = svg("#dbe8f6", underground(260) + pine(80, 260, .5) + pine(520, 260, .55) + den(300, 430, 220, 120) + sleepbear(300, 500, 1.15) + zz(430, 340))

# p3 no food in winter: a deer stretches for a bare twig in the deep snow
P["p3"] = svg("#dbe8f6", snowscape() + bare(420, 450, 1.1) + pine(80, 430, .5) + deer(260, 540, .8))

# p4 hibernating is like a deep sleep that can last for weeks: a hedgehog curled in a leafy hollow
P["p4"] = svg("#e8dcc8", f'<rect width="600" height="600" fill="#e8dcc8"/><ellipse cx="300" cy="380" rx="260" ry="200" fill="#5a3a20" {O}/>'
    + f'<ellipse cx="300" cy="480" rx="220" ry="70" fill="#c9783a"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="12" fill="{c}" stroke="{K}" stroke-width="3" transform="rotate({x % 60} {x} {y})"/>' for x, y, c in ((140, 470, "#ef8a1f"), (210, 500, "#ffd23f"), (400, 500, "#ef4b3c"), (460, 470, "#ef8a1f"), (300, 520, "#c9583a")))
    + hedgehog(300, 470, 1.2) + zz(420, 300) + calendar(500, 110))

# p5 breathing slowly, the heart beating slower, not eating: the bear asleep, a slow heartbeat beside it
P["p5"] = svg("#dbe8f6", underground(220) + den(260, 420, 230, 130) + sleepbear(260, 500, 1.2) + heartbeat(500, 380)
    + part("drift", f'<path d="M150 400 q-20 -10 -40 0" fill="none" stroke="#fff" stroke-width="6"/>') + f'<g transform="translate(500 520)"><circle r="40" fill="#fff" {O4}/>' + fish(0, 0, .3, "#9fb3c8") + f'<path d="M-28 28 L28 -28" stroke="#ef3b2c" stroke-width="8"/></g>')

# p6 how do they stay alive?  a raccoon eats lots of food in the autumn, before winter comes
P["p6"] = svg("#ffe9c4", f'<rect width="600" height="600" fill="#ffe9c4"/>' + tree(480, 440, .9, "#ff8a1f") + f'<rect y="440" width="600" height="160" fill="#c9b45a"/><path d="M0 440 H600" stroke="{K}" stroke-width="6"/>'
    + raccoon(220, 560, .8) + feast(400, 560))

# p7 living off their fat in a safe place: a snake and a lizard asleep in a burrow
P["p7"] = svg("#dbe8f6", underground(220) + f'<path d="M420 220 Q440 300 380 360" fill="none" stroke="#5a3a20" stroke-width="60"/>' + den(300, 440, 230, 110)
    + snake(250, 470, .5) + lizard(380, 500, .9, "#c9783a") + zz(470, 360, .8))

# p8 safe from the cold and from hungry animals: a dormouse asleep in its nest; a fox sniffs above the snow
P["p8"] = svg("#dbe8f6", underground(260) + fox(150, 250, .45) + part("bob", text(260, 120, "?", 60, "#7c4dff")) + grassnest(330, 450, 1.2) + dormouse(330, 480, .7) + zz(460, 360, .7))

# p9 hibernating animals: snakes and frogs, turtles and mice, squirrels and bats
P["p9"] = svg("#fff8e8", f'<rect width="600" height="600" fill="#fff8e8"/>'
    + panel(10, 10, 285, 185, "#d7efc8", snake(150, 130, .45), "h1") + panel(305, 10, 285, 185, "#d7efc8", frog(447, 175, .5), "h2")
    + panel(10, 205, 285, 185, "#cfeaff", tortoise(150, 360, .6), "h3") + panel(305, 205, 285, 185, "#ffe9c4", mouse(447, 365, .7), "h4")
    + panel(10, 400, 285, 190, "#e6f7e0", squirrel(150, 570, .6), "h5") + panel(305, 400, 285, 190, "#3b2f6b", part("flap", flybat(447, 490, .6)), "h6"))

# p10 spring: the bear, a raccoon and a skunk wake up among the new flowers
P["p10"] = svg("#e0f4ff", yard("#e0f4ff", 440) + sun(90, 90, 44, True) + den(470, 470, 120, 70)
    + biped(470, 560, .55, "bear", ((-150, -330), (150, -330)), "sleepy", colors=("#7a4f30", "#a8784f", "#4a2f1c")) + raccoon(130, 580, .5) + skunk(290, 590, .45)
    + "".join(flower(x, 600, .45, c, 60) for x, c in ((40, "#ff5fa2"), (210, "#ffd23f"), (360, "#b06cff"), (570, "#ff5fa2"))))

save("hibernation", P)

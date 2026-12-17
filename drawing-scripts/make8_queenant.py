"""The Queen Ant's Birthday — new pictures for Picture books 8th.
The ants are ant8 from make8_ants.py, coloured orange (the queen is a big rust-red ant with a golden crown,
clear wings and a heart necklace), with their own tools: a clipboard, brooms, a shovel and a mud bucket.
The nest is drawn as cut-away rooms and tunnels in the soil; outside there are a sunflower, a picnic blanket
and an anthill.  In the end the food on the floor spells HAPPY BIRTHDAY.
Moving parts: legs march (bob), antennae wiggle (wag), eyes blink, Zzz and dust drift, balloons bob, the sun
spins, confetti twinkles."""
import random
from b8lib import *

_a = borrow8("make8_ants.py", ["ant8", "egg", "nest_bg", "tunnel", "room_"])
ant8, egg, nest_bg, tunnel, room_ = (_a[n] for n in ("ant8", "egg", "nest_bg", "tunnel", "room_"))

ANT, QUEEN = "#e8792a", "#c0442a"

def worker(x, y, s=.6, carry="", flip=False, jaws=False, rot=0):
    g = ant8(0, 0, 1, ANT, rot, jaws=jaws, carry=carry)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{g}</g>'

def queen(x, y, s=1, awake=False):
    wings = part("flap", f'<ellipse cx="-30" cy="-120" rx="70" ry="30" fill="#e8f6ff" fill-opacity=".85" {O4} transform="rotate(-20 -30 -120)"/>', "80% 100%")
    g = ant8(0, 0, 1, QUEEN, 0, big_head=True, crown=True)
    lids = "" if awake else f'<circle cx="58" cy="-70" r="11" fill="{QUEEN}"/><path d="M48 -70 q10 8 20 0" fill="none" stroke="{K}" stroke-width="4"/>'
    mouth = f'<ellipse cx="72" cy="-46" rx="8" ry="10" fill="#e05050" {O4}/>' if awake else ""
    neck = f'<path d="M28 -40 q10 10 20 0" fill="none" stroke="#ffd23f" stroke-width="4"/><path d="M38 -34 l-5 -6 a3 3 0 0 1 5 -3 a3 3 0 0 1 5 3 Z" fill="#ff5fa2"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{wings}{g}{lids}{mouth}{neck}</g>'

def broom(rot=0):
    return f'<g transform="rotate({rot} 70 -80)"><path d="M70 -150 L90 -20" stroke="#a0683a" stroke-width="8"/><path d="M76 -30 L104 -30 L112 10 L70 10 Z" fill="#f2c46a" {O4}/></g>'

def shovel():
    return f'<path d="M60 -150 L80 -30" stroke="#a0683a" stroke-width="8"/><path d="M66 -40 Q80 -50 94 -38 L98 0 Q82 10 70 -2 Z" fill="#b8c0ca" {O4}/>'

def clipboard():
    return f'<rect x="60" y="-170" width="60" height="76" rx="6" fill="#a0683a" {O4}/><rect x="68" y="-160" width="44" height="58" fill="#fff"/><path d="M74 -148 h32 M74 -136 h32 M74 -124 h24" stroke="#7c4dff" stroke-width="3"/>'

def mudbucket():
    return f'<path d="M50 -110 L56 -60 H96 L102 -110 Z" fill="#2f9be1" {O4}/><ellipse cx="76" cy="-110" rx="26" ry="8" fill="#7a4e2a" {O4}/><path d="M50 -110 Q76 -150 102 -110" fill="none" stroke="{K}" stroke-width="4"/>'

def cookie(x=60, y=-120, r=34):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e0a860" {O4}/>' + "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="5" fill="#5a3a24"/>' for dx, dy in ((-12, -8), (10, -14), (0, 10), (14, 8)))

def grapes(x=60, y=-130):
    return "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="12" fill="#7c4dff" {O4}/>' for dx, dy in ((-12, -10), (12, -10), (0, 6), (-12, 20), (12, 20), (0, 34))) + f'<path d="M{x} {y - 22} v-14" stroke="#3fae49" stroke-width="5"/>'

def cheese(x=40, y=-110):
    return f'<path d="M{x} {y + 30} V{y - 10} L{x + 70} {y - 34} L{x + 80} {y - 10} V{y + 30} Z" fill="#ffd23f" {O4}/><circle cx="{x + 24}" cy="{y + 10}" r="7" fill="#f2b81f" stroke="{K}" stroke-width="2"/><circle cx="{x + 54}" cy="{y + 4}" r="5" fill="#f2b81f" stroke="{K}" stroke-width="2"/>'

def seedcarry():
    return f'<ellipse cx="70" cy="-120" rx="16" ry="28" fill="#5a4a3a" {O4} transform="rotate(30 70 -120)"/><path d="M64 -140 l12 30" stroke="#e8e0d0" stroke-width="3"/>'

def leafcarry():
    return f'<path d="M20 -100 Q40 -190 130 -170 Q120 -110 20 -100 Z" fill="#5bbf4a" {O4}/><path d="M26 -104 Q70 -140 124 -166" stroke="#3f9a3a" stroke-width="3" fill="none"/>'

def soil(c="#c98d55"):
    r = random.Random(3)
    pebbles = "".join(f'<ellipse cx="{r.randint(10, 590)}" cy="{r.randint(20, 590)}" rx="{r.randint(6, 12)}" ry="{r.randint(4, 8)}" fill="#b07a46"/>' for _ in range(30))
    return f'<rect width="600" height="600" fill="{c}"/>' + pebbles

def bigroom(floor_y=520):
    """one big nest room filling the picture (a cut-away cave in the soil)"""
    return soil() + f'<path d="M30 {floor_y} Q20 120 300 90 Q580 120 570 {floor_y} Z" fill="#8a5a33" {O}/><path d="M30 {floor_y} H570" stroke="{K}" stroke-width="5"/><rect x="30" y="{floor_y}" width="540" height="40" fill="#a0683a"/>'

def leafbed(x, y, w=260):
    return f'<path d="M{x - w / 2} {y} Q{x} {y - 60} {x + w / 2} {y} Q{x} {y + 20} {x - w / 2} {y} Z" fill="#5bbf4a" {O}/><path d="M{x - w / 2 + 20} {y} Q{x} {y - 30} {x + w / 2 - 20} {y}" fill="none" stroke="#3f9a3a" stroke-width="4"/>'

def eggs_pile(x, y):
    return "".join(egg(x + dx, y + dy, rot, 1.4) for dx, dy, rot in ((-60, 0, 10), (-30, -6, -10), (0, 2, 0), (30, -4, 14), (60, 2, -6), (-44, -22, 0), (-12, -24, 10), (20, -22, -8), (50, -20, 4)))

def outside(sky="#d8f2ff"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + sun(520, 70, 32) + cloud(150, 70, .7)
            + f'<path d="M-10 400 Q300 370 610 400 V610 H-10 Z" fill="#6fbf55" {O}/>')

def sunflower(x, y, s=1):
    petals = "".join(f'<ellipse cx="0" cy="-60" rx="18" ry="34" fill="#ffd23f" {O4} transform="rotate({a})"/>' for a in range(0, 360, 30))
    seeds = "".join(f'<circle cx="{dx}" cy="{dy}" r="4" fill="#3d2a1a"/>' for dx, dy in ((-14, -10), (0, -18), (14, -8), (-8, 8), (10, 10), (0, 0)))
    return (f'<path d="M{x} {y} V{y - 300 * s}" stroke="{K}" stroke-width="{18 * s}"/><path d="M{x} {y} V{y - 300 * s}" stroke="#3fae49" stroke-width="{10 * s}"/>'
            + f'<path d="M{x} {y - 120 * s} q-60 -10 -80 30 q50 10 80 -30 Z" fill="#5bbf4a" {O4}/>'
            + f'<g transform="translate({x} {y - 300 * s}) scale({s})">{petals}<circle r="44" fill="#8a5226" {O4}/>{seeds}</g>')

def fly_x(x, y, s=1):
    """a little fly lying on its back"""
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-10" rx="18" ry="12" fill="#3d4651" {O4}/><ellipse cx="-10" cy="-26" rx="10" ry="6" fill="#e8f6ff" {O4}/><ellipse cx="10" cy="-26" rx="10" ry="6" fill="#e8f6ff" {O4}/><path d="M-8 0 l-4 8 M0 0 v8 M8 0 l4 8" stroke="{K}" stroke-width="3"/></g>'

def blanket():
    sq = "".join(f'<rect x="{x}" y="{y}" width="60" height="40" fill="#ef4b3c" opacity=".85"/>' for i, x in enumerate(range(-10, 620, 60)) for j, y in enumerate(range(440, 620, 40)) if (i + j) % 2 == 0)
    return f'<path d="M-10 440 H610 V610 H-10 Z" fill="#fff" {O}/>' + sq

def anthill(x, y, w=380, h=200):
    return f'<path d="M{x - w / 2} {y} Q{x - w / 4} {y - h} {x} {y - h} Q{x + w / 4} {y - h} {x + w / 2} {y} Z" fill="#d9a066" {O}/><ellipse cx="{x}" cy="{y - h + 26}" rx="30" ry="14" fill="#5a3a1a"/>'

def beetle(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><ellipse cx="0" cy="-40" rx="56" ry="38" fill="#3f8a4a" {O}/><path d="M0 -78 V-2" stroke="{K}" stroke-width="4"/><circle cx="58" cy="-44" r="20" fill="#2b4a2e" {O4}/>'
            + "".join(f'<path d="M{lx} -10 l-10 14" stroke="{K}" stroke-width="5"/>' for lx in (-30, 0, 30)) + f'<circle cx="64" cy="-50" r="5" fill="#fff"/></g>')

def letters_food():
    """HAPPY BIRTHDAY spelled with crumbs, seeds and grapes on the floor"""
    out = ""
    for k, ch in enumerate("HAPPY"):
        out += text(130 + k * 80, 300, ch, 76, ["#e0a860", "#ffd23f", "#7c4dff", "#5bbf4a", "#a0683a"][k])
    for k, ch in enumerate("BIRTHDAY"):
        out += text(90 + k * 60, 400, ch, 64, ["#7c4dff", "#e0a860", "#ffd23f", "#5bbf4a", "#a0683a", "#ff5fa2", "#e0a860", "#7c4dff"][k])
    return out

def partyhat_(x, y, c):
    return f'<path d="M{x - 14} {y} L{x} {y - 40} L{x + 14} {y} Z" fill="{c}" {O4}/><circle cx="{x}" cy="{y - 42}" r="6" fill="#ffd23f" {O4}/>'

def confetti(seed=4, n=24):
    r = random.Random(seed)
    cols = ("#ff5fa2", "#ffd23f", "#2f9be1", "#5bbf4a", "#7c4dff")
    return part("twinkle", "".join(f'<rect x="{r.randint(20, 580)}" y="{r.randint(20, 220)}" width="10" height="16" fill="{cols[k % 5]}" transform="rotate({r.randint(0, 90)} 300 120)"/>' for k in range(n)))

P = {}
# cover: the queen asleep on her leaf bed with her eggs, Zzz
P["cover"] = svg("#c98d55", bigroom() + leafbed(300, 500, 400) + eggs_pile(180, 490) + queen(330, 480, 1.7) + part("drift", text(470, 200, "Z z z", 50, "#fff")))

# p3 today is a big day at the ant nest: it's the queen ant's birthday!
P["p3"] = svg("#dff3ff", nest_bg(300) + tunnel("M300 206 V296", 30) + tunnel("M300 296 Q240 340 170 400", 30) + tunnel("M300 296 Q380 360 450 440", 30) + room_(160, 430, 110, 60) + room_(450, 470, 110, 60)
    + queen(140, 470, .6) + worker(420, 500, .42) + worker(500, 500, .42, flip=True) + balloons([(480, 360, "#ff5fa2")], strings_to=(460, 450)))

# p4 the ants have many jobs to do before the queen wakes up; they will work together to surprise her
P["p4"] = svg("#c98d55", bigroom() + worker(170, 520, .7, clipboard()) + worker(430, 520, .7, flip=True) + worker(300, 500, .45))

# p5 some worker ants clean the nest; they use their six legs to make the rooms neat
dust = part("drift", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e8d0a8" {O4}/>' for x, y, r in ((250, 500, 10), (270, 480, 7), (440, 500, 9))))
P["p5"] = svg("#c98d55", bigroom() + worker(160, 520, .75, broom(20)) + worker(400, 520, .75, broom(-10), flip=True) + dust)

# p6 they fix cracks in the walls and dig to make the rooms bigger
crack = f'<path d="M540 330 l-20 30 l16 20 l-24 36" fill="none" stroke="#5a3a1a" stroke-width="6"/>'
P["p6"] = svg("#c98d55", bigroom() + crack + worker(450, 520, .6, mudbucket(), flip=True) + worker(200, 520, .75, shovel()) + f'<path d="M330 520 Q370 470 420 520 Z" fill="#a0683a" {O4}/>')

# p7 other workers look for food: tasty seeds, leaves and a few dead flies
P["p7"] = svg("#d8f2ff", outside() + sunflower(120, 520, 1.0) + worker(260, 560, .55, seedcarry()) + worker(400, 520, .55, leafcarry()) + fly_x(520, 560, 1.2) + fly_x(470, 580, 1.0))

# p8 they find a picnic with the queen's favourite foods: cookies, grapes and cheese
P["p8"] = svg("#d8f2ff", outside() + tree(500, 400, .8) + blanket() + worker(130, 560, .6, cookie()) + worker(300, 580, .6, grapes()) + worker(460, 570, .6, cheese()))

# p9 back home, the strongest ants guard the nest; they can use their large jaws to fight
P["p9"] = svg("#d8f2ff", outside() + anthill(300, 460, 420, 220) + worker(140, 560, .95, jaws=True) + worker(460, 560, .95, jaws=True, flip=True))

# p10 nothing will get by the ants on this special day (a beetle turns back)
P["p10"] = svg("#d8f2ff", outside() + sunflower(530, 420, .8) + anthill(260, 440, 360, 200) + worker(200, 520, .55, jaws=True) + worker(320, 520, .55, jaws=True, flip=True)
    + beetle(500, 560, .9, flip=True) + bubble(470, 330, "Oops!", 28))

# p11 the queen wakes from her nap — what a surprise!
P["p11"] = svg("#c98d55", bigroom() + leafbed(300, 500, 400) + eggs_pile(180, 490) + queen(330, 480, 1.7, awake=True) + soundword(450, 170, "Surprise!", 40))

# p12 what surprised her the most?  She never knew her children could spell! (HAPPY BIRTHDAY in food)
hats = "".join(worker(x, 590, .4, partyhat_(60, -90, c)) for x, c in ((80, "#ff5fa2"), (200, "#2f9be1"), (400, "#5bbf4a")))
P["p12"] = svg("#c98d55", bigroom(560) + letters_food() + hats + queen(520, 590, .55, awake=True) + confetti())

save("the-queen-ants-birthday", P)

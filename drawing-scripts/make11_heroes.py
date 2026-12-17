"""Heroes of September 11 — new pictures for Picture books 11th part 1 (the book is news photos; these are our own,
gentle drawings for a young child).  No planes, no burning towers and no hurt people are drawn: the pictures show
the helpers — office workers on the stairs, a wheelchair carried to safety, rescue dogs and a guide dog, firefighters,
paramedics with an ambulance, iron workers and a thank-you crowd — against a city with grey smoke clouds far away.
New: a stairwell with an EXIT sign, a wheelchair, a rescue-dog vest, a guide-dog harness and a white cane, safety
cones, a pile of grey concrete blocks and bent beams (ruins), a beam being cut with sparks, thank-you signs.
Borrowed, unchanged: fireman and hose_spray from make7_community.py; firewoman and smoke from make7_firefighters.py;
firetruck from make5_caretakers.py; ambulance from make9b_help.py (through borrow11file).
From the shared library: person, standdog, sniffer, runpup, hardhat, vest, skyline, cone, heart, stars, cloud.
Moving parts: eyes blink, dogs' tails wag, smoke drifts, sparks and stars twinkle, wheels spin.
The sun never moves (there is none: a grey day)."""
from b11lib import *

fireman = borrow11file("make7_community.py", ["fireman"])["fireman"]
_F = borrow11file("make7_firefighters.py", ["firewoman", "smoke"])
firewoman, smoke = _F["firewoman"], _F["smoke"]
firetruck = borrow11file("make5_caretakers.py", ["firetruck"])["firetruck"]
ambulance = borrow11file("make9b_help.py", ["ambulance"])["ambulance"]


def greysky(gy=470, haze=True):
    h = part("drift", smoke(450, 160, 1.1) + smoke(360, 120, .8)) if haze else ""
    return (f'<rect width="600" height="600" fill="#c9d1d9"/>' + h + skyline(gy, hs=.75)
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#9aa5b1"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>')


def stairwell(sign=""):
    steps = "".join(f'<rect x="{80 + k * 60}" y="{180 + k * 50}" width="70" height="{420 - k * 50}" fill="#d9dde2" stroke="#9aa5b1" stroke-width="3"/>' for k in range(8))
    rail = f'<path d="M40 60 L560 480" stroke="{K}" stroke-width="12"/><path d="M40 60 L560 480" stroke="#ffd23f" stroke-width="6"/>'
    exit_ = f'<rect x="420" y="40" width="130" height="56" rx="8" fill="#3fbf7f" {O}/><text x="485" y="80" text-anchor="middle" {FONT} font-size="32" fill="#fff">EXIT</text>'
    num = f'<rect x="40" y="40" width="120" height="70" rx="8" fill="#fff" {O}/><text x="100" y="90" text-anchor="middle" {FONT} font-size="42" fill="{K}">{sign}</text>' if sign else ""
    return f'<rect width="600" height="600" fill="#eef0f2"/>{rail}{steps}{exit_}{num}'


def wheelchair(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("spin", f'<circle cx="0" cy="-60" r="60" fill="none" stroke="{K}" stroke-width="12"/><circle cx="0" cy="-60" r="8" fill="{K}"/>', "0px -60px")
            + f'<path d="M-40 -150 V-60 H70 L80 0" fill="none" stroke="#7d8794" stroke-width="12"/><circle cx="80" cy="-10" r="14" fill="{K}"/>'
            f'<rect x="-50" y="-140" width="100" height="20" rx="8" fill="#2f6fd0" {O4}/><path d="M-40 -150 V-220 L-64 -230" fill="none" stroke="#7d8794" stroke-width="10"/></g>')


def dogvest(x, y, s=1, flip=False, c="#ef3b2c"):
    """an orange rescue-dog vest over a side-view dog's back (x,y = the dog's feet, like standdog)"""
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({f * s} {s})"><rect x="-70" y="-150" width="110" height="56" rx="16" fill="{c}" {O}/><path d="M-50 -122 h70" stroke="#fff36b" stroke-width="8"/></g>'


def harness(x, y, s=1):
    """a guide-dog harness handle rising from a side-view dog's back (x,y = the dog's feet)"""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 -140 L-10 -230 H60 L70 -140" fill="none" stroke="{K}" stroke-width="10"/><rect x="-60" y="-150" width="120" height="24" rx="8" fill="#ffffff" {O4}/></g>'


def ruins(gy=470):
    blocks = "".join(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" transform="rotate({r} {bx} {by})" fill="{c}" {O4}/>'
                     for bx, by, bw, bh, r, c in ((40, 420, 120, 60, -10, "#9aa5b1"), (150, 400, 100, 70, 12, "#b0b8c0"), (260, 380, 140, 80, -6, "#8a949e"),
                                                  (400, 410, 120, 60, 8, "#a8b0b8"), (480, 360, 90, 70, -14, "#9aa5b1"), (90, 350, 90, 50, 20, "#b0b8c0")))
    beams = "".join(f'<path d="M{a} {b} L{c} {d}" stroke="{K}" stroke-width="18"/><path d="M{a} {b} L{c} {d}" stroke="#a0522d" stroke-width="10"/>' for a, b, c, d in ((200, 380, 320, 240), (380, 400, 460, 280)))
    return beams + blocks


def cut_spark(x, y):
    return part("twinkle", "".join(f'<path d="M{x} {y} l{dx} {dy}" stroke="#ffb020" stroke-width="4" stroke-linecap="round"/>' for dx, dy in ((30, 20), (40, 0), (24, 34), (10, 40), (36, -16))))


def thanks(x, y, word, c="#ffd23f", rot=-6):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><path d="M0 0 V80" stroke="#a0683a" stroke-width="10"/><rect x="-90" y="-60" width="180" height="70" rx="10" fill="#fff" {O}/>'
            f'<text x="0" y="-12" text-anchor="middle" {FONT} font-size="34" fill="{c}">{word}</text></g>')


def worker(x, y, s=.55, wave=False, held=""):
    return person("uncle", x, y, s, "happy", hat=hardhat("#ffd23f"), over=vest() + held, wave=wave, colors=dict(pants="#3d4b5c", shoes="#5a3a24"))


P = {}
# cover: firefighters and a rescue dog stand together
P["cover"] = svg("#c9d1d9", greysky(470, False) + fireman(150, 590, .55) + firewoman(300, 590, .55, wave=True) + fireman(450, 590, .55)
                 + standdog(300, 598, .4) + dogvest(300, 598, .4))

# p3 Emergency. Planes hit two huge buildings; fire; people needed to get out. Many brave heroes stepped in to help.
P["p3"] = svg("#c9d1d9", greysky() + firetruck(190, 560, .6) + ambulance(450, 570, .45))

# p4 Office Workers. The buildings filled with smoke; not safe to use the elevators. People rushed down the stairs.
P["p4"] = svg("#eef0f2", stairwell() + person("aunt", 235, 280, .36) + person("uncle", 355, 380, .36) + person("mom", 475, 480, .36))

# p5 Two men saw a woman in a wheelchair on floor 68 and carried her to safety. Many office workers helped others.
P["p5"] = svg("#eef0f2", stairwell("68") + person("papa", 235, 280, .4) + wheelchair(330, 350, .55) + person("nico", 415, 430, .4))

# p6 Dogs. About 400 dogs helped that day: looking for people to rescue, or just helping people feel better.
P["p6"] = svg("#c9d1d9", greysky() + firewoman(150, 590, .55) + standdog(350, 598, .5) + dogvest(350, 598, .5) + sniffer(500, 598, .4, True) + dogvest(500, 598, .4, True, "#2f9be1"))

# p7 One dog helped her owner, a blind office worker. The dog led her owner down to safety from floor 78!
P["p7"] = svg("#eef0f2", stairwell("78") + person("grandpa", 235, 280, .42, "smile", over='<path d="M92 -226 L150 0" stroke="#ffffff" stroke-width="10"/><path d="M140 -40 L150 0" stroke="#ef3b2c" stroke-width="10"/>')
              + sniffer(370, 380, .38, False, "#f2d79a", "#e8c27a") + harness(370, 380, .38))

# p8 Firefighters. Firefighters raced to the buildings and ran inside. They put themselves in danger to save others.
P["p8"] = svg("#c9d1d9", greysky() + firetruck(160, 560, .55) + fireman(380, 590, .5) + firewoman(500, 590, .5))

# p9 Other firefighters cleared the area. They moved everyone away from danger.
P["p9"] = svg("#c9d1d9", greysky() + cone(80, 600) + cone(520, 600) + fireman(170, 590, .5, wave=True)
              + person("mom", 330, 590, .45) + person("sam", 420, 590, .36) + person("dad", 510, 590, .46))

# p10 Firefighters looked for people to rescue. They found lost people and took hurt ones to doctors.
P["p10"] = svg("#c9d1d9", greysky() + ambulance(400, 580, .55) + firewoman(120, 590, .5) + person("leo", 230, 590, .46, "sorry"))

# p11 Iron Workers. The buildings fell down. Piles of broken walls and floors lay everywhere. These ruins were not safe.
P["p11"] = svg("#c9d1d9", greysky(470) + ruins() + cone(560, 600) + worker(520, 600, .4))

# p12 Iron workers came from all over to help. Iron workers are builders. Some had built the buildings that burned.
P["p12"] = svg("#c9d1d9", greysky(470, False) + worker(120, 590, .5, wave=True) + worker(250, 590, .52) + worker(380, 590, .5, wave=True) + worker(510, 590, .5))

# p13 The iron workers had to work with care to clean up the ruins, in danger every day until the mess was safe.
P["p13"] = svg("#c9d1d9", greysky(470, False) + ruins() + worker(160, 590, .5) + cut_spark(250, 400))

# p14 Help in Hard Times. Brave people and dogs faced danger to keep others safe. Fear didn't stop these heroes.
P["p14"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + part("drift", cloud(120, 70, .5)) + skyline(470, hs=.6)
               + f'<rect y="470" width="600" height="130" fill="#9aa5b1"/>' + thanks(134, 309, "THANKS!", "#ef4b3c", 0) + thanks(341, 300, "HEROES", "#2f6fd0", 0)
               + person("kai", 80, 590, .42, "excited", wave=True) + person("zoe", 280, 590, .44, "excited", wave=True) + fireman(450, 590, .5) + standdog(540, 598, .34) + dogvest(540, 598, .34)
               + heart(470, 150, 1.2))

save("heroes-of-september-11", P)

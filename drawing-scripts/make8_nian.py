"""The Legend of Nian — new pictures for Picture books 8th.
Nian (nian8) is a new beast drawn here: a big purple scaly beast with a yellow belly, a spiky green mane, one
golden horn, round yellow eyes and a wide mouth with blunt cartoon teeth (not the book's beast, and never
gory).  The villagers are roster people in long tunics with sashes; the old man is roster Grandpa with a long
white beard, a staff and a cloth bag.  Places: a village of curved-roof houses below misty mountains, the deep
sea, a rocky shore, a mountain cave, and a modern New Year street with red lanterns and firecrackers.
Moving parts: eyes blink, Nian's tail wags, lanterns swing (tilt), firecracker sparks and stars twinkle,
BOOM/BANG/CLANG drift, waves and bubbles bob."""
import math
from b8lib import *

PURPLE, PURPLE2, MANE = "#8a5ad6", "#6a3ab6", "#3fae49"

def nian8(x, y, s=.6, mouth="open", flip=False, sleep=False):
    """Nian facing left, feet at x,y (about 420 tall at s=1, 560 long)"""
    legs = "".join(f'<path d="M{lx} -150 Q{lx - 10} -60 {lx} -20" fill="none" stroke="{K}" stroke-width="58" stroke-linecap="round"/><path d="M{lx} -150 Q{lx - 10} -60 {lx} -20" fill="none" stroke="{PURPLE}" stroke-width="46" stroke-linecap="round"/>'
                   f'<path d="M{lx - 30} -6 l8 -16 l8 16 l8 -16 l8 16 l8 -16 l8 16" fill="#fff" stroke="{K}" stroke-width="3"/>' for lx in (-150, -90, 130, 190))
    tail = part("wag", f'<path d="M240 -200 Q330 -220 320 -320 Q310 -360 350 -380" fill="none" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M240 -200 Q330 -220 320 -320 Q310 -360 350 -380" fill="none" stroke="{PURPLE}" stroke-width="24" stroke-linecap="round"/>'
                + f'<path d="M340 -390 l30 -30 l-6 40 l30 -10 Z" fill="{MANE}" {O4}/>', "0% 100%")
    scales = "".join(f'<path d="M{sx} {sy} q12 -12 24 0" fill="none" stroke="{PURPLE2}" stroke-width="4"/>' for sx in range(-120, 220, 40) for sy in (-280, -250))
    body = (f'<ellipse cx="40" cy="-220" rx="220" ry="100" fill="{PURPLE}" {O}/>' + scales + f'<path d="M-120 -150 Q40 -100 200 -150 Q180 -126 40 -124 Q-100 -126 -120 -150 Z" fill="#ffd96a" {O4}/>'
            + "".join(f'<path d="M{sx} -318 l14 -30 l14 30" fill="{MANE}" stroke="{K}" stroke-width="4"/>' for sx in range(-60, 220, 34)))
    mane = "".join(f'<path d="M-200 -290 L{-200 + 120 * math.cos(a):.0f} {-290 + 120 * math.sin(a):.0f} L{-200 + 90 * math.cos(a + .26):.0f} {-290 + 90 * math.sin(a + .26):.0f} Z" fill="{MANE}" {O4}/>' for a in [k * .52 for k in range(12)])
    if sleep:
        eyes = f'<path d="M-240 -320 q14 10 28 0 M-176 -320 q14 10 28 0" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/>'
    else:
        eyes = part("blink", f'<circle cx="-226" cy="-322" r="18" fill="#ffe14d" {O4}/><circle cx="-162" cy="-322" r="18" fill="#ffe14d" {O4}/><circle cx="-230" cy="-320" r="8" fill="{K}"/><circle cx="-166" cy="-320" r="8" fill="{K}"/>')
    if mouth == "open":
        jaw = (f'<path d="M-280 -270 Q-200 -150 -110 -270 Z" fill="#c03a5a" {O}/>'
               + "".join(f'<path d="M{tx} -270 l10 22 l10 -22 Z" fill="#fff" stroke="{K}" stroke-width="3"/>' for tx in (-262, -232, -202, -172, -142))
               + f'<ellipse cx="-195" cy="-212" rx="28" ry="12" fill="#ff7a90"/>')
    else:
        jaw = f'<path d="M-260 -270 Q-195 -236 -130 -270" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/><path d="M-236 -262 l6 12 l6 -12 M-160 -262 l6 12 l6 -12" fill="#fff" stroke="{K}" stroke-width="3"/>'
    head = (mane + f'<ellipse cx="-195" cy="-300" rx="100" ry="86" fill="{PURPLE}" {O}/><ellipse cx="-195" cy="-270" rx="70" ry="34" fill="#ffd96a" {O4}/>'
            + f'<path d="M-200 -380 L-186 -450 L-170 -378 Z" fill="#ffd23f" {O}/><path d="M-266 -360 l-26 -16 l10 30 Z M-124 -360 l26 -16 l-10 30 Z" fill="{PURPLE2}" {O4}/>'
            + f'<circle cx="-210" cy="-282" r="5" fill="{K}"/><circle cx="-180" cy="-282" r="5" fill="{K}"/>' + eyes + jaw)
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{tail}{legs}{body}{head}</g>'


def tunic(c, sash="#ffd23f"):
    """a long tunic with a crossed collar and a sash (body coordinates)"""
    return (f'<path d="M-72 -380 L72 -380 L84 -140 L-84 -140 Z" fill="{c}" {O4}/><path d="M-30 -380 L30 -300 M30 -380 L-6 -330" stroke="#fff" stroke-width="8"/>'
            f'<rect x="-80" y="-270" width="160" height="22" fill="{sash}" {O4}/>')

def villager(who, x, y, s=.4, c="#2fb5a8", expr="happy", wave=False, over=""):
    return person(who, x, y, s, expr=expr, over=tunic(c) + over, wave=wave, colors=dict(shirt=c, pants="#3d4b5c", shoes="#2b2b2b"))

def oldman(x, y, s=.5, wave=False, over=""):
    beard = f'<path d="M-60 30 Q0 220 60 30 Q0 80 -60 30 Z" fill="#f4f4f4" {O4}/>'
    staff = f'<path d="M-92 -226 V-500 M-92 0 V-226" stroke="{K}" stroke-width="16"/><path d="M-92 0 V-500" stroke="#a0683a" stroke-width="9"/>'
    return person("grandpa", x, y, s, expr="smile", hat=beard, over=tunic("#9aa3ad", "#ef4b3c") + staff + over, wave=wave, colors=dict(shirt="#9aa3ad", pants="#6b6b6b", shoes="#2b2b2b"))

def roofhouse(x, y, w=160, c="#f2ead8"):
    """a house with a curved tiled roof, bottom-left x,y"""
    return (f'<rect x="{x}" y="{y - 110}" width="{w}" height="110" fill="{c}" {O4}/><rect x="{x + w / 2 - 18}" y="{y - 70}" width="36" height="70" fill="#7a4a22" {O4}/>'
            f'<path d="M{x - 26} {y - 104} Q{x - 10} {y - 116} {x + 10} {y - 150} H{x + w - 10} Q{x + w + 10} {y - 116} {x + w + 26} {y - 104} Z" fill="#3d4651" {O4}/>'
            + "".join(f'<path d="M{x + k} {y - 146} V{y - 112}" stroke="#5a6470" stroke-width="3"/>' for k in range(10, w, 18)))

def mountains(c="#b8c4cc"):
    return (f'<path d="M-10 330 L90 160 L170 260 L280 110 L400 280 L480 180 L610 330 Z" fill="{c}" {O4}/>'
            f'<path d="M-10 280 Q150 250 300 300 T610 270" fill="none" stroke="#fff" stroke-width="30" opacity=".6"/>')

def village(sky="#e6ecef"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + mountains() + f'<path d="M-10 420 Q300 400 610 420 V610 H-10 Z" fill="#d8d0b8" {O}/>'
            + roofhouse(30, 420, 150) + roofhouse(220, 410, 170, "#efe4cc") + roofhouse(430, 420, 150))

def noise(x, y, w, size=40, c="#ffd23f"):
    return part("drift", soundword(x, y, w, size, c))

def lantern(x, y, s=1):
    return part("tilt", f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -60 V-30" stroke="{K}" stroke-width="3"/><ellipse cx="0" cy="0" rx="40" ry="32" fill="#ef3b2c" {O}/>'
                f'<path d="M-20 -28 Q-30 0 -20 28 M20 -28 Q30 0 20 28" fill="none" stroke="#c0282a" stroke-width="4"/><rect x="-14" y="-38" width="28" height="10" fill="#ffd23f" {O4}/>'
                f'<rect x="-14" y="28" width="28" height="10" fill="#ffd23f" {O4}/><path d="M-6 38 v20 M0 38 v24 M6 38 v20" stroke="#ffd23f" stroke-width="3"/></g>', "50% 0%")

def firecrackers(x, y, n=6):
    return (f'<path d="M{x} {y} V{y + n * 30}" stroke="{K}" stroke-width="3"/>' + "".join(f'<rect x="{x - 26 if k % 2 else x + 2}" y="{y + k * 30}" width="24" height="12" rx="4" fill="#ef3b2c" {O4}/>' for k in range(n))
            + part("twinkle", f'<path d="M{x} {y + n * 30 + 6} l8 14 l14 -4 l-8 12 l10 10 l-14 0 l-4 14 l-6 -14 l-14 4 l8 -12 l-10 -10 l14 0 Z" fill="#ffd23f" {O4}/>'))

def bag(x, y, s=1, open_=False):
    if open_:
        return f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 0 Q-120 -60 -80 -70 H80 Q120 -60 110 0 Z" fill="#e8c06a" {O}/><path d="M-80 -70 Q0 -40 80 -70" fill="none" stroke="#b8902a" stroke-width="6"/></g>'
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 Q-70 -60 -20 -80 L-30 -100 L30 -100 L20 -80 Q70 -60 50 0 Z" fill="#e8c06a" {O}/><path d="M-26 -84 H26" stroke="#ef3b2c" stroke-width="8"/></g>'

def pan(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><circle r="34" fill="#c9d1d9" {O}/><circle r="22" fill="none" stroke="#a8b0b8" stroke-width="4"/><rect x="30" y="-7" width="60" height="14" rx="6" fill="#5a3a24" {O4}/></g>'

def redshirt(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 -60 L-20 -70 Q0 -56 20 -70 L50 -60 L64 -30 L40 -22 V30 H-40 V-22 L-64 -30 Z" fill="#ef3b2c" {O4}/><path d="M-8 -64 L8 -40" stroke="#ffd23f" stroke-width="5"/></g>'

def stick(x, y, rot=-30, s=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-6" y="-60" width="12" height="120" rx="5" fill="#a0683a" {O4}/></g>'

P = {}
# cover: Nian looms over the village; the villagers run
P["cover"] = svg("#e6ecef", village() + nian8(360, 560, .62, "open") + villager("leo", 80, 590, .34, "#2fb5a8", "scared") + villager("mia", 150, 590, .3, "#ff8fb1", "scared"))

# p3 long ago in China, people were afraid of Nian, the dragon beast
P["p3"] = svg("#e6ecef", village() + nian8(330, 580, .5, "shut") + villager("sam", 70, 590, .3, "#7cc7ff", "scared"))

# p4 Nian had a sharp horn and a huge mouth; he could eat five people in one big bite!  Glump!
P["p4"] = svg("#e6ecef", f'<rect width="600" height="600" fill="#e6ecef"/>' + mountains() + f'<path d="M-10 460 H610 V610 H-10 Z" fill="#d8d0b8" {O}/>'
    + nian8(460, 600, .8, "open") + runkid("kai", 70, 600, .4) + runkid("zoe", 170, 600, .36) + noise(120, 120, "Glump!", 46))

# p5 all year long Nian slept deep in the ocean; by the end of winter he was very hungry
sea = f'<rect width="600" height="600" fill="#1f6aa8"/>' + "".join(f'<path d="M{x} 600 q-14 -60 0 -120 q14 -60 0 -120" fill="none" stroke="#3fae49" stroke-width="12"/>' for x in (60, 540))
sea += part("bob", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#fff" stroke-width="4"/>' for x, y, r in ((150, 260, 12), (170, 220, 9), (160, 180, 7))))
sea += f'<path d="M-10 540 Q300 510 610 540 V610 H-10 Z" fill="#e0c07a" {O}/>' + fish(470, 120, .45, "#ffd23f", "#ff7a1a") + fish(380, 170, .35, "#ff8fb1", "#ef4b3c")
P["p5"] = svg("#1f6aa8", sea + nian8(330, 560, .62, "shut", sleep=True) + part("drift", text(180, 300, "Z z z", 44, "#fff")))

# p6 each year, just before the Chinese New Year, Nian would climb out of the ocean (onto the rocks)
shore = (f'<rect width="600" height="600" fill="#c8d4dc"/>' + mountains("#a8b4bc") + f'<rect y="380" width="600" height="220" fill="#3f8ac8"/>'
         + part("bob", "".join(f'<path d="M{x} {y} q20 -12 40 0 t40 0" fill="none" stroke="#fff" stroke-width="6"/>' for x, y in ((40, 450), (380, 520), (200, 560))))
         + f'<path d="M-10 610 V430 Q60 380 160 400 Q260 420 300 470 L330 610 Z" fill="#8a8f9e" {O}/>')
P["p6"] = svg("#c8d4dc", shore + f'<g transform="rotate(-14 260 470)">{nian8(260, 470, .5, "open", flip=True)}</g>')

# p7 he would look for people to eat; people would run away and hide in a cave
cave = f'<path d="M330 600 V380 Q330 260 450 260 Q570 260 570 380 V600 Z" fill="#3d3a46" {O}/>'
P["p7"] = svg("#e6ecef", f'<rect width="600" height="600" fill="#e6ecef"/><path d="M250 610 L300 230 L450 160 L610 260 V610 Z" fill="#9aa3ad" {O}/>' + cave
    + f'<path d="M-10 480 H610 V610 H-10 Z" fill="#d8d0b8" {O}/>' + nian8(110, 482, .2, "open")
    + runkid("sam", 300, 600, .34) + villager("aunt", 200, 600, .36, "#ff8fb1", "scared") + runkid("mia", 410, 600, .3))

# p8 one New Year's Eve a very old man came; he said he could scare away the beast
P["p8"] = svg("#e6ecef", village() + oldman(380, 590, .58, over=bag(92, -200, .9)) + villager("dad", 150, 590, .5, "#7cc7ff", "sorry") + villager("mom", 250, 590, .46, "#ff8fb1", "sad"))

# p9 no one believed him so they hid in the cave; that night they heard boom, bang and clang — and Nian roar
inside = (f'<rect width="600" height="600" fill="#3d3a46"/><path d="M80 600 V250 Q80 90 300 90 Q520 90 520 250 V600 Z" fill="#1f2a5c"/>'
          + stars([(200, 160, .7), (400, 140, .6), (300, 220, .5)]) + f'<path d="M80 600 V250 Q80 90 300 90 Q520 90 520 250 V600" fill="none" stroke="{K}" stroke-width="6"/>')
hide = "".join(villager(w, x, 600, .34, c, "scared") for w, x, c in (("aunt", 150, "#ff8fb1"), ("leo", 250, "#7cc7ff"), ("mom", 350, "#ffd23f"), ("kai", 450, "#2fb5a8")))
P["p9"] = svg("#3d3a46", inside + noise(170, 170, "BOOM!", 40) + noise(420, 160, "BANG!", 40, "#ff8fb1") + noise(300, 260, "CLANG!", 36, "#7cc7ff") + hide)

# p10 on New Year's morning the old man was gone — and Nian was gone too, and never came back
P["p10"] = svg("#fff1d6", village("#fff1d6") + sun(300, 120, 44) + villager("dad", 200, 590, .5, "#7cc7ff", "happy", wave=True)
    + villager("kai", 330, 590, .36, "#2fb5a8", "excited") + bag(470, 580, .8))

# p11 the old man had left a bag: red shirts, firecrackers, tin pans and sticks — Nian was afraid of noise and red!
P["p11"] = svg("#fff1d6", village("#fff1d6") + bag(300, 590, 1.2, open_=True) + redshirt(220, 470, .9) + redshirt(300, 450, .9) + pan(390, 470, .9, -20) + stick(420, 470, 30)
    + "".join(f'<rect x="{x}" y="{y}" width="40" height="14" rx="5" fill="#ef3b2c" {O4} transform="rotate({r} {x} {y})"/>' for x, y, r in ((230, 530, -20), (250, 520, -10), (270, 536, 10))) + villager("mom", 80, 590, .44, "#ff8fb1", "excited") + villager("sam", 520, 590, .36, "#7cc7ff", "excited"))

# p12 now on New Year's Eve people wear bright red, light firecrackers and make noise all night long!
street = (f'<rect width="600" height="600" fill="#2b2457"/>' + stars([(80, 60, .8), (520, 80, .7)]) + roofhouse(20, 440, 180, "#ffe9c9") + roofhouse(400, 440, 180, "#ffe9c9")
          + f'<path d="M0 120 Q300 170 600 120" fill="none" stroke="{K}" stroke-width="4"/>' + "".join(lantern(x, 160 + abs(300 - x) // 12, .8) for x in (100, 220, 380, 500))
          + f'<rect y="440" width="600" height="160" fill="#c9a77a"/><path d="M0 440 H600" stroke="{K}" stroke-width="5"/>')
reds = person("kai", 150, 590, .44, expr="excited", wave=True, colors=dict(shirt="#ef3b2c")) + person("mia", 300, 590, .4, expr="excited", over=pan(92, -226, .7) , colors=dict(shirt="#ef3b2c")) + person("leo", 450, 590, .44, expr="happy", over=stick(92, -260, -30), colors=dict(shirt="#ef3b2c"))
P["p12"] = svg("#2b2457", street + firecrackers(560, 296, 5) + reds + noise(300, 300, "BANG!", 36))

save("the-legend-of-nian", P)

"""Using Less Energy — new pictures for Picture books 7th.
The storyteller is roster mia in a yellow top with a green leaf on it and purple trousers; her grey
cat (sitcat with a red collar) follows her everywhere.  She reads a book with a light bulb on it, cycles to a
friend's house past a parked car, cools off by a desk fan, hangs washing with her dad, washes dishes by hand
on a step stool, makes a robot gift from a box and tubes, takes a quick shower with a sand timer, and
finally switches off a light, picks carrots and recycles.  Moving parts: eyes blink, wheels spin, the fan
spins, washing sways, water drops drift, the sand timer twinkles, the light bulb twinkles.  Borrowed: crown_tree (make7_seasons.py)."""
from b7lib import *

crown_tree = borrow7("make7_seasons.py", ["crown_tree"])["crown_tree"]

LEAF = f'<path d="M0 -300 Q-30 -330 0 -360 Q30 -330 0 -300 Z" fill="#3fae49" {O4}/><path d="M0 -304 V-354" stroke="#9fdd7a" stroke-width="4"/>'
GREY = [("#ff9f43", "#8f9aa8"), ("#ffe0bd", "#f2f4f7"), ("#d9782a", "#5a6470")]   # recolour pairs for sitcat: a dark grey cat
COL = dict(shirt="#ffd23f", pants="#7c4dff", shoes="#3fae49")

def girl(x, y, s=.6, expr="happy", wave=False, over="", hat=""):
    return person("mia", x, y, s, expr, wave=wave, hat=hat, over=LEAF + over, colors=COL)

def cat(x, y, s=.4, flip=False):
    return sitcat(x, y, s, GREY, "#ef3b2c", flip)

def bulb(x, y, s=1, on=True):
    glow = part("twinkle", f'<circle cx="0" cy="-30" r="44" fill="#fff6b0" opacity=".7"/>') if on else ""
    return f'<g transform="translate({x} {y}) scale({s})">{glow}<circle cx="0" cy="-30" r="28" fill="{"#ffe14a" if on else "#e6ebf0"}" {O4}/><rect x="-14" y="-4" width="28" height="18" fill="#9aa3ad" {O4}/></g>'

def deskfan(x, y, s=1):
    blades = part("spin", f'<g>' + "".join(f'<ellipse cx="0" cy="-40" rx="20" ry="40" fill="#bfe6ff" {O4} transform="rotate({a})"/>' for a in (0, 120, 240)) + '</g>', "0px 0px")
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-10" y="0" width="20" height="110" fill="#9aa3ad" {O4}/><ellipse cx="0" cy="116" rx="60" ry="16" fill="#2f9be1" {O4}/>'
            f'<circle r="90" fill="#fff" {O}/>{blades}<circle r="16" fill="#2f9be1" {O4}/>' + f'<path d="M0 -90 V90 M-90 0 H90" stroke="#c9d1d9" stroke-width="4"/></g>')

def windlines(x, y):
    return part("drift", f'<path d="M{x} {y} q30 -16 60 0 t60 0 M{x + 10} {y + 40} q30 -16 60 0 t40 0" fill="none" stroke="#7cc7ff" stroke-width="6" stroke-linecap="round"/>')

def shirt_on_line(x, y, c, w=70):
    return part("tilt", f'<g transform="translate({x} {y})"><path d="M{-w / 2} 0 L{-w / 2 - 20} 24 L{-w / 2 + 4} 34 V{w} H{w / 2 - 4} V34 L{w / 2 + 20} 24 L{w / 2} 0 Z" fill="{c}" {O4}/><circle cx="{-w / 4}" cy="0" r="6" fill="#ffd23f" {O4}/><circle cx="{w / 4}" cy="0" r="6" fill="#ffd23f" {O4}/></g>', f"{x}px {y}px")

def sock(x, y, c):
    return part("tilt", f'<path d="M{x} {y} v60 q0 20 24 20 h14 q8 0 8 -14 q0 -10 -16 -10 h-10 v-56 Z" fill="{c}" {O4}/>', f"{x}px {y}px")

def kitchen():
    return (f'<rect width="600" height="600" fill="#e9f7ef"/>' + "".join(f'<rect x="{x}" y="{y}" width="56" height="56" fill="#fff" stroke="#cfe8dc" stroke-width="3"/>' for x in range(0, 600, 60) for y in range(150, 400, 60))
            + f'<rect y="400" width="600" height="200" fill="#c98a4b"/><rect y="390" width="600" height="24" fill="#9aa3ad" {O}/>' + "".join(f'<rect x="{x}" y="430" width="140" height="150" rx="6" fill="#d9a86a" {O4}/>' for x in (20, 220, 420)))

def plate(x, y, s=1):
    return f'<ellipse cx="{x}" cy="{y}" rx="{50 * s}" ry="{18 * s}" fill="#fff" {O4}/><ellipse cx="{x}" cy="{y}" rx="{30 * s}" ry="{10 * s}" fill="none" stroke="#7cc7ff" stroke-width="3"/>'

def timer(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-40" y="-104" width="80" height="14" rx="4" fill="#a0683a" {O4}/><rect x="-40" y="0" width="80" height="14" rx="4" fill="#a0683a" {O4}/>'
            f'<path d="M-30 -90 L30 -90 L4 -46 L30 0 L-30 0 L-4 -46 Z" fill="#e8f6ff" {O4}/>' + part("twinkle", f'<path d="M-18 -80 L18 -80 L2 -56 Z M-20 -4 L20 -4 L0 -24 Z" fill="#ffd23f"/>') + '</g>')

def robotgift(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-120" width="120" height="120" rx="8" fill="#c98a4b" {O}/><rect x="-40" y="-200" width="80" height="70" rx="8" fill="#d9a86a" {O}/>'
            f'<circle cx="-16" cy="-168" r="10" fill="#7cc7ff" {O4}/><circle cx="16" cy="-168" r="10" fill="#7cc7ff" {O4}/><path d="M0 -200 v-30" stroke="{K}" stroke-width="5"/><circle cx="0" cy="-234" r="8" fill="#ef3b2c" {O4}/>'
            f'<rect x="-100" y="-110" width="40" height="22" rx="10" fill="#9aa3ad" {O4}/><rect x="60" y="-110" width="40" height="22" rx="10" fill="#9aa3ad" {O4}/>'
            f'<rect x="-36" y="-90" width="72" height="40" rx="6" fill="#fff" {O4}/><circle cx="-14" cy="-70" r="7" fill="#ef3b2c"/><circle cx="14" cy="-70" r="7" fill="#3fae49"/></g>')

def binbox(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 -150 H60 L52 0 H-52 Z" fill="#2f9be1" {O}/><rect x="-68" y="-170" width="136" height="24" rx="8" fill="#2f6fb5" {O4}/>'
            f'<path d="M-20 -90 l16 -26 l16 26 M18 -78 l-6 28 h-30 M-26 -56 l-10 -24" fill="none" stroke="#fff" stroke-width="6" stroke-linejoin="round"/></g>')

def carrot(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-12 0 H12 L0 60 Z" fill="#ff8a1f" {O4}/><path d="M0 0 l-12 -30 M0 0 v-34 M0 0 l12 -30" stroke="#3f8f3a" stroke-width="7"/></g>'

def outdoors(sky="#cfeaff", gy=460):
    return f'<rect width="600" height="600" fill="{sky}"/><rect y="{gy}" width="600" height="{600 - gy}" fill="#8bd46a"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="6"/>' + cloud(470, 80, .7)

P = {}
# cover: she rides her bike, the cat trotting beside her
P["cover"] = svg("#cfeaff", outdoors() + house(30, 460, 170, 130, "#ffd27a", "#ef6f6c") + f'<path d="M0 540 H600" stroke="#c9ced6" stroke-width="80"/>'
    + V.bike(330, 520, 1.0, "#7c4dff", (ROSTER["mia"][0], ROSTER["mia"][1], "#ffd23f")) + cat(520, 590, .35, True))

# p3 many things I do use energy; how can I use less?  she reads under a tree, a bulb above
P["p3"] = svg("#cfeaff", outdoors() + crown_tree(110, 470, .9, "#5bbf4a") + girl(280, 600, .6, "lookup", over=f'<rect x="-110" y="-280" width="90" height="70" rx="6" fill="#3fae49" {O4}/>')
    + cat(470, 600, .4, True) + bulb(300, 150, 1.4) + text(390, 120, "?", 60, "#7c4dff"))

# p4 I ride my bike to my friend's house; it uses less energy than Mom's car (car parked, bike moving)
P["p4"] = svg("#dff3ff", outdoors("#dff3ff") + house(410, 460, 170, 130, "#bfe6ff", "#7c4dff") + f'<path d="M0 540 H600" stroke="#c9ced6" stroke-width="80"/>'
    + V.familycar(100, 520, .6, "#ef3b2c") + V.bike(360, 530, .8, "#7c4dff", (ROSTER["mia"][0], ROSTER["mia"][1], "#ffd23f")) + windlines(180, 470))

# p5 I use a fan to cool off; fans use less energy than air conditioners
P["p5"] = svg("#fff4e0", room("#fff4e0", "#d9b27a", 470, None) + f'<rect x="330" y="350" width="240" height="20" rx="6" fill="#a0683a" {O}/><rect x="350" y="370" width="16" height="230" fill="#7a4a22" {O4}/><rect x="534" y="370" width="16" height="230" fill="#7a4a22" {O4}/>'
    + deskfan(450, 230, .9) + windlines(230, 230) + girl(180, 600, .62, "happy") + cat(330, 600, .35))

# p6 I can hang clothes up to dry; hanging uses less energy than a dryer
P["p6"] = svg("#cfeaff", outdoors() + sun(90, 90, 40, True) + f'<path d="M40 470 V180 M560 470 V180" stroke="#8a5a33" stroke-width="14"/><path d="M40 200 Q300 240 560 200" fill="none" stroke="{K}" stroke-width="4"/>'
    + shirt_on_line(170, 214, "#ef3b2c") + sock(260, 222, "#fff") + sock(300, 224, "#7cc7ff") + shirt_on_line(420, 214, "#3fae49", 80)
    + girl(200, 600, .55, "happy", wave=True) + person("dad", 420, 600, .62, "happy", colors=dict(shirt="#2f9be1", pants="#3d4b5c", shoes="#5a3a24")) + cat(540, 600, .35, True))

# p7 I can wash the dishes by hand (she stands on a step stool at the sink)
P["p7"] = svg("#e9f7ef", kitchen() + f'<rect x="200" y="370" width="200" height="30" rx="8" fill="#c9d1d9" {O4}/>' + part("drift", f'<circle cx="250" cy="340" r="12" fill="#fff" {O4}/><circle cx="280" cy="310" r="8" fill="#fff" {O4}/><circle cx="330" cy="330" r="10" fill="#fff" {O4}/>')
    + cut_below(girl(300, 520, .62, "happy", over=f'<ellipse cx="0" cy="-230" rx="60" ry="20" fill="#fff" {O4}/>'), 390, "g7") + f'<rect x="200" y="390" width="200" height="24" fill="#9aa3ad" {O}/>'
    + "".join(plate(470 + k * 12, 380 - k * 16, .8) for k in range(3)) + cat(110, 390, .3))

# p8 I can make gifts from things around the house: a robot from a box
P["p8"] = svg("#fff4e0", room("#fff4e0", "#d9b27a", 470, None) + robotgift(400, 590, 1.1) + girl(180, 600, .6, "excited", over=f'<path d="M92 -226 L150 -260" stroke="#ef3b2c" stroke-width="10" stroke-linecap="round"/>')
    + f'<rect x="20" y="540" width="70" height="40" fill="#ffd23f" {O4}/><rect x="40" y="520" width="30" height="20" fill="#3fae49" {O4}/>' + heart(400, 160, .6))

# p9 I can take quick showers (a sand timer on the shelf)
P["p9"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + "".join(f'<rect x="{x}" y="{y}" width="56" height="56" fill="#fff" stroke="#bfe0f0" stroke-width="3"/>' for x in range(0, 600, 60) for y in range(0, 600, 60))
    + f'<path d="M300 40 V80 H340" fill="none" stroke="#9aa3ad" stroke-width="12"/><ellipse cx="340" cy="90" rx="30" ry="12" fill="#c9d1d9" {O4}/>'
    + part("drift", "".join(f'<path d="M{x} {y} v20" stroke="#2f9be1" stroke-width="5" stroke-linecap="round"/>' for x, y in ((320, 120), (340, 140), (360, 110), (330, 170), (355, 190))))
    + cut_below(bust("mia", 340, 300, .7, "happy"), 400, "g9") + f'<path d="M0 24 H200" stroke="#9aa3ad" stroke-width="10"/>' + part("tilt", f'<path d="M10 30 H170 Q150 120 175 210 Q150 300 170 400 H10 Z" fill="#7cc7ff" {O}/><path d="M60 30 V400 M110 30 V400" stroke="#5aa8e6" stroke-width="5"/>', "90px 30px")
    + f'<rect x="440" y="270" width="140" height="16" fill="#fff" {O4}/>' + timer(510, 266, .9) + f'<rect y="400" width="600" height="200" fill="#fff" {O}/><rect x="200" y="420" width="290" height="40" rx="20" fill="#bfe6ff" {O4}/>')

# p10 can you name other ways to save energy?  switching off a light, growing carrots, recycling
P["p10"] = svg("#fff8e8", f'<rect width="600" height="600" fill="#fff8e8"/>'
    + f'<rect x="20" y="20" width="270" height="270" rx="20" fill="#fff4e0" {O}/>' + f'<rect x="200" y="110" width="50" height="80" rx="6" fill="#fff" {O4}/><rect x="216" y="150" width="18" height="26" rx="4" fill="#9aa3ad" {O4}/>' + bulb(90, 110, .9, False)
    + cut_below(bust("mia", 110, 230, .4, "happy"), 286, "g10a")
    + f'<rect x="310" y="20" width="270" height="270" rx="20" fill="#dff3ff" {O}/><rect x="310" y="210" width="270" height="80" fill="#9a6b45"/>' + "".join(carrot(x, 200, .9) for x in (360, 420, 480, 540))
    + f'<rect x="20" y="310" width="560" height="270" rx="20" fill="#e8f8dc" {O}/>' + binbox(420, 560, 1.1) + girl(220, 570, .42, "excited") + cat(320, 570, .3)
    + text(540, 400, "?", 70, "#7c4dff"))

save("using-less-energy", P)

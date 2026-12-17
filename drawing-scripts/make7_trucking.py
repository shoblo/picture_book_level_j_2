"""Trucking — new pictures for Picture books 7th.
Every truck is built from one cab (facing right, with a smiling driver window) plus a back: a mixer drum,
an open pickup bed, a tow boom pulling a little car, a closed box, a flatbed of logs, a fire-truck ladder,
a garbage hopper, a dump bed of rocks.  Backgrounds: a building site, a town street, a farm road, a forest
road, a city with a fire, a recycling depot and a quarry.  No brand names or logos.
Moving parts: wheels turn (spin), the mixer drum spins, the beacon twinkles, exhaust puffs drift."""
from b7lib import *

def wheel(x, y, r=34):
    return part("spin", f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="#3d4b5c" {O}/><circle cx="{x}" cy="{y}" r="{r * .4:.0f}" fill="#c9d1d9" {O4}/><path d="M{x - r * .4:.0f} {y} H{x + r * .4:.0f} M{x} {y - r * .4:.0f} V{y + r * .4:.0f}" stroke="{K}" stroke-width="3"/></g>', f"{x}px {y}px")

def cab(c="#2f9be1", h=170, light=False):
    """a cab facing right in truck coordinates: front bumper at x=120, ground at 0, back of cab at x=0"""
    g = (f'<path d="M0 -40 V{-h} H70 L120 {-h + 70} V-40 Z" fill="{c}" {O}/><path d="M14 {-h + 14} H64 L100 {-h + 70} H14 Z" fill="#cfeaff" {O4}/>'
         f'<rect x="110" y="-70" width="22" height="30" rx="6" fill="#ffd23f" {O4}/><rect x="-6" y="-50" width="140" height="14" rx="6" fill="#9aa3ad" {O4}/>')
    if light:
        g += part("twinkle", f'<rect x="30" y="{-h - 18}" width="30" height="16" rx="6" fill="#ff8a1f" {O4}/>')
    return g

def truck(x, y, s=1, c="#2f9be1", back="", wheels=(-150, 70), h=170, light=False, flip=False, puff=True):
    """back is drawn in truck coordinates behind the cab (x from about -260 to 0)"""
    f = -1 if flip else 1
    smoke = part("drift", f'<circle cx="-10" cy="{-h - 40}" r="14" fill="#e6ebf0" {O4}/><circle cx="-30" cy="{-h - 70}" r="18" fill="#e6ebf0" {O4}/>') + f'<rect x="-14" y="{-h - 20}" width="12" height="{h - 30}" fill="#9aa3ad" {O4}/>' if puff else ""
    g = smoke + back + cab(c, h, light) + "".join(wheel(wx, -30) for wx in wheels)
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def mixer(c="#e6ebf0"):
    drum = part("spin", f'<g><ellipse cx="-130" cy="-150" rx="120" ry="80" fill="{c}" {O}/><path d="M-220 -190 Q-130 -100 -60 -210 M-230 -130 Q-140 -60 -50 -160" fill="none" stroke="#ff8a1f" stroke-width="12"/></g>', "-130px -150px")
    return f'<rect x="-260" y="-70" width="270" height="30" fill="#5a6470" {O4}/>' + drum + f'<path d="M-260 -120 L-300 -80 L-280 -70 L-240 -110 Z" fill="#9aa3ad" {O4}/>'

def pickupbed(c="#ef3b2c", load=""):
    return f'<path d="M-220 -40 V-110 H0 V-40 Z" fill="{c}" {O}/><path d="M-210 -110 V-100 H-10 V-110" fill="none" stroke="{K}" stroke-width="4"/>' + load

def boxbody(c="#ffd23f", h=200, label=""):
    return f'<rect x="-280" y="{-h - 40}" width="270" height="{h}" rx="8" fill="{c}" {O}/><rect x="-262" y="{-h - 22}" width="234" height="{h - 36}" rx="6" fill="none" stroke="#fff" stroke-width="5"/>' + label

def flatbed(load=""):
    return f'<rect x="-300" y="-80" width="300" height="34" fill="#5a6470" {O}/><rect x="-300" y="-180" width="12" height="100" fill="#3d4b5c"/><rect x="-14" y="-180" width="12" height="100" fill="#3d4b5c"/>' + load

def logs(x0=-290, x1=-10, rows=3):
    g = ""
    for r in range(rows):
        y = -100 - r * 36
        g += f'<rect x="{x0 + r * 14}" y="{y - 18}" width="{x1 - x0 - r * 28}" height="36" rx="18" fill="#b5793a" {O4}/>'
        g += f'<circle cx="{x1 - r * 14 - 4}" cy="{y}" r="16" fill="#e8c38a" {O4}/>'
        g += "".join(f'<path d="M{x0 + 30 + k * 60 + r * 14} {y - 10} q12 6 0 16" fill="none" stroke="#8a5a33" stroke-width="3"/>' for k in range(4))
    return g

def ladder(x0=-300, x1=-10, y=-180):
    rungs = "".join(f'<path d="M{xx} {y - 10} v24" stroke="{K}" stroke-width="5"/>' for xx in range(x0 + 20, x1, 30))
    return f'<rect x="{x0}" y="{y - 14}" width="{x1 - x0}" height="32" fill="#e6ebf0" {O4}/>{rungs}'

def firebody():
    return (f'<rect x="-300" y="-170" width="300" height="130" rx="6" fill="#ef3b2c" {O}/>' + "".join(f'<rect x="{xx}" y="-150" width="60" height="70" rx="6" fill="#c92a1c" {O4}/>' for xx in (-280, -200, -120))
            + ladder() + f'<path d="M-300 -80 H0" stroke="#ffd23f" stroke-width="8"/>')

def garbage():
    return (f'<path d="M-290 -40 V-220 Q-290 -240 -260 -240 H-10 V-40 Z" fill="#3fae49" {O}/><path d="M-290 -220 L-330 -170 V-60 L-290 -40" fill="#2f8f3a" {O}/>'
            + "".join(f'<path d="M{xx} -220 V-60" stroke="#2f8f3a" stroke-width="8"/>' for xx in (-230, -170, -110, -50))
            + f'<path d="M-170 -170 a28 28 0 1 1 1 0" fill="none" stroke="#fff" stroke-width="8"/>')

def dumpbed(tilt=0, rocks=True):
    rk = "".join(f'<ellipse cx="{xx}" cy="{yy}" rx="34" ry="24" fill="#9aa3ad" {O4}/>' for xx, yy in ((-230, -190), (-170, -200), (-110, -195), (-60, -185), (-200, -220), (-130, -230))) if rocks else ""
    return f'<g transform="rotate({-tilt} -300 -60)">{rk}<path d="M-300 -60 L-310 -180 H0 L-10 -60 Z" fill="#ffd23f" {O}/><path d="M-290 -150 H-20" stroke="#c9a000" stroke-width="6"/></g>'

def littlecar(x, y, s=1, c="#7cc7ff", tilt=0):
    return (f'<g transform="translate({x} {y}) rotate({tilt}) scale({s})"><path d="M-100 -30 V-70 Q-60 -130 0 -130 Q60 -130 90 -70 H110 V-30 Z" fill="{c}" {O}/>'
            f'<path d="M-50 -76 Q-30 -114 0 -114 V-76 Z M14 -76 V-114 Q44 -110 66 -76 Z" fill="#dff3ff" {O4}/>' + wheel(-60, -26, 28) + wheel(60, -26, 28) + '</g>')

def ground(sky="#dff3ff", y=480, c="#c9ced6", road=True):
    g = f'<rect width="600" height="600" fill="{sky}"/><rect y="{y}" width="600" height="{600 - y}" fill="{c}"/><path d="M0 {y} H600" stroke="{K}" stroke-width="6"/>' + cloud(110, 80, .7)
    if road:
        g += "".join(f'<rect x="{x}" y="{y + 70}" width="50" height="10" fill="#fff"/>' for x in range(20, 600, 100))
    return g

P = {}
# cover: three trucks in a row
P["cover"] = svg("#dff3ff", ground() + truck(200, 470, .5, "#3fae49", flatbed(logs())) + truck(500, 470, .5, "#2f9be1", dumpbed()) + truck(350, 595, .75, "#ef3b2c", boxbody("#ffd23f")))

# p3 different kinds of trucks do different jobs: a cement mixer at a building site
P["p3"] = svg("#dff3ff", ground("#dff3ff", 480, "#d9c27a", False) + f'<rect x="420" y="200" width="150" height="280" fill="#d9a86a" {O}/>' + "".join(f'<rect x="{x}" y="{y}" width="40" height="40" fill="#cfeaff" {O4}/>' for x in (440, 510) for y in (230, 310))
    + f'<path d="M480 200 V60 H580 M560 60 V140" fill="none" stroke="#ffd23f" stroke-width="10"/>' + truck(300, 560, .95, "#2f6fb5", mixer()))

# p4 trucks are all around: a town street with a fire truck, a street sweeper and a crane truck
P["p4"] = svg("#dff3ff", ground() + house(20, 470, 150, 120, "#ffd27a", "#ef6f6c") + house(420, 470, 150, 120, "#bfe6ff", "#7c4dff")
    + truck(200, 595, .55, "#ef3b2c", firebody(), light=True) + truck(500, 595, .5, "#fff", f'<rect x="-200" y="-180" width="200" height="140" rx="30" fill="#e6ebf0" {O}/>' + part("spin", f'<circle cx="-150" cy="-30" r="34" fill="#ffd23f" {O4}/>', "-150px -30px"))
    + truck(300, 470, .3, "#ef3b2c", flatbed(f'<path d="M-200 -80 L-80 -260 L40 -240" fill="none" stroke="#ffd23f" stroke-width="16"/>')))

# p5 pickup trucks have an open place in the back to carry things
P["p5"] = svg("#e8f6ff", ground("#e8f6ff", 480, "#8bd46a", False) + f'<path d="M0 560 H600" stroke="#c9ced6" stroke-width="60"/>' + truck(330, 590, 1.0, "#ffd23f",
    pickupbed("#3d4b5c", f'<rect x="-200" y="-170" width="70" height="60" fill="#c98a4b" {O4}/><rect x="-120" y="-160" width="60" height="50" fill="#c98a4b" {O4}/><ellipse cx="-50" cy="-130" rx="40" ry="24" fill="#ffd23f" {O4}/>'), h=150, wheels=(-160, 70)))

# p6 tow trucks pull other cars
P["p6"] = svg("#dff3ff", ground() + truck(430, 580, .8, "#fff", f'<rect x="-200" y="-110" width="200" height="70" fill="#ff8a1f" {O}/><path d="M-120 -110 L-250 -200 L-300 -120" fill="none" stroke="{K}" stroke-width="10"/>', light=True)
    + littlecar(110, 580, .9, "#2f9be1", -8) + f'<path d="M190 500 L190 470" stroke="{K}" stroke-width="6"/>')

# p7 delivery trucks have a closed place in the back to carry many things
P["p7"] = svg("#fff8e0", ground("#fff8e0", 480, "#c9ced6") + "".join(f'<circle cx="{x}" cy="470" r="14" fill="#ffd23f" {O4}/>' for x in range(20, 600, 40)) + truck(360, 590, 1.0, "#ef3b2c", boxbody("#ffd23f", 220,
    f'<rect x="-230" y="-190" width="80" height="60" fill="#c98a4b" {O4}/><path d="M-230 -160 H-150 M-190 -190 V-130" stroke="#8a5a33" stroke-width="4"/>'), wheels=(-220, -120, 70)))

# p8 flatbed trucks have a flat place in the back and carry big things: logs on a forest road
P["p8"] = svg("#dff3ff", ground("#dff3ff", 480, "#a8b06a") + "".join(pine(x, 480, .5, "#2f7f4a") for x in (40, 120, 480, 560)) + truck(360, 590, .95, "#2f6fb5", flatbed(logs()), wheels=(-250, -180, 70)))

# p9 fire trucks carry firefighters to fires
P["p9"] = svg("#ffe9c2", ground("#ffe9c2") + f'<rect x="420" y="240" width="160" height="240" fill="#d9a86a" {O}/>' + part("bob", f'<path d="M440 240 Q460 160 490 200 Q500 130 530 190 Q560 150 560 240 Z" fill="#ff8a1f" {O4}/>')
    + truck(270, 590, .9, "#ef3b2c", firebody(), light=True, wheels=(-230, -150, 70))
    + person("dad", 500, 600, .42, "happy", hat=firehelmet(), colors=dict(shirt="#3d4b5c", pants="#3d4b5c", shoes="#2b2b2b")))

# p10 garbage trucks pick up trash
P["p10"] = svg("#dff3ff", ground() + truck(280, 590, .9, "#3fae49", garbage(), wheels=(-230, -150, 70))
    + "".join(f'<path d="M{x - 36} 470 L{x - 30} 390 H{x + 30} L{x + 36} 470 Z" fill="{c}" {O}/><rect x="{x - 40}" y="378" width="80" height="16" rx="6" fill="{c}" {O4}/>' for x, c in ((460, "#2f9be1"), (550, "#9aa3ad"))))

# p11 the dump truck carries heavy rocks and dumps them in another place
P["p11"] = svg("#ffd9b0", ground("#ffd9b0", 480, "#c9783a", False) + f'<path d="M-10 480 L120 300 L260 480 Z M380 480 L500 330 L620 480 Z" fill="#a8582a" {O}/>'
    + truck(390, 590, .9, "#ffd23f", dumpbed(18), wheels=(-230, -150, 70), puff=False)
    + "".join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="20" fill="#9aa3ad" {O4}/>' for x, y in ((60, 570), (110, 585), (85, 540), (140, 565))))

# p12 all kinds of trucks are important: an ambulance, a box truck and a log truck help us
P["p12"] = svg("#dff3ff", ground() + truck(170, 470, .45, "#3fae49", flatbed(logs())) + truck(430, 470, .45, "#2f9be1", boxbody("#fff", 200))
    + truck(300, 595, .55, "#fff", boxbody("#fff", 200, f'<path d="M-170 -170 v60 M-200 -140 h60" stroke="#ef3b2c" stroke-width="18"/>'), light=True) + heart(300, 90, .6))

save("trucking", P)

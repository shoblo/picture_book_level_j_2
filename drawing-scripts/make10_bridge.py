"""Building a Bridge — new pictures for Picture books 10th part 1 (a photo book: every picture is a new drawing,
and none of the real bridges is copied - each bridge here is a made-up one of its kind).
Workers are roster grown-ups with b5lib's hard hat and safety vest; cars are make9_city.py's car (borrowed,
unchanged).  New: a river scene, a blue suspension bridge, a floating pontoon bridge, a steel arch over a canyon, a log
bridge and a rope bridge, a stone aqueduct, the four bridge types (overpass, aqueduct, viaduct, causeway) as
small labelled pictures, a cable-stayed bridge, a crane on a barge driving a steel pile, a dam holding back the
water, piers like table legs, caps and girders, steel bars and a concrete mixer chute.
Moving parts: car wheels spin, boats and water bob, the crane hook and clouds drift, the hammer bobs.
The sun never moves."""
from b10lib import *

car = borrow10("make9_city.py", ["car"])["car"]

def sky(c="#bfe9ff", sun_at=(520, 80)):
    return f'<rect width="600" height="600" fill="{c}"/>' + (sun(*sun_at, 34) if sun_at else "") + part("drift", cloud(130, 90, .5))

def river(y=420, c="#2f86d0"):
    return (f'<rect y="{y}" width="600" height="{620 - y}" fill="{c}" {O}/>'
            + part("bob", "".join(f'<path d="M{x} {y + 40 + (x % 3) * 40} q20 -10 40 0" fill="none" stroke="#ffffff" stroke-width="5" opacity=".7"/>' for x in range(20, 600, 90))))

def banks(y=420, c="#8bd46a"):
    return f'<path d="M-10 {y - 30} L110 {y - 20} L140 {y + 190} H-10 Z M610 {y - 30} L490 {y - 20} L460 {y + 190} H610 Z" fill="{c}" {O}/>'

def road(x0, x1, y, h=22, c="#7d8794"):
    return f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{h}" fill="{c}" {O}/><path d="M{x0 + 10} {y + h / 2} H{x1 - 10}" stroke="#ffd23f" stroke-width="4" stroke-dasharray="18 14"/>'

def boat(x, y, s=1, c="#ffffff"):
    return part("bob", f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 0 H60 L40 30 H-40 Z" fill="{c}" {O}/><path d="M0 0 V-70 L40 -10 Z" fill="#ffd23f" {O4}/></g>')

def qy(t, y0, yc, y1):
    """the height of a quadratic curve at t (0..1) from y0 through control yc to y1"""
    return (1 - t) ** 2 * y0 + 2 * t * (1 - t) * yc + t ** 2 * y1

def suspension(x0=40, x1=560, deck_y=330, top=120, c="#2f6fd0"):
    a, b = x0 + 140, x1 - 140
    ctrl = 2 * (deck_y - 20) - top          # the main cable sags to 20 above the deck in the middle
    towers = "".join(f'<rect x="{tx - 18}" y="{top}" width="36" height="{620 - top}" fill="{c}" {O}/><path d="M{tx - 18} {top + 60} H{tx + 18} M{tx - 18} {top + 130} H{tx + 18}" stroke="{K}" stroke-width="5"/>' for tx in (a, b))
    cable = (f'<path d="M-10 {deck_y - 4} Q{(a - 10) / 2:.0f} {deck_y - 4} {a} {top + 6}" fill="none" stroke="{c}" stroke-width="10"/>'
             f'<path d="M{a} {top + 6} Q{(a + b) / 2:.0f} {ctrl} {b} {top + 6}" fill="none" stroke="{K}" stroke-width="12"/><path d="M{a} {top + 6} Q{(a + b) / 2:.0f} {ctrl} {b} {top + 6}" fill="none" stroke="{c}" stroke-width="7"/>'
             f'<path d="M{b} {top + 6} Q{(b + 610) / 2:.0f} {deck_y - 4} 610 {deck_y - 4}" fill="none" stroke="{c}" stroke-width="10"/>')
    hang = "".join(f'<path d="M{hx} {deck_y} V{qy((hx - a) / (b - a), top + 6, ctrl, top + 6):.0f}" stroke="{c}" stroke-width="4"/>' for hx in range(a + 20, b - 10, 22))
    return towers + hang + cable + f'<rect x="-10" y="{deck_y}" width="620" height="22" fill="{c}" {O}/>'

def pontoon(x, y, n=5):
    return "".join(f'<ellipse cx="{x + k * 70}" cy="{y + 14}" rx="30" ry="14" fill="#9aa3ad" {O4}/>' for k in range(n)) + f'<rect x="{x - 40}" y="{y - 10}" width="{70 * n + 10}" height="18" fill="#c98a4b" {O4}/>'

def steelarch(y=330, c="#7d8794"):
    """a steel arch under the road, from the canyon walls (80 and 520, y+220) up to y+90 in the middle"""
    ribs = "".join(f'<path d="M{rx} {y} V{qy((rx - 80) / 440, y + 220, y - 40, y + 220):.0f}" stroke="{c}" stroke-width="6"/>' for rx in range(120, 490, 40))
    return ribs + f'<path d="M80 {y + 220} Q300 {y - 40} 520 {y + 220}" fill="none" stroke="{K}" stroke-width="24"/><path d="M80 {y + 220} Q300 {y - 40} 520 {y + 220}" fill="none" stroke="{c}" stroke-width="14"/>' + road(-10, 610, y - 22)

def througharch(y=290, x0=60, x1=620, top=80, c="#7d8794"):
    """a steel arch rising above the road, with hangers from the arch down to the road"""
    ctrl = 2 * top - y
    hang = "".join(f'<path d="M{hx} {y} V{qy((hx - x0) / (x1 - x0), y + 10, ctrl, y + 10):.0f}" stroke="{c}" stroke-width="5"/>' for hx in range(x0 + 40, x1 - 20, 40))
    return hang + f'<path d="M{x0} {y + 10} Q{(x0 + x1) / 2} {ctrl} {x1} {y + 10}" fill="none" stroke="{K}" stroke-width="26"/><path d="M{x0} {y + 10} Q{(x0 + x1) / 2} {ctrl} {x1} {y + 10}" fill="none" stroke="{c}" stroke-width="16"/>' + road(-10, 610, y - 2)

def canyon():
    return sky("#ffd9a8") + f'<path d="M-10 300 H180 L230 610 H-10 Z M610 300 H420 L370 610 H610 Z" fill="#d9773a" {O}/><path d="M230 610 L250 560 H350 L370 610 Z" fill="#2f86d0" {O4}/>'

def logbridge():
    return (f'<rect x="80" y="380" width="440" height="40" rx="20" fill="#8a5a34" {O}/>' + "".join(f'<circle cx="{lx}" cy="400" r="16" fill="#c98a4b" {O4}/>' for lx in (100, 500)))

def ropebridge(y=220, x0=50, x1=550, sag=120):
    """two sagging ropes between posts with planks lying along the lower one"""
    yy = lambda x, dy: qy((x - x0) / (x1 - x0), y + dy, y + dy + sag * 2, y + dy)
    ropes = "".join(f'<path d="M{x0} {y + dy} Q{(x0 + x1) / 2} {y + dy + 2 * sag} {x1} {y + dy}" fill="none" stroke="#a0683a" stroke-width="6"/>' for dy in (0, 60))
    planks = "".join(f'<rect x="{px - 11}" y="{yy(px, 60) - 6:.0f}" width="22" height="12" fill="#c98a4b" {O4}/>' for px in range(x0 + 20, x1 - 10, 28))
    return ropes + planks

def stonearches(x0, x1, y, h, n, c="#d9b86a", tiers=2):
    g = ""
    w = (x1 - x0) / n
    for t in range(tiers):
        ty = y - t * h
        g += f'<rect x="{x0}" y="{ty - h}" width="{x1 - x0}" height="{h}" fill="{c}" {O}/>' + "".join(f'<path d="M{x0 + k * w + w * .15:.0f} {ty} V{ty - h * .45:.0f} Q{x0 + k * w + w / 2:.0f} {ty - h * .95:.0f} {x0 + (k + 1) * w - w * .15:.0f} {ty - h * .45:.0f} V{ty} Z" fill="#bfe9ff" {O4}/>' for k in range(n))
        n *= 2 if t == 0 else 1; w = (x1 - x0) / n
    return g

def overpass(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#dff3ff"/><rect x="{x}" y="{y + h - 30}" width="{w}" height="30" fill="#7d8794"/>'
            + "".join(f'<rect x="{x + px}" y="{y + 40}" width="16" height="{h - 70}" fill="#9aa3ad" {O4}/>' for px in (30, w / 2 - 8, w - 46)) + f'<rect x="{x}" y="{y + 26}" width="{w}" height="18" fill="#c9ced6" {O4}/>')

def aqueduct_pic(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#dff3ff"/><rect x="{x}" y="{y + h - 20}" width="{w}" height="20" fill="#8bd46a"/>' + stonearches(x, x + w, y + h - 20, (h - 30) / 2, 3)

def viaduct_pic(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#dff3ff"/><path d="M{x} {y + h} Q{x + w / 2} {y + 30} {x + w} {y + h} Z" fill="#8bd46a"/>'
            + f'<rect x="{x}" y="{y + 30}" width="{w}" height="14" fill="#c9ced6" {O4}/>' + "".join(f'<rect x="{x + px}" y="{y + 44}" width="10" height="{h - 44}" fill="#9aa3ad" {O4}/>' for px in range(20, int(w) - 10, 40)))

def causeway_pic(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#dff3ff"/><rect x="{x}" y="{y + h * .5}" width="{w}" height="{h * .5}" fill="#5ac8f5"/>'
            + f'<rect x="{x}" y="{y + h * .5 - 8}" width="{w}" height="12" fill="#c9ced6" {O4}/>' + "".join(f'<rect x="{x + px}" y="{y + h * .5 + 4}" width="6" height="24" fill="#9aa3ad"/>' for px in range(10, int(w), 26)))

def cell(x, y, w, h, pic, label, cid):
    """one small labelled picture of a bridge type (label "" for none)"""
    tag = (f'<rect x="{x + 10}" y="{y + 8}" width="{w - 20}" height="34" rx="8" fill="#ffffff" {O4}/>' + text(x + w / 2, y + 34, label, 22)) if label else ""
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/></clipPath><g clip-path="url(#{cid})">{pic(x, y, w, h)}</g>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="none" {O}/>' + tag)

def worker(who, x, y, s=.5, expr="happy", over="", wave=False):
    return person(who, x, y, s, expr, hat=hardhat(), over=vest() + over, wave=wave)

def crane(x, y, s=1, hook=(0, 0), load=""):
    hx, hy = hook
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-90" y="-50" width="180" height="50" fill="#ef4b3c" {O}/><rect x="-50" y="-110" width="80" height="60" fill="#ffd23f" {O}/>'
            f'<path d="M-20 -110 L{hx} {hy - 300}" stroke="{K}" stroke-width="16"/><path d="M-20 -110 L{hx} {hy - 300}" stroke="#ffd23f" stroke-width="8"/>'
            + part("drift", f'<path d="M{hx} {hy - 300} V{hy}" stroke="{K}" stroke-width="4"/>{load}') + '</g>')

def barge(x, y, w=300):
    return part("bob", f'<rect x="{x - w / 2}" y="{y - 30}" width="{w}" height="40" fill="#5a6a7a" {O}/>')

def pile(x, y, h=200, c="#ef6f3c"):
    return f'<rect x="{x - 16}" y="{y - h}" width="32" height="{h}" fill="{c}" {O}/><ellipse cx="{x}" cy="{y - h}" rx="16" ry="6" fill="#c9ced6" {O4}/>'

def pier(x, y, h=200, cap=False):
    c = f'<rect x="{x - 64}" y="{y - h - 30}" width="128" height="30" fill="#dfe3e8" {O}/>' if cap else ""
    return f'<rect x="{x - 28}" y="{y - h + 30}" width="56" height="{h - 30}" fill="#c9ced6" {O}/><path d="M{x - 28} {y - h + 30} L{x - 50} {y - h} H{x + 50} L{x + 28} {y - h + 30} Z" fill="#c9ced6" {O}/>{c}'

def label(x, y, t, tx, ty):
    return f'<path d="M{x} {y} L{tx} {ty}" stroke="{K}" stroke-width="4"/><rect x="{x - 50}" y="{y - 30}" width="100" height="36" rx="8" fill="#ffffff" {O4}/>' + text(x, y - 4, t, 24)

def cablestayed(y=350):
    tw = "".join(f'<path d="M{tx} 600 V140" stroke="{K}" stroke-width="30"/><path d="M{tx} 600 V140" stroke="#ffffff" stroke-width="18"/>' for tx in (180, 420))
    cab = "".join(f'<path d="M{tx} {150 + k * 14} L{tx + d * (40 + k * 30)} {y}" stroke="#ffffff" stroke-width="3"/>' for tx in (180, 420) for d in (-1, 1) for k in range(5))
    return tw + cab + road(-10, 610, y)

def mixer_chute(x, y):
    return f'<path d="M{x} {y} L{x + 140} {y - 140}" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M{x} {y} L{x + 140} {y - 140}" stroke="#9aa3ad" stroke-width="22" stroke-linecap="round"/>' + part("bob", f'<path d="M{x - 10} {y + 10} q-10 30 0 60" stroke="#a8a8a8" stroke-width="20" stroke-linecap="round" fill="none"/>')

def rebar(y=500):
    return f'<rect x="-10" y="{y}" width="620" height="110" fill="#bfbfbf" {O}/>' + "".join(f'<path d="M{x} {y + 10} L{x + 60} {y + 100}" stroke="#8a4a2a" stroke-width="5"/>' for x in range(-40, 600, 40)) + "".join(f'<path d="M-10 {yy} H610" stroke="#8a4a2a" stroke-width="5"/>' for yy in range(y + 20, y + 110, 26))

P = {}
# cover: a blue suspension bridge over the bay
P["cover"] = svg("#bfe9ff", sky() + river(400) + suspension() + car(200, 326, .5, "#ffd23f") + car(420, 326, .5, "#3fbf7f") + boat(300, 480, .8))

# p3 Bridges go over rivers and lakes, bays and swamps, highways and railroads. Some even float.
P["p3"] = svg("#bfe9ff", sky() + river(360) + suspension(40, 560, 280, 90) + car(160, 276, .45, "#ef4b3c") + pontoon(120, 470, 6) + boat(480, 560, .6))

# p4 Bridges are long and short ... high above the water ... carry cars, trucks, trains, and buses ... people ... water or oil.
P["p4"] = svg("#ffd9a8", canyon() + steelarch(300) + car(200, 296, .5, "#2f9be1") + car(400, 296, .5, "#ffd23f"))

# p5 The first bridges were made out of wood, rope, or stone. Today, most are made of steel and concrete.
P["p5"] = svg("#bfe9ff", sky() + river(430) + skyline(430, seed=4) + f'<rect x="60" y="260" width="70" height="200" fill="#d9c7a0" {O}/>'
    + througharch(290))

# p6 The first bridges were simple: logs placed across a stream, ropes stretched across a river.
P["p6"] = svg("#d8f2ff", f'<rect width="600" height="600" fill="#d8f2ff"/>' + blob([(-20, 60, 110), (620, 70, 110)], "#3f9a3a") + ropebridge(140)
    + f'<path d="M50 130 V420 M550 130 V420" stroke="#8a5a34" stroke-width="16"/>' + f'<rect y="420" width="600" height="190" fill="#8bd46a" {O}/><path d="M-10 480 Q300 450 610 480 V560 Q300 530 -10 560 Z" fill="#5ac8f5" {O}/>'
    + f'<rect x="100" y="470" width="400" height="34" rx="17" fill="#8a5a34" {O}/><circle cx="116" cy="487" r="13" fill="#c98a4b" {O4}/>')

# p7 Later, stones were used to build stronger and longer bridges ... Today they are concrete and steel, across longer distances.
P["p7"] = svg("#bfe9ff", sky() + river(430) + blob([(-20, 400, 80), (620, 400, 80)], "#6cc04a") + stonearches(40, 560, 430, 120, 4))

# p8 There are names for different types of bridges. This table shows some of the types.
P["p8"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/>' + f'<rect x="60" y="60" width="480" height="380" rx="20" fill="#ffffff" {O}/>'
    + cell(90, 90, 200, 150, overpass, "", "c1") + cell(310, 90, 200, 150, aqueduct_pic, "", "c2") + cell(90, 260, 200, 150, viaduct_pic, "", "c3") + cell(310, 260, 200, 150, causeway_pic, "", "c4")
    + person("kai", 300, 620, .32, "excited", wave=True))

# p9 (the table) Overpass, aqueduct, viaduct, causeway.
P["p9"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/>' + cell(20, 20, 270, 270, overpass, "OVERPASS", "d1") + cell(310, 20, 270, 270, aqueduct_pic, "AQUEDUCT", "d2")
    + cell(20, 310, 270, 270, viaduct_pic, "VIADUCT", "d3") + cell(310, 310, 270, 270, causeway_pic, "CAUSEWAY", "d4"))

# p10 Building bridges is a big job ... many years ... millions of dollars ... many workers ... a bridge over a river.
P["p10"] = svg("#bfe9ff", sky() + river(400) + cablestayed(330) + worker("uncle", 90, 600, .36) + worker("aunt", 190, 600, .36, wave=True) + worker("ben", 290, 600, .36))

# p11 First, workers build supports under the water: steel tubes (piles) hammered into the river bottom, filled with concrete.
P["p11"] = svg("#e6ecf2", sky("#e6ecf2", None) + river(380) + barge(300, 420, 360) + crane(220, 400, 1, (180, 40), pile(180, 200, 220))
    + pile(430, 470, 120) + pile(500, 470, 100) + label(520, 250, "pile", 470, 330))

# p12 Next, workers put supports across the piles ... a special dam holds the water back. The workers can work where it is dry.
P["p12"] = svg("#bfe9ff", sky() + river(300) + f'<rect x="80" y="320" width="440" height="290" fill="#8a7a6a" {O}/><rect x="100" y="340" width="400" height="270" fill="#c9b8a0" {O4}/>'
    + "".join(pile(px, 560, 80, "#c9ced6") for px in (170, 260, 350, 440)) + worker("uncle", 220, 600, .3) + worker("ben", 400, 600, .3) + label(300, 290, "dam", 300, 330))

# p13 Next, workers build piers. They are like the legs on a table. They will hold up the bridge.
P["p13"] = svg("#bfe9ff", sky() + river(430) + pier(150, 560, 250) + pier(330, 560, 230) + pier(510, 560, 210) + crane(560, 430, .8, (-150, -100), "") + label(330, 170, "pier", 330, 280))

# p14 Then caps go on the tops of the piers. Concrete girders are put between two piers. The girders hold up the roadway.
P["p14"] = svg("#bfe9ff", sky() + river(430) + pier(120, 560, 220, cap=True) + pier(340, 560, 220, cap=True) + f'<rect x="100" y="290" width="260" height="30" fill="#c9ced6" {O}/>'
    + crane(560, 440, .9, (-150, -90), f'<rect x="-280" y="-90" width="260" height="30" fill="#c9ced6" {O}/>') + label(230, 230, "girder", 230, 290))

# p15 Steel bars ... concrete poured over the steel bars ... gets hard. Finally, the new bridge is ready for traffic.
P["p15"] = svg("#bfe9ff", sky() + rebar(470) + mixer_chute(330, 480) + worker("uncle", 160, 600, .46) + worker("aunt", 480, 600, .46, wave=True)
    + road(-10, 610, 330) + car(150, 326, .5, "#ef4b3c") + car(430, 326, .5, "#2f9be1") + "".join(f'<rect x="{px}" y="352" width="30" height="120" fill="#c9ced6" {O4}/>' for px in (60, 300, 520)))

save("building-a-bridge", P)

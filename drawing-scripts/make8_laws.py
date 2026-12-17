"""Laws for Kids — new pictures for Picture books 8th.
A family — roster Leo, his mum (roster Mom), his dad (roster Dad), baby in a stroller and Bud, a brown dog with a
red collar and a round name tag — follows the laws: Bud on a leash at the crossing, Bud's address tag in close-up,
a car seat, waiting for the walking-man signal, a bike lane, bike helmets, a "please don't pick" sign by the
flowers, a trash can in the park, and a crossing guard with a STOP sign.
Moving parts: eyes blink, Bud's tail wags, the signal lamp twinkles, wheels spin, the flowers tilt."""
from b8lib import *
import vehicles as V

_c = borrow8("make_city.py", ["car", "wheel"]); car = _c["car"]
HR, HL = (92, -226), (-92, -226)

def bud(x, y, s=.5, flip=False, head_dy=0):
    return sniffer(x, y, s, flip, c="#b8742a", patch="#7a4a1a", head_dy=head_dy)

def walk_bud(px, py, ps, dx, dy, ds):
    """Bud facing back toward the person on his left, and a red leash from the person's right hand
    (px + 92ps, py - 226ps) to Bud's collar"""
    hx, hy = px + 92 * ps, py - 226 * ps
    cx, cy = dx - 100 * ds, dy - 140 * ds
    return bud(dx, dy, ds, flip=True) + f'<path d="M{hx:.0f} {hy:.0f} Q{(hx + cx) / 2:.0f} {max(hy, cy) + 40:.0f} {cx:.0f} {cy:.0f}" fill="none" stroke="#ef4b3c" stroke-width="5"/>'

def stroller(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 -150 Q-70 -60 0 -60 H70 V-110 Q20 -110 0 -160 Z" fill="#ff8a1f" {O}/>'
            f'<path d="M70 -110 L110 -200" stroke="{K}" stroke-width="8"/><path d="M-50 -60 L-60 -20 M50 -60 L60 -20" stroke="{K}" stroke-width="6"/>'
            f'<circle cx="-60" cy="-14" r="16" fill="#3d4651" {O4}/><circle cx="60" cy="-14" r="16" fill="#3d4651" {O4}/>'
            f'<circle cx="-10" cy="-120" r="26" fill="#f2c9a0" {O4}/><path d="M-20 -122 v2 M2 -122 v2" stroke="{K}" stroke-width="5" stroke-linecap="round"/><path d="M-18 -108 q8 6 16 0" fill="none" stroke="{K}" stroke-width="3"/></g>')

def street(sky="#cfeeff"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + building(30, 300, 180, 200, "#f6d9b0", rows=2, cols=3) + building(390, 300, 190, 240, "#c9e0b8", rows=3, cols=3)
            + f'<rect y="300" width="600" height="70" fill="#d7dde3"/><path d="M0 300 H600 M0 370 H600" stroke="{K}" stroke-width="5"/>'
            + f'<rect y="370" width="600" height="230" fill="#7d8794"/>' + "".join(f'<rect x="{x}" y="390" width="56" height="190" fill="#fff"/>' for x in range(30, 600, 100)))

def walksign(x, y, walk=True):
    man = (f'<circle cx="{x}" cy="{y - 34}" r="7" fill="#fff"/><path d="M{x} {y - 26} L{x - 2} {y - 6} M{x - 2} {y - 6} L{x - 10} {y + 8} M{x - 2} {y - 6} L{x + 8} {y + 6} M{x} {y - 22} L{x - 12} {y - 12} M{x} {y - 22} L{x + 12} {y - 14}" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
           if walk else f'<path d="M{x - 14} {y - 30} h28 v40 h-28 Z" fill="#ff5c3a"/>')
    return (f'<rect x="{x - 6}" y="{y + 30}" width="12" height="{470 - y}" fill="#5d6670" {O4}/><rect x="{x - 40}" y="{y - 60}" width="80" height="94" rx="10" fill="#3d4651" {O}/>'
            + part("twinkle", f'<rect x="{x - 30}" y="{y - 50}" width="60" height="74" rx="6" fill="{"#2fc47a" if walk else "#7a2a20"}"/>' + man))

def tag_closeup():
    face = (f'<rect width="600" height="600" fill="#ffe9c8"/><circle cx="300" cy="250" r="200" fill="#b8742a" {O}/><path d="M120 120 Q60 260 130 330 Q170 220 160 140 Z M480 120 Q540 260 470 330 Q430 220 440 140 Z" fill="#7a4a1a" {O}/>'
            + part("blink", f'<circle cx="230" cy="220" r="20" fill="{K}"/><circle cx="370" cy="220" r="20" fill="{K}"/><circle cx="236" cy="212" r="6" fill="#fff"/><circle cx="376" cy="212" r="6" fill="#fff"/>', "50% 37%")
            + f'<ellipse cx="300" cy="300" rx="90" ry="60" fill="#e8c79a" {O4}/><ellipse cx="300" cy="276" rx="34" ry="24" fill="{K}"/><path d="M270 330 Q300 350 330 330" fill="none" stroke="{K}" stroke-width="6"/>'
            + f'<path d="M140 420 Q300 470 460 420 L460 456 Q300 506 140 456 Z" fill="#ef4b3c" {O}/>')
    tag = f'<path d="M300 470 V500" stroke="{K}" stroke-width="6"/><circle cx="300" cy="540" r="54" fill="#7cc7ff" {O}/>' + text(300, 534, "BUD", 30) + text(300, 566, "12 Elm Rd", 16)
    return face + part("tilt", tag, "50% 78%")

def carinside():
    return (f'<rect width="600" height="600" fill="#2f7de1"/><rect x="40" y="40" width="520" height="300" rx="30" fill="#bfe6ff" {O}/>' + "".join(f'<rect x="{bx}" y="{by}" width="60" height="30" fill="#d9775a" stroke="#a8503a" stroke-width="3"/>' for bx in range(40, 560, 62) for by in range(180, 340, 32))
            + f'<rect x="40" y="330" width="520" height="270" fill="#9aa3ad"/>')

def carseat(x, y):
    return (f'<path d="M{x - 90} {y} V{y - 220} Q{x - 90} {y - 280} {x - 30} {y - 280} H{x + 30} Q{x + 90} {y - 280} {x + 90} {y - 220} V{y} Z" fill="#3d4651" {O}/>'
            f'<path d="M{x - 70} {y - 20} V{y - 200} Q{x - 70} {y - 250} {x - 20} {y - 250} H{x + 20} Q{x + 70} {y - 250} {x + 70} {y - 200} V{y - 20} Z" fill="#ff8a1f"/>')

def bikelane(sky="#cfeeff"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + tree(80, 320, .6) + tree(520, 330, .5) + f'<rect y="320" width="600" height="280" fill="#7d8794"/><path d="M0 320 H600" stroke="{K}" stroke-width="5"/>'
            + f'<rect y="470" width="600" height="110" fill="#3fae7a"/><path d="M0 470 H600 M0 580 H600" stroke="#fff" stroke-width="8"/>' + text(300, 560, "BIKE LANE", 48, "#fff")
            + "".join(f'<rect x="{x}" y="390" width="60" height="10" fill="#ffd23f"/>' for x in range(20, 600, 120)))

def rider(x, y, who, s=.42, c="#ef4b3c", helmet="#2f9be1"):
    """a roster person riding a bike (vehicles.bike's own rider), wheels on y, with a bike helmet on"""
    p, skin, cols = ROSTER[who]
    bs = s * 1.3
    return V.bike(x, y, bs, c, rider=(p, skin, cols.get("shirt", "#ef4b3c"))) + f'<g transform="translate({x} {y}) scale({bs}) translate(-56 -270) scale(.55)">{bikehelmet(helmet)}</g>'

def park(sky="#d8f2ff"):
    return f'<rect width="600" height="600" fill="{sky}"/>' + tree(90, 360, .8) + tree(520, 350, .7) + f'<path d="M-10 360 Q300 330 610 360 V610 H-10 Z" fill="#8bd46a" {O}/><path d="M250 610 Q300 450 420 360" fill="none" stroke="#e8d6a8" stroke-width="70"/>'

def trashcan(x, y):
    return f'<path d="M{x - 50} {y - 130} H{x + 50} L{x + 40} {y} H{x - 40} Z" fill="#3fae49" {O}/><rect x="{x - 60}" y="{y - 150}" width="120" height="26" rx="8" fill="#2f8f3a" {O}/>' + "".join(f'<path d="M{x + dx} {y - 110} V{y - 20}" stroke="#2f8f3a" stroke-width="6"/>' for dx in (-20, 0, 20))

def stopsign(hx, hy):
    pts = " ".join(f"{hx + 46 * math.cos(math.pi / 8 + k * math.pi / 4):.0f},{hy - 120 + 46 * math.sin(math.pi / 8 + k * math.pi / 4):.0f}" for k in range(8))
    return f'<path d="M{hx} {hy} V{hy - 80}" stroke="{K}" stroke-width="10"/><polygon points="{pts}" fill="#ef3b2c" {O4}/>' + text(hx, hy - 110, "STOP", 24, "#fff")

def vest():
    return f'<path d="M-62 -380 L-70 -230 H70 L62 -380 Z" fill="#ffd23f" {O4}/><path d="M-66 -300 H66" stroke="#fff" stroke-width="10"/>'

P = {}
# cover: the family waits at the crossing — Leo with Bud on his leash, Mum with the stroller, Dad
P["cover"] = svg("#cfeeff", street() + walksign(560, 230) + person("dad", 90, 470, .5) + person("leo", 210, 480, .45) + walk_bud(210, 480, .45, 340, 480, .42) + person("mom", 430, 470, .5) + stroller(500, 470, .6))

# p3 Laws are rules that everyone must follow; laws protect people and the things they own (a bustling crossing)
P["p3"] = svg("#cfeeff", street() + walksign(560, 230) + car(110, 560, .9, "#2f7de1") + person("dad", 300, 470, .48) + person("mom", 400, 470, .48) + stroller(490, 470, .55))

# p4 a law says Bud must be on a leash when we walk: it keeps Bud and others safe
P["p4"] = svg("#cfeeff", street() + person("dad", 120, 590, .58) + person("leo", 260, 590, .52) + walk_bud(260, 590, .52, 460, 590, .58))

# p5 a law says Bud must wear a tag with our address, so people know where he lives if he's lost
P["p5"] = svg("#ffe9c8", tag_closeup())

# p6 a law says kids have to ride in special seats in cars: it keeps kids safe
belt = f'<path d="M210 380 L300 480 L390 380" fill="none" stroke="{K}" stroke-width="14"/><path d="M210 380 L300 480 L390 380" fill="none" stroke="#5d6670" stroke-width="8"/><rect x="284" y="466" width="32" height="26" rx="4" fill="#b8c0ca" {O4}/>'
P["p6"] = svg("#2f7de1", carinside() + carseat(300, 600) + f'<clipPath id="seatc"><rect width="600" height="460"/></clipPath><g clip-path="url(#seatc)">{bust("leo", 300, 330, .62, expr="happy")}</g>' + belt)

# p7 a law says we have to wait for a "walk" signal before we cross; it keeps us safe from passing cars
P["p7"] = svg("#cfeeff", street() + walksign(470, 200, walk=False) + car(330, 560, .9, "#ef4b3c") + person("leo", 120, 470, .5) + bud(210, 470, .4))

# p8 a law says bike riders must follow the traffic laws (riding in the bike lane past a traffic light)
light = f'<rect x="300" y="80" width="14" height="240" fill="#5d6670" {O4}/><rect x="270" y="60" width="74" height="150" rx="12" fill="#3d4651" {O}/>' + "".join(f'<circle cx="307" cy="{cy}" r="18" fill="{c}"/>' for cy, c in ((90, "#5a2a2a"), (134, "#5a5a2a"))) + part("twinkle", f'<circle cx="307" cy="178" r="18" fill="#2fc47a"/>')
P["p8"] = svg("#cfeeff", bikelane() + light + rider(170, 550, "leo") + rider(430, 550, "mom", .46, "#7c4dff", "#ff5fa2"))

# p9 a law says bike riders must wear helmets; it protects us if we have an accident (a whole group of riders)
P["p9"] = svg("#e6f6ff", bikelane("#e6f6ff") + rider(100, 560, "zoe", .36, "#3fbf7f", "#ffd23f") + rider(260, 560, "kai", .36, "#2f9be1", "#ef4b3c") + rider(420, 560, "mia", .36, "#ff8a1f", "#7c4dff")
    + rider(530, 470, "jack", .3, "#ef4b3c", "#3fbf7f"))

# p10 a law says people shouldn't pick flowers in the park, so more people can enjoy them
flowers_ = part("tilt", "".join(flower(fx, 560, .5, c, 50) for fx, c in ((330, "#ef3b2c"), (380, "#ff5fa2"), (430, "#ef3b2c"), (480, "#ffd23f"), (530, "#ef3b2c"))), "70% 95%")
sign = f'<rect x="560" y="430" width="10" height="140" fill="#8a5626" {O4}/><rect x="490" y="380" width="110" height="64" rx="8" fill="#fff" {O}/>' + flower(520, 420, .3, "#ef3b2c", 0) + '<path d="M555 392 L585 432 M585 392 L555 432" stroke="#ef3b2c" stroke-width="6"/>'
P["p10"] = svg("#d8f2ff", park() + person("dad", 180, 590, .58) + person("leo", 70, 590, .42, wave=True) + flowers_ + sign)

# p11 a law says people should put their trash in trash cans to keep the park clean for everyone
P["p11"] = svg("#d8f2ff", park() + bust("mom", 360, 330, .34) + bust("dad", 460, 330, .36) + table(410, 520, 260, 110, "#c98a4b", cloth="#ff8fa3") + trashcan(150, 590) + person("leo", 270, 600, .55, over=f'<g transform="translate(-140 -260)"><path d="M0 0 l20 -10 l14 14 l-10 16 Z" fill="#fff" {O4}/></g>'))

# p12 breaking laws can get you into trouble; following the laws helps everyone stay safe (a crossing guard)
P["p12"] = svg("#cfeeff", street() + person("aunt", 110, 590, .58, over=vest() + stopsign(*HR)) + person("dad", 260, 500, .45) + person("leo", 350, 510, .4) + walk_bud(350, 510, .4, 440, 510, .36) + person("mom", 520, 500, .45))

save("laws-for-kids", P)

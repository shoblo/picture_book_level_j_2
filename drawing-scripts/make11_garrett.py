"""Garrett Morgan and the Traffic Signal — new pictures for Picture books 11th part 1 (the book is photos; these are
our own drawings).  The man himself is a real person, so he is never drawn: the pictures show the busy streets,
his idea, his signal, his other inventions and his city instead.
New: an old-fashioned car (oldcar), a horse and buggy (buggy, using the library horse), an old-time street with lamp
posts, a bump-and-stars crash, a light-bulb idea over a drawing desk, a blueprint of a signal, a T-shaped STOP/GO arm
signal (armsignal), a corner with a crosswalk, a smoke hood on a hook, a newspaper press sheet, a puzzle piece fitting in.
Borrowed, unchanged: trafficlight from make8_signs.py, bike from vehicles.py, newspaper from make6_timeforbed.py
(through borrow11file).  From the shared library: person, horse, building, skyline, sidewalk, stars, cloud, sun.
Moving parts: eyes blink, wheels spin, the signal arm and the lit lamp twinkle, stars twinkle, clouds drift.
The sun never moves."""
from b11lib import *
import math

trafficlight = borrow11file("make8_signs.py", ["trafficlight"])["trafficlight"]
bike = borrow11file("vehicles.py", ["bike"], kid=KD.kid)["bike"]
newspaper = borrow11file("make6_timeforbed.py", ["newspaper"])["newspaper"]


def oldcar(x, y, s=1, c="#3d4b5c", flip=False):
    """an old-fashioned open car with tall thin wheels, facing right, wheels on y"""
    f = -1 if flip else 1
    wheel = lambda cx: part("spin", f'<circle cx="{cx}" cy="0" r="34" fill="#f2f2f2" {O}/>' + "".join(f'<path d="M{cx} 0 l{30 * math.cos(a):.0f} {30 * math.sin(a):.0f}" stroke="#7d8794" stroke-width="3"/>' for a in [k * .7854 for k in range(8)]) + f'<circle cx="{cx}" cy="0" r="8" fill="{K}"/>', f"{cx}px 0px")
    body = (f'<path d="M-130 -20 V-70 H-20 L10 -110 H50 V-70 H130 V-20 Z" fill="{c}" {O}/><path d="M-120 -130 H-10 V-70" fill="none" stroke="{K}" stroke-width="8"/>'
            f'<rect x="-130" y="-140" width="120" height="14" rx="6" fill="#2b2b2b" {O4}/><path d="M60 -70 L70 -110" stroke="{K}" stroke-width="6"/><circle cx="130" cy="-60" r="12" fill="#fff36b" {O4}/>')
    return f'<g transform="translate({x} {y}) scale({f * s} {s})">{body}{wheel(-80)}{wheel(80)}</g>'


def buggy(x, y, s=1, flip=False):
    """a horse pulling a two-wheeled buggy, facing right; ground at y"""
    f = -1 if flip else 1
    cart = (f'<g transform="translate({x - 210 * s * f} {y}) scale({f * s} {s})"><path d="M-80 -60 H60 V-150 Q0 -200 -80 -150 Z" fill="#2b2b2b" {O}/>'
            f'<rect x="-90" y="-70" width="160" height="30" rx="6" fill="#5a3a24" {O}/><path d="M60 -60 L190 -90" stroke="{K}" stroke-width="8"/>'
            + part("spin", f'<circle cx="0" cy="-30" r="44" fill="none" stroke="{K}" stroke-width="8"/>' + "".join(f'<path d="M0 -30 l{40 * math.cos(a):.0f} {40 * math.sin(a):.0f}" stroke="{K}" stroke-width="3"/>' for a in [k * .7854 for k in range(8)]), "0px -30px")
            + '</g>')
    return cart + horse(x, y, .6 * s, flip, "#f2f2f2", "#9a9a9a")


def lamppost(x, y):
    return f'<path d="M{x} {y} V{y - 240}" stroke="{K}" stroke-width="12"/><circle cx="{x}" cy="{y - 254}" r="22" fill="#fff6c8" {O}/>'


def oldstreet(gy=470):
    return (f'<rect width="600" height="600" fill="#e8e0cc"/>' + part("drift", cloud(140, 70, .5))
            + "".join(f'<rect x="{bx}" y="{by}" width="{bw}" height="{gy - by}" fill="{c}" {O}/>' + "".join(f'<rect x="{bx + 16 + i * 40}" y="{by + 20 + j * 50}" width="22" height="30" fill="#fff6c8" {O4}/>' for i in range(int((bw - 20) // 40)) for j in range(int((gy - by - 40) // 50)))
                      for bx, by, bw, c in ((0, 150, 160, "#c9a27a"), (170, 100, 140, "#a0826a"), (320, 170, 130, "#c9b8a0"), (460, 120, 140, "#b09a80")))
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#a89a88"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>')


def bump_stars(x, y):
    return part("twinkle", stars([(x - 30, y - 40, .9), (x + 30, y - 60, .7), (x, y - 10, .6)], "#ffd23f")) + soundword(x, y - 120, "BUMP!", 44)


def bulb(x, y, s=1):
    rays = "".join(f'<path d="M{70 * math.cos(a):.0f} {70 * math.sin(a):.0f} L{96 * math.cos(a):.0f} {96 * math.sin(a):.0f}" stroke="#ffb020" stroke-width="8" stroke-linecap="round"/>' for a in [math.pi + k * math.pi / 6 for k in range(7)])
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("twinkle", rays) + f'<circle cx="0" cy="0" r="52" fill="#fff36b" {O}/>'
            f'<rect x="-24" y="46" width="48" height="40" rx="6" fill="#c9d1d9" {O}/><path d="M-24 60 h48 M-24 74 h48" stroke="{K}" stroke-width="3"/></g>')


def blueprint(x, y, s=1):
    sig = (f'<path d="M0 100 V-60 M-70 -60 H70" stroke="#fff" stroke-width="5"/><rect x="-90" y="-76" width="60" height="30" fill="none" stroke="#fff" stroke-width="4"/>'
           f'<rect x="30" y="-76" width="60" height="30" fill="none" stroke="#fff" stroke-width="4"/><text x="-60" y="-55" text-anchor="middle" {FONT} font-size="16" fill="#fff">STOP</text>'
           f'<text x="60" y="-55" text-anchor="middle" {FONT} font-size="16" fill="#fff">GO</text><path d="M-40 100 H40" stroke="#fff" stroke-width="5"/>')
    grid = "".join(f'<path d="M{gx} -130 V130" stroke="#5a8fd9" stroke-width="1"/>' for gx in range(-150, 160, 30))
    return f'<g transform="translate({x} {y}) rotate(-4) scale({s})"><rect x="-160" y="-140" width="320" height="280" fill="#2f5fb5" {O}/>{grid}{sig}</g>'


def armsignal(x, y, s=1, up="STOP"):
    """the T-shaped signal post with arms that read STOP or GO; the arm sign twinkles"""
    down = "GO" if up == "STOP" else "STOP"
    cu = "#ef3b2c" if up == "STOP" else "#3fbf7f"
    arm = (f'<rect x="-150" y="-360" width="300" height="56" rx="10" fill="#fff6e0" {O}/>'
           f'<text x="0" y="-318" text-anchor="middle" {FONT} font-size="44" fill="{cu}">{up}</text>')
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-420" stroke="{K}" stroke-width="26"/><path d="M0 0 V-420" stroke="#7d8794" stroke-width="16"/>'
            f'<ellipse cx="0" cy="0" rx="70" ry="16" fill="#7d8794" {O}/>' + part("twinkle", arm)
            + f'<rect x="-50" y="-260" width="100" height="40" rx="8" fill="#e8eef4" {O4}/><text x="0" y="-230" text-anchor="middle" {FONT} font-size="26" fill="#9aa5b1">{down}</text>'
            + f'<circle cx="0" cy="-430" r="24" fill="#c9d1d9" {O}/></g>')


def crosswalk(y=500):
    """zebra stripes across the street, starting at height y"""
    return "".join(f'<rect x="{150 + k * 70}" y="{y}" width="40" height="90" fill="#fff"/>' for k in range(5))


def hood(x, y, s=1):
    """a cloth smoke hood with a breathing tube, hanging on a hook"""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-12" y="-150" width="24" height="24" rx="6" fill="#a0683a" {O4}/><path d="M0 -130 V-110" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-60 -110 Q0 -150 60 -110 V20 Q0 40 -60 20 Z" fill="#c9a27a" {O}/><rect x="-40" y="-70" width="80" height="30" rx="8" fill="#cfeaff" {O4}/>'
            f'<path d="M-40 20 Q-80 120 -20 160" fill="none" stroke="{K}" stroke-width="18"/><path d="M-40 20 Q-80 120 -20 160" fill="none" stroke="#9a7a5a" stroke-width="10"/></g>')


def puzzle(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 -80 H-20 q0 -30 20 -30 q20 0 20 30 H80 V-20 q30 0 30 20 q0 20 -30 20 V80 H-80 Z" fill="#3fbf7f" {O}/>'
            f'<path d="M-180 -80 H-100 V80 H-180 Z" fill="#2f9be1" {O}/></g>')


def street(gy=470):
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(130, 80, .55)) + sun(520, 70, 36)
            + skyline(gy, hs=.7) + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#9aa5b1"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>')


P = {}
# cover: the arm signal on a busy corner, an old car stopped and a buggy waiting
P["cover"] = svg("#e8e0cc", oldstreet() + armsignal(300, 590, .9) + oldcar(130, 580, .7) + buggy(410, 590, .6, flip=True))

# p3 Traffic Problems. In the 1920s, the streets were getting very busy. Many things shared the streets.
P["p3"] = svg("#e8e0cc", oldstreet() + lamppost(40, 470) + oldcar(150, 540, .7) + buggy(440, 540, .5, flip=True)
              + person("leo", 290, 600, .33) + bike(470, 600, .45, "#3d4b5c"))

# p4 Cars were on the streets. Horses and buggies were on the streets. People and bikes were on the streets, too.
P["p4"] = svg("#e8e0cc", oldstreet() + oldcar(170, 540, .8) + buggy(390, 590, .7, flip=True) + bike(330, 590, .5, "#7a3a2a"))

# p5 A man named Garrett Morgan lived in Cleveland, Ohio. He saw a car hit a horse and buggy. The streets were not safe.
P["p5"] = svg("#e8e0cc", oldstreet() + oldcar(150, 570, .75) + buggy(380, 590, .65, flip=True) + bump_stars(270, 470))

# p6 Making a Plan. Each day more traffic. Mr. Morgan knew there would be more problems. He thought about how to solve them.
P["p6"] = svg("#e8e0cc", oldstreet() + "".join(oldcar(cx, cy, .5, c, fl) for cx, cy, c, fl in ((90, 520, "#3d4b5c", False), (250, 520, "#7a3a2a", False), (420, 520, "#2f4f3a", False), (160, 590, "#5a3a5a", True), (370, 590, "#3d4b5c", True)))
              + buggy(460, 590, .45, flip=True) + text(300, 110, "?", 90, "#ef4b3c"))

# p7 Mr. Morgan knew Cleveland needed a way to help the traffic. He made a plan for a traffic signal.
P["p7"] = svg("#fff6e0", room("#fff6e0", "#c98a4b", 470) + table(300, 600, 440, 140) + blueprint(300, 300, .9) + bulb(500, 110, .8))

# p8 The Traffic Signal. The traffic signal had arms. The arms went up and down.
P["p8"] = svg("#e8e0cc", oldstreet() + armsignal(220, 590, 1.0, "STOP") + armsignal(460, 590, .7, "GO"))

# p9 Later, traffic signals used lights. The lights told traffic when to stop and when to go.
P["p9"] = svg("#bfe9ff", street() + trafficlight(200, 590, "red") + trafficlight(420, 590, "green"))

# p10 Mr. Morgan's traffic signal could also stop all traffic. Then it was safe for people to cross the street.
P["p10"] = svg("#e8e0cc", oldstreet() + crosswalk(490) + armsignal(80, 590, .7, "STOP") + oldcar(500, 520, .55, flip=True)
               + person("mia", 260, 590, .42, wave=True) + person("leo", 350, 580, .42) + person("grandpa", 440, 600, .44))

# p11 The traffic signal was put on street corners. It was easy to make traffic stop and go at corners. The plan worked!
P["p11"] = svg("#e8e0cc", oldstreet() + armsignal(470, 590, .75, "GO") + oldcar(220, 560, .8) + stars([(300, 110, 1), (130, 150, .8)]))

# p12 The Man with the Plan. Garrett Morgan made the streets safe for people, cars, and horses and buggies.
P["p12"] = svg("#e8e0cc", oldstreet() + armsignal(300, 590, .8, "STOP") + oldcar(120, 560, .6) + buggy(440, 560, .45, flip=True)
               + person("aunt", 220, 600, .4, wave=True) + person("kai", 390, 600, .38))

# p13 Mr. Morgan also made other things: a mask to help keep firefighters safe, and a newspaper in Cleveland.
P["p13"] = svg("#fff6e0", room("#fff6e0", "#c98a4b", 470) + hood(170, 330, 1.0) + table(420, 600, 300, 140) + newspaper(420, 410, .9))

# p14 Mr. Morgan was a problem solver. He saw a problem. He looked for a way to solve it.
P["p14"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + puzzle(360, 330, 1.2) + bulb(300, 120, .8))

save("garrett-morgan-and-the-traffic-signal", P)

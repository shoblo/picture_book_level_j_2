"""Firefighters — new pictures for Picture books 11th part 1 (the book is photos; these are our own drawings).
Firefighters are the roster people in fire gear from the 7th site's Firefighters (firewoman, fireman, borrowed).
New: a small house fire with gentle cartoon flames, a store and a factory front, a fire extinguisher, a smoke fan,
a rescue truck, a fireboat spraying arcs of water, a bucket ladder, a written test on a desk, a "fire safety" board.
Borrowed, unchanged: fireman and hose_spray from make7_community.py; firewoman, flames, smoke, laddertruck, tanker, plane, forest, axe, hosecoil,
speedlines from make7_firefighters.py; firetruck from make5_caretakers.py; helicopter from
make10_flying.py; boat from make_wheels.py (through borrow11file).
From the shared library: person, house, shop, building, waves, board, desk, cloud, sun, stars.
Moving parts: eyes blink, flames bob, water and smoke drift, wheels spin, the fan spins, rotor blades spin, lights
twinkle, clouds drift.  The sun never moves."""
from b11lib import *

_C = borrow11file("make7_community.py", ["fireman", "hose_spray"])
fireman, hose_spray = _C["fireman"], _C["hose_spray"]
_F = borrow11file("make7_firefighters.py", ["firewoman", "flames", "smoke", "laddertruck", "tanker", "plane",
                                            "forest", "axe", "hosecoil", "speedlines"])
firewoman, flames, smoke = (_F[k] for k in ("firewoman", "flames", "smoke"))
laddertruck, tanker, plane, forest = (_F[k] for k in ("laddertruck", "tanker", "plane", "forest"))
axe, hosecoil, speedlines = (_F[k] for k in ("axe", "hosecoil", "speedlines"))
firetruck = borrow11file("make5_caretakers.py", ["firetruck"])["firetruck"]
helicopter = borrow11file("make10_flying.py", ["helicopter"])["helicopter"]


def extinguisher(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-30" y="-150" width="60" height="150" rx="24" fill="#ef3b2c" {O}/>'
            f'<rect x="-20" y="-110" width="40" height="44" rx="6" fill="#fff" {O4}/><rect x="-12" y="-176" width="24" height="30" fill="#2b2b2b" {O4}/>'
            f'<path d="M12 -170 Q60 -170 56 -110 L70 -70" fill="none" stroke="{K}" stroke-width="10"/></g>')


def bigfan(x, y, s=1):
    blades = part("spin", "".join(f'<ellipse cx="0" cy="-40" rx="18" ry="40" transform="rotate({a})" fill="#c9d1d9" {O4}/>' for a in (0, 90, 180, 270)) + f'<circle r="14" fill="#7d8794" {O4}/>', "50% 50%")
    return (f'<g transform="translate({x} {y}) scale({s})"><circle r="96" fill="#e8eef4" {O}/>{blades}'
            + "".join(f'<circle r="{r}" fill="none" stroke="#9aa5b1" stroke-width="4"/>' for r in (60, 86)) + '</g>')


def rescuetruck(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-200" y="-170" width="280" height="140" rx="12" fill="#ef3b2c" {O}/>'
            + "".join(f'<rect x="{dx}" y="-150" width="70" height="60" rx="6" fill="#c9d1d9" {O4}/>' for dx in (-186, -106))
            + "".join(f'<path d="M{dx + 12} -120 h46 M{dx + 12} -104 h46" stroke="#7d8794" stroke-width="5"/>' for dx in (-186, -106))
            + f'<path d="M80 -150 H150 L190 -90 V-30 H80 Z" fill="#ef3b2c" {O}/><path d="M96 -136 H144 L172 -94 H96 Z" fill="#cfeaff" {O4}/>'
            + part("twinkle", f'<rect x="-10" y="-190" width="50" height="20" rx="6" fill="#2f9be1" {O4}/>')
            + f'<text x="-60" y="-50" text-anchor="middle" {FONT} font-size="26" fill="#fff">RESCUE</text>'
            + wheel4(-140, -26, 30) + wheel4(120, -26, 30) + '</g>')


def fireboat(x, y, s=1):
    sprays = part("drift", "".join(f'<path d="M{sx} -120 Q{sx + dx} -380 {sx + 2 * dx} -150" fill="none" stroke="#cfeaff" stroke-width="12" stroke-linecap="round"/>'
                                   for sx, dx in ((-60, -90), (0, 0), (60, 90))))
    return (f'<g transform="translate({x} {y}) scale({s})">{sprays}<path d="M-200 -60 H200 L170 0 H-170 Z" fill="#ef3b2c" {O}/>'
            f'<rect x="-120" y="-120" width="180" height="60" rx="8" fill="#fff" {O}/>'
            + "".join(f'<rect x="{wx}" y="-108" width="30" height="26" rx="4" fill="#9fd8ff" {O4}/>' for wx in (-104, -60, -16))
            + f'<rect x="-70" y="-150" width="40" height="30" fill="#ef3b2c" {O4}/></g>')


def bucketladder(x, y, s=1):
    rungs = "".join(f'<path d="M{-16 + 0 * k} {-40 * k} h32" stroke="{K}" stroke-width="5"/>' for k in range(1, 9))
    return (f'<g transform="translate({x} {y}) rotate(14) scale({s})"><path d="M-18 0 V-360 M18 0 V-360" stroke="#c9d1d9" stroke-width="12"/>'
            f'<path d="M-18 0 V-360 M18 0 V-360" stroke="{K}" stroke-width="3" opacity=".6"/>{rungs}'
            f'<path d="M-70 -360 H70 L60 -440 H-60 Z" fill="#ffd23f" {O}/></g>')


def testpaper(x, y, s=1):
    rows = "".join(f'<path d="M-50 {-50 + 22 * k} h80" stroke="#9aa5b1" stroke-width="5"/><rect x="38" y="{-58 + 22 * k}" width="14" height="14" fill="none" stroke="{K}" stroke-width="3"/>' for k in range(5))
    return f'<g transform="translate({x} {y}) rotate(-4) scale({s})"><rect x="-66" y="-76" width="132" height="150" fill="#fff" {O}/>{rows}</g>'


def burnt_house(x, y, s=1):
    """a house with a little fire on its roof (gentle cartoon flames and smoke)"""
    return house(x, y, 240 * s, 170 * s, "#d9c7a0", "#8a6a4a", "#5a3a24") + flames(x + 160 * s, y - 220 * s, .8 * s) + smoke(x + 150 * s, y - 330 * s, .8 * s)


def factory(x, y, s=1):
    stacks = "".join(f'<rect x="{x + dx * s}" y="{y - 330 * s}" width="{40 * s}" height="{120 * s}" fill="#9aa5b1" {O}/>' for dx in (30, 110))
    return (stacks + f'<path d="M{x} {y} V{y - 210 * s} L{x + 80 * s} {y - 260 * s} V{y - 210 * s} L{x + 160 * s} {y - 260 * s} V{y - 210 * s} L{x + 240 * s} {y - 260 * s} V{y} Z" fill="#c98a6a" {O}/>'
            + "".join(f'<rect x="{x + wx * s}" y="{y - 150 * s}" width="{40 * s}" height="{50 * s}" fill="#fff3b0" {O4}/>' for wx in (30, 100, 170)))


def city(gy=470):
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(120, 80, .55) + cloud(420, 120, .45)) + sun(520, 70, 36)
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#9aa5b1"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>'
            + f'<path d="M0 {gy + 60} H600" stroke="#fff" stroke-width="6" stroke-dasharray="40 30"/>')


def station(wall="#fff1d6"):
    return room(wall, "#c9d1d9", 470)


P = {}
# cover: a fire truck races past, lights flashing
P["cover"] = svg("#bfe9ff", city(470) + firetruck(300, 560, 1.0) + speedlines(80, 430))

# p3 Introduction. Firefighters rush to fight a fire, save lives, keep fires from starting, teach fire safety.
P["p3"] = svg("#fff4e0", room("#fff4e0", "#d9a066", 470) + board(150, 50, 300, 150, "Fire safety")
              + firewoman(470, 590, .58, wave=True) + person("lola", 150, 590, .42) + person("finn", 270, 590, .42))

# p4 Types of Fires. Houses, shops, and factories. They also fight forest fires.
P["p4"] = svg("#bfe9ff", city(470) + factory(330, 470, .9) + burnt_house(40, 470, .9) + fireman(520, 590, .5) + hose_spray(474, 470, 250, 230))

# p5 Firefighting Tools. They spray water or foam; they use ladders to reach high places; they break down doors with axes.
LADDER = (f'<path d="M440 590 L520 90 M500 590 L580 90" stroke="{K}" stroke-width="20"/><path d="M440 590 L520 90 M500 590 L580 90" stroke="#c9d1d9" stroke-width="12"/>'
          + "".join(f'<path d="M{447 + k * 7.6:.0f} {550 - k * 46} h56" stroke="#c9d1d9" stroke-width="10"/>' for k in range(10)))
P["p5"] = svg("#fff1d6", station() + axe(120, 500, 1.2, -30) + hosecoil(300, 540, 1.0) + LADDER)

# p6 Smoke masks protect firefighters from smoke. Fans remove smoke from rooms. Fire extinguishers put out small fires.
P["p6"] = svg("#fff1d6", station() + fireman(160, 590, .58) + extinguisher(330, 590, 1.1) + bigfan(470, 400, .9))

# p7 Firefighting Machines. Fire trucks are important. The fire engine has a pump to spray water.
P["p7"] = svg("#bfe9ff", city(470) + firetruck(300, 570, 1.0) + hose_spray(420, 440, 600, 300))

# p8 Ladder trucks carry ladders. Tanker trucks carry water. Rescue trucks carry tools to help trapped people.
P["p8"] = svg("#bfe9ff", city(470) + laddertruck(170, 360, .55) + tanker(460, 360, .55) + rescuetruck(320, 580, .7))

# p9 There are other kinds of firefighting machines. Fireboats fight fires from the water.
P["p9"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(100, 70, .5)) + sun(520, 70, 36)
              + building(20, 360, 120, 200, "#9bb7d4") + building(450, 360, 130, 180, "#c9b7d4")
              + f'<rect y="360" width="600" height="240" fill="#3f86d0"/><path d="M0 360 H600" stroke="{K}" stroke-width="5"/>' + fireboat(300, 480, 1.0))

# p10 Helicopters drop water on fires. Large planes help put out forest fires.
DROP = part("drift", "".join(f'<path d="M{dx} 220 q-6 60 4 120" fill="none" stroke="#5ab8f0" stroke-width="10" stroke-linecap="round"/>' for dx in (130, 160, 190)))
P["p10"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + forest(600) + flames(200, 470, .8) + smoke(260, 330, .8)
               + helicopter(160, 160, .7) + DROP + plane(440, 120, .6))

# p11 Becoming a Firefighter: at least 18, strong and fit, pass a written test.
P["p11"] = svg("#fff4e0", room("#fff4e0", "#d9a066", 470) + person("leo", 160, 590, .55, wave=True)
               + desk(400, 600, .9) + testpaper(400, 430, .8) + firewoman(540, 590, .5))

# p12 Firefighters go to firefighting school. They learn about different kinds of fires.
P["p12"] = svg("#bfe9ff", city(500) + fireman(452, 244, .3) + bucketladder(360, 600, 1.0) + firewoman(150, 600, .45, wave=True))

# p13 Summary. Fires destroy thousands of buildings every year. Fires also take lives and destroy forests.
P["p13"] = svg("#d9e2ec", city(470) + burnt_house(200, 470, 1.0) + fireman(110, 590, .5) + hose_spray(150, 420, 300, 300))

# p14 Long ago, fires burned down entire cities. Today, firefighters put out fires and keep us safe.
P["p14"] = svg("#bfe9ff", city(470) + firetruck(450, 540, .6) + firewoman(110, 590, .5, wave=True) + fireman(240, 590, .52, wave=True)
               + firewoman(350, 590, .48, wave=True) + stars([(120, 150, 1), (300, 110, .9), (470, 160, 1)]))

save("firefighters", P)

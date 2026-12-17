"""The Ship of Shapes — new pictures for Picture books 11th part 2 (our own drawings, not the book's).
New characters of our own: shape people (circle, square, triangle, rectangle, oval, star, heart) with faces and
little legs, and Elder Decagon, a ten-sided shape with a flower and a walking stick.
New: Shape Island with round huts, palm trees and a smoking mountain, the open sea with the island far away, little one-shape boats (a tipping triangle
boat, an oval boat with no sail, a slow square raft), a stick drawing in the sand, the big shipshape ship (square
sails, an oval hull, a triangle keel, a star propeller and heart oars), sea waves.
Gentle on purpose: the mountain only puffs a little smoke and never erupts.
Borrowed, unchanged: palm from make8_camel.py (through borrow11file).
From the shared library: sun, cloud, lines.
Moving parts: eyes blink, mouths talk, waves and smoke drift, fans wag.
The sun never moves."""
import math
from b11lib import *

palm = borrow11file("make8_camel.py", ["palm"])["palm"]

COL = {"circle": "#ef4b3c", "square": "#2f9be1", "triangle": "#3fbf7f", "rectangle": "#ffd23f", "oval": "#ff8a1f", "star": "#7c4dff", "heart": "#ff5fa2"}


def shapepath(kind, r=50):
    if kind == "circle":
        return f'<circle r="{r}"'
    if kind == "square":
        return f'<rect x="{-r}" y="{-r}" width="{2 * r}" height="{2 * r}" rx="6"'
    if kind == "rectangle":
        return f'<rect x="{-r * 1.3:.0f}" y="{-r * .75:.0f}" width="{r * 2.6:.0f}" height="{r * 1.5:.0f}" rx="6"'
    if kind == "oval":
        return f'<ellipse rx="{r * 1.3:.0f}" ry="{r * .8:.0f}"'
    if kind == "triangle":
        return f'<path d="M0 {-r * 1.1:.0f} L{r * 1.1:.0f} {r * .8:.0f} H{-r * 1.1:.0f} Z" stroke-linejoin="round"'
    if kind == "star":
        pts = " ".join(f"{(r * 1.1 if k % 2 == 0 else r * .5) * math.cos(math.radians(-90 + 36 * k)):.0f},{(r * 1.1 if k % 2 == 0 else r * .5) * math.sin(math.radians(-90 + 36 * k)):.0f}" for k in range(10))
        return f'<polygon points="{pts}" stroke-linejoin="round"'
    if kind == "heart":
        return f'<path d="M0 {r * .9:.0f} C{-r * 1.6:.0f} {-r * .1:.0f} {-r * .6:.0f} {-r * 1.2:.0f} 0 {-r * .4:.0f} C{r * .6:.0f} {-r * 1.2:.0f} {r * 1.6:.0f} {-r * .1:.0f} 0 {r * .9:.0f} Z"'
    if kind == "decagon":
        pts = " ".join(f"{r * math.cos(math.radians(18 + 36 * k)):.0f},{r * math.sin(math.radians(18 + 36 * k)):.0f}" for k in range(10))
        return f'<polygon points="{pts}"'
    raise ValueError(kind)


def shape(kind, x, y, s=1, expr="happy", legs=True, c=None):
    """a shape person standing with its feet at y (body centre 60*s above); expr: happy | scared | sorry | talk"""
    c = c or COL.get(kind, "#c9ced6")
    leg = (f'<path d="M-16 40 V70 M16 40 V70" stroke="{K}" stroke-width="7" stroke-linecap="round"/>'
           f'<ellipse cx="-20" cy="72" rx="12" ry="6" fill="{K}"/><ellipse cx="20" cy="72" rx="12" ry="6" fill="{K}"/>') if legs else ""
    eyes = (f'<circle cx="-14" cy="-8" r="9" fill="#fff" {O4}/><circle cx="14" cy="-8" r="9" fill="#fff" {O4}/><circle cx="-14" cy="-7" r="4" fill="{K}"/><circle cx="14" cy="-7" r="4" fill="{K}"/>'
            if expr == "scared" else f'<circle cx="-13" cy="-8" r="5" fill="{K}"/><circle cx="13" cy="-8" r="5" fill="{K}"/>')
    mouth = {"scared": f'<ellipse cx="0" cy="14" rx="7" ry="9" fill="#7a2a1a"/>',
             "sorry": f'<path d="M-10 18 Q0 10 10 18" fill="none" stroke="{K}" stroke-width="4"/>',
             "talk": part("talk", f'<ellipse cx="0" cy="14" rx="9" ry="7" fill="#b3261e" stroke="{K}" stroke-width="3"/>')}.get(expr, f'<path d="M-12 10 Q0 22 12 10" fill="none" stroke="{K}" stroke-width="4"/>')
    return (f'<g transform="translate({x} {y - 72 * s:.0f}) scale({s})">{leg}{shapepath(kind)} fill="{c}" stroke="{K}" stroke-width="5"/>'
            + part("blink", eyes) + mouth + '</g>')


def elder(x, y, s=1, expr="happy", stick=True):
    """Elder Decagon: a big lilac ten-sided shape with a flower and a walking stick, feet at y"""
    st = (f'<path d="M80 -40 V110" stroke="{K}" stroke-width="12" stroke-linecap="round"/>'
          f'<path d="M80 -40 V110" stroke="#a0683a" stroke-width="6" stroke-linecap="round"/>') if stick else ""
    flower = "".join(f'<circle cx="{fx}" cy="{fy}" r="10" fill="#ffd23f" {O4}/>' for fx, fy in ((-40, -50), (-26, -58), (-32, -40))) + '<circle cx="-33" cy="-50" r="6" fill="#ef4b3c"/>'
    return (f'<g transform="translate({x} {y - 110 * s:.0f}) scale({s})">{st}'
            f'<path d="M-20 50 V100 M20 50 V100" stroke="{K}" stroke-width="8" stroke-linecap="round"/>'
            f'<ellipse cx="-24" cy="104" rx="14" ry="7" fill="{K}"/><ellipse cx="24" cy="104" rx="14" ry="7" fill="{K}"/>'
            f'<g transform="scale(1.3)">{shapepath("decagon")} fill="#b39ddb" stroke="{K}" stroke-width="4"/></g>{flower}'
            + part("blink", f'<circle cx="-16" cy="-8" r="6" fill="{K}"/><circle cx="16" cy="-8" r="6" fill="{K}"/>')
            + (f'<ellipse cx="0" cy="22" rx="12" ry="12" fill="#b3261e" stroke="{K}" stroke-width="3"/>' if expr == "talk"
               else f'<path d="M-16 16 Q0 30 16 16" fill="none" stroke="{K}" stroke-width="4"/>') + '</g>')


def island(gy=430, smoke=True):
    mountain = (f'<path d="M380 {gy} L470 200 L520 200 L600 {gy} Z" fill="#8a6a4a" {O}/><path d="M470 200 L495 230 L520 200 Z" fill="#ef4b3c" {O4}/>'
                + (part("drift", "".join(f'<circle cx="{495 + dx}" cy="{170 - k * 30}" r="{18 + k * 6}" fill="#c9ced6" opacity=".9"/>' for k, dx in enumerate((0, 14, -6)))) if smoke else ""))
    waves = part("drift", "".join(f'<path d="M{wx} {gy + 90} q20 -12 40 0" fill="none" stroke="#fff" stroke-width="5"/>' for wx in (40, 260, 480)))
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(80, 80, 36) + part("drift", cloud(270, 80, .5)) + mountain
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#2f9be1"/>{waves}'
            + f'<path d="M-10 {gy + 40} Q300 {gy - 40} 610 {gy + 40} V610 H-10 Z" fill="#f2d79a" {O}/>')


def hut(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-80" width="120" height="80" fill="#e8c890" {O}/>'
            f'<path d="M-80 -70 L0 -140 L80 -70 Z" fill="#c9a04a" {O}/><path d="M-20 0 V-50 H20 V0" fill="#8a5a33" {O4}/></g>')


def fan(x, y, s=1):
    return part("wag", f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 L-30 -50 Q0 -64 30 -50 Z" fill="#fff36b" {O4}/><path d="M0 0 V30" stroke="{K}" stroke-width="5"/></g>', f"{x}px {y + 30 * s:.0f}px")


def boat(kind, x, y, s=1):
    """the little one-shape boats: triangle (tips over), oval (no sail), square (a slow raft)"""
    if kind == "triangle":
        return (f'<g transform="translate({x} {y}) rotate(-25) scale({s})"><path d="M-80 -40 H80 L0 40 Z" fill="#3fbf7f" {O}/>'
                f'<path d="M0 -40 V-140 L60 -60 Z" fill="#fff" {O4}/></g>')
    if kind == "oval":
        return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-10" rx="100" ry="36" fill="#ff8a1f" {O}/><ellipse cx="0" cy="-24" rx="80" ry="16" fill="#ffb066"/></g>'
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-70" y="-40" width="140" height="40" fill="#2f9be1" {O}/>'
            + "".join(f'<path d="M{sx} -40 V0" stroke="{K}" stroke-width="3"/>' for sx in (-35, 0, 35)) + '</g>')


def bigship(x, y, s=1, riders=True):
    """the shipshape ship: an oval hull, a triangle keel, two square sails, a star propeller and heart oars"""
    oars = "".join(f'<g transform="translate({ox} 10) rotate(30)"><path d="M0 0 V70" stroke="{K}" stroke-width="8"/>'
                   f'<g transform="translate(0 86) rotate(180) scale(.35)">{shapepath("heart")} fill="#ff5fa2" stroke="{K}" stroke-width="10"/></g></g>' for ox in (-90, 0, 90))
    prop = f'<g transform="translate(-200 10) scale(.5)">{shapepath("star")} fill="#7c4dff" stroke="{K}" stroke-width="8"/></g>'
    people = (shape("circle", -120, -40, .4) + shape("triangle", -50, -40, .4) + shape("rectangle", 20, -40, .4)
              + shape("heart", 90, -40, .4) + shape("star", 150, -40, .4)) if riders else ""
    return (f'<g transform="translate({x} {y}) scale({s})">{oars}<path d="M-50 40 L0 110 L50 40 Z" fill="#3fbf7f" {O}/>'
            f'<path d="M0 -60 V-280" stroke="{K}" stroke-width="10"/><rect x="-80" y="-270" width="160" height="90" fill="#2f9be1" {O}/>'
            f'<rect x="-60" y="-170" width="120" height="90" fill="#2f9be1" {O}/>{people}'
            f'<ellipse cx="0" cy="0" rx="200" ry="60" fill="#ff8a1f" {O}/><path d="M-180 -10 H180" stroke="#ffb066" stroke-width="12"/>{prop}</g>')


def seascape(gy=330, isle_x=110, smoke=True):
    """open sea with Shape Island small on the horizon (its mountain and a palm)"""
    isle = (f'<path d="M{isle_x - 120} {gy} Q{isle_x} {gy - 50} {isle_x + 120} {gy} Z" fill="#f2d79a" {O}/>'
            f'<path d="M{isle_x - 20} {gy - 30} L{isle_x + 20} {gy - 130} L{isle_x + 40} {gy - 130} L{isle_x + 80} {gy - 18} Z" fill="#8a6a4a" {O4}/>'
            + (part("drift", f'<circle cx="{isle_x + 30}" cy="{gy - 150}" r="14" fill="#c9ced6" opacity=".9"/>') if smoke else ""))
    waves = part("drift", "".join(f'<path d="M{wx} {wy} q20 -12 40 0" fill="none" stroke="#fff" stroke-width="5"/>' for wx, wy in ((60, 420), (420, 380), (260, 560), (500, 520))))
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(520, 80, 36) + part("drift", cloud(300, 90, .5))
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#2f9be1"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="4"/>' + isle + waves)


def waterfront(y):
    return f'<path d="M-10 {y} q40 -10 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 V610 H-10 Z" fill="#2f9be1" opacity=".85"/>'


def beach(gy=430):
    return island(gy) + palm(80, gy + 60, .6)


def sanddrawing(x, y, s=1):
    """Elder Decagon's stick drawing: the big ship, drawn with lines in the sand"""
    line = 'fill="none" stroke="#a0683a" stroke-width="6" stroke-linecap="round"'
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="150" ry="40" {line}/><path d="M-40 30 L0 80 L40 30" {line}/>'
            f'<path d="M0 -40 V-200 M-60 -190 H60 V-120 H-60 Z M-50 -110 H50 V-50 H-50 Z" {line}/><path d="M-200 0 l20 -20 l20 20 l-20 20 Z" {line}/></g>')


P = {}
# cover: the shapes sail away together on their shipshape ship
P["cover"] = svg("#bfe9ff", seascape() + bigship(330, 450, .85) + waterfront(480))

# p3 One day, Elder Decagon saw that the shapes on Shape Island had become lazy. They sat in their huts, fanning themselves ...
P["p3"] = svg("#bfe9ff", beach() + hut(250, 470, .8) + hut(420, 480, .8) + shape("circle", 250, 480, .7, "sorry") + fan(290, 400, .7)
              + shape("square", 420, 490, .7, "sorry") + fan(460, 410, .7) + elder(110, 580, .75))

# p4 The different shapes didn't like to spend time with each other. The Rectangles stayed with the Rectangles ...
P["p4"] = svg("#bfe9ff", beach() + shape("rectangle", 150, 540, .6) + shape("rectangle", 230, 560, .6)
              + shape("circle", 400, 540, .6) + shape("circle", 480, 560, .6) + shape("triangle", 310, 590, .5, "sorry"))

# p5 Elder Decagon came up with a plan. "Oh, oh, oh!" she exclaimed ... "Big Scary Fire Mountain just spoke" ... "We must leave the island!"
P["p5"] = svg("#bfe9ff", island() + elder(220, 580, .9, "talk") + shape("circle", 380, 560, .55, "scared") + shape("square", 470, 580, .55, "scared")
              + shape("star", 540, 560, .45, "scared"))

# p6 The shapes were confused and scared. "Didn't you hear me?" "Pants will be on fire!" Elder Decagon yelled.
P["p6"] = svg("#bfe9ff", island() + elder(160, 580, .9, "talk") + shape("triangle", 320, 560, .55, "scared") + shape("oval", 420, 580, .5, "scared")
              + shape("heart", 520, 560, .5, "scared"))

# p7 "What should we do?" the shapes asked. "You should build a ship," she said very slowly. The shapes cheered ...
P["p7"] = svg("#bfe9ff", beach() + elder(170, 580, .85) + shape("circle", 330, 560, .55, "talk") + shape("square", 420, 580, .55, "happy")
              + shape("triangle", 510, 560, .5, "happy"))

# p8 The next day, Elder Decagon was surprised to see many ships on the beach. Each ship was meant for only one kind of shape.
P["p8"] = svg("#bfe9ff", island() + boat("triangle", 120, 520, .7) + boat("oval", 300, 540, .8) + boat("square", 470, 540, .8) + elder(540, 600, .6))

# p9 "None of these ships are shipshape," she said. "The Triangles' boat will tip ... The Ovals' ship ... won't move ... The Squares' ship ... too slowly."
P["p9"] = svg("#bfe9ff", island() + boat("triangle", 120, 500, .7) + shape("triangle", 120, 470, .4, "scared")
              + boat("oval", 300, 510, .8) + shape("oval", 300, 480, .4, "sorry") + boat("square", 470, 510, .8) + shape("square", 470, 470, .4, "sorry")
              + elder(545, 610, .42, "talk"))

# p10 "What should we do?" ... "You should build one big ship," ... This time, the shapes didn't cheer. They weren't sure how to work together.
P["p10"] = svg("#bfe9ff", beach() + elder(170, 580, .85, "talk") + shape("rectangle", 330, 560, .5, "sorry") + shape("heart", 420, 580, .5, "sorry")
               + shape("star", 510, 560, .5, "sorry"))

# p11 Elder Decagon picked up a stick and started to draw. She showed them how the Squares' sails would move the Ovals' boat ...
P["p11"] = svg("#f2d79a", f'<rect width="600" height="600" fill="#f2d79a"/>' + sanddrawing(330, 300, 1.1) + elder(110, 590, .6, stick=False)
               + f'<path d="M150 470 L230 380" stroke="{K}" stroke-width="10" stroke-linecap="round"/><path d="M150 470 L230 380" stroke="#a0683a" stroke-width="5" stroke-linecap="round"/>')

# p12 The shapes stared at the drawing, but no one moved. "Pants will be on fire!" Elder Decagon yelled. The shapes went to work.
P["p12"] = svg("#f2d79a", f'<rect width="600" height="600" fill="#f2d79a"/>' + sanddrawing(300, 240, .7) + elder(90, 590, .55, "talk")
               + shape("circle", 230, 560, .45, "scared") + shape("square", 320, 580, .45, "scared") + shape("triangle", 410, 560, .45, "scared")
               + shape("oval", 500, 580, .4, "scared"))

# p13 When it was finished, all the shapes climbed onto the ship. They waited for Big Scary Fire Mountain to erupt, but it never did ...
P["p13"] = svg("#bfe9ff", seascape(330, 160) + bigship(360, 450, .8) + waterfront(480))

# p14 She just said, "Look at this wonderful, shipshape ship." "It shows that if you work hard together, you can go anywhere and do anything."
P["p14"] = svg("#bfe9ff", seascape(330, 470) + bigship(330, 450, .7) + waterfront(480)
               + f'<path d="M-10 470 Q120 420 200 470 Q220 540 200 610 H-10 Z" fill="#f2d79a" {O}/>' + elder(90, 600, .6, "talk"))

# p15 After some thought, the shapes agreed. They decided to work together to make Shape Island a better place ... explore the seas ...
P["p15"] = svg("#bfe9ff", seascape(330, 90, False) + bigship(360, 450, .75) + waterfront(480))

save("the-ship-of-shapes", P)

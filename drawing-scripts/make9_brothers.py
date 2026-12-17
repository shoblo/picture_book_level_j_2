"""Brother Messy, Brother Neat — new pictures for Picture books 9th.
Pablo (messy hair, yellow T-shirt) and Nico (neat hair, green collared shirt, grey trousers), their mother
(pink top, bun), their father (blue shirt, beard) and baby Maria (make5_caretakers.baby) are this site's own
looks.  Their shared room has a leafy green wall; Pablo's half is crayons, drawings and clothes, Nico's half is
a tidy bookshelf.  New here: a bookshelf, a crib, a closet with a bed roll, a tape line on the floor, the list of
fifteen rules, paint cans, and the mural they both agree on (a big smiling whale with fish).  Seated or lying
children are busts clipped by the table or blanket.  Moving parts: eyes blink, the baby's rattle wags,
crayon squiggles and the mural's fish drift, the ceiling lamp twinkles."""
import random
from b9lib import *
import kids as KDS

CC = borrow9("make5_caretakers.py", ["baby", "rattle"])
baby = CC["baby"]

def bedroom(wall="#c8e6c0", floor="#c9a77a", lamp=True):
    leaves = "".join(f'<path d="M{lx} {ly} q30 -30 60 0 q-30 30 -60 0 Z" fill="#a8d898" transform="rotate({a} {lx} {ly})"/>' for lx, ly, a in ((40, 80, 20), (160, 150, -30), (300, 60, 10), (430, 130, -20), (540, 70, 30), (90, 260, -10), (500, 260, 15)))
    g = room(wall, floor, 470) + leaves
    if lamp:
        g += f'<path d="M300 0 V40" stroke="{K}" stroke-width="5"/>' + part("twinkle", f'<path d="M270 40 H330 L340 70 H260 Z" fill="#ffd23f" {O4}/>')
    return g

def bookshelf(x, y, s=1, neat=True):
    cols = ("#ef4b3c", "#2f9be1", "#3fbf7f", "#ffb627", "#7c4dff", "#ff5fa2")
    g = f'<rect x="-100" y="-380" width="200" height="380" rx="8" fill="#a0683a" {O}/>' + "".join(f'<rect x="-86" y="{sy}" width="172" height="10" fill="#7a4f2a"/>' for sy in (-280, -180, -80))
    r = random.Random(7)
    for k, sy in enumerate((-370, -270, -170, -70)):
        bx = -84
        for j in range(7):
            w = 20 + (j % 3) * 2
            h = 78 if neat else r.randint(50, 80)
            rot = 0 if neat else r.choice((0, 0, 14, -18))
            g += f'<rect x="{bx}" y="{sy + 88 - h}" width="{w}" height="{h}" rx="3" fill="{cols[(j + k) % 6]}" {O4} transform="rotate({rot} {bx + w / 2} {sy + 88})"/>'
            bx += w + 3
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

def drawings(pts):
    """Pablo's crayon drawings scattered on the floor (x, y, rot)"""
    pics = ('<circle cx="0" cy="-6" r="14" fill="#ffd23f"/>', '<path d="M-24 10 L0 -16 L24 10 Z" fill="#3fbf7f"/>', '<path d="M-20 0 q20 -24 40 0" fill="none" stroke="#2f9be1" stroke-width="6"/>')
    return "".join(f'<g transform="translate({x} {y}) rotate({a})"><rect x="-40" y="-30" width="80" height="60" fill="#fff" {O4}/>{pics[k % 3]}</g>' for k, (x, y, a) in enumerate(pts))

def crayons(pts):
    cs = ("#ef4b3c", "#2f9be1", "#ffb627", "#7c4dff", "#3fbf7f")
    return "".join(f'<g transform="translate({x} {y}) rotate({a})"><rect x="-30" y="-7" width="54" height="14" rx="4" fill="{cs[k % 5]}" {O4}/><path d="M24 -7 L38 0 L24 7 Z" fill="{cs[k % 5]}" {O4}/></g>' for k, (x, y, a) in enumerate(pts))

def clothes(x, y, c="#ef4b3c", rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})"><path d="M-40 -20 L-14 -30 Q0 -20 14 -30 L40 -20 L34 0 L20 -6 V24 H-20 V-6 L-34 0 Z" fill="{c}" {O4}/></g>'

def crib(x, y, s=1, inner=""):
    bars = "".join(f'<path d="M{bx} -150 V-40" stroke="{K}" stroke-width="12"/><path d="M{bx} -150 V-40" stroke="#fff6e4" stroke-width="6"/>' for bx in range(-130, 140, 26))
    return (f'<g transform="translate({x} {y}) scale({s})">{inner}'
            f'<rect x="-150" y="-170" width="300" height="20" rx="8" fill="#fff6e4" {O}/>{bars}<rect x="-150" y="-50" width="300" height="24" rx="8" fill="#fff6e4" {O}/>'
            f'<path d="M-140 -26 V0 M140 -26 V0" stroke="{K}" stroke-width="16"/></g>')

def closet(x, y, w=240, h=360, dark=False):
    inside = "#2b3348" if dark else "#7a6a5a"
    hang = "".join(clothes(x - w / 2 + 40 + k * 46, y - h + 80, c, 0) for k, c in enumerate(("#ef4b3c", "#3fbf7f", "#2f9be1", "#ffb627")))
    return (f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="{inside}" {O}/><path d="M{x - w / 2} {y - h + 40} H{x + w / 2}" stroke="#c9ced6" stroke-width="8"/>{hang}'
            f'<path d="M{x - w / 2 - 70} {y - h} L{x - w / 2} {y - h + 20} V{y} L{x - w / 2 - 70} {y + 20} Z" fill="#d9a066" {O}/>'
            f'<path d="M{x + w / 2 + 70} {y - h} L{x + w / 2} {y - h + 20} V{y} L{x + w / 2 + 70} {y + 20} Z" fill="#d9a066" {O}/>')

def sleeper(x, y, s=.5, who="pablo", blanket="#7c4dff", expr="sleepy"):
    """a child lying down asleep: head on a pillow, blanket over the body (no body drawn)"""
    p, skin, _ = ROSTER[who]
    head = KDS.kid(p, skin, expr, 0, 0, 1, body=False)
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="-40" cy="20" rx="130" ry="60" fill="#fff" {O}/>'
            f'<g transform="rotate(-70)">{head}</g>'
            f'<path d="M60 -40 Q300 -80 420 -20 Q440 60 400 90 H60 Q20 40 60 -40 Z" fill="{blanket}" {O}/><path d="M120 -40 Q200 -60 260 -50" fill="none" stroke="#fff" stroke-width="8" opacity=".5"/></g>')

def tapeline(y, x0=300, x1=None):
    return f'<path d="M{x0} {y} L{x1 if x1 is not None else x0} 600" stroke="#ffe14a" stroke-width="26"/><path d="M{x0} {y} L{x1 if x1 is not None else x0} 600" stroke="{K}" stroke-width="3" stroke-dasharray="10 20"/>'

def ruleslist(x, y, s=1, rot=-4):
    rows = "".join(f'<text x="-150" y="{-200 + k * 26}" {FONT} font-size="18" fill="#2f6fd0">{k + 1}.</text><path d="M-118 {-206 + k * 26} H{120 - (k * 37) % 70}" stroke="#9ab0d0" stroke-width="6" stroke-linecap="round"/>' for k in range(15))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-170" y="-250" width="340" height="440" rx="10" fill="#fffdf0" {O}/>'
            f'<text x="0" y="-222" text-anchor="middle" {FONT} font-size="26" fill="{K}">ROOM RULES</text>{rows}</g>')

def paintcan(x, y, s=1, c="#2f9be1"):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-40" y="-80" width="80" height="80" rx="8" fill="#c9ced6" {O}/><ellipse cx="0" cy="-80" rx="40" ry="12" fill="{c}" {O4}/>'
            f'<path d="M-40 -60 Q-20 -40 -30 -10" fill="none" stroke="{c}" stroke-width="12" stroke-linecap="round"/><path d="M-40 -80 Q0 -130 40 -80" fill="none" stroke="{K}" stroke-width="5"/></g>')

def brush(c="#2f9be1"):
    """a paintbrush held in a raised right hand (person body coordinates, hand at 128, -478)"""
    return (f'<path d="M128 -478 L150 -600" stroke="{K}" stroke-width="20" stroke-linecap="round"/><path d="M128 -478 L150 -600" stroke="#c98a4b" stroke-width="11" stroke-linecap="round"/>'
            f'<path d="M140 -600 L160 -604 L168 -650 L146 -656 Z" fill="{c}" {O4}/>')

def whale_mural(x, y, s=1):
    fishes = part("drift", fish(x - 150 * s, y - 120 * s, .35 * s, "#ffb627", "#ffe14a") + fish(x + 180 * s, y - 160 * s, .3 * s, "#ff5fa2", "#ffd0e2", True) + fish(x + 140 * s, y + 70 * s, .3 * s, "#3fbf7f", "#c9f2d8"))
    body = (f'<g transform="translate({x} {y}) scale({s})"><path d="M-200 0 Q-200 -140 -20 -150 Q160 -150 200 -40 Q220 40 120 70 H-120 Q-200 60 -200 0 Z" fill="#5a7fd0" {O}/>'
            f'<path d="M-180 30 Q0 80 180 20 Q120 70 0 72 Q-140 70 -180 30 Z" fill="#cfe0ff" {O4}/><path d="M200 -40 L270 -100 L262 -30 L290 10 Z" fill="#5a7fd0" {O}/>'
            f'<circle cx="-120" cy="-50" r="12" fill="{K}"/><path d="M-160 0 Q-130 24 -100 4" fill="none" stroke="{K}" stroke-width="6"/>'
            f'<path d="M-40 -150 Q-50 -210 -80 -230 M-40 -150 Q-30 -210 0 -230" fill="none" stroke="#7cc7ff" stroke-width="10" stroke-linecap="round"/></g>')
    return f'<rect x="20" y="30" width="560" height="380" rx="20" fill="#9fdcff"/>' + body + fishes

def door(x, y, w=130, h=330, c="#d9a066"):
    return f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{c}" {O}/><circle cx="{x + w - 22}" cy="{y - h / 2}" r="9" fill="#ffd23f" {O4}/>'

MESS = drawings([(90, 540, -10), (200, 580, 14), (40, 500, 30)]) + crayons([(150, 520, 20), (250, 540, -30), (60, 590, 60), (300, 590, 10)]) + clothes(270, 500, "#2f9be1", 20)

P = {}
# cover: Pablo's messy half on the left, Nico's neat half on the right
P["cover"] = svg("#c8e6c0", bedroom() + bookshelf(470, 470, .9) + MESS
    + person("pablo", 190, 590, .7, "excited", wave=True) + person("nico", 380, 590, .7, "shy"))

# p3 Pablo was messy; he liked to draw whenever he could (at his little table, crayons everywhere)
P["p3"] = svg("#c8e6c0", bedroom() + MESS
    + f'<clipPath id="c3"><rect x="0" y="0" width="600" height="420"/></clipPath><g clip-path="url(#c3)">{bust("pablo", 330, 290, .6, "happy")}</g>'
    + table(330, 560, 420, 140) + drawings([(300, 412, -4)]) + crayons([(400, 410, 0), (200, 414, 30)]))

# p4 Nico was neat; he liked to organize whatever he could (putting a book back on the shelf)
P["p4"] = svg("#d8eef8", bedroom("#d8eef8") + bookshelf(380, 470, 1.05) + person("nico", 200, 590, .72, "smile", wave=True,
    over=f'<rect x="110" y="-560" width="34" height="90" rx="4" fill="#ef4b3c" {O4} transform="rotate(12 128 -478)"/>'))

# p5 when their sister Maria was born, the boys had to share a room (everyone looks into the crib)
P["p5"] = svg("#ffe9f0", room("#ffe9f0", "#c9a77a", 470) + person("papa", 470, 590, .82, "happy") + person("mama", 130, 590, .8, "smile")
    + person("pablo", 210, 600, .55, "excited") + person("nico", 380, 600, .55, "lookdown")
    + crib(300, 600, .95, baby(-10, -120, .7, "#ff9fc0", SKINS["tan"], awake=False)))

# p6 "I'm not sharing a room with that slob," Nico said (pointing at the mess)
P["p6"] = svg("#c8e6c0", bedroom() + MESS + clothes(120, 470, "#ffb627", -14) + person("nico", 420, 590, .75, "mad", wave=True) + person("pablo", 170, 600, .6, "sorry"))

# p7 "How can I do anything fun when everything is so clean?" Pablo asked (the room is all tidy)
P["p7"] = svg("#d8eef8", bedroom("#d8eef8") + bookshelf(120, 470, .9) + bookshelf(480, 470, .9) + person("pablo", 300, 590, .75, "sad", wave="both"))

# p8 "Find a way to work it out," their mother said, holding baby Maria
P["p8"] = svg("#ffe9f0", room("#ffe9f0", "#c9a77a", 470) + person("mama", 200, 590, .85, "smile", over=baby(10, -260, .7, "#ff9fc0", SKINS["tan"]))
    + person("pablo", 400, 600, .55, "sad") + person("nico", 520, 600, .55, "sad"))

# p9 their first week together, Pablo slept in the closet: "It's too clean out there"
P["p9"] = svg("#c8e6c0", bedroom(lamp=False) + closet(300, 480, 300, 380) + sleeper(250, 440, .55) + crayons([(420, 470, 10)]))

# p10 the closet was too dark at night, though; Pablo moved back into their room (dragging his blanket)
blanket = '<path d="M-92 -226 Q-200 -100 -170 0 H-40 Q-60 -120 -92 -226 Z" fill="#7c4dff" stroke="#2b2118" stroke-width="5"/>'
P["p10"] = svg("#2b3348", room("#3a4a6a", "#5a5a7a", 470) + closet(130, 480, 200, 380, dark=True) + moon(480, 110, 40) + stars([(380, 80, .6), (540, 200, .5)], "#fff36b")
    + person("pablo", 380, 590, .72, "sleepy", over=blanket))

# p11 the second week, Nico put tape on the floor: "You stay on your side"
P["p11"] = svg("#c8e6c0", bedroom() + bookshelf(510, 470, .8) + drawings([(80, 540, -10)]) + crayons([(160, 580, 20)]) + tapeline(470, 300, 300)
    + person("pablo", 170, 590, .65, "mad") + person("nico", 430, 590, .65, "smile"))

# p12 Nico had to cross the line every day to leave the room; he pulled up the tape
tape_held = '<path d="M-92 -226 Q-60 -120 -120 0" fill="none" stroke="#ffe14a" stroke-width="22"/>'
P["p12"] = svg("#c8e6c0", bedroom() + door(30, 470) + tapeline(470, 300, 330) + person("nico", 260, 590, .68, "sorry", over=tape_held) + person("pablo", 470, 590, .62, "excited"))

# p13 the third week they decided to come up with rules (writing them together at the table)
P["p13"] = svg("#fff1d6", bedroom("#fff1d6")
    + f'<clipPath id="c13"><rect x="0" y="0" width="600" height="420"/></clipPath><g clip-path="url(#c13)">{bust("pablo", 180, 290, .55, "happy")}{bust("nico", 420, 290, .55, "smile")}</g>'
    + table(300, 560, 520, 140) + ruleslist(300, 408, .4, -2) + crayons([(130, 410, -20), (470, 412, 15)]))

# p14 they thought up a list of fifteen rules they promised they wouldn't break; then they agreed on one more thing
P["p14"] = svg("#ffe9c8", f'<rect width="600" height="600" fill="#ffe9c8"/>' + ruleslist(300, 330, 1.15, -4))

# p15 "We need to paint our room!"
P["p15"] = svg("#c8e6c0", bedroom() + paintcan(300, 590, .9, "#5a7fd0") + paintcan(520, 590, .7, "#ffb627")
    + person("pablo", 150, 590, .72, "excited", wave=True, over=brush("#5a7fd0")) + person("nico", 420, 590, .72, "excited", wave=True, over=brush("#ffb627")))

# p16 lucky for them, they both agreed on what to paint: a big smiling whale and fish all over the wall
P["p16"] = svg("#c8e6c0", room("#c8e6c0", "#c9a77a", 470) + whale_mural(300, 230, .9) + paintcan(470, 590, .6, "#5a7fd0")
    + person("nico", 180, 600, .62, "smile", wave=True, over=brush("#5a7fd0")) + person("pablo", 350, 600, .62, "excited", wave=True, over=brush("#ffb627")))

save("brother-messy-brother-neat", P)

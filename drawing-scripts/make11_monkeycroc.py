"""Monkey and Crocodile — new pictures for Picture books 11th part 1 (our own drawings, not the book's).
New characters of our own: Monkey (a brown monkey with a curly tail and no clothes) and Crocodile (a long green
crocodile with eye bumps and a wide grin).  New: a mango tree by the river with a low branch, mangoes, a river with
a bank and a front water band so swimming animals sink in, a thought cloud with a heart in the tree, reeds, flowers.
Gentle on purpose: Crocodile's teeth show only as a grin; nobody is hurt.
From the shared library: svg, part, cloud, sun, think, heart.
Moving parts: eyes blink, Monkey's tail wags, Crocodile's tail wags, river ripples drift, Monkey's pounding heart
bobs.  The sun never moves."""
from b11lib import *

FUR, SKIN_M = "#a8643a", "#f2cfa0"
GREEN, GREEN2, BELLY = "#5fb34a", "#3f8f3a", "#d8ee9a"
WATER, WATER2 = "#3f8fd8", "#7cc7ff"


def mango(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="22" ry="26" fill="#ffb020" {O4}/>'
            f'<path d="M-10 -14 q10 -10 20 4" fill="none" stroke="#ff7a1a" stroke-width="6"/><path d="M2 -26 q10 -14 22 -12 q-6 10 -22 12 Z" fill="#3fae49" {O4}/></g>')


def monkey(x, y, s=1, pose="sit", expr="happy", held="", flip=False):
    """Monkey seen from the front, bottom at x,y.  pose: sit | wave | hang | up | point; expr: happy | scared | laugh;
    held: svg drawn at the left hand (monkey coordinates: the left hand is at (-74, -96) for sit/wave/point)"""
    f = -1 if flip else 1
    arm_d = {"sit": ("M-40 -120 Q-80 -110 -74 -96", "M40 -120 Q80 -110 74 -96"),
             "wave": ("M-40 -120 Q-80 -110 -74 -96", "M40 -120 Q100 -150 96 -230"),
             "hang": ("M-40 -120 Q-80 -110 -74 -96", "M40 -120 Q60 -220 50 -330"),
             "up": ("M-40 -120 Q-100 -160 -110 -230", "M40 -120 Q100 -160 110 -230"),
             "point": ("M-40 -120 Q-80 -110 -74 -96", "M40 -120 Q120 -130 170 -150")}[pose]
    hands = {"sit": ((-74, -96), (74, -96)), "wave": ((-74, -96), (96, -230)), "hang": ((-74, -96), (50, -330)),
             "up": ((-110, -230), (110, -230)), "point": ((-74, -96), (170, -150))}[pose]
    arms = "".join(f'<path d="{d}" fill="none" stroke="{K}" stroke-width="26" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{FUR}" stroke-width="15" stroke-linecap="round"/>' for d in arm_d)
    handg = "".join(f'<circle cx="{hx}" cy="{hy}" r="15" fill="{SKIN_M}" {O4}/>' for hx, hy in hands)
    if pose == "up":
        legs = (f'<path d="M-24 -40 Q-60 -10 -90 10 M24 -40 Q60 -10 90 10" fill="none" stroke="{K}" stroke-width="26" stroke-linecap="round"/>'
                f'<path d="M-24 -40 Q-60 -10 -90 10 M24 -40 Q60 -10 90 10" fill="none" stroke="{FUR}" stroke-width="15" stroke-linecap="round"/>'
                f'<ellipse cx="-96" cy="14" rx="20" ry="12" fill="{SKIN_M}" {O4}/><ellipse cx="96" cy="14" rx="20" ry="12" fill="{SKIN_M}" {O4}/>')
    else:
        legs = f'<ellipse cx="-34" cy="-8" rx="30" ry="14" fill="{SKIN_M}" {O4}/><ellipse cx="34" cy="-8" rx="30" ry="14" fill="{SKIN_M}" {O4}/>'
    tail = part("wag", f'<path d="M30 -30 Q120 -10 120 -100 Q120 -150 84 -142 Q62 -134 80 -112" fill="none" stroke="{K}" stroke-width="20" stroke-linecap="round"/>'
                f'<path d="M30 -30 Q120 -10 120 -100 Q120 -150 84 -142 Q62 -134 80 -112" fill="none" stroke="{FUR}" stroke-width="10" stroke-linecap="round"/>', "0% 100%")
    if expr == "scared":
        face = (part("blink", f'<circle cx="-20" cy="-190" r="15" fill="#fff" {O4}/><circle cx="20" cy="-190" r="15" fill="#fff" {O4}/><circle cx="-18" cy="-188" r="6" fill="{K}"/><circle cx="18" cy="-188" r="6" fill="{K}"/>')
                + f'<ellipse cx="0" cy="-150" rx="12" ry="14" fill="#7a2a1a" {O4}/>')
    elif expr == "laugh":
        face = (f'<path d="M-30 -186 q10 -12 20 0 M10 -186 q10 -12 20 0" fill="none" stroke="{K}" stroke-width="5"/>'
                f'<path d="M-30 -160 Q0 -120 30 -160 Z" fill="#b3261e" {O4}/>')
    else:
        face = (part("blink", f'<circle cx="-18" cy="-188" r="8" fill="{K}"/><circle cx="18" cy="-188" r="8" fill="{K}"/>')
                + f'<path d="M-26 -158 Q0 -136 26 -158" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>')
    head = (f'<circle cx="-60" cy="-186" r="22" fill="{FUR}" {O}/><circle cx="-60" cy="-186" r="11" fill="{SKIN_M}"/>'
            f'<circle cx="60" cy="-186" r="22" fill="{FUR}" {O}/><circle cx="60" cy="-186" r="11" fill="{SKIN_M}"/>'
            f'<circle cx="0" cy="-180" r="60" fill="{FUR}" {O}/>'
            f'<path d="M-46 -170 Q-46 -214 -16 -208 Q0 -200 16 -208 Q46 -214 46 -170 Q46 -128 0 -126 Q-46 -128 -46 -170 Z" fill="{SKIN_M}" {O4}/>'
            f'<circle cx="-5" cy="-170" r="3" fill="{K}"/><circle cx="5" cy="-170" r="3" fill="{K}"/>' + face)
    body = f'<ellipse cx="0" cy="-70" rx="48" ry="58" fill="{FUR}" {O}/><ellipse cx="0" cy="-64" rx="30" ry="40" fill="{SKIN_M}"/>'
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{tail}{legs}{body}{arms}{handg}{head}{held}</g>'


def croc(x, y, s=1, flip=False, expr="smile", legs=True):
    """Crocodile, side view facing right, belly line at y.  expr: smile | open | sly | sad | angry"""
    f = -1 if flip else 1
    tail = part("wag", f'<path d="M-140 -40 Q-260 -60 -330 -10 Q-250 -20 -140 0 Z" fill="{GREEN}" {O}/>', "100% 50%")
    bumps = "".join(f'<path d="M{bx} -66 l14 -18 l14 18 Z" fill="{GREEN2}" {O4}/>' for bx in range(-150, 100, 34))
    legg = "".join(f'<path d="M{lx} -10 l-10 34 h30 l-4 -34 Z" fill="{GREEN}" {O4}/>' for lx in (-110, -40, 60, 120)) if legs else ""
    body = f'<path d="M-160 -30 Q-150 -70 -20 -72 Q100 -72 150 -50 L160 0 Q0 10 -150 0 Z" fill="{GREEN}" {O}/><path d="M-130 -4 Q0 6 150 -6" fill="none" stroke="{BELLY}" stroke-width="10"/>'
    mouth = {"open": (f'<path d="M150 -40 Q240 -84 330 -60 L330 -46 Q240 -62 150 -30 Z" fill="{GREEN}" {O}/>'
                      f'<path d="M156 -30 Q240 -56 326 -44 L326 -30 Q240 -26 156 -18 Z" fill="#b3261e" {O4}/>'
                      + "".join(f'<path d="M{tx} {-46 + (tx - 160) * -0.02:.0f} l7 12 l7 -12 Z" fill="#fff" stroke="{K}" stroke-width="2"/>' for tx in range(176, 320, 22))
                      + f'<path d="M150 -18 Q240 -20 330 -28 Q330 -8 300 -4 Q220 2 150 0 Z" fill="{GREEN}" {O}/>'),
             }.get(expr, f'<path d="M150 -56 Q250 -70 330 -44 Q340 -20 300 -10 Q220 2 150 0 Z" fill="{GREEN}" {O}/>'
                         + (f'<path d="M180 -24 Q250 -8 310 -30" fill="none" stroke="{K}" stroke-width="5"/>' if expr in ("smile", "sly") else
                            f'<path d="M180 -16 Q250 -34 310 -22" fill="none" stroke="{K}" stroke-width="5"/>')
                         + ("".join(f'<path d="M{tx} -20 l6 9 l6 -9 Z" fill="#fff" stroke="{K}" stroke-width="2"/>' for tx in range(200, 300, 20)) if expr == "smile" else ""))
    lid = {"sly": f'<path d="M170 -96 h40" stroke="{K}" stroke-width="6"/>', "sad": f'<path d="M168 -104 l40 10" stroke="{K}" stroke-width="6"/>',
           "angry": f'<path d="M168 -94 l40 -12" stroke="{K}" stroke-width="6"/>'}.get(expr, "")
    eye = (f'<ellipse cx="190" cy="-80" rx="26" ry="24" fill="{GREEN}" {O}/><circle cx="192" cy="-84" r="16" fill="#fff36b" {O4}/>'
           + part("blink", f'<ellipse cx="196" cy="-84" rx="6" ry="10" fill="{K}"/>') + lid)
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">{tail}{legg}{body}{bumps}{mouth}{eye}'
            f'<circle cx="316" cy="-56" r="4" fill="{K}"/></g>')


def mangotree(x, y, s=1, fruit=True):
    """a mango tree, foot at x,y, with a low branch reaching right (branch tip near x+200, y-300 at s=1)"""
    fr = "".join(mango(fx, fy, .9) for fx, fy in ((-120, -420), (-40, -470), (60, -430), (-90, -340), (120, -380), (20, -360))) if fruit else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 L-20 -300 Q0 -320 20 -300 L30 0 Z" fill="#8a5a33" {O}/>'
            f'<path d="M10 -260 Q100 -290 210 -296" fill="none" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M10 -260 Q100 -290 210 -296" fill="none" stroke="#8a5a33" stroke-width="18" stroke-linecap="round"/>'
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" {O}/>' for cx, cy, r, c in
                      ((-120, -400, 90, "#3fae49"), (0, -460, 100, "#4fbf5a"), (110, -400, 90, "#3fae49"), (-50, -360, 80, "#5bbf4a"), (60, -350, 70, "#4fbf5a"), (220, -320, 44, "#5bbf4a")))
            + fr + '</g>')


def bankscene(river_y=420, bank_w=260, sky="#bfe9ff"):
    """sky, a river from river_y down, and a grassy bank on the left, bank_w wide at the top"""
    bank = f'<path d="M-10 {river_y - 20} H{bank_w} Q{bank_w + 60} {river_y + 30} {bank_w} 600 H-10 Z" fill="#6cc04a" {O}/>'
    ripples = part("drift", "".join(f'<path d="M{rx} {ry} q20 -12 40 0 q20 12 40 0" fill="none" stroke="{WATER2}" stroke-width="5"/>' for rx, ry in ((300, 480), (440, 540), (120, 560), (500, 450))))
    return (f'<rect width="600" height="600" fill="{sky}"/>' + part("drift", cloud(330, 80, .5)) + sun(530, 70, 32)
            + f'<path d="M0 {river_y - 60} Q150 {river_y - 120} 300 {river_y - 60} T600 {river_y - 70} V{river_y} H0 Z" fill="#8bd46a" {O}/>'
            + f'<rect y="{river_y}" width="600" height="{600 - river_y}" fill="{WATER}"/>{ripples}{bank}')


def water_front(y, x0=-10, opacity=.88):
    """the front band of river water drawn over a swimmer so it sinks in up to y; it starts at x0 (the bank's edge)"""
    n = int((620 - x0) // 80) + 1
    waves = " t80 0" * (n - 1)
    return (f'<path d="M{x0} {y} q40 -10 80 0{waves} V610 H{x0} Z" fill="{WATER}" opacity="{opacity}"/>'
            f'<path d="M{x0} {y} q40 -10 80 0{waves}" fill="none" stroke="{WATER2}" stroke-width="5"/>')


def hangmonkey(tx, ty, ts, ms, expr="happy", held=""):
    """Monkey hanging by one hand from the low branch of mangotree(tx, ty, ts); his hand holds the branch"""
    return monkey(tx + 146 * ts - 50 * ms, ty - 290 * ts + 330 * ms, ms, "hang", expr, held)


def flowers(pts):
    return "".join(f'<g transform="translate({fx} {fy})">' + "".join(f'<circle cx="{px}" cy="{py}" r="9" fill="{c}" {O4}/>' for px, py in ((0, -9), (9, 0), (0, 9), (-9, 0)))
                   + f'<circle r="6" fill="#ffd23f"/></g>' for fx, fy, c in pts)


FL = [(40, 560, "#ef4b3c"), (90, 590, "#fff"), (200, 570, "#ff5fa2")]

P = {}
# cover: Monkey rides on Crocodile's back across the river
P["cover"] = svg("#bfe9ff", bankscene(380, 200) + mangotree(70, 380, .55)
                 + croc(260, 470, .9, False, "sly", legs=False) + monkey(220, 420, .65, "up", "happy") + water_front(470, 230))

# p3 Monkey lived in a fine fruit tree by the side of a river. He spent his days eating the fruit of the tree and swinging in its branches.
P["p3"] = svg("#bfe9ff", bankscene(470, 300) + mangotree(170, 470, .9) + hangmonkey(170, 470, .9, .62, "happy", mango(-74, -100, 1.1)) + flowers(FL))

# p4 One day, Crocodile took rest under the tree. Monkey greeted Crocodile, saying, "As you are under my tree, that makes you my guest ..."
P["p4"] = svg("#bfe9ff", bankscene(480, 480) + mangotree(120, 480, .9) + hangmonkey(120, 480, .9, .52, "happy")
              + croc(250, 585, .6, False, "smile"))

# p5 Monkey tossed down fruit after sweet fruit to Crocodile. Crocodile visited Monkey's tree each day after that.
P["p5"] = svg("#bfe9ff", bankscene(480, 480) + mangotree(120, 480, .9) + hangmonkey(120, 480, .9, .52, "happy")
              + mango(360, 470, .9) + croc(250, 585, .6, False, "open") + mango(60, 590, .9))

# p6 One day, Crocodile asked Monkey to cross the river with him for dinner. He called up to Monkey, "Please join me ..."
P["p6"] = svg("#bfe9ff", bankscene(420, 240) + mangotree(110, 420, .8) + hangmonkey(110, 420, .8, .48, "happy")
              + croc(330, 525, .72, False, "smile", legs=False) + water_front(515, 280))

# p7 "I'd love to come," Monkey said, "but I can't swim. How shall I cross the river?" "Please take a ride on my back," Crocodile said.
P["p7"] = svg("#bfe9ff", bankscene(420, 260) + mangotree(70, 420, .6, fruit=False) + monkey(190, 470, .6, "wave", "happy")
              + croc(350, 530, .75, False, "smile", legs=False) + water_front(520, 300))

# p8 "The pleasure is all mine," said Monkey. He left his safe tree and climbed onto Crocodile's back.
P["p8"] = svg("#bfe9ff", bankscene(440, 220) + mangotree(70, 440, .6) + croc(320, 520, .85, False, "sly", legs=False)
              + monkey(300, 470, .6, "sit", "happy") + water_front(510, 250))

# p9 They set out across the river. "What, may I ask, is for dinner?" Monkey asked.
P["p9"] = svg("#bfe9ff", bankscene(380, 120) + croc(250, 500, .9, False, "sly", legs=False)
              + monkey(210, 450, .65, "point", "happy") + water_front(500, 150))

# p10 By this time, the two were halfway across the river ... "You are for dinner, my furry little friend ..."
P["p10"] = svg("#bfe9ff", bankscene(380, -20) + croc(230, 500, .9, False, "open", legs=False)
               + monkey(170, 450, .65, "sit", "scared") + water_front(500))

# p11 The monkey was scared to death. His heart boomed in his chest, but he kept his wits about him.
P["p11"] = svg("#bfe9ff", bankscene(380, -20) + croc(230, 500, .9, False, "sly", legs=False)
               + monkey(200, 450, .7, "sit", "scared", held=heart(0, -70, .6, "#ff5c8a")) + water_front(500))

# p12 "In that case," Monkey said, "let me fetch my heart ... I left it back in my tree." "Oh, yes," Crocodile agreed, "please fetch your heart!"
P["p12"] = svg("#bfe9ff", bankscene(420, -20) + croc(260, 520, .85, False, "smile", legs=False)
               + monkey(220, 470, .62, "point", "happy", flip=True) + water_front(510)
               + think(420, 140, 260, 180, mangotree(420, 260, .32, fruit=False) + heart(426, 150, .6, "#ff5c8a"), (232, 298)))

# p13 Crocodile turned and swam back to Monkey's tree ... Monkey jumped off and climbed out of reach. He laughed down at Crocodile.
P["p13"] = svg("#bfe9ff", bankscene(460, 220) + mangotree(120, 460, .9) + hangmonkey(120, 460, .9, .52, "laugh")
               + croc(620, 545, .8, True, "sad", legs=False) + water_front(535, 270))

# p14 "Crocodile," he called, "my big, scaly friend, I won't be coming tonight for dinner."
P["p14"] = svg("#bfe9ff", bankscene(460, 220) + mangotree(120, 460, .9) + hangmonkey(120, 460, .9, .55, "laugh", mango(-74, -100, 1.1))
               + croc(620, 545, .8, True, "sad", legs=False) + water_front(535, 270))

# p15 Crocodile was angry and ashamed. He knew then that Monkey had outsmarted him. From that day forward, monkeys have never trusted crocodiles.
P["p15"] = svg("#bfe9ff", bankscene(460, 220) + mangotree(120, 460, .9) + monkey(120 + 120 * .9, 460 - 284 * .9, .42, "sit", "happy")
               + croc(620, 545, .8, True, "angry", legs=False) + water_front(535, 270) + flowers(FL))

save("monkey-and-crocodile", P)

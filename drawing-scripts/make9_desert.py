"""A Desert Counting Book — new pictures for Picture books 9th.
Bailey here is a cream-coated dog in a blue vest (not the book's brown dog with a purple collar), drawn with
the sniffer dog from make8_dogsatwork.py.  New desert animals drawn here: javelinas, roadrunners, quails and
chicks, striped tree lizards on a mesquite trunk, yellow poppies and prickly pears; the jackrabbits are the
long-eared run/tall rabbits from animals.py, the hummingbirds come from make8_bird.py.  Each counting page
has a number badge.  Backgrounds change: red mesas, a dry wash, a mesquite tree, a sunset, a poppy field.
Moving parts: eyes blink, the dog's tail wags, wings flap, lizard tails wag, dust puffs and clouds drift,
flowers tilt.  The sun never moves."""
import random
from b9lib import *
import animals as A

dog = borrow9("make8_dogsatwork.py", ["dog"])["dog"]
hummingbird = borrow9("make8_bird.py", ["hummingbird"])["hummingbird"]

SAND, SAND2 = "#f2d79a", "#e8c27a"

def bailey(x, y, s=.6, flip=False, head_dy=0):
    return dog(x, y, s, "cream", flip=flip, head_dy=head_dy, vest="#2f9be1")

def desert(sky="#bfe9ff", gy=400, mesa="#e08a5a", sun_at=(500, 90), clouds=True):
    g = [f'<rect width="600" height="600" fill="{sky}"/>']
    if sun_at:
        g.append(sun(*sun_at, 40))
    if clouds:
        cx = (360, 230) if sun_at and sun_at[0] < 300 else (140, 360)     # keep the clouds away from the sun
        g.append(part("drift", cloud(cx[0], 90, .6) + cloud(cx[1], 150, .45)))
    if mesa:
        g.append(f'<path d="M-10 {gy} V{gy - 90} L40 {gy - 120} H170 L200 {gy - 80} L250 {gy - 70} L270 {gy - 40} V{gy} Z" fill="{mesa}" {O}/>'
                 f'<path d="M380 {gy} L410 {gy - 150} H520 L560 {gy - 110} L610 {gy - 100} V{gy} Z" fill="{mesa}" {O}/>'
                 f'<path d="M60 {gy - 100} H150 M420 {gy - 120} H500" stroke="#c06a3a" stroke-width="6"/>')
    g.append(f'<path d="M-10 {gy} Q300 {gy - 24} 610 {gy} V610 H-10 Z" fill="{SAND}" {O}/>')
    r = random.Random(gy)
    g.append("".join(f'<ellipse cx="{r.randint(20, 580)}" cy="{r.randint(gy + 30, 590)}" rx="{r.randint(6, 14)}" ry="5" fill="{SAND2}"/>' for _ in range(14)))
    return "".join(g)

def prickly(x, y, s=1, fruit=True):
    pads = [(0, -60, 0), (-46, -120, -24), (40, -130, 20), (0, -180, 4)]
    g = "".join(f'<ellipse cx="{px}" cy="{py}" rx="40" ry="56" transform="rotate({a} {px} {py})" fill="#7fb86a" {O4}/>'
                + "".join(f'<circle cx="{px + dx}" cy="{py + dy}" r="2.5" fill="{K}"/>' for dx, dy in ((-14, -20), (12, -6), (-6, 16), (16, 24)))
                for px, py, a in pads)
    if fruit:
        g += "".join(f'<ellipse cx="{fx}" cy="{fy}" rx="10" ry="14" fill="#e0457a" {O4}/>' for fx, fy in ((-30, -170), (24, -232), (66, -170)))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

def saguaro(x, y, s=1, blooms=False):
    g = cactus_tall(0, 0, 1)
    if blooms:
        g += "".join(f'<circle cx="{bx}" cy="{by}" r="12" fill="#fff6d8" {O4}/><circle cx="{bx}" cy="{by}" r="4" fill="#ffd23f"/>' for bx, by in ((-12, -372), (16, -366), (-70, -286), (70, -246)))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

def stone(x, y, s=1, c="#c9b8a6"):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 0 Q-80 -50 -30 -64 Q20 -84 60 -50 Q86 -20 74 0 Z" fill="{c}" {O}/><path d="M-30 -40 q20 -10 40 0" fill="none" stroke="#a89886" stroke-width="5"/></g>'

def javelina(x, y, s=1, flip=False):
    """a bristly grey-brown peccary with a pale collar band, side view facing right, feet at y"""
    f = -1 if flip else 1
    legs = "".join(f'<rect x="{lx}" y="-60" width="18" height="60" rx="6" fill="#5a4a40" {O4}/>' for lx in (-70, -40, 40, 70))
    body = (f'<path d="M-110 -70 Q-120 -150 -40 -160 Q40 -176 100 -140 Q130 -120 120 -80 Q90 -50 0 -52 Q-100 -46 -110 -70 Z" fill="#8a7a6e" {O}/>'
            + "".join(f'<path d="M{bx} {-158 + abs(bx) * .06:.0f} l-6 -16 M{bx + 8} {-160 + abs(bx) * .06:.0f} l2 -16" stroke="{K}" stroke-width="4"/>' for bx in range(-70, 90, 26))
            + f'<path d="M50 -164 Q40 -110 56 -56" fill="none" stroke="#e4dcd0" stroke-width="16"/>')
    head = (f'<path d="M100 -140 Q150 -150 196 -104 L204 -84 Q170 -70 110 -78 Z" fill="#7a6a5e" {O}/><ellipse cx="204" cy="-92" rx="12" ry="14" fill="#5a4a40" {O4}/>'
            f'<path d="M110 -146 l10 -28 l16 22 Z" fill="#7a6a5e" {O4}/>' + part("blink", f'<circle cx="150" cy="-118" r="6" fill="{K}"/>'))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{legs}{body}{head}</g>'

def roadrunner(x, y, s=1, flip=False, run=True):
    """a streaky brown roadrunner with a shaggy crest and a long tail, side view facing right"""
    f = -1 if flip else 1
    legs = (f'<path d="M-10 -60 L-40 -6 L-64 -4 M-10 -60 L-40 -6" stroke="{K}" stroke-width="7" fill="none"/><path d="M10 -60 L40 -14 L66 -20" stroke="{K}" stroke-width="7" fill="none"/>' if run
            else f'<path d="M-6 -60 V0 H-24 M10 -60 V0 H28" stroke="{K}" stroke-width="7" fill="none"/>')
    body = (part("wag", f'<path d="M-50 -90 L-190 -150 L-180 -118 L-60 -70 Z" fill="#6e5a44" {O4}/>', "100% 80%")
            + f'<ellipse cx="0" cy="-90" rx="64" ry="34" fill="#a08464" {O}/><path d="M-30 -96 l10 10 M-6 -102 l10 10 M18 -98 l10 10 M-10 -80 l10 10" stroke="#5a4634" stroke-width="5"/>'
            + f'<path d="M40 -110 Q60 -160 90 -160 Q120 -156 116 -130 Q100 -110 60 -96 Z" fill="#a08464" {O}/>'
            + f'<path d="M80 -160 l-10 -26 l18 14 l4 -24 l10 24 l14 -14 l-6 26 Z" fill="#3d3024" {O4}/>'
            + f'<path d="M112 -142 L176 -134 L112 -126 Z" fill="#3d3024" {O4}/><path d="M96 -144 q8 -2 12 6" fill="none" stroke="#2f9be1" stroke-width="5"/>'
            + part("blink", f'<circle cx="94" cy="-140" r="5" fill="{K}"/>') + f'<path d="M100 -132 q10 4 8 12" fill="none" stroke="#ff8a1f" stroke-width="5"/>')
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{legs}{body}</g>'

def puffs(x, y, n=3, s=1, right=False):
    """dust puffs trailing behind a runner: to the left of x (or to the right when the runner faces left)"""
    d = 1 if right else -1
    return part("drift", "".join(f'<circle cx="{x + d * k * 30 * s:.0f}" cy="{y - (k % 2) * 8}" r="{(16 - k * 3) * s:.0f}" fill="#fff6e4" {O4}/>' for k in range(n)))

def quail(x, y, s=1, flip=False, chick=False):
    """a plump blue-grey quail with a curly top plume (chick: small and fluffy, no plume)"""
    f = -1 if flip else 1
    if chick:
        g = (f'<path d="M-6 -6 V6 M8 -6 V6" stroke="{K}" stroke-width="5"/><ellipse cx="0" cy="-34" rx="34" ry="28" fill="#d9c7a8" {O}/>'
             f'<circle cx="26" cy="-58" r="20" fill="#d9c7a8" {O}/><path d="M42 -58 l14 4 l-14 4 Z" fill="#3d3024"/>' + part("blink", f'<circle cx="30" cy="-62" r="4" fill="{K}"/>')
             + f'<path d="M-20 -40 q10 -8 20 0" fill="none" stroke="#a08464" stroke-width="4"/>')
    else:
        g = (f'<path d="M-10 -10 V8 M14 -10 V8" stroke="{K}" stroke-width="6"/><ellipse cx="0" cy="-54" rx="64" ry="46" fill="#8a96b0" {O}/>'
             f'<path d="M-40 -40 q30 30 70 4" fill="#c9a06a" stroke="{K}" stroke-width="4"/>'
             + "".join(f'<circle cx="{dx}" cy="{dy}" r="4" fill="#fff"/>' for dx, dy in ((-30, -30), (-6, -22), (16, -26)))
             + f'<circle cx="48" cy="-100" r="30" fill="#6e7a94" {O}/><path d="M64 -104 l20 6 l-20 6 Z" fill="#3d3024" {O4}/>'
             + f'<path d="M44 -128 Q30 -170 60 -170" fill="none" stroke="{K}" stroke-width="10"/><circle cx="62" cy="-170" r="10" fill="{K}"/>'
             + f'<path d="M40 -100 Q60 -84 76 -96" fill="none" stroke="#fff" stroke-width="5"/>' + part("blink", f'<circle cx="54" cy="-108" r="5" fill="{K}"/>'))
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def treelizard(x, y, s=1, rot=0, c="#b49a6a"):
    """a striped tree lizard (top view), nose to the right before rotating"""
    stripes = "".join(f'<path d="M{sx} -14 v28" stroke="#6e5a40" stroke-width="7"/>' for sx in (-44, -20, 4, 28))
    tail = part("wag", f'<path d="M-60 0 Q-120 14 -160 -10" fill="none" stroke="{K}" stroke-width="16"/><path d="M-60 0 Q-120 14 -160 -10" fill="none" stroke="{c}" stroke-width="8"/>', "100% 50%")
    legs = "".join(f'<path d="M{lx} 10 l-12 22 l-8 2 M{lx} -10 l-12 -22 l-8 -2" stroke="{K}" stroke-width="7" fill="none"/>' for lx in (-34, 36))
    head = f'<ellipse cx="80" cy="0" rx="28" ry="18" fill="{c}" {O4}/>' + part("blink", f'<circle cx="90" cy="-8" r="4" fill="{K}"/><circle cx="90" cy="8" r="4" fill="{K}"/>')
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{tail}{legs}<ellipse cx="0" cy="0" rx="72" ry="20" fill="{c}" {O4}/>{stripes}{head}</g>'

def mesquite(x, y, s=1):
    """a thick leaning trunk with feathery green branches at the top"""
    leaves = blob([(-120, -470, 70), (-30, -520, 90), (80, -500, 80), (150, -440, 60), (-160, -400, 50)], "#9ccf6a", w=6)
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 0 Q-40 -220 -60 -420 L20 -430 Q40 -220 70 0 Z" fill="#a0835a" {O}/>'
            f'<path d="M-30 -380 Q-110 -430 -140 -460 M0 -400 Q60 -450 120 -460" fill="none" stroke="{K}" stroke-width="26"/><path d="M-30 -380 Q-110 -430 -140 -460 M0 -400 Q60 -450 120 -460" fill="none" stroke="#a0835a" stroke-width="16"/>'
            f'{leaves}<path d="M-30 -300 q10 30 0 60 M10 -160 q14 30 4 60" fill="none" stroke="#7a6040" stroke-width="5"/></g>')

def poppy(x, y, s=1, c="#ffc21a", stem=120):
    cup = (f'<path d="M-40 -10 Q-50 -60 -20 -70 Q0 -50 0 -80 Q0 -50 20 -70 Q50 -60 40 -10 Q0 14 -40 -10 Z" fill="{c}" {O4}/>'
           f'<path d="M-20 -10 Q0 -40 20 -10" fill="none" stroke="#ff8a1f" stroke-width="5"/>')
    st = f'<path d="M0 0 Q-10 {stem / 2} 4 {stem}" fill="none" stroke="#5a9a3a" stroke-width="8"/><path d="M0 {stem * .6} q-40 -10 -50 -40 M2 {stem * .4} q36 -6 46 -34" fill="none" stroke="#7cbf5a" stroke-width="7"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{st}' + part("tilt", cup, "50% 100%") + '</g>'

def trumpets(x, y, s=1):
    """a hanging vine of pink trumpet flowers"""
    fl = "".join(f'<path d="M{fx - 6} {fy} L{fx - 22} {fy + 46} Q{fx} {fy + 58} {fx + 22} {fy + 46} L{fx + 6} {fy} Z" fill="#ff6fa8" {O4}/><ellipse cx="{fx}" cy="{fy + 48}" rx="18" ry="7" fill="#ffd0e2" stroke="{K}" stroke-width="3"/>'
                 for fx, fy in ((-60, 40), (-20, 90), (30, 60), (70, 120), (-50, 150)))
    return f'<g transform="translate({x} {y}) scale({s})">' + blob([(-80, 0, 60), (0, 20, 70), (70, 0, 60), (10, 80, 50)], "#5bbf4a", w=6) + fl + '</g>'

def jumplines(x, y):
    """two little arcs under a leaping rabbit"""
    return part("drift", f'<path d="M{x} {y} q30 30 70 30 M{x + 10} {y + 30} q24 20 50 20" fill="none" stroke="#c9a06a" stroke-width="6" stroke-linecap="round"/>')

def jack(x, y, s=.5, pose="run", flip=False):
    return A.rabbit(x, y, s, c="#c9b08a", belly="#f2e8d6", inner="#f4b6c2", pose=pose, flip=flip)

P = {}
# cover: Bailey stands by a saguaro; a roadrunner dashes past
P["cover"] = svg("#bfe9ff", desert(sun_at=(90, 90)) + prickly(70, 470, .6) + saguaro(470, 520, .9, True) + bailey(250, 520, .8)
    + roadrunner(330, 595, .5, flip=True) + puffs(420, 585, right=True))

# p3 This is Bailey; she lives in Arizona: let's count her favorite things
P["p3"] = svg("#ffe6c8", desert("#ffe6c8", 380, "#c95a3a") + saguaro(520, 500, .8) + prickly(70, 540, .7)
    + bailey(300, 540, .9) + stone(150, 580, .6))

# p4 one cactus (it grows very slowly); Bailey sits and looks up at its blooms
P["p4"] = svg("#bfe9ff", desert(mesa=None, sun_at=(90, 90)) + saguaro(330, 560, 1.15, True) + bailey(120, 560, .6, head_dy=-30) + badge(530, 70, 1))

# p5 two javelinas trot past; Bailey watches from behind rocks
P["p5"] = svg("#d8f2ff", desert("#d8f2ff", 360, "#d9925a", (90, 80)) + bailey(110, 390, .45, flip=True) + stone(150, 400, 1.1) + prickly(540, 430, .6)
    + javelina(220, 520, .9) + javelina(400, 580, .9) + badge(530, 70, 2))

# p6 three roadrunners race across the wash, dust flying
P["p6"] = svg("#fff3d6", desert("#fff3d6", 330, "#e5a070", (90, 80)) + bailey(460, 340, .5, flip=True)
    + roadrunner(160, 420, .6) + puffs(80, 410) + roadrunner(320, 500, .6) + puffs(240, 490) + roadrunner(150, 590, .6) + puffs(70, 580) + badge(530, 70, 3))

# p7 four jackrabbits run and jump; Bailey sits by an agave
agave = "".join(f'<path d="M500 420 Q{500 + dx} {420 - h} {500 + dx * 1.2} {420 - h - 30} Q{500 + dx * .6} {420 - h * .6} 520 420 Z" fill="#8fc7a0" {O4}/>' for dx, h in ((-120, 90), (-70, 150), (0, 180), (60, 150), (110, 90)))
P["p7"] = svg("#c8ecff", desert("#c8ecff", 400, None, (520, 80)) + agave + bailey(490, 440, .45, flip=True)
    + jack(150, 380, .4, "run") + jumplines(60, 350) + jack(340, 520, .4, "run") + jumplines(250, 490) + jack(230, 600, .42, "tall") + jack(80, 600, .42, "sit") + badge(80, 70, 4))

# p8 five quails (two grown-ups, three chicks) hide by a bush
bushes = blob([(380, 460, 90), (470, 420, 100), (540, 470, 80), (440, 500, 70)], "#8fbf5a", w=6)
P["p8"] = svg("#e8f6ff", desert("#e8f6ff", 360, "#d9a070", (330, 80)) + bailey(140, 360, .55) + bushes
    + quail(170, 520, .8) + quail(300, 540, .75, flip=True) + quail(110, 590, .55, chick=True) + quail(240, 590, .5, chick=True) + quail(380, 580, .5, chick=True) + badge(530, 70, 5))

# p9 six tree lizards climb a mesquite trunk; Bailey sniffs at the bottom
P["p9"] = svg("#bfe0ff", desert("#bfe0ff", 470, None, None) + mesquite(320, 560, 1.05)
    + treelizard(300, 160, .55, -80) + treelizard(350, 250, .5, -100) + treelizard(290, 340, .5, -70) + treelizard(360, 420, .5, -110)
    + treelizard(210, 540, .5, 10) + treelizard(450, 560, .5, 170) + bailey(110, 600, .55, head_dy=10) + badge(530, 70, 6))

# p10 seven hummingbirds zip around pink trumpet flowers
hbs = "".join(hummingbird(hx, hy, .55) for hx, hy in ((250, 150), (380, 110), (470, 220), (300, 280), (420, 340), (200, 380), (520, 420)))
P["p10"] = svg("#9fdcff", desert("#9fdcff", 500, None, None) + trumpets(80, 60, 1.2) + trumpets(60, 260, .8) + hbs + bailey(450, 590, .45, flip=True, head_dy=-30) + badge(530, 60, 7))

# p11 eight desert poppies bloom in spring; Bailey sniffs one
pops = "".join(poppy(px, py, .8 if py > 450 else .65) for px, py in ((90, 420), (190, 380), (300, 430), (420, 390), (520, 440), (140, 500), (270, 520), (400, 500)))
P["p11"] = svg("#d8f6ff", desert("#d8f6ff", 360, "#e5b080", (520, 80)) + pops + bailey(470, 600, .5, flip=True, head_dy=30) + badge(70, 70, 8))

# p12 everything Bailey loves, all together: 1 cactus, 2 javelinas, 3 roadrunners, 4 jackrabbits, 5 quails, 6 lizards, 7 hummingbirds, 8 flowers
alls = (saguaro(80, 470, .6) + mesquite(530, 470, .55)
    + "".join(treelizard(510 + dx, 230 + dy, .25, -90) for dx, dy in ((0, 0), (20, 40), (-10, 80), (22, 120), (0, 160), (16, 200)))
    + "".join(hummingbird(hx, hy, .3) for hx, hy in ((180, 80), (250, 50), (320, 90), (390, 60), (220, 140), (300, 160), (380, 130)))
    + javelina(200, 450, .42) + javelina(360, 455, .42)
    + roadrunner(150, 520, .32) + roadrunner(260, 520, .32) + roadrunner(370, 520, .32)
    + jack(450, 560, .22, "run") + jack(520, 520, .2, "tall") + jack(560, 580, .2, "sit") + jack(400, 590, .22, "run")
    + quail(60, 590, .32) + quail(120, 595, .3) + quail(170, 600, .22, chick=True) + quail(210, 600, .22, chick=True) + quail(250, 600, .22, chick=True)
    + "".join(poppy(px, 552 + (k % 2) * 22, .28) for k, px in enumerate(range(290, 430, 20)))
    + bailey(300, 340, .32))
P["p12"] = svg("#c8ecff", desert("#c8ecff", 330, "#d9925a", (90, 70), clouds=False) + alls)

save("a-desert-counting-book", P)

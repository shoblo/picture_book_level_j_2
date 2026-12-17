"""I Bet I Can — new pictures for Picture books 8th.
A big boastful bear (a b6lib bear biped in a blue vest) bets he can jump the river (SPLASH, a kangaroo laughs),
jump a tall stone wall (SPLAT, a goat laughs), swing on a rope (SNAP, a fox laughs) — and sleep all winter in his
cave, which he really can do, while the hawk watches the snow fall.
Moving parts: eyes blink, tails wag, water and snow drift, the rope swings (tilt), the Zzz drifts."""
from b8lib import *

_g = borrow8("make_animalseat.py", ["goat"]); goat = _g["goat"]
_h = borrow8("make6_cityanimals.py", ["hawk"]); hawk = _h["hawk"]
_c = borrow8("make7_wherecub.py", ["cave"]); cave = _c["cave"]

VEST = f'<path d="M-62 -196 L-66 -80 H-14 L-20 -190 Z M62 -196 L66 -80 H14 L20 -190 Z" fill="#2f7de1" {O4}/>'
POINT = ((-80, -100), (140, -200))

def bear(x, y, s=.7, expr="happy", hands=((-80, -100), (80, -100)), flip=False, hat="", tilt=0):
    return biped(x, y, s, "bear", hands, expr, hat=hat, over=VEST, flip=flip, tilt=tilt)

def roo(x, y, s=.6, expr="happy", flip=False, hands=((-80, -100), (80, -100))):
    return biped(x, y, s, "kangaroo", hands, expr, flip=flip)

def meadow(sky="#cfeeff", gy=420, gc="#9ad66a", pines=True):
    tr = "".join(pine(px, gy, .5) for px in (60, 160, 470, 560)) if pines else ""
    return f'<rect width="600" height="600" fill="{sky}"/>' + cloud(300, 70, .7) + tr + f'<path d="M-10 {gy} Q300 {gy - 30} 610 {gy} V610 H-10 Z" fill="{gc}" {O}/>'

def river(y0=420, y1=520):
    waves = "".join(f'<path d="M{wx} {wy} q15 -10 30 0 q15 10 30 0" fill="none" stroke="#fff" stroke-width="4"/>' for wx, wy in ((60, y0 + 30), (260, y0 + 60), (430, y0 + 30), (150, y0 + 80)))
    return f'<path d="M-10 {y0} Q300 {y0 - 20} 610 {y0} V{y1} Q300 {y1 - 20} -10 {y1} Z" fill="#5aa9e6" {O}/>' + part("drift", waves)

def wall(x0=120, x1=480, top=200, bottom=470):
    rows = "".join(f'<rect x="{x0 + (j % 2) * 30 + k * 60}" y="{top + j * 45}" width="60" height="45" fill="#b0a8c8" stroke="#7a7090" stroke-width="4"/>'
                   for j in range(int((bottom - top) / 45) + 1) for k in range(-1, int((x1 - x0) / 60) + 1))
    return f'<clipPath id="wallc"><rect x="{x0}" y="{top}" width="{x1 - x0}" height="{bottom - top}"/></clipPath><g clip-path="url(#wallc)">{rows}</g><rect x="{x0}" y="{top}" width="{x1 - x0}" height="{bottom - top}" fill="none" {O}/>'

def splash(x, y):
    return part("bob", "".join(f'<path d="M{x} {y} q{dx * .5:.0f} -60 {dx} -90" fill="none" stroke="#5aa9e6" stroke-width="10" stroke-linecap="round"/>' for dx in (-90, -40, 40, 90))
                + "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="10" fill="#bfe6ff" {O4}/>' for dx, dy in ((-100, -110), (110, -100), (0, -130))))

def branch_rope(x=380, top=130, length=230, broken=False):
    b = f'<path d="M180 120 L600 100" stroke="{K}" stroke-width="40" stroke-linecap="round"/><path d="M180 120 L600 100" stroke="#8a5626" stroke-width="28" stroke-linecap="round"/>'
    rope = (f'<path d="M{x} {top} V{top + (length if not broken else 60)}" stroke="#a77bf0" stroke-width="10"/>' + (f'<circle cx="{x}" cy="{top + length}" r="14" fill="#a77bf0" {O4}/>' if not broken else
            f'<path d="M{x - 10} {top + 60} l-10 12 M{x + 10} {top + 60} l10 12" stroke="#ffd23f" stroke-width="5"/>'))
    return b + part("tilt", rope, f"{x / 6:.0f}% {top / 6:.0f}%")

def snowy(sky="#e6eefc"):
    flakes = part("drift", "".join(f'<circle cx="{fx}" cy="{fy}" r="6" fill="#fff" stroke="#b8c4d8" stroke-width="2"/>' for fx, fy in ((60, 90), (170, 160), (290, 60), (400, 140), (520, 80), (110, 260), (470, 250))))
    return f'<rect width="600" height="600" fill="{sky}"/>' + flakes + f'<path d="M-10 420 Q300 390 610 420 V610 H-10 Z" fill="#fff" {O}/>'

P = {}
# cover: the bear points at the tall wall and grins; the goat shakes its head
P["cover"] = svg("#cfeeff", meadow(pines=False) + wall(60, 420, 230, 440) + goat(110, 590, .7) + bear(400, 590, .85, "proud", POINT))

# p3 "I bet I can jump over the river," said the bear.  "I bet you can't," said the kangaroo.
P["p3"] = svg("#cfeeff", meadow() + river(400, 500) + bear(150, 600, .8, "proud", POINT) + roo(480, 600, .65, flip=True))

# p4 so the bear ran to the river and jumped: SPLASH — he did not jump over it (the kangaroo laughs)
P["p4"] = svg("#cfeeff", meadow() + river(380, 540) + f'<g transform="rotate(-20 260 470)">{bear(260, 560, .6, "surprised", ((-130, -230), (130, -230)))}</g>' + splash(260, 470)
    + soundword(150, 140, "SPLASH!", 50, "#bfe6ff", -8, "#2f9be1") + roo(500, 600, .55, "proud", flip=True))

# p5 "I bet I can jump over that tall wall," said the bear.  "I bet you can't," said the goat.
P["p5"] = svg("#d8f2ff", meadow(pines=False) + wall(120, 480, 200, 440) + bear(160, 600, .8, "proud", POINT) + goat(460, 600, .75, flip=True))

# p6 so the bear ran toward the wall and jumped: SPLAT — flat against the stones; the goat laughs
P["p6"] = svg("#d8f2ff", meadow(pines=False) + wall(60, 540, 140, 450) + bear(300, 470, .62, "surprised", ((-150, -260), (150, -260)))
    + soundword(450, 110, "SPLAT!", 50, "#fff36b", 8, "#ff6b5b") + goat(520, 600, .6, flip=True))

# p7 "I bet I can swing on the rope," said the bear.  "I bet you can't," said the fox.
P["p7"] = svg("#cfeeff", meadow() + branch_rope() + bear(250, 600, .8, "proud", ((-80, -100), (130, -290))) + fox(490, 600, .6, flip=True, sit=True))

# p8 so the bear grabbed the rope, ran and jumped: SNAP went the rope, down went the bear
P["p8"] = svg("#cfeeff", meadow() + branch_rope(broken=True) + f'<g transform="rotate(25 360 420)">{bear(360, 520, .55, "surprised", ((-130, -230), (130, -300)))}</g>'
    + f'<path d="M430 300 Q470 350 450 400" fill="none" stroke="#a77bf0" stroke-width="10"/>' + soundword(150, 150, "SNAP!", 50, "#fff36b", -8, "#ff6b5b") + fox(110, 600, .55, sit=True))

# p9 "I bet I can sleep all winter," said the bear.  "I bet you can't," said the hawk.  (snow begins)
P["p9"] = svg("#e6eefc", snowy() + cave(470, 450, .6) + bear(260, 600, .8, "proud", ((-80, -100), (140, -240)), hat=b_nightcap("#ef4b3c", "#fff")) + f'<rect x="40" y="380" width="120" height="40" rx="14" fill="#b8b0a6" {O4}/>' + hawk(100, 380, .7))

# p10 so the bear went into a cave, curled up into a big ball: ZZZZZZZZZZZ — and he did sleep all winter
inside = f'<rect width="600" height="600" fill="#e6eefc"/>' + snowy() + f'<path d="M20 600 Q20 200 300 180 Q580 200 580 600 Z" fill="#6e5a4a" {O}/><path d="M80 600 Q80 260 300 250 Q520 260 520 600 Z" fill="#4a3a30"/>'
ball = f'<ellipse cx="300" cy="520" rx="170" ry="90" fill="#c98a4b" {O}/><ellipse cx="300" cy="540" rx="110" ry="50" fill="#f0cf9e"/>'
head = f'<circle cx="420" cy="470" r="62" fill="#c98a4b" {O}/><circle cx="380" cy="420" r="20" fill="#c98a4b" {O4}/><path d="M400 470 q10 8 20 0 M430 470 q10 8 20 0" fill="none" stroke="{K}" stroke-width="5"/><ellipse cx="430" cy="500" rx="22" ry="14" fill="#f0cf9e" {O4}/><circle cx="430" cy="494" r="6" fill="{K}"/>'
P["p10"] = svg("#e6eefc", inside + ball + head + f'<g transform="translate(420 470) scale(.9)">{b_nightcap("#ef4b3c", "#fff")}</g>' + part("drift", text(260, 330, "Z Z Z Z Z", 50, "#ffd23f")))

save("i-bet-i-can", P)

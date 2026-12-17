"""Extreme Insects — new pictures for Picture books 10th part 1 (a photo book: every picture is a new drawing).
Every insect is drawn new from one side-view bug builder (head, thorax, abdomen, six legs, feelers, wings):
an ambush bug on a daisy, a robber fly, a peanut-head bug with eye-spot wings, a Goliath beetle next to a pen and
a banana (b3lib's banana), a walking stick next to a pencil (make5_eraser.py's pencil, borrowed unchanged), a
trash bug carrying bits on its back, a leaf-like katydid, a caterpillar puffing up snake eyes, an antlion pit with
an ant sliding in (b5lib's ant), an assassin bug with its long beak, a bombardier beetle's hot spray.
Moving parts: eyes blink, wings flap, feelers tilt, the spray puffs and sparkles twinkle, leaves drift.
The sun never moves."""
from b10lib import *

pencil = borrow10("make5_eraser.py", ["pencil"])["pencil"]

def bug(x, y, s=1, flip=False, body="#6a8a3a", head=None, legs=None, abdomen=(110, 44), thorax=(40, 30), wing="", feelers=80, eye="#2b2b2b", beak=0, front=0):
    """a side-view insect facing right, legs standing on y"""
    f = -1 if flip else 1
    head = head or body; legs = legs or body
    ax, ay = abdomen; tx, ty = thorax
    lg = "".join(f'<path d="M{lx} -40 L{lx + dx} -10 L{lx + dx + 10 * (1 if dx > 0 else -1)} 0" fill="none" stroke="{K}" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"/><path d="M{lx} -40 L{lx + dx} -10 L{lx + dx + 10 * (1 if dx > 0 else -1)} 0" fill="none" stroke="{legs}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>' for lx, dx in ((-30, -40), (10, 0), (40, 40)))
    fr = (f'<path d="M{tx + 10} -60 L{tx + 60} -110 L{tx + 90} -80" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/><path d="M{tx + 10} -60 L{tx + 60} -110 L{tx + 90} -80" fill="none" stroke="{legs}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>' if front else "")
    bk = f'<path d="M{tx + 50} -60 L{tx + 50 + beak} -30" stroke="{K}" stroke-width="8" stroke-linecap="round"/>' if beak else ""
    fe = part("tilt", f'<path d="M{tx + 40} -76 Q{tx + 70} {-76 - feelers * .6:.0f} {tx + 40 + feelers} {-76 - feelers}" fill="none" stroke="{K}" stroke-width="5"/>', f"{tx + 40}px -76px") if feelers else ""
    return (f'<g transform="translate({x} {y}) scale({f * s} {s})">{lg}<ellipse cx="{-ax * .6:.0f}" cy="-50" rx="{ax}" ry="{ay}" fill="{body}" {O}/>{wing}'
            f'<ellipse cx="10" cy="-56" rx="{tx}" ry="{ty}" fill="{body}" {O}/>{fr}{bk}{fe}<circle cx="{tx + 40}" cy="-60" r="26" fill="{head}" {O}/>'
            + part("blink", f'<circle cx="{tx + 50}" cy="-66" r="9" fill="{eye}"/><circle cx="{tx + 53}" cy="-69" r="3" fill="#ffffff"/>') + '</g>')

def wings(c="#dff3ff", rx=110, ry=36, dy=-90):
    return part("flap", f'<ellipse cx="-50" cy="{dy}" rx="{rx}" ry="{ry}" fill="{c}" fill-opacity=".85" {O4} transform="rotate(-12 -50 {dy})"/>', "100% 100%")

def daisy(x, y, s=1, stem=200):
    pet = "".join(f'<ellipse cx="{x + 70 * s * math.cos(a):.0f}" cy="{y + 70 * s * math.sin(a):.0f}" rx="{36 * s:.0f}" ry="{16 * s:.0f}" fill="#ffffff" {O4} transform="rotate({math.degrees(a):.0f} {x + 70 * s * math.cos(a):.0f} {y + 70 * s * math.sin(a):.0f})"/>' for a in [k * math.pi / 7 for k in range(14)])
    return f'<path d="M{x} {y} V{y + stem}" stroke="#3fae49" stroke-width="12"/>{pet}<circle cx="{x}" cy="{y}" r="{46 * s:.0f}" fill="#ffd23f" {O}/>'

def leafy(c="#cfeec0"):
    return f'<rect width="600" height="600" fill="{c}"/>' + part("drift", "".join(f'<path d="M{lx} {ly} q40 -50 80 0 q-40 50 -80 0 Z" fill="#7ccf6a" {O4}/>' for lx, ly in ((40, 80), (460, 60), (500, 200), (30, 260))))

def branch(y=470, x0=-10, x1=610, c="#8a5a34"):
    return f'<path d="M{x0} {y} L{x1} {y - 30}" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M{x0} {y} L{x1} {y - 30}" stroke="{c}" stroke-width="22" stroke-linecap="round"/>'

def eyespot(cx, cy, r):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffd23f" {O4}/><circle cx="{cx}" cy="{cy}" r="{r * .55:.0f}" fill="#2b2118"/><circle cx="{cx - r * .2:.0f}" cy="{cy - r * .2:.0f}" r="{r * .18:.0f}" fill="#ffffff"/>'

def snakepillar(x, y, s=1):
    segs = "".join(f'<circle cx="{-200 + k * 40}" cy="{-30 - k * 2}" r="{34 + k * 3}" fill="#8bd34a" {O4}/>' for k in range(6))
    return (f'<g transform="translate({x} {y}) scale({s})">{segs}<ellipse cx="80" cy="-70" rx="80" ry="72" fill="#8bd34a" {O}/>'
            + eyespot(56, -96, 22) + eyespot(118, -92, 20) + f'<path d="M140 -40 Q80 -20 30 -36" fill="none" stroke="#5aa02a" stroke-width="6"/></g>')

def pit(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="220" ry="80" fill="#c9a06a" {O}/><ellipse cx="0" cy="10" rx="150" ry="52" fill="#a87a48"/>'
            f'<ellipse cx="0" cy="20" rx="70" ry="24" fill="#7a5530"/><path d="M-20 10 Q-40 -10 -60 0 M20 10 Q40 -10 60 0" fill="none" stroke="#3a2414" stroke-width="10" stroke-linecap="round"/></g>')

def spray(x, y, s=1):
    return part("twinkle", f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<circle cx="{-k * 40}" cy="{k * 6}" r="{14 + k * 6}" fill="#fff6d8" fill-opacity=".9" {O4}/>' for k in range(1, 5))
                + f'<path d="M-200 -40 q10 -20 0 -40 M-170 -50 q10 -20 0 -40" fill="none" stroke="#ef4b3c" stroke-width="5"/></g>')

def trashpile():
    return "".join(f'<path transform="translate({px} {py}) rotate({r})" d="M-16 -10 L18 -14 L14 12 L-12 14 Z" fill="{c}" {O4}/>' for px, py, r, c in ((-150, -76, 10, "#c9a06a"), (-110, -88, -20, "#e8d4b0"), (-70, -80, 30, "#a8b48a"), (-130, -100, 0, "#d9b86a"), (-90, -106, 20, "#c9a06a")))

def katywing():
    return f'<path d="M-180 -60 Q-90 -170 40 -100 Q-60 -20 -180 -60 Z" fill="#7ccf6a" {O}/><path d="M-180 -60 Q-60 -90 40 -100" fill="none" stroke="#3fae49" stroke-width="5"/>'

P = {}
# cover: an ambush bug on a daisy
P["cover"] = svg("#cfeec0", leafy() + daisy(300, 380, 1.4) + bug(290, 320, .9, body="#c8d86a", head="#9aae4a", front=1, abdomen=(80, 40), feelers=50))

# p3 Introduction. Insects are always in danger. They have many enemies. They are food for each other.
P["p3"] = svg("#cfeec0", leafy() + f'<path d="M-10 500 Q300 420 610 480 V610 H-10 Z" fill="#7ccf6a" {O}/>'
    + bug(300, 470, 1.1, body="#4a3a2a", legs="#c98a3a", abdomen=(140, 28), wing=wings(), feelers=30) + bug(470, 470, .5, body="#3fbf7f", feelers=40))

# p4 Insects have many traits that help them stay alive: size, looks, and weapons.
P["p4"] = svg("#ffe8a0", f'<rect width="600" height="600" fill="#ffe8a0"/>' + "".join(f'<path d="M-10 {y} Q300 {y - 30} 610 {y}" fill="none" stroke="#e8c84a" stroke-width="8"/>' for y in range(60, 600, 70))
    + bug(260, 440, 1, body="#c9a06a", head="#e8c088", abdomen=(80, 30), feelers=40,
          wing=part("flap", f'<path d="M-40 -80 Q-120 -240 -240 -200 Q-260 -80 -40 -60 Z" fill="#e8dcc0" {O}/>' + eyespot(-180, -150, 34), "100% 100%")))

# p5 Extreme Size. This beetle can grow as long as a pen and weigh as much as a banana. A hard cover protects it.
P["p5"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/><rect y="380" width="600" height="230" fill="#c98a4b" {O}/>'
    + bug(330, 400, 1.3, body="#c9a24a", head="#5a3a24", legs="#3a2414", abdomen=(110, 56), thorax=(56, 40), feelers=40) + pencil(320, 470, 1.3, 90) + banana(330, 560, 1, 0))

# p6 This insect can grow longer than a new pencil ... they think it is just a big stick.
P["p6"] = svg("#cfeec0", leafy() + f'<rect y="500" width="600" height="110" fill="#c98a4b" {O}/>' + branch(400, 60, 560) + bug(340, 384, 1, body="#8a6a4a", abdomen=(170, 12), thorax=(40, 12), feelers=90) + pencil(300, 550, 1.3, 90))

# p7 Extreme Look-Alikes. Many insects look like other things. Their looks help them hide.
P["p7"] = svg("#d8ecc8", f'<rect width="600" height="600" fill="#d8ecc8"/><path d="M-10 520 Q300 420 610 500 V610 H-10 Z" fill="#a8cc8a" {O}/>'
    + bug(300, 500, 1.3, body="#e8dcc0", abdomen=(90, 30), feelers=40, wing=trashpile()))

# p8 Some insects look like parts of plants: leaves, flowers, stems, or even thorns.
P["p8"] = svg("#cfeec0", leafy() + branch(480) + bug(320, 460, 1.1, body="#7ccf6a", abdomen=(60, 26), feelers=160, wing=katywing()))

# p9 Insects with large fake eyes scare hungry animals away. This caterpillar can look like a snake.
P["p9"] = svg("#cfeec0", leafy() + branch(500) + snakepillar(330, 470, 1.4))

# p10 Extreme Weapons. Some insects use weapons to get food; others to keep from becoming food.
P["p10"] = svg("#cfeec0", leafy() + daisy(260, 400, 1.2) + bug(250, 350, .8, body="#c8d86a", head="#9aae4a", front=1, abdomen=(80, 40), feelers=50)
    + bug(470, 200, .5, body="#3a3a3a", wing=wings(), feelers=30, flip=True))

# p11 This insect digs a pit in the sand. It traps ants in the pit and grabs one in its jaws. Yummy!
P["p11"] = svg("#f2d9a0", f'<rect width="600" height="600" fill="#f2d9a0"/>' + pit(300, 400, 1.2) + ant(250, 360, 1.2) + ant(480, 230, 1))

# p12 This bug jumps on other insects. It stabs them with its sharp beak ... Slurp!
P["p12"] = svg("#cfeec0", leafy() + branch(480) + bug(260, 450, 1, body="#7a3a8a", legs="#ef8a3a", abdomen=(110, 24), feelers=120, beak=60) + bug(480, 440, .45, body="#3fbf7f", feelers=40))

# p13 Watch out! This beetle sprays out boiling hot poison when touched. It stops animals from eating it.
P["p13"] = svg("#3a3a3a", f'<rect width="600" height="600" fill="#2b2b33"/><rect y="460" width="600" height="150" fill="#5a4a3a" {O}/>'
    + bug(380, 470, 1.3, body="#ef8a1f", head="#2b2118", legs="#ef8a1f", abdomen=(80, 40), feelers=70) + spray(220, 410, 1.1))

# p14 Conclusion. Insects have many ways to protect themselves: size, color, and weapons.
P["p14"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/>' + daisy(110, 300, .8, 300)
    + bug(250, 560, .7, body="#c9a24a", head="#5a3a24", abdomen=(110, 56), thorax=(56, 40), feelers=40) + bug(470, 560, .6, body="#ef8a1f", head="#2b2118", abdomen=(80, 40))
    + branch(330, 260, 610) + snakepillar(440, 310, .7) + bug(110, 260, .45, body="#c8d86a", front=1, feelers=40))

save("extreme-insects", P)

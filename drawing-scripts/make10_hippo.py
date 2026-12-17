"""Hippo's Toothache — new pictures for Picture books 10th part 1 (our own drawings, not the book's).
Harry and Harriet are standing hippos made from b6lib's biped with a new hippo muzzle laid over the head
(hippo_face), Harry in striped pyjamas and Harriet in a spotted dress. Ziggy is a standing lion (biped with a mane
behind the head). Milly is the library gorilla, Polly a blue-and-yellow library birdie, plus the library monkey and
mouse. Borrowed, unchanged: giraffe (and its eye) from make5_tongues.py, the lying-down lion from make10_zoo.py.
New: Ella the elephant (pulling, running), a vine with leaves, a hippo house wall with a curtained window, the
bedroom with an alarm clock, a cliff, a big rock, a flying tooth.
Moving parts: eyes blink, mouths talk, wings flap, noise lines and sweat drops twinkle, the tooth bobs.
The sun never moves."""
from b10lib import *

giraffe = borrow10("make5_tongues.py", ["giraffe", "eye"])["giraffe"]
liedown = borrow10("make10_zoo.py", ["lion"])["lion"]

HARRY = ("#d9b382", "#f2dcb8", "#a8805a")
HARRIET = ("#a9a9b8", "#d9d9e3", "#7a7a8a")
LION = ("#e8b062", "#fff1d6", "#c98a3a")
SKY = "#bfe9ff"
VINE = "#4f9a3a"


def hippo_face(mouth="smile", soft="#f2dcb8", ache=False):
    """a hippo muzzle for biped(hat=...): head coordinates (head centre 0,0, radius 68).
    mouth: smile | ache | open | talk | gap (a big grin with one tooth missing)"""
    g = [f'<ellipse cx="0" cy="42" rx="74" ry="38" fill="{soft}" {O}/>',
         f'<ellipse cx="-22" cy="24" rx="8" ry="6" fill="{K}"/><ellipse cx="22" cy="24" rx="8" ry="6" fill="{K}"/>']
    if mouth == "smile":
        g.append(f'<path d="M-38 54 Q0 76 38 54" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/>')
    elif mouth == "ache":
        g.append(f'<path d="M-34 62 Q-17 52 0 62 Q17 72 34 62" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/>')
    elif mouth == "open":
        g.append(f'<ellipse cx="0" cy="56" rx="42" ry="22" fill="#8a1e2a" {O4}/><ellipse cx="0" cy="66" rx="22" ry="9" fill="#ff8fa3"/>'
                 f'<rect x="-26" y="36" width="12" height="13" rx="3" fill="#fff" {O4}/><rect x="14" y="36" width="12" height="13" rx="3" fill="#fff" {O4}/>')
    elif mouth == "talk":
        g.append(part("talk", f'<ellipse cx="0" cy="58" rx="18" ry="11" fill="#8a1e2a" {O4}/>', "50% 0%"))
    elif mouth == "gap":
        g.append(f'<path d="M-40 50 Q0 92 40 50 Z" fill="#8a1e2a" {O4}/><rect x="-26" y="50" width="12" height="11" rx="3" fill="#fff" {O4}/>')
    if ache:
        g.append(part("twinkle", f'<path d="M84 -40 q-10 16 0 22 q10 -6 0 -22 Z M-90 -30 q-10 16 0 22 q10 -6 0 -22 Z" fill="#6ec3ff" stroke="#2f7de1" stroke-width="3"/>'))
    return "".join(g)


def pyjamas():
    """Harry's striped pyjama top for biped(over=...) (body coordinates)"""
    stripes = "".join(f'<rect x="{sx}" y="-220" width="14" height="160" fill="#7c9ad9"/>' for sx in (-58, -30, -2, 26, 54))
    return (f'<rect x="-70" y="-224" width="140" height="168" rx="30" fill="#f4f6ff" {O}/>' + stripes
            + f'<path d="M-30 -226 L0 -196 L30 -226" fill="#f4f6ff" {O4}/><circle cx="0" cy="-160" r="6" fill="#4a5aa0"/><circle cx="0" cy="-120" r="6" fill="#4a5aa0"/>')


def dress():
    """Harriet's spotted pink dress for biped(over=...)"""
    dots = "".join(f'<circle cx="{dx}" cy="{dy}" r="7" fill="#fff"/>' for dx, dy in ((-40, -180), (10, -196), (40, -150), (-20, -130), (-50, -90), (20, -90), (50, -60), (-10, -50)))
    return (f'<path d="M-50 -226 H50 L84 -30 Q0 -6 -84 -30 Z" fill="#ff8fb8" {O}/>' + dots
            + f'<path d="M-50 -226 Q0 -196 50 -226" fill="none" stroke="#ffffff" stroke-width="8"/>')


def mane():
    """Ziggy's mane, drawn behind his head (biped over=...)"""
    bumps = "".join(f'<circle cx="{96 * math.cos(a):.0f}" cy="{-270 + 96 * math.sin(a):.0f}" r="30" fill="#a0522d" {O4}/>' for a in [k * math.pi / 6 for k in range(12)])
    return bumps + f'<circle cx="0" cy="-270" r="96" fill="#a0522d"/>'


def harry(x, y, s=1, mouth="smile", hands=((-80, -100), (80, -100)), expr="happy", ache=False, flip=False, tilt=0):
    return biped(x, y, s, "bear", hands, expr, hat=hippo_face(mouth, HARRY[1], ache), over=pyjamas(), flip=flip, tilt=tilt, colors=HARRY)


def harriet(x, y, s=1, mouth="talk", hands=((-80, -100), (80, -100)), expr="happy", flip=False):
    return biped(x, y, s, "bear", hands, expr, hat=hippo_face(mouth, HARRIET[1]), over=dress(), flip=flip, colors=HARRIET)


def ziggy(x, y, s=1, hands=((-80, -100), (80, -100)), expr="happy", flip=False, held=""):
    return biped(x, y, s, "bear", hands, expr, over=mane(), flip=flip, colors=LION, held=held)


def polly(x, y, s=1, fly=False, flip=False):
    return birdie(x, y, s, "#2f9be1", "#ffd23f", flip=flip, fly=fly, beak="#3d3d3d", legs=not fly)


def mouth_at(x, y, s=1, flip=False):
    """where Harry's open-mouth tooth is in page coordinates (for tying the vine)"""
    f = -1 if flip else 1
    return x + 18 * s * f, y - 240 * s


def ella(x, y, s=1, pose="pull", flip=False):
    """Ella the elephant, side view facing right, feet at y. pose: pull (trunk stretched forward, leaning back) | run"""
    f = -1 if flip else 1
    c, d = "#a9b3c6", "#7f8aa3"
    if pose == "run":
        legs = (f'<rect x="-140" y="-120" width="46" height="120" rx="16" fill="{c}" {O} transform="rotate(30 -117 -110)"/>'
                f'<rect x="-70" y="-120" width="46" height="120" rx="16" fill="{c}" {O} transform="rotate(-20 -47 -110)"/>'
                f'<rect x="40" y="-120" width="46" height="120" rx="16" fill="{c}" {O} transform="rotate(30 63 -110)"/>'
                f'<rect x="100" y="-120" width="46" height="120" rx="16" fill="{c}" {O} transform="rotate(-24 123 -110)"/>')
        trunk = f'M200 -230 Q290 -260 300 -330 Q306 -360 284 -360'
    else:
        legs = "".join(f'<rect x="{lx}" y="-120" width="46" height="120" rx="16" fill="{c}" {O}/>' for lx in (-140, -76, 40, 100))
        trunk = f'M210 -200 Q260 -170 320 -170'
    tail = part("wag", f'<path d="M-170 -200 Q-200 -170 -196 -130" fill="none" stroke="{K}" stroke-width="8"/>', "0% 0%")
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">' + tail + legs
            + f'<ellipse cx="0" cy="-200" rx="175" ry="110" fill="{c}" {O}/>'
            + f'<path d="{trunk}" fill="none" stroke="{K}" stroke-width="44" stroke-linecap="round"/><path d="{trunk}" fill="none" stroke="{c}" stroke-width="32" stroke-linecap="round"/>'
            + f'<circle cx="170" cy="-240" r="72" fill="{c}" {O}/>'
            + f'<path d="M110 -290 Q40 -280 50 -200 Q60 -140 120 -170 Q140 -230 110 -290 Z" fill="{d}" {O}/>'
            + part("blink", f'<circle cx="196" cy="-262" r="8" fill="{K}"/>')
            + f'<path d="M216 -218 Q236 -206 250 -220" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/></g>')


def ella_trunk(x, y, s=1, flip=False):
    """the tip of Ella's trunk in the pull pose, in page coordinates"""
    f = -1 if flip else 1
    return x + 320 * s * f, y - 170 * s


def vine(x1, y1, x2, y2, sag=30):
    """a thick green vine from (x1, y1) to (x2, y2) with a few leaves along it"""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2 + sag
    d = f'M{x1:.0f} {y1:.0f} Q{mx:.0f} {my:.0f} {x2:.0f} {y2:.0f}'
    leaves = ""
    for t in (.3, .55, .8):
        lx = (1 - t) ** 2 * x1 + 2 * (1 - t) * t * mx + t * t * x2
        ly = (1 - t) ** 2 * y1 + 2 * (1 - t) * t * my + t * t * y2
        leaves += f'<ellipse cx="{lx:.0f}" cy="{ly - 12:.0f}" rx="14" ry="8" fill="#6cc04a" {O4} transform="rotate(-30 {lx:.0f} {ly - 12:.0f})"/>'
    return (f'<path d="{d}" fill="none" stroke="{K}" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{VINE}" stroke-width="8" stroke-linecap="round"/>' + leaves)


def jungle(y=460):
    """sky, palms, bushes and a grass floor from y down"""
    return (f'<rect width="600" height="600" fill="{SKY}"/>' + cloud(470, 80, .8)
            + palmtree(60, y + 10, .9) + palmtree(560, y + 20, .8)
            + f'<rect y="{y}" width="600" height="{600 - y}" fill="#7cc95a" {O}/>' + bush(300, y + 6, .9, "#4fa53a"))


def housewall(wx, wy, ww, wh, bottom=600):
    """the hippos' house seen from outside: a wall (from the top of the page down to bottom) with a window hole
    (wx, wy, ww, wh) - drawn with evenodd so whoever stands behind it shows through - and pink curtains"""
    wall = (f'<path fill-rule="evenodd" d="M0 0 H600 V{bottom} H0 Z M{wx} {wy} H{wx + ww} V{wy + wh} H{wx} Z" fill="#f2dfb0" {O}/>'
            + "".join(f'<rect x="{bx}" y="{by}" width="44" height="18" rx="4" fill="#e3b77a" {O4}/>' for bx, by in ((40, 60), (90, 120), (500, 90), (520, 300), (60, 330))))
    dots = lambda cx: "".join(f'<circle cx="{cx + dx}" cy="{wy + dy}" r="6" fill="#fff"/>' for dx, dy in ((-10, 30), (10, 80), (-6, 130), (12, 180)) if dy < wh)
    curt = (f'<path d="M{wx - 10} {wy - 10} H{wx + 40} Q{wx + 20} {wy + wh / 2} {wx + 30} {wy + wh} H{wx - 10} Z" fill="#ff8fb8" {O4}/>' + dots(wx + 14)
            + f'<path d="M{wx + ww + 10} {wy - 10} H{wx + ww - 40} Q{wx + ww - 20} {wy + wh / 2} {wx + ww - 30} {wy + wh} H{wx + ww + 10} Z" fill="#ff8fb8" {O4}/>' + dots(wx + ww - 14))
    sill = f'<rect x="{wx - 20}" y="{wy + wh}" width="{ww + 40}" height="22" rx="6" fill="#ffe08a" {O}/>'
    return wall + curt + sill


def inside(wx, wy, ww, wh):
    """what shows through the window: the room's back wall"""
    return f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="#fff6d8"/>'


def alarmclock(x, y, s=1, ringing=False):
    ring = part("twinkle", f'<path d="M-50 -60 l-16 -10 M50 -60 l16 -10 M-56 -30 h-18 M56 -30 h18" stroke="{K}" stroke-width="5" stroke-linecap="round"/>') if ringing else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-26 0 l-8 10 M26 0 l8 10" stroke="{K}" stroke-width="6"/>'
            f'<circle cx="-24" cy="-62" r="14" fill="#ffd23f" {O4}/><circle cx="24" cy="-62" r="14" fill="#ffd23f" {O4}/>'
            f'<circle cx="0" cy="-34" r="38" fill="#ef4b3c" {O}/><circle cx="0" cy="-34" r="28" fill="#fff" {O4}/>'
            f'<path d="M0 -34 V-52 M0 -34 H14" stroke="{K}" stroke-width="5" stroke-linecap="round"/></g>' + ring)


def bedroom(sunny=True):
    """Harry's bedroom: wall, floor, a window with the morning sun (the sun stays still), a bed and a little table"""
    return (f'<rect width="600" height="600" fill="#fff0c8"/><rect y="450" width="600" height="160" fill="#d9b382" {O}/>'
            + f'<rect x="330" y="70" width="210" height="190" fill="{SKY}" {O}/>' + sun(470, 180, 40)
            + f'<path d="M435 60 V270 M325 165 H545" stroke="{K}" stroke-width="6"/>'
            + f'<path d="M320 60 H380 Q350 160 370 270 H320 Z M550 60 H490 Q520 160 500 270 H550 Z" fill="#ff8fb8" {O4}/>'
            + bed(152, 470, .6) + f'<rect x="420" y="380" width="120" height="20" rx="6" fill="#ffb627" {O}/><rect x="440" y="400" width="80" height="70" rx="8" fill="#ef4b3c" {O}/>')


def cliffscene(edge=380, top=420):
    """grass on top of a cliff from the left up to x=edge, then the drop; sky behind"""
    return (f'<rect width="600" height="600" fill="{SKY}"/>' + cloud(500, 90, .8)
            + f'<path d="M0 {top} H{edge} L{edge + 30} 600 H0 Z" fill="#c9a26a" {O}/>'
            + f'<path d="M0 {top} H{edge + 6} V{top + 22} H0 Z" fill="#7cc95a" {O}/>'
            + f'<path d="M{edge - 60} {top + 70} l20 30 M{edge - 120} {top + 120} l26 20 M{edge - 30} {top + 140} l10 30" stroke="#8a6a3a" stroke-width="6" stroke-linecap="round"/>')


def bigrock(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-70 0 Q-90 -60 -40 -90 Q20 -110 60 -70 Q90 -30 70 0 Z" fill="#9a8f84" {O}/>'
            f'<path d="M-30 -60 Q0 -76 30 -60" fill="none" stroke="#7a7066" stroke-width="6"/></g>')


def tooth(x, y, s=1):
    return part("bob", f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 -16 Q0 -24 14 -16 Q18 0 12 14 L6 6 L0 16 L-6 6 L-12 14 Q-18 0 -14 -16 Z" fill="#fff" {O4}/></g>')


def trunk(x, y=470, top=150):
    """a tree trunk to lean on, with leaves at the top"""
    return (f'<rect x="{x - 26}" y="{top}" width="52" height="{y - top + 10}" fill="#8a5a34" {O}/>'
            + f'<ellipse cx="{x}" cy="{top}" rx="90" ry="60" fill="#4fa53a" {O}/>')


def noise(x, y, s=1, ang=0):
    return part("twinkle", lines(x, y, 3, ang, 40 * s))


P = {}

# cover: Harry Hippo holds his sore cheek
P["cover"] = svg(SKY, jungle(470) + harry(300, 570, 1.1, "ache", ((-80, -250), (80, -100)), "upset", ache=True))

# p3 Harry Hippo awoke early one morning.
P["p3"] = svg("#fff0c8", bedroom() + alarmclock(480, 380, .8) + harry(300, 570, 1, "smile", ((-120, -330), (120, -330)), "sleepy"))

# p4 "OWWWW!" he moaned. "I have a horrible, terrible toothache."
P["p4"] = svg("#fff0c8", bedroom() + alarmclock(480, 380, .8, ringing=True)
    + harry(270, 600, 1.25, "open", ((-140, -330), (140, -330)), "surprised", ache=True) + noise(470, 250, 1, 20) + noise(60, 250, 1, 160))

# p5 Harry moaned and groaned so loudly he woke up everyone.
P["p5"] = svg(SKY, jungle(450) + giraffe(80, 560, .75, tongue_out=False) + liedown(330, 570, .7, mane=True)
    + gorilla(545, 590, .45, arms="up") + monkey(250, 580, .45, arms="up") + polly(450, 110, .6, fly=True)
    + noise(40, 120, .8, 200) + noise(570, 300, .8, -20))

# p6 "What is wrong?" they asked. "Why is Harry moaning and groaning so loudly?"
P["p6"] = svg(SKY, jungle(470) + giraffe(380, 620, .8, tongue_out=False) + gorilla(480, 610, .55, arms="wide")
    + ziggy(330, 610, .75, ((-90, -100), (-140, -230)), "surprised") + polly(530, 200, .5)
    + harry(130, 600, .95, "ache", ((-80, -250), (80, -100)), "upset", ache=True))

# p7 "Harry has a toothache," said his wife, Harriet.
WX, WY, WW, WH = 200, 90, 220, 230
P["p7"] = svg("#f2dfb0", inside(WX, WY, WW, WH) + harriet(310, 520, .95, "talk", ((-120, -200), (110, -150)))
    + housewall(WX, WY, WW, WH) + f'<rect y="500" width="600" height="110" fill="#7cc95a" {O}/>'
    + gorilla(110, 590, .5) + ziggy(500, 590, .65, expr="look", flip=True) + polly(470, 80, .5, fly=True))

# p8 "What shall we do?" asked Polly the parrot.
P["p8"] = svg("#f2dfb0", inside(120, 110, 300, 280) + harriet(250, 600, 1.15, "smile", expr="look")
    + housewall(120, 110, 300, 280) + polly(440, 410, 1, flip=True))

# p9 "We will have to pull out the tooth," said Harriet. "But who will pull it out?" asked Polly.
P["p9"] = svg("#f2dfb0", inside(WX, WY, WW, WH) + harriet(310, 520, .95, "talk", ((-120, -200), (110, -150)))
    + housewall(WX, WY, WW, WH) + f'<rect y="500" width="600" height="110" fill="#7cc95a" {O}/>'
    + gorilla(110, 590, .5, arms="wide") + ziggy(500, 590, .65, expr="look", flip=True) + polly(470, 340, .55, flip=True))

# p10 "I will," said Milly the gorilla. "But how will you pull it out?" asked Ziggy the lion.
P["p10"] = svg(SKY, jungle(470) + gorilla(190, 590, .8, arms="up") + ziggy(430, 590, 1, ((-150, -230), (80, -100)), "surprised", flip=True))

# p11 Milly found a vine, tied it to Harry's tooth and pulled and pulled, but the tooth did not come out.
hx, hy = mouth_at(140, 560, .9)
P["p11"] = svg(SKY, jungle(470) + trunk(80, 470, 120) + harry(140, 560, .9, "open", ((-120, -140), (90, -170)), "upset", ache=True)
    + vine(hx, hy, 430, 360, 20) + f'<g transform="rotate(12 470 590)">{gorilla(470, 590, .6, arms="wide")}</g>' + noise(560, 330, .7, 0))

# p12 "Let me help," said Ziggy. So Ziggy and Milly pulled, but the tooth did not come out. "What will we do now?" asked Polly.
P["p12"] = svg(SKY, jungle(470) + vine(0, 330, 560, 380, 10)
    + f'<g transform="rotate(10 230 590)">{gorilla(230, 590, .6, arms="wide")}</g>'
    + f'<g transform="rotate(10 450 600)">{ziggy(450, 600, .75, ((-150, -220), (-100, -230)), "upset", flip=True)}</g>' + polly(300, 110, .55, fly=True))

# p13 "I have an idea," said Milly. They took Harry to a cliff and tied the vine to a big rock.
hx, hy = mouth_at(150, 560, .85)
P["p13"] = svg(SKY, cliffscene(440, 430) + harry(150, 560, .85, "open", ((-120, -140), (90, -170)), "upset", ache=True)
    + vine(hx, hy, 380, 400, 40) + bigrock(400, 440, .9) + gorilla(300, 560, .45, arms="up") + polly(360, 120, .5, fly=True))

# p14 They pushed the rock over the cliff. But Harry's tooth did not come out.
hx, hy = mouth_at(170, 560, .85)
P["p14"] = svg(SKY, cliffscene(400, 430) + harry(170, 560, .85, "open", ((-120, -140), (90, -170)), "surprised", ache=True)
    + vine(hx, hy, 480, 470, -20) + bigrock(490, 540, .8, 40) + lines(540, 420, 3, -90, 30)
    + ziggy(330, 600, .55, ((-100, -330), (100, -330)), "surprised") + noise(60, 200, .7, 160))

# p15 "Now what?" asked Ziggy. "I have a better idea," said Polly, and she flew off. Harry moaned and groaned even louder.
P["p15"] = svg(SKY, jungle(470) + harry(240, 600, 1.25, "open", ((-140, -330), (140, -330)), "upset", ache=True)
    + polly(500, 140, .6, fly=True) + lines(420, 170, 3, 180, 40) + noise(500, 360, 1, 0) + noise(60, 300, 1, 180))

# p16 Polly came back with Ella the elephant ... They tied the vine to Ella. She pulled and pulled, but still the tooth did not come out.
hx, hy = mouth_at(120, 560, .8)
ex, ey = ella_trunk(470, 560, .65, flip=True)
P["p16"] = svg(SKY, jungle(470) + trunk(60, 470, 120) + harry(120, 560, .8, "open", ((-120, -140), (90, -170)), "upset", ache=True)
    + vine(hx, hy, ex, ey, 20) + ella(470, 560, .65, "pull", flip=True) + polly(370, 357, .4))

# p17 Then out of the jungle crept a mouse. Ella saw the mouse and took off running very fast.
P["p17"] = svg(SKY, jungle(470) + ella(320, 480, .75, "run") + lines(110, 260, 3, 180, 50) + vine(70, 330, 190, 300, 20)
    + mouse(140, 560, .8) + noise(600, 230, .7, 0))

# p18 Out came Harry's tooth. Harry stopped moaning and groaning. The jungle was quiet. Everyone was happy, especially Harry.
P["p18"] = svg(SKY, jungle(470) + sun(520, 90, 44) + harry(230, 590, 1.05, "gap", ((-130, -360), (130, -360)), "happy")
    + vine(330, 300, 600, 150, 30) + tooth(470, 180, 1.4) + polly(500, 400, .5, flip=True))

save("hippos-toothache", P)

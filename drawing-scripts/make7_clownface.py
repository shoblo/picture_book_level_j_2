"""A Clown Face — new pictures for Picture books 7th.
Rosa (our own character: brown skin, black hair under a yellow headband, an orange T-shirt) turns into a
clown one step at a time in front of a light-bulb mirror: white face paint, a red smile, blue eyelids,
fuzzy purple eyebrows, pink cheeks, a red honking nose and a curly teal-and-blue wig.  Then she dresses
in a purple polka-dot jacket, green-and-white striped pants and big red shoes and goes out to the kids.
Moving parts: eyes blink, brushes and the sponge bob, the mirror bulbs twinkle, kids laugh (talk)."""
from b7lib import *

SKIN, HAIR = "#b9784a", "#1f1a17"
SHIRT = "#ff8a1f"

def dressing_room(wall="#ffe7c4", mirror=True):
    """warm wall, a dressing table at the bottom and a big mirror ringed with bulbs"""
    g = f'<rect width="600" height="600" fill="{wall}"/>' + "".join(f'<rect x="{x}" y="0" width="30" height="600" fill="#ffd9a8" opacity=".6"/>' for x in range(20, 600, 90))
    if mirror:
        g += f'<rect x="60" y="40" width="480" height="440" rx="30" fill="#e9c27a" {O}/><rect x="90" y="70" width="420" height="380" rx="16" fill="#cfeaf5" {O4}/>'
        g += part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="#fff6b0" {O4}/>' for x, y in
                  [(x, 54) for x in range(100, 520, 60)] + [(74, y) for y in range(110, 460, 70)] + [(526, y) for y in range(110, 460, 70)]))
    return g

def tabletop(y=520, c="#c98a4b"):
    return f'<rect x="-10" y="{y}" width="620" height="100" fill="{c}" {O}/><path d="M-10 {y + 16} H610" stroke="#a8692f" stroke-width="6"/>'

def paintpot(x, y, c, s=1, label=""):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="40" ry="14" fill="#9aa8b8" {O4}/><rect x="-40" y="-40" width="80" height="40" fill="#d7dde3" {O4}/>'
            f'<ellipse cx="0" cy="-40" rx="40" ry="14" fill="{c}" {O4}/></g>')

def brush(x, y, rot=0, tip="#ef3b2c", s=1):
    """a make-up brush, tip at x,y, handle down-right before rotating"""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-8" y="30" width="16" height="120" rx="8" fill="#7c4dff" {O4}/>'
            f'<rect x="-10" y="20" width="20" height="18" fill="#d7dde3" {O4}/><path d="M-10 22 Q-12 -4 0 -12 Q12 -4 10 22 Z" fill="{tip}" {O4}/></g>')

def hand(x, y, rot=0, s=1, sleeve=SHIRT, skin=SKIN, held=""):
    """a hand coming up from below (wrist at the bottom), fingers at x,y; held drawn under the fingers"""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{held}<path d="M-26 120 L-30 220 H30 L26 120 Z" fill="{sleeve}" {O}/>'
            f'<path d="M-30 20 Q-34 -26 -14 -34 Q0 -40 14 -34 Q34 -26 30 20 L26 120 H-26 Z" fill="{skin}" {O}/>'
            f'<path d="M-30 4 Q-50 -10 -46 -30 Q-40 -40 -28 -26" fill="{skin}" {O4}/><path d="M-12 -34 V-10 M4 -36 V-10 M18 -32 V-10" stroke="{K}" stroke-width="3" opacity=".5"/></g>')

def face(stage, cx=300, cy=280, s=1, mouth="smile", eyes="open", half=False, shoulders=True):
    """Rosa's head, close up (head centre cx,cy, about 200 wide at s=1).
    stage: 0 plain, 1 white paint, 2 + red smile, 3 + blue eyelids, 4 + fuzzy eyebrows, 5 + pink cheeks,
    6 + red nose, 7 + curly wig.  half=True paints only part of the white (being put on)."""
    g = []
    if shoulders:   # shoulders and neck (the whole clown has its jacket instead)
        g.append(f'<path d="M-230 330 Q-220 190 -60 170 H60 Q220 190 230 330 Z" fill="{SHIRT}" {O}/><path d="M-60 172 Q0 230 60 172" fill="none" stroke="{K}" stroke-width="6"/>')
        g.append(f'<rect x="-44" y="100" width="88" height="90" fill="{SKIN}" {O}/>')
    if stage < 7:   # hair pulled back, with a puff behind
        g.append(f'<circle cx="0" cy="-150" r="70" fill="{HAIR}" {O}/><ellipse cx="0" cy="-40" rx="148" ry="160" fill="{HAIR}" {O}/>')
    # ears and face
    g.append(f'<ellipse cx="-128" cy="10" rx="24" ry="34" fill="{SKIN}" {O}/><ellipse cx="128" cy="10" rx="24" ry="34" fill="{SKIN}" {O}/>')
    g.append(f'<ellipse cx="0" cy="0" rx="128" ry="150" fill="{SKIN}" {O}/>')
    if stage >= 1:
        if half:
            g.append(f'<path d="M-118 -50 Q-128 60 -60 120 Q-10 140 10 100 Q-20 60 30 20 Q-10 -20 20 -70 Q-40 -110 -100 -90 Z" fill="#ffffff" stroke="#e9e9e9" stroke-width="3"/>')
        else:
            g.append(f'<ellipse cx="0" cy="2" rx="118" ry="140" fill="#ffffff"/>')
    if stage < 7:   # hairline and the yellow headband
        g.append(f'<path d="M-128 -40 Q-120 -150 0 -152 Q120 -150 128 -40 Q90 -110 0 -112 Q-90 -110 -128 -40 Z" fill="{HAIR}" {O4}/>'
                 f'<path d="M-132 -60 Q0 -150 132 -60" fill="none" stroke="{K}" stroke-width="30"/><path d="M-132 -60 Q0 -150 132 -60" fill="none" stroke="#ffd23f" stroke-width="20"/>')
    if stage >= 3:   # blue eyelids
        g.append(f'<path d="M-82 -18 Q-44 -64 -10 -18 Z M10 -18 Q44 -64 82 -18 Z" fill="#4fa3ff" stroke="{K}" stroke-width="4"/>')
    # eyes
    if eyes == "closed":
        g.append(f'<path d="M-66 -12 Q-44 4 -22 -12 M22 -12 Q44 4 66 -12" fill="none" stroke="{K}" stroke-width="6"/>')
    else:
        dx = {"open": 0, "left": -8, "right": 8, "up": 0}[eyes]
        dy = -6 if eyes == "up" else 0
        g.append(part("blink", "".join(f'<ellipse cx="{x}" cy="-12" rx="16" ry="19" fill="#fff" stroke="{K}" stroke-width="5"/><circle cx="{x + dx}" cy="{-10 + dy}" r="9" fill="{K}"/><circle cx="{x + dx + 3}" cy="{-14 + dy}" r="3" fill="#fff"/>' for x in (-44, 44)), "50% 40%"))
    if stage >= 4:   # big fuzzy purple eyebrows
        g.append("".join(f'<path d="M{sx * 18} -54 ' + " ".join(f'L{sx * (18 + k * 10)} {-54 - (14 if k % 2 else 0) - (k * 6 if k < 4 else (8 - k) * 6)}' for k in range(1, 9)) + f' L{sx * 100} -60 Q{sx * 60} -70 {sx * 18} -54 Z" fill="#9b4dff" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>' for sx in (-1, 1)))
    else:
        g.append(f'<path d="M-70 -46 Q-44 -58 -20 -48 M20 -48 Q44 -58 70 -46" fill="none" stroke="{HAIR}" stroke-width="8"/>')
    if stage >= 5:
        g.append(f'<circle cx="-78" cy="50" r="26" fill="#ff7fb0" stroke="{K}" stroke-width="4"/><circle cx="78" cy="50" r="26" fill="#ff7fb0" stroke="{K}" stroke-width="4"/>')
    # mouth
    if stage >= 2:
        g.append(f'<path d="M-92 52 Q-96 40 -84 42 Q0 96 84 42 Q96 40 92 52 Q60 138 0 136 Q-60 138 -92 52 Z" fill="#ef2b3c" stroke="{K}" stroke-width="5"/>'
                 f'<path d="M-62 66 Q0 104 62 66 Q40 108 0 108 Q-40 108 -62 66 Z" fill="#fff"/>')
    elif mouth == "o":
        g.append(f'<ellipse cx="0" cy="80" rx="18" ry="22" fill="#8a2a3a" stroke="{K}" stroke-width="5"/>')
    else:
        g.append(f'<path d="M-40 70 Q0 104 40 70" fill="#8a2a3a" stroke="{K}" stroke-width="5"/>')
    # nose
    if stage >= 6:
        g.append(part("bob", f'<circle cx="0" cy="26" r="34" fill="#ef2b3c" stroke="{K}" stroke-width="6"/><circle cx="-10" cy="14" r="9" fill="#fff" opacity=".8"/>', "50% 50%"))
    else:
        g.append(f'<path d="M-6 10 Q-16 40 0 44 Q12 44 12 38" fill="none" stroke="{K}" stroke-width="5"/>')
    if stage >= 7:   # curly wig: teal and blue curls all round the head
        curls = [(x, y) for x, y in wig_points(0, -20, 150, 160, 22) if y < 70]
        g.append("".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="40" fill="{("#2ec4b6", "#3a86ff")[k % 2]}" stroke="{K}" stroke-width="5"/>' for k, (x, y) in enumerate(curls)))
        g.append(f'<path d="M-118 -40 Q-90 -130 0 -132 Q90 -130 118 -40" fill="none" stroke="{K}" stroke-width="3"/>')
    return f'<g transform="translate({cx} {cy}) scale({s})">' + "".join(g) + '</g>'

def wig_points(cx, cy, rx, ry, n):
    """n points round an ellipse, starting at the top"""
    return [(cx + rx * math.cos(2 * math.pi * k / n - math.pi / 2), cy + ry * math.sin(2 * math.pi * k / n - math.pi / 2)) for k in range(n)]

def clown(x, y, s=1, wave=False, step=False):
    """the whole dressed clown, feet at x,y, about 560 tall at s=1"""
    g = []
    lift = -30 if step else 0
    # big red shoes
    g.append(f'<ellipse cx="-70" cy="-20" rx="90" ry="34" fill="#ef2b3c" {O}/><ellipse cx="80" cy="{-20 + lift}" rx="90" ry="34" fill="#ef2b3c" {O}/>'
             f'<ellipse cx="-110" cy="-30" rx="24" ry="10" fill="#fff" opacity=".7"/><ellipse cx="120" cy="{-30 + lift}" rx="24" ry="10" fill="#fff" opacity=".7"/>')
    # striped baggy pants
    stripes = "".join(f'<rect x="{-120 + k * 30}" y="-230" width="15" height="210" fill="#fff"/>' for k in range(8))
    g.append(f'<clipPath id="clownpants{int(x)}{int(y)}"><path d="M-110 -230 H110 L120 -40 Q100 -20 70 -40 L10 -150 L-50 -40 Q-90 -20 -120 -40 Z"/></clipPath>'
             f'<path d="M-110 -230 H110 L120 -40 Q100 -20 70 -40 L10 -150 L-50 -40 Q-90 -20 -120 -40 Z" fill="#3fbf7f"/>'
             f'<g clip-path="url(#clownpants{int(x)}{int(y)})">{stripes}</g>'
             f'<path d="M-110 -230 H110 L120 -40 Q100 -20 70 -40 L10 -150 L-50 -40 Q-90 -20 -120 -40 Z" fill="none" {O}/>')
    # polka-dot jacket
    g.append(f'<path d="M-120 -220 Q-130 -360 -60 -390 H60 Q130 -360 120 -220 Q0 -196 -120 -220 Z" fill="#8f4dff" {O}/>'
             + "".join(f'<circle cx="{dx}" cy="{dy}" r="12" fill="#ffd23f"/>' for dx, dy in ((-80, -340), (-30, -300), (40, -350), (80, -280), (-70, -250), (10, -240), (60, -230), (-20, -360)))
             + f'<path d="M0 -390 V-210" stroke="{K}" stroke-width="5"/><circle cx="0" cy="-330" r="10" fill="#ef2b3c" {O4}/><circle cx="0" cy="-270" r="10" fill="#ef2b3c" {O4}/>')
    # ruffle collar
    g.append("".join(f'<circle cx="{dx}" cy="-392" r="22" fill="#fff" {O4}/>' for dx in range(-66, 80, 33)))
    # arms with white gloves
    if wave:
        g.append(f'<path d="M100 -370 Q170 -420 190 -500" fill="none" stroke="{K}" stroke-width="48"/><path d="M100 -370 Q170 -420 190 -500" fill="none" stroke="#8f4dff" stroke-width="36"/>'
                 + part("tilt", f'<circle cx="192" cy="-520" r="30" fill="#fff" {O4}/>', "50% 100%"))
    else:
        g.append(f'<path d="M100 -370 Q160 -300 150 -220" fill="none" stroke="{K}" stroke-width="48"/><path d="M100 -370 Q160 -300 150 -220" fill="none" stroke="#8f4dff" stroke-width="36"/><circle cx="150" cy="-206" r="30" fill="#fff" {O4}/>')
    g.append(f'<path d="M-100 -370 Q-160 -300 -150 -220" fill="none" stroke="{K}" stroke-width="48"/><path d="M-100 -370 Q-160 -300 -150 -220" fill="none" stroke="#8f4dff" stroke-width="36"/><circle cx="-150" cy="-206" r="30" fill="#fff" {O4}/>')
    return f'<g transform="translate({x} {y}) scale({s})">' + face(7, 0, -520, .6, shoulders=False) + "".join(g) + '</g>'

def kid_laugh(who, x, y, s=.42):
    return person(who, x, y, s, expr="excited")

P = {}
# cover: the finished clown waves in front of a striped circus tent, balloons bobbing
tent = (f'<path d="M40 470 L300 120 L560 470 Z" fill="#fff" {O}/>' + "".join(f'<path d="M300 120 L{x} 470 L{x + 52} 470 Z" fill="#ef4b3c"/>' for x in range(40, 560, 104))
        + f'<path d="M40 470 L300 120 L560 470 Z" fill="none" {O}/><path d="M300 120 V70" stroke="{K}" stroke-width="6"/>' + part("tilt", f'<path d="M300 70 L350 86 L300 102 Z" fill="#ffd23f" {O4}/>', "0% 50%"))
P["cover"] = svg("#bfe6ff", f'<rect width="600" height="600" fill="#bfe6ff"/>' + tent + f'<rect y="470" width="600" height="130" fill="#8bd46a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + balloons([(90, 150, "#ffd23f"), (510, 140, "#3fbf7f")], None) + clown(300, 590, .88, wave=True))

# p3 Rosa rests her chin on her hands at the dressing table; paint pots wait, a big question mark
P["p3"] = svg("#ffe7c4", dressing_room() + face(0, 300, 290, .95, eyes="up") + tabletop(500)
    + hand(200, 430, -10, .8) + hand(400, 430, 10, .8) + paintpot(90, 560, "#fff") + paintpot(510, 560, "#ef2b3c")
    + part("bob", text(470, 170, "?", 110, "#8f4dff")))

# p4 white face paint: she pats it on with a sponge; the pot of white is open on the table
P["p4"] = svg("#ffe7c4", dressing_room() + face(1, 300, 290, .95, half=True, eyes="right") + tabletop(500)
    + part("bob", hand(220, 260, 20, .8, held=f'<rect x="-34" y="-62" width="68" height="40" rx="12" fill="#fff" {O4}/>'))
    + paintpot(470, 570, "#fff", 1.2) + paintpot(110, 560, "#ef2b3c"))

# p5 the red smile: a red brush paints round her mouth
P["p5"] = svg("#ffe7c4", dressing_room("#ffd8e4") + face(2, 300, 290, .95, eyes="left") + tabletop(500, "#b9784a")
    + part("bob", brush(370, 380, -30, "#ef2b3c", 1.1)) + hand(430, 470, -30, .7) + paintpot(110, 570, "#ef2b3c", 1.1))

# p6 eyelids: a blue brush dabs her eyelid
P["p6"] = svg("#ffe7c4", dressing_room("#e4f0ff") + face(3, 300, 300, .95, eyes="closed") + tabletop(510)
    + part("bob", brush(350, 265, -40, "#4fa3ff", 1.0)) + hand(450, 390, -40, .7) + paintpot(100, 575, "#4fa3ff", 1.1) + paintpot(500, 575, "#fff"))

# p7 fuzzy eyebrows: she presses on big purple brows; more brows wait in a little box
P["p7"] = svg("#ffe7c4", dressing_room("#efe2ff") + face(4, 300, 300, .95, eyes="up") + tabletop(510)
    + hand(150, 330, 25, .7) + f'<rect x="420" y="530" width="130" height="50" rx="8" fill="#ffd23f" {O4}/>'
    + part("bob", f'<path d="M440 530 l10 -24 l12 16 l10 -22 l12 18 l10 -20 l12 20 l10 -16 l12 28 Z" fill="#9b4dff" stroke="{K}" stroke-width="4"/>'))

# p8 pink cheeks: a fat pink brush circles her cheek
P["p8"] = svg("#ffe7c4", dressing_room("#ffe0ec") + face(5, 300, 300, .95) + tabletop(510)
    + part("bob", brush(400, 330, -50, "#ff7fb0", 1.1)) + hand(480, 420, -50, .7) + paintpot(100, 575, "#ff7fb0", 1.1))

# p9 the red nose goes on, and it honks!
P["p9"] = svg("#ffe7c4", dressing_room("#fff4b0") + face(6, 300, 300, .95, eyes="up") + tabletop(510)
    + soundword(440, 150, "HONK!", 50, "#ffd23f", -10, "#ff6b5b") + hand(170, 410, 30, .7))

# p10 the silly wig: curly teal-and-blue curls go on top
P["p10"] = svg("#ffe7c4", dressing_room("#dff7f2") + face(7, 300, 310, .9) + tabletop(520)
    + part("bob", text(90, 150, "♪", 70, "#3a86ff")) + part("bob", text(520, 170, "♪", 60, "#2ec4b6")))

# p11 dressed: the whole clown in her polka-dot jacket, striped pants and floppy shoes; the empty rack behind
rack = f'<path d="M380 120 H580 M400 120 V500 M560 120 V500" stroke="#a8692f" stroke-width="12"/>' + "".join(f'<path d="M{x} 120 l-16 30 h32 Z" fill="none" stroke="{K}" stroke-width="4"/>' for x in (430, 480, 530))
P["p11"] = svg("#e9e2ff", f'<rect width="600" height="600" fill="#e9e2ff"/>' + rack + f'<rect y="500" width="600" height="100" fill="#c98a4b"/><path d="M0 500 H600" stroke="{K}" stroke-width="6"/>'
    + rug(260, 560, 220, 30, "#ffd23f", "#ef4b3c") + clown(240, 580, .85, step=True))

# p12 out the door: the clown steps out of the dressing room; laughing kids wait on a bench
P["p12"] = svg("#fff4c9", f'<rect width="600" height="600" fill="#fff4c9"/>' + "".join(f'<path d="M{x} 0 L{x + 40} 60 L{x + 80} 0 Z" fill="{c}" {O4}/>' for x, c in zip(range(0, 600, 80), ("#ef4b3c", "#2f9be1", "#ffd23f", "#3fbf7f") * 2))
    + f'<rect y="470" width="600" height="130" fill="#e0a87a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + f'<rect x="20" y="110" width="200" height="370" fill="#a8692f" {O}/><rect x="40" y="130" width="160" height="340" fill="#ffe7c4" {O4}/>' + text(120, 100, "DRESSING ROOM", 22, K)
    + clown(170, 585, .62, wave=True)
    + f'<rect x="300" y="450" width="290" height="24" rx="8" fill="#2f9be1" {O4}/>'
    + kid_laugh("leo", 350, 540) + kid_laugh("zoe", 430, 545) + kid_laugh("kai", 510, 540)
    + part("bob", text(400, 250, "Ha ha!", 40, "#ef4b3c")) + part("bob", text(500, 200, "Hee hee!", 34, "#8f4dff")))

save("a-clown-face", P)

"""How to Make Paper — new pictures for Picture books 10th part 2 (a photo book: every picture is a new drawing).
Pia and her dad are new roster people with our own looks (not the photos' children or workers).
From the shared library: person, bust, table, clockface, heart, flower, leaf, sparkle, lines, stars.
New: big paper rolls and a mill machine, colourful paper scraps, a measuring cup, a blender (empty, with paper
and water, with pulp), a water jug, plates of chunky and watery pulp, a wire-hanger frame in a stocking, a flat
pan of pulp, drips, a newspaper stack, felt, a sponge, a sheet of finished paper (plain or with pressed plants),
a birthday card and a thank-you tag.
Moving parts: eyes blink, drips and sparkles twinkle, the blender spins its blade, steam bobs.
There is no sun in this book."""
from b10lib import *

ROSTER.update({
    "pia": (KD.P(style="braids", hair="#5a2f1b", bow="#3fbf7f", shirt="#7c4dff"), SKINS["tan"], dict(shirt="#7c4dff", pants="#3f6fb5", shoes="#ff5fa2")),
    "piadad": (KD.P(style="short", hair="#2b2118", shirt="#2f9be1", neck="collar"), SKINS["tan"], dict(shirt="#2f9be1", pants="#5a4a3a", shoes="#2b2b2b")),
})
PULP = "#f2a84a"
SCRAP = ["#ff8fb8", "#ffd23f", "#8fd3ff", "#b39ddb", "#ff9f43"]


def scraps(pts):
    """little torn paper pieces"""
    return "".join(f'<path transform="translate({x} {y}) rotate({r})" d="M-14 -10 L12 -12 L16 8 L-10 12 Z" fill="{SCRAP[k % 5]}" stroke="{K}" stroke-width="3"/>' for k, (x, y, r) in enumerate(pts))


def cup(x, y, s=1, fill="scraps"):
    """a glass measuring cup, bottom middle x, y; fill: scraps | water | none"""
    inside = ""
    if fill == "scraps":
        inside = scraps([(-30, -30, 10), (0, -40, -20), (30, -28, 30), (-18, -64, 40), (16, -70, -10), (-36, -90, 5), (20, -100, 25)])
    elif fill == "water":
        inside = f'<rect x="-48" y="-90" width="96" height="86" fill="#bfe9ff" opacity=".8"/>'
    return (f'<g transform="translate({x} {y}) scale({s})">' + inside
            + f'<path d="M-56 -130 L-50 0 H50 L56 -130 Z" fill="#e8f6ff" fill-opacity=".35" {O}/><path d="M56 -110 Q96 -100 90 -60 Q84 -30 52 -30" fill="none" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<path d="M-46 {-30 * k} h18" stroke="#ef4b3c" stroke-width="4"/>' for k in (1, 2, 3)) + '</g>')


def blender(x, y, s=1, fill="none"):
    """a blender, bottom middle x, y; fill: none | paper | pulp"""
    inside = ""
    if fill == "paper":
        inside = f'<rect x="-56" y="-200" width="112" height="90" fill="#bfe9ff" opacity=".8"/>' + scraps([(-30, -130, 10), (6, -150, -30), (34, -124, 20), (-14, -176, 40), (24, -186, 0)])
    elif fill == "pulp":
        inside = f'<path d="M-60 -220 H60 L50 -110 H-50 Z" fill="{PULP}"/>' + "".join(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#d98a2a"/>' for cx, cy in ((-30, -180), (10, -200), (30, -150), (-10, -140), (20, -120)))
    blade = part("spin", f'<path d="M-24 -110 L24 -110 M0 -122 L0 -98" stroke="#9aa3ad" stroke-width="6" stroke-linecap="round"/>', "50% 50%")
    return (f'<g transform="translate({x} {y}) scale({s})">' + inside + blade
            + f'<path d="M-66 -260 L-50 -100 H50 L66 -260 Z" fill="#e8f6ff" fill-opacity=".35" {O}/><rect x="-74" y="-284" width="148" height="28" rx="8" fill="#3d3d3d" {O4}/>'
            f'<path d="M-70 -100 H70 L80 0 H-80 Z" fill="#3d3d3d" {O}/>' + "".join(f'<circle cx="{bx}" cy="-50" r="8" fill="#9aa3ad" {O4}/>' for bx in (-36, -12, 12, 36)) + '</g>')


def jug(x, y, s=1, rot=0):
    """a water jug tipped by rot degrees, with a stream when tipped"""
    stream = f'<path d="M60 -110 Q80 -40 70 60" fill="none" stroke="#6ec3ff" stroke-width="12" stroke-linecap="round"/>' if rot else ""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + stream
            + f'<path d="M-50 -120 L60 -120 L50 0 H-40 Z" fill="#bfe9ff" fill-opacity=".8" {O}/><path d="M-50 -100 Q-90 -90 -80 -50 Q-70 -20 -44 -30" fill="none" stroke="{K}" stroke-width="7"/></g>')


def plate(x, y, s=1, kind="soup"):
    """a paper plate of pulp seen from above: soup (just right) | chunky | watery"""
    if kind == "watery":
        top = f'<ellipse cx="0" cy="0" rx="130" ry="56" fill="#f7c98a"/>' + part("twinkle", f'<path d="M-60 -10 q20 -8 40 0 M20 14 q20 -8 40 0" fill="none" stroke="#fff" stroke-width="5"/>')
    elif kind == "chunky":
        top = f'<ellipse cx="0" cy="0" rx="120" ry="50" fill="#f7d9a8"/>' + "".join(f'<path transform="translate({cx} {cy}) rotate({r})" d="M-16 -10 L14 -12 L18 10 L-12 12 Z" fill="{PULP}" stroke="#c0601e" stroke-width="3"/>' for cx, cy, r in ((-60, -10, 10), (-20, 10, -20), (20, -14, 30), (60, 6, 0), (0, -26, 15), (-40, 24, 40)))
    else:
        top = f'<ellipse cx="0" cy="0" rx="120" ry="50" fill="{PULP}"/>' + "".join(f'<circle cx="{cx}" cy="{cy}" r="6" fill="#d98a2a"/>' for cx, cy in ((-60, 0), (-20, -20), (30, 10), (70, -10), (0, 20)))
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="170" ry="76" fill="#fff" {O}/><ellipse cx="0" cy="0" rx="140" ry="62" fill="#f4f4f4" stroke="#ddd" stroke-width="3"/>{top}</g>'


def frame(x, y, s=1, rot=0, pulp=False, stocking=True):
    """the paper-making frame: a wire hanger bent into a rectangle inside a stocking, the leg's end tied as a knot"""
    sock = f'<path d="M-110 -80 H110 V80 H-110 Z" fill="#c9905a" fill-opacity=".85" {O}/><path d="M110 60 Q150 70 160 110 Q166 140 150 150 Q140 130 136 110 Q120 90 110 80 Z" fill="#c9905a" {O4}/>' if stocking else ""
    wire = f'<rect x="-110" y="-80" width="220" height="160" fill="none" stroke="#7a7a7a" stroke-width="7"/>'
    top = f'<rect x="-96" y="-66" width="192" height="132" rx="20" fill="{PULP}" {O4}/>' + "".join(f'<circle cx="{cx}" cy="{cy}" r="6" fill="#d98a2a"/>' for cx, cy in ((-50, -30), (10, 10), (50, -20), (-20, 40), (70, 40))) if pulp else ""
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + (sock if stocking else "") + wire + top + '</g>'


def hanger(x, y, s=1):
    """a wire coat hanger"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -90 Q0 -120 20 -120 Q40 -120 36 -100 M0 -90 L-130 0 H130 Z" fill="none" stroke="#7a7a7a" stroke-width="7" stroke-linejoin="round"/></g>')


def pan(x, y, w=340, h=180, pulp=True):
    """a glass baking pan seen from above"""
    inside = f'<rect x="{x - w / 2 + 16}" y="{y - h / 2 + 16}" width="{w - 32}" height="{h - 32}" rx="16" fill="{PULP if pulp else "#bfe9ff"}" opacity=".9"/>'
    return f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="24" fill="#e8f6ff" {O}/>' + inside


def drips(pts):
    return "".join(part("twinkle", f'<path d="M{x} {y} q-9 15 0 22 q9 -7 0 -22 Z" fill="#6ec3ff" stroke="#2f7de1" stroke-width="2"/>') for x, y in pts)


def newspaper(x, y, w=300, h=200, n=4):
    g = "".join(f'<rect x="{x - w / 2 + 4 * i}" y="{y - h / 2 - 4 * i}" width="{w}" height="{h}" fill="#f0f0ea" {O4}/>' for i in range(n))
    top = n - 1
    return g + "".join(f'<path d="M{x - w / 2 + 20 + 4 * top} {y - h / 2 + 30 + k * 26 - 4 * top} h{w * .4:.0f} M{x + 20 + 4 * top} {y - h / 2 + 30 + k * 26 - 4 * top} h{w * .3:.0f}" stroke="#9a9a9a" stroke-width="5"/>' for k in range(6))


def felt(x, y, w=260, h=180, c="#2e9a4a"):
    return f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="8" fill="{c}" {O}/><rect x="{x - w / 2 + 10}" y="{y - h / 2 - 10}" width="{w}" height="{h}" rx="8" fill="#3fbf5f" {O4}/>'


def sponge(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-50" y="-30" width="100" height="60" rx="14" fill="#4a90e2" {O4}/>' + "".join(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#2f6fd0"/>' for cx, cy in ((-24, -8), (10, 10), (30, -12), (-10, 14))) + '</g>'


def sheet(x, y, s=1, rot=0, plants=False, c="#f7e3b0"):
    """a finished sheet of handmade paper with a rough edge; plants=True has pressed grass, flowers and leaves"""
    edge = "M-110 -80 L-80 -86 L-40 -78 L0 -86 L40 -80 L80 -88 L110 -80 L106 -40 L112 0 L106 40 L112 80 L70 86 L30 80 L-10 88 L-50 80 L-90 86 L-110 80 L-104 40 L-112 0 L-104 -40 Z"
    dots = "".join(f'<circle cx="{cx}" cy="{cy}" r="3" fill="#c9a06a"/>' for cx, cy in ((-70, -40), (-20, 30), (40, -50), (70, 30), (0, -10), (-60, 50)))
    pl = (f'<path d="M-60 60 Q-50 0 -70 -40 M-40 60 Q-30 10 -20 -30" stroke="#5a9a3a" stroke-width="4" fill="none"/>' + flower(30, -10, .4, "#ff5fa2", 0)
          + leaf(60, 40, .6, 30, "#5bbf4a", 3)) if plants else ""
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="{edge}" fill="{c}" {O}/>' + dots + pl + '</g>'


def card(x, y, s=1, rot=0, text="Happy Birthday"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + sheet(0, 0, 1, 0, False, "#e8b86a")
            + f'<rect x="-80" y="-36" width="160" height="72" rx="6" fill="#fff" {O4}/>'
            f'<text x="0" y="8" text-anchor="middle" {FONT} font-size="19" fill="#2f6fd0">{text}</text></g>')


def tabletop(y=380, c="#f2e6d0"):
    """a plain work table seen from above, filling the lower page"""
    return f'<rect width="600" height="600" fill="#cfe3f2"/><rect y="{y}" width="600" height="{600 - y}" fill="{c}" {O}/>'


def mill():
    """inside a paper mill: a long machine and giant rolls of paper"""
    return (f'<rect width="600" height="600" fill="#9fb6d0"/><rect y="440" width="600" height="170" fill="#7a8a99" {O}/>'
            + f'<rect x="30" y="80" width="540" height="200" rx="12" fill="#2f6fd0" {O}/><rect x="60" y="60" width="480" height="40" rx="8" fill="#ffd23f" {O}/>'
            + "".join(f'<circle cx="{cx}" cy="230" r="34" fill="#9aa3ad" {O4}/>' for cx in (120, 220, 320, 420, 520))
            + "".join(f'<rect x="{x0}" y="320" width="150" height="160" rx="70" fill="#fbfbf6" {O}/><ellipse cx="{x0 + 18}" cy="400" rx="18" ry="80" fill="#eee" {O4}/>' for x0 in (40, 230, 420)))


P = {}

# cover: sheets of homemade paper and a little flower
P["cover"] = svg("#cfe3f2", tabletop(0, "#d9c29a") + sheet(170, 210, 1.2, -10, False, "#cfd8e6") + sheet(420, 200, 1.1, 8, True, "#f7f1e0")
    + sheet(300, 400, 1.4, 3, False, "#f2a84a") + sparkle([(120, 90, 1), (520, 360, .8), (300, 560, .8)]))

# p3 Have you ever wanted to know how paper is made? Machines in big mills ... make your own at home or school ... with an adult.
P["p3"] = svg("#9fb6d0", mill() + person("piadad", 500, 598, .45, "happy") + person("pia", 400, 598, .38, "excited"))

# p4 (PDF 6) The first step is to find old paper. Rip the paper into small pieces. Rip enough paper to fill one cup.
P["p4"] = svg("#cfe3f2", tabletop(330) + bust("pia", 300, 210, .9, "happy", arms="") + f'<rect y="330" width="600" height="280" fill="#f2e6d0" {O}/>'
    + scraps([(120, 420, 10), (170, 460, -30), (90, 500, 40), (220, 420, 20), (200, 520, -10), (260, 480, 50)]) + cup(440, 540, 1.2))

# p5 (PDF 7) Second, put the paper pieces in a blender. Pour three cups of warm water. Blend on high for ten seconds.
P["p5"] = svg("#cfe3f2", tabletop(420) + blender(420, 570, .9, "paper") + person("piadad", 190, 600, .62, "happy", wave=True) + jug(322, 336, .7, -55))

# p6 (PDF 8) The paper and water will turn into pulp. The pulp should look like thick soup.
P["p6"] = svg("#cfe3f2", tabletop(420) + blender(150, 560, 1, "pulp") + plate(410, 500, 1, "soup"))

# p7 (PDF 9) Add more water if the pulp is as thick as oatmeal. Add more paper if the pulp is as thin as water.
P["p7"] = svg("#cfe3f2", tabletop(250) + plate(170, 330, .9, "chunky") + plate(430, 470, .9, "watery") + jug(460, 250, .5) + scraps([(150, 470, 10), (200, 500, -20), (120, 510, 30)]))

# p8 (PDF 10) Third, bend the wire hanger into a rectangle. Cut off one leg of the pantyhose. Put the hanger inside the leg. The frame.
P["p8"] = svg("#cfe3f2", tabletop(200) + hanger(150, 240, .9) + arrow(300, 260, 80) + frame(440, 260, .65, 0, False, False)
    + arrow(300, 440, 80, 0) + frame(440, 460, .75))

# p9 (PDF 11) Fourth, pour the pulp into the flat pan. Slide the frame into the pan. Move it around until the pulp evenly covers it.
P["p9"] = svg("#cfe3f2", tabletop(160) + pan(300, 400, 440, 300) + frame(300, 400, .9, -6, True) + blender(500, 240, .5, "pulp"))

# p10 (PDF 12) Slowly lift the frame out of the pan. Hold it flat above the pan. Let the extra water drip into the pan.
P["p10"] = svg("#cfe3f2", tabletop(320) + pan(300, 470, 440, 220, False) + frame(300, 230, .85, 0, True)
    + drips([(200, 330), (260, 350), (330, 340), (400, 360), (240, 400), (360, 410)]))

# p11 (PDF 13) Fifth, place ten sheets of newspaper on a flat table. Two pieces of felt on top. Lay the frame pulp side up on the felt.
P["p11"] = svg("#cfe3f2", tabletop(140) + newspaper(300, 380, 420, 300, 5) + felt(300, 370, 340, 240) + frame(300, 360, .9, 4, True))

# p12 (PDF 14) Press a sponge on the pulp to soak up the water. Let it dry for twenty-four hours. Then, peel the paper from the frame.
P["p12"] = svg("#cfe3f2", tabletop(220) + felt(200, 420, 300, 240) + frame(200, 410, .8, 0, True) + sponge(200, 390, 1.1)
    + clockface(480, 130, 60, 8, 0) + sheet(470, 430, .8, 6))

# p13 (PDF 15) You did it! You made your own paper. Use your paper to make cards or write notes to someone.
P["p13"] = svg("#ffe9c4", f'<rect width="600" height="600" fill="#ffe9c4"/>' + person("pia", 160, 598, .5, "excited")
    + card(410, 220, .9, -8) + card(430, 440, .8, 6, "Thank You") + heart(300, 120, .6) + sparkle([(520, 90, 1), (300, 330, .8)]))

# p14 (PDF page 15 side box): Add Plants. You can use grass, flowers, leaves. Place the plants onto the pulp after the steps on page 13.
P["p14"] = svg("#e8f4e0", f'<rect width="600" height="600" fill="#e8f4e0"/>' + frame(300, 300, 1.2, 0, True)
    + f'<path d="M180 300 Q200 240 180 200 M200 320 Q230 260 230 210" stroke="#5a9a3a" stroke-width="5" fill="none"/>' + flower(310, 320, .5, "#ff5fa2", 0) + flower(380, 260, .45, "#ffd23f", 0)
    + leaf(400, 360, .9, 30, "#5bbf4a", 4) + leaf(250, 360, .8, -20, "#3f9a3f", 4)
    + f'<path d="M60 560 Q80 500 60 460 M90 560 Q110 500 100 450" stroke="#5a9a3a" stroke-width="6" fill="none"/>' + flower(300, 580, .7, "#7c4dff") + leaf(520, 540, 1.1, 20, "#5bbf4a", 4))

save("how-to-make-paper", P)

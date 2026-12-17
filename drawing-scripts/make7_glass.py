"""Glassblowing — new pictures for Picture books 7th.
Our glassblower is roster aunt in safety goggles, a teal T-shirt and a brown leather apron, working in a
studio with a brick furnace that glows orange.  She gathers runny glass on a long pipe, rolls it on the steel
table, blows a bubble, adds coloured bits, reheats it, shapes it with her tools, spins it wider, breaks it off
the pipe and finishes a spotted amber bowl that cools on a shelf with others.
Moving parts: eyes blink, the furnace glow and the glass pulse (twinkle), sparks drift, the bubble grows (bob)."""
from b7lib import *

def goggles():
    return f'<rect x="-70" y="-30" width="140" height="44" rx="20" fill="#bfe6ff" fill-opacity=".7" stroke="{K}" stroke-width="6"/><path d="M-70 -8 H-98 M70 -8 H98" stroke="{K}" stroke-width="8"/>'

def leather():
    return f'<path d="M-56 -360 H56 L66 -120 Q0 -104 -66 -120 Z" fill="#a8692f" {O}/><path d="M-56 -360 Q-60 -390 -40 -400 M56 -360 Q60 -390 40 -400" fill="none" stroke="#7a4a22" stroke-width="8"/><rect x="-30" y="-250" width="60" height="40" rx="6" fill="none" stroke="#7a4a22" stroke-width="4"/>'

def maker(x, y, s=.62, expr="happy", wave=False, held="", under=""):
    return person("aunt", x, y, s, expr, hat=goggles(), wave=wave, over=leather() + held, under=under, colors=dict(shirt="#2ec4b6", pants="#3d4b5c", shoes="#5a3a24"))

def glob_(x, y, r=30, c="#ff8a1f", hot=True):
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {O4}/><circle cx="{x - r * .3:.0f}" cy="{y - r * .3:.0f}" r="{r * .3:.0f}" fill="#ffe08a"/>'
    return part("twinkle", g) if hot else g

def pipe(x0, y0, x1, y1):
    return f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{K}" stroke-width="14" stroke-linecap="round"/><path d="M{x0} {y0} L{x1} {y1}" stroke="#9aa8b8" stroke-width="7" stroke-linecap="round"/>'

def held_pipe(length=420, drop=0, end=""):
    """a blowpipe in both hands (body coordinates), pointing right; end is drawn at its tip"""
    x1, y1 = 92 + length, -226 + drop
    return pipe(-92, -226, x1, y1) + f'<g transform="translate({x1} {y1})">{end}</g>'

def furnace(x, y, s=1, glow=True):
    bricks = "".join(f'<path d="M{-150 + (k % 2) * 30} {yy} H150" stroke="#8a3a2a" stroke-width="3"/>' for k, yy in enumerate(range(-320, 0, 30)))
    mouth = (f'<circle cx="0" cy="-160" r="70" fill="#ff8a1f" {O}/>' + part("twinkle", f'<circle cx="0" cy="-160" r="48" fill="#ffd23f"/><circle cx="0" cy="-160" r="26" fill="#fff6c8"/>') if glow
             else f'<circle cx="0" cy="-160" r="70" fill="#3d3330" {O}/>')
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-160 0 V-240 Q-160 -340 0 -340 Q160 -340 160 -240 V0 Z" fill="#c9583a" {O}/>'
            f'<clipPath id="furn{int(x)}"><path d="M-160 0 V-240 Q-160 -340 0 -340 Q160 -340 160 -240 V0 Z"/></clipPath><g clip-path="url(#furn{int(x)})">{bricks}</g>{mouth}</g>')

def studio(wall="#f2e2cf"):
    return (f'<rect width="600" height="600" fill="{wall}"/>' + "".join(f'<rect x="{x}" y="{y}" width="58" height="28" fill="none" stroke="#e2cbb0" stroke-width="3"/>' for x in range(0, 600, 60) for y in range(0, 470, 30))
            + f'<rect y="470" width="600" height="130" fill="#7d8794"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>')

def bowl(x, y, s=1, c="#e8962a", dots="#7a3a1a", w=1):
    g = (f'<g transform="translate({x} {y}) scale({s * w} {s})"><path d="M-70 -120 Q-100 -40 -50 0 H50 Q100 -40 70 -120 Z" fill="{c}" {O}/><ellipse cx="0" cy="-120" rx="70" ry="16" fill="#ffd27a" {O4}/>'
         + "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="9" ry="12" fill="{dots}" opacity=".8"/>' for dx, dy in ((-50, -80), (-20, -60), (14, -84), (44, -60), (-36, -30), (0, -26), (34, -28), (56, -96), (-60, -104), (-6, -104)))
         + f'<path d="M-50 -100 Q-60 -60 -40 -30" fill="none" stroke="#fff" stroke-width="6" opacity=".6"/></g>')
    return g

def shelf(y, items):
    return f'<rect x="20" y="{y}" width="560" height="16" rx="4" fill="#a8692f" {O4}/>' + "".join(items)

def sparks(x, y):
    return part("drift", "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="4" fill="#ffd23f"/>' for dx, dy in ((-20, -30), (10, -50), (30, -20), (-34, -60), (20, -76))))

def steeltable(x, y, w=300):
    return f'<rect x="{x - w / 2}" y="{y - 120}" width="{w}" height="26" fill="#c9d1d9" {O}/><rect x="{x - w / 2 + 20}" y="{y - 94}" width="18" height="94" fill="#7d8794" {O4}/><rect x="{x + w / 2 - 38}" y="{y - 94}" width="18" height="94" fill="#7d8794" {O4}/>'

P = {}
# cover: the glassblower holds up a glowing ball of glass on her pipe beside the furnace
P["cover"] = svg("#f2e2cf", studio() + furnace(470, 470, .9) + maker(170, 590, .66, held=held_pipe(300, -60, glob_(0, 0, 44))) + sparks(410, 330))

# p3 "I am a glassblower": she waves in her studio, finished bowls on the shelves
P["p3"] = svg("#f2e2cf", studio() + shelf(170, [bowl(x, 170, .5, c, d) for x, c, d in ((100, "#5ab8e6", "#2f5bd9"), (230, "#e8962a", "#7a3a1a"), (370, "#7fe0a0", "#2f9f6a"), (500, "#ff8fb1", "#c0306a"))])
    + maker(300, 590, .66, wave=True))

# p4 the oven is very, very hot: inside, the glass is runny like honey
P["p4"] = svg("#3d3330", f'<rect width="600" height="600" fill="#3d3330"/>' + furnace(300, 600, 1.7)
    + pipe(-20, 330, 280, 330) + part("bob", f'<path d="M280 330 Q300 330 300 360 Q300 420 290 440 Q280 420 280 380 Z" fill="#ff8a1f" stroke="{K}" stroke-width="4"/>') + sparks(360, 220))

# p5 she dips her pipe, then rolls the hot glass on the steel table to smooth and cool it
P["p5"] = svg("#f2e2cf", studio() + furnace(500, 470, .6) + steeltable(330, 560, 320) + maker(140, 590, .66, "lookdown", held=held_pipe(300, 70, glob_(0, 0, 32)))
    + f'<path d="M300 420 q30 -16 60 0" fill="none" stroke="#ff8a1f" stroke-width="5" stroke-dasharray="8 6"/>')

# p6 she blows into the pipe; a bubble swells in the gooey glass
blow = pipe(10, -440, 420, -260) + f'<g transform="translate(420 -260)">' + part("bob", f'<circle r="54" fill="#ff8a1f" fill-opacity=".85" {O4}/><circle r="30" fill="#ffd27a" fill-opacity=".8"/>') + '</g>'
P["p6"] = svg("#f2e2cf", studio() + maker(160, 590, .7, "smile", held=blow) + f'<path d="M500 300 q20 -10 30 -30 M520 340 q30 0 50 -14" fill="none" stroke="#fff" stroke-width="5"/>')

# p7 she adds other colours: blue and green bits stick to the hot glass
bits = "".join(f'<circle cx="{dx}" cy="{dy}" r="8" fill="{c}" {O4}/>' for dx, dy, c in ((-20, -20, "#2f9be1"), (10, 14, "#3fbf7f"), (24, -16, "#2f9be1"), (-14, 22, "#ff5fa2")))
trays = "".join(f'<rect x="{x}" y="440" width="80" height="24" rx="6" fill="#d7dde3" {O4}/>' + "".join(f'<circle cx="{x + 16 + k * 16}" cy="436" r="7" fill="{c}" {O4}/>' for k in range(4)) for x, c in ((330, "#2f9be1"), (430, "#3fbf7f"), (530, "#ff5fa2")))
P["p7"] = svg("#f2e2cf", studio() + steeltable(450, 560, 280) + trays + maker(150, 590, .66, "happy", held=held_pipe(250, 20, glob_(0, 0, 40) + bits)))

# p8 back into the oven again: the heat makes the colours flow
P["p8"] = svg("#f2e2cf", studio() + furnace(430, 470, 1.0) + maker(130, 590, .64, "smile", held=held_pipe(377, -180, "")) + sparks(430, 260))

# p9 her tools help her shape the glass: wooden paddle and big steel tweezers
tools = (f'<path d="M-92 -226 L330 -226" stroke="{K}" stroke-width="14"/><path d="M-92 -226 L330 -226" stroke="#9aa8b8" stroke-width="7"/>' + f'<g transform="translate(380 -226)">{glob_(0, 0, 56, "#e8962a")}</g>'
         + f'<path d="M92 -226 L320 -300 M92 -226 L330 -280" stroke="{K}" stroke-width="8"/><path d="M92 -226 L320 -300 M92 -226 L330 -280" stroke="#c9d1d9" stroke-width="4"/>')
P["p9"] = svg("#f2e2cf", studio() + f'<rect x="20" y="400" width="560" height="30" rx="6" fill="#a8692f" {O}/>' + maker(170, 590, .7, "lookdown", held=tools)
    + f'<g transform="translate(545 392) rotate(-90)"><rect x="-10" y="0" width="20" height="100" rx="6" fill="#c98a4b" {O4}/><rect x="-28" y="-80" width="56" height="84" rx="10" fill="#d9a35a" {O4}/></g>')

# p10 she spins the glass as fast as she can; the bowl opens wider and wider
spin = held_pipe(300, -40, f'<g>{bowl(0, 70, .8, "#e8962a", "#7a3a1a", 1.6)}</g>')
P["p10"] = svg("#ffd9a8", f'<rect width="600" height="600" fill="#ffd9a8"/>' + part("twinkle", f'<circle cx="460" cy="230" r="170" fill="#ffb03a" opacity=".5"/>') + f'<rect y="470" width="600" height="130" fill="#7d8794"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + maker(130, 590, .66, "excited", held=spin) + f'<path d="M380 120 A100 60 0 0 1 560 140" fill="none" stroke="{K}" stroke-width="6"/><path d="M552 124 l14 18 l-22 4 Z" fill="{K}"/>')

# p11 she breaks the bowl off the pipe, then heats it again with a little torch to make it smooth
torch = f'<rect x="80" y="-250" width="30" height="80" rx="8" fill="#ef3b2c" {O4}/><path d="M95 -250 L130 -290" stroke="{K}" stroke-width="8"/>' + part("bob", f'<path d="M130 -290 q30 -10 50 -40 q-10 30 -40 50 Z" fill="#7cc7ff" {O4}/>')
P["p11"] = svg("#f2e2cf", studio() + steeltable(380, 560, 320) + bowl(400, 440, .8) + part("drift", f'<path d="M250 380 l30 -10 M260 400 l30 6" stroke="#ffd23f" stroke-width="6"/>')
    + pipe(150, 360, 330, 400) + soundword(200, 160, "TAP!", 44, "#fff36b", -10, "#ff8a1f") + maker(140, 590, .64, "lookdown", held=torch))

# p12 the glass cools slowly; her beautiful bowl is done
P["p12"] = svg("#fff4e0", f'<rect width="600" height="600" fill="#fff4e0"/>' + shelf(160, [bowl(x, 160, .38, c, d) for x, c, d in ((90, "#5ab8e6", "#2f5bd9"), (210, "#ff8fb1", "#c0306a"), (390, "#7fe0a0", "#2f9f6a"), (510, "#ffd23f", "#ef8a1f"))])
    + f'<rect x="170" y="480" width="260" height="40" rx="8" fill="#fff" stroke="{K}" stroke-width="6"/><rect y="520" width="600" height="80" fill="#c98a4b"/><path d="M0 520 H600" stroke="{K}" stroke-width="6"/>'
    + bowl(300, 480, 1.5) + sparkle([(150, 330, .8), (460, 300, 1), (420, 420, .6)]))

save("glassblowing", P)

"""Earth's Water — new pictures for Picture books 9th (the book is photos; these are new cartoon drawings).
Roster kids (Kai, Zoe, Leo, Mia) appear in some pages.  New here: a landscape with a snowy peak, a river, a lake
and the sea; the Earth globe with clouds; a back yard with a hose and a dog in a tub; three containers holding
the same water; ice cubes and icicles; a polar ice sheet with penguins; a mountain lake with fireweed and faint
wavy "invisible water" lines; a melting snowman; a drying puddle with rising wavy lines; a rain cloud over the
desert (saguaro from make9_desert); a bird bath; murky polluted water next to clear water.  Headings that the
narrator reads are part of the page text.  Moving parts: eyes blink, water ripples and drips drift, rain falls,
the bird's wings flap, the dog's tail wags, wavy lines drift up.  The sun never moves."""
import random
from b9lib import *

dog = borrow9("make8_dogsatwork.py", ["dog"])["dog"]
saguaro = borrow9("make9_desert.py", ["saguaro", "cactus_tall"])["saguaro"]
WATER, DEEP = "#5ab8e6", "#3f8fd0"

def planet(x, y, r):
    """the Earth: blue oceans, a few green-and-tan lands, white polar caps, drifting clouds"""
    lands = (blob([(-90, -60, 50), (-50, -100, 40), (-110, 0, 34)], "#7cc25a", w=5) + blob([(60, 20, 46), (90, 70, 40), (40, 90, 30)], "#7cc25a", w=5)
             + blob([(70, -110, 34), (110, -80, 30)], "#c9a85a", w=5) + blob([(-40, 120, 28)], "#7cc25a", w=5))
    caps = f'<ellipse cx="0" cy="{-r * .92:.0f}" rx="{r * .4:.0f}" ry="{r * .12:.0f}" fill="#fff"/><ellipse cx="0" cy="{r * .92:.0f}" rx="{r * .45:.0f}" ry="{r * .12:.0f}" fill="#fff"/>'
    clouds = cloud(-60, -20, .5) + cloud(70, -140, .4) + cloud(40, 130, .45)
    return (f'<clipPath id="pl"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><g clip-path="url(#pl)"><circle cx="{x}" cy="{y}" r="{r}" fill="{DEEP}"/>'
            f'<g transform="translate({x} {y}) scale({r / 160:.2f})">{lands}</g><g transform="translate({x} {y})">{caps}</g>'
            + part("drift", f'<g transform="translate({x} {y})">{clouds}</g>')
            + f'</g><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{K}" stroke-width="8"/>')

def ripples(pts, c="#fff"):
    return part("drift", "".join(f'<path d="M{x} {y} q20 -12 40 0 t40 0" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>' for x, y in pts))

def wavy_up(pts, c="#9fd0ff"):
    """faint wavy lines rising: water turning into invisible gas"""
    return part("drift", "".join(f'<path d="M{x} {y} q-14 -20 0 -40 t0 -40 t0 -40" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round" stroke-dasharray="10 12" opacity=".8"/>' for x, y in pts))

def raindrops(x0, x1, y0, y1, n=18, seed=2):
    r = random.Random(seed)
    return part("drift", "".join(f'<path d="M{x} {y} q-6 12 0 18 q6 -6 0 -18 Z" fill="#5ab8e6" stroke="{K}" stroke-width="2"/>' for x, y in ((r.randint(x0, x1), r.randint(y0, y1)) for _ in range(n))))

def landscape():
    """a snowy peak, a river running into a lake, the sea at the right, a beach"""
    return (f'<rect width="600" height="600" fill="#cfeaff"/>' + part("drift", cloud(130, 80, .5) + cloud(440, 120, .45))
            + f'<path d="M-20 330 L150 110 L320 330 Z" fill="#8a9ac0" {O}/><path d="M110 162 L150 110 L190 162 L170 154 L150 168 L130 154 Z" fill="#fff" {O4}/>'
            + f'<path d="M-10 330 Q300 300 610 330 V610 H-10 Z" fill="#8bd46a" {O}/>'
            + f'<path d="M150 330 Q130 380 170 420 Q210 460 160 500" fill="none" stroke="{K}" stroke-width="34"/><path d="M150 330 Q130 380 170 420 Q210 460 160 500" fill="none" stroke="{WATER}" stroke-width="24"/>'
            + f'<ellipse cx="170" cy="530" rx="120" ry="40" fill="{WATER}" {O}/>'
            + f'<path d="M380 610 Q400 420 610 380 V610 Z" fill="#f2d79a" {O}/><path d="M450 610 Q470 470 610 440 V610 Z" fill="{DEEP}" {O}/>'
            + ripples([(110, 530), (500, 520), (540, 580)]) + "".join(pine(px, 330, .4) for px in (300, 360, 440)))

def tub(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-80" rx="110" ry="24" fill="{WATER}" {O}/><path d="M-110 -80 L-90 0 H90 L110 -80" fill="#c9ced6" {O}/><path d="M-120 -80 Q0 -60 120 -80" fill="none" stroke="{K}" stroke-width="5"/></g>'

def spray(x0, y0, x1, y1):
    return (f'<path d="M{x0} {y0} Q{(x0 + x1) / 2} {min(y0, y1) - 90} {x1} {y1}" fill="none" stroke="#9fd8ff" stroke-width="14" stroke-linecap="round" stroke-dasharray="2 14"/>'
            + part("drift", "".join(f'<circle cx="{x1 + dx}" cy="{y1 + dy}" r="6" fill="#9fd8ff" stroke="{K}" stroke-width="2"/>' for dx, dy in ((-20, -10), (10, -20), (24, 6), (-6, 12)))))

def jug(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 V-180 Q-40 -220 -20 -240 H20 Q40 -220 40 -180 V0 Z" fill="#e8f6ff" fill-opacity=".8" {O}/>'
            f'<path d="M-38 -2 V-130 H38 V-2 Z" fill="{WATER}" opacity=".85"/>' + ripples([(-30, -130)], "#e8f6ff") + '</g>')

def mcup(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 0 V-140 H80 V0 Z" fill="#e8f6ff" fill-opacity=".8" {O}/><path d="M-78 -2 V-90 H78 V-2 Z" fill="{WATER}" opacity=".85"/>'
            f'<path d="M80 -120 Q130 -110 120 -60 Q110 -30 80 -40" fill="none" stroke="{K}" stroke-width="12"/>' + "".join(f'<path d="M-60 {-30 - k * 26} h24" stroke="#ef4b3c" stroke-width="5"/>' for k in range(4)) + '</g>')

def bowl(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-130 -70 Q-120 20 0 20 Q120 20 130 -70 Z" fill="#e8f6ff" fill-opacity=".8" {O}/>'
            f'<path d="M-118 -50 Q-100 14 0 14 Q100 14 118 -50 Z" fill="{WATER}" opacity=".85"/><ellipse cx="0" cy="-70" rx="130" ry="20" fill="none" stroke="{K}" stroke-width="6"/></g>')

def icecube(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-40 -40 L0 -60 L40 -40 V30 L0 50 L-40 30 Z" fill="#dff3ff" {O}/>'
            f'<path d="M-40 -40 L0 -20 L40 -40 M0 -20 V50" fill="none" stroke="{K}" stroke-width="5"/><path d="M-26 -10 l10 -6 M14 -4 l10 -6" stroke="#fff" stroke-width="6" stroke-linecap="round"/></g>')

def icicles(y, x0=0, x1=600, step=50):
    return "".join(f'<path d="M{x} {y} L{x + 12} {y + 40 + (x * 7) % 50} L{x + 24} {y} Z" fill="#dff3ff" {O4}/>' for x in range(x0, x1, step))

def penguin(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><ellipse cx="0" cy="-90" rx="60" ry="90" fill="#2b2b36" {O}/><ellipse cx="6" cy="-80" rx="40" ry="70" fill="#ffffff"/>'
            f'<circle cx="0" cy="-160" r="44" fill="#2b2b36" {O}/><ellipse cx="10" cy="-152" rx="26" ry="24" fill="#fff"/>' + part("blink", f'<circle cx="16" cy="-158" r="6" fill="{K}"/>')
            + f'<path d="M30 -150 L60 -144 L30 -138 Z" fill="#ffb627" {O4}/>' + part("flap", f'<path d="M-56 -120 Q-90 -60 -60 -30 Q-46 -80 -44 -110 Z" fill="#2b2b36" {O4}/>', "100% 0%")
            + f'<path d="M-30 0 l-20 6 h30 Z M20 0 l-10 6 h30 Z" fill="#ffb627" {O4}/></g>')

def snowman_melt(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-10" rx="170" ry="34" fill="#dff3ff" {O}/>' + ripples([(-140, -4), (60, 4)], "#9fd0ff")
            + f'<path d="M-110 -20 Q-120 -150 0 -160 Q120 -150 110 -20 Z" fill="#ffffff" {O}/><path d="M-60 -150 Q-70 -230 0 -236 Q70 -230 60 -150 Z" fill="#ffffff" {O}/>'
            f'<circle cx="0" cy="-270" r="46" fill="#ffffff" {O}/><path d="M0 -268 L40 -260 L0 -252 Z" fill="#ff8a1f" {O4}/><circle cx="-16" cy="-284" r="6" fill="{K}"/><circle cx="16" cy="-284" r="6" fill="{K}"/>'
            f'<path d="M-20 -248 q20 -10 40 0" fill="none" stroke="{K}" stroke-width="5"/><path d="M-40 -310 L40 -310 L30 -330 L-30 -330 Z" fill="#3fbf7f" {O4}/>'
            + part("drift", f'<path d="M-100 -60 q-6 12 0 18 q6 -6 0 -18 Z M90 -90 q-6 12 0 18 q6 -6 0 -18 Z" fill="#9fd0ff" stroke="{K}" stroke-width="2"/>') + '</g>')

def fireweed(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-170" stroke="#3f8f3a" stroke-width="7"/>'
            + part("tilt", "".join(f'<circle cx="{(-1) ** k * 10}" cy="{-120 - k * 14}" r="9" fill="#ff5fa2" stroke="{K}" stroke-width="3"/>' for k in range(6)), "50% 100%")
            + '<path d="M0 -40 q-30 -10 -40 -40 M0 -70 q30 -10 40 -40" fill="none" stroke="#5bbf4a" stroke-width="8" stroke-linecap="round"/></g>')

def birdbath(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 H30 L16 -150 H-16 Z" fill="#c9ced6" {O}/><path d="M-140 -170 Q0 -110 140 -170 Z" fill="#c9ced6" {O}/>'
            f'<ellipse cx="0" cy="-170" rx="140" ry="26" fill="{WATER}" {O}/>' + ripples([(-60, -172)], "#fff") + '</g>')

def trash(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-14" y="-50" width="28" height="60" rx="8" fill="#9fd0a8" {O4} transform="rotate(30)"/>'
            f'<path d="M30 -10 L80 -30 L70 10 Z" fill="#ef4b3c" {O4}/><circle cx="-50" cy="10" r="16" fill="#c9ced6" {O4}/></g>')

P = {}
# cover: a kid runs into the waves at the beach, splashing
P["cover"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(510, 80, 38) + f'<rect y="300" width="600" height="300" fill="{DEEP}"/><path d="M0 300 H600" stroke="{K}" stroke-width="5"/>'
    + ripples([(60, 360), (400, 340), (250, 420)]) + f'<path d="M-10 520 Q300 470 610 520 V610 H-10 Z" fill="#f2d79a" {O}/>'
    + person("kai", 300, 590, .75, "excited", wave="both", colors=dict(shirt="#ff8a1f", pants="#2f9be1"))
    + part("drift", "".join(f'<circle cx="{sx}" cy="{sy}" r="10" fill="#9fd8ff" stroke="{K}" stroke-width="3"/>' for sx, sy in ((200, 480), (420, 470), (390, 430), (220, 430)))))

# p3 Water Everywhere: in ponds, lakes and oceans, rivers and streams, in the air, frozen as snow and ice
P["p3"] = svg("#cfeaff", landscape())

# p4 most of Earth is covered with water; plants and animals need water to live
P["p4"] = svg("#1e2a4a", f'<rect width="600" height="600" fill="#1e2a4a"/>' + stars([(60, 80, .6), (520, 60, .5), (480, 520, .6), (90, 500, .5), (300, 40, .4)], "#fff36b")
    + planet(300, 300, 220))

# p5 what are some ways you use Earth's water?  (watering the dog with the hose)
P["p5"] = svg("#d8f2ff", f'<rect width="600" height="600" fill="#d8f2ff"/>' + sun(520, 80, 36) + house(30, 430, 200, 180, "#ffd27a", "#ef6f6c")
    + f'<path d="M-10 430 Q300 410 610 430 V610 H-10 Z" fill="#8bd46a" {O}/>' + tub(440, 580, .9) + dog(440, 530, .45, "gold", flip=True)
    + person("zoe", 220, 590, .7, "excited", over=f'<path d="M92 -226 L130 -240" stroke="{K}" stroke-width="14" stroke-linecap="round"/><path d="M92 -226 L130 -240" stroke="#3fbf7f" stroke-width="7"/>')
    + spray(310, 420, 430, 420))

# p6 Different Forms of Water: most water we see is liquid; it takes the shape of its container
P["p6"] = svg("#e0f0f8", f'<rect width="600" height="600" fill="#e0f0f8"/><rect y="440" width="600" height="160" fill="#c9a77a"/><path d="M0 440 H600" stroke="{K}" stroke-width="6"/>'
    + jug(110, 500, 1.0) + mcup(300, 500, 1.0) + bowl(480, 520, .85))

# p7 not all water is liquid: when it gets very cold it freezes and becomes solid; solid water is ice
P["p7"] = svg("#cfe8ff", f'<rect width="600" height="600" fill="#cfe8ff"/><rect x="0" y="0" width="600" height="40" fill="#a0683a" {O4}/>' + icicles(40)
    + f'<rect y="450" width="600" height="150" fill="#9fb8d8"/><path d="M0 450 H600" stroke="{K}" stroke-width="6"/>'
    + icecube(180, 420, 1.4, -8) + icecube(330, 440, 1.2, 10) + icecube(460, 420, 1.3, -4) + icecube(260, 520, 1.0, 20) + icecube(420, 530, 1.0, -14))

# p8 much of Earth's frozen water is at the North and South Poles (penguins on the ice)
P["p8"] = svg("#d8ecff", f'<rect width="600" height="600" fill="#d8ecff"/>' + part("drift", cloud(140, 90, .5))
    + f'<path d="M-10 300 L120 230 L240 280 L380 210 L520 270 L610 240 V610 H-10 Z" fill="#f4fbff" {O}/><path d="M60 400 l80 30 M320 460 l90 -20 M200 540 l70 20" stroke="#bfe3ff" stroke-width="7"/>'
    + penguin(200, 540, .9) + penguin(330, 560, .75, flip=True) + penguin(440, 520, .6))

# p9 some of Earth's water is invisible: it is in the air; this water is a gas
P["p9"] = svg("#cfe8ff", f'<rect width="600" height="600" fill="#cfe8ff"/>' + f'<path d="M150 380 L330 150 L510 380 Z" fill="#8a9ac0" {O}/><path d="M290 202 L330 150 L370 202 L350 194 L330 208 L310 194 Z" fill="#fff" {O4}/>'
    + "".join(pine(px, 380, .5) for px in (60, 130, 470, 540)) + f'<rect y="380" width="600" height="110" fill="{WATER}" {O}/>' + ripples([(100, 420), (360, 450)])
    + f'<path d="M-10 480 Q300 460 610 480 V610 H-10 Z" fill="#8bd46a" {O}/>' + "".join(fireweed(fx, 600, .9) for fx in (70, 150, 470, 540)) + wavy_up([(220, 360), (310, 330), (400, 360)]))

# p10 Changing Water: frozen water heated melts into liquid; liquid that gets cold freezes into ice (a melting snowman)
P["p10"] = svg("#d8f2ff", f'<rect width="600" height="600" fill="#d8f2ff"/>' + sun(490, 100, 46) + f'<path d="M-10 470 Q300 450 610 470 V610 H-10 Z" fill="#8bd46a" {O}/>' + snowman_melt(270, 560, 1.0))

# p11 a puddle dries up on a hot day: the Sun's energy changes liquid water into a gas (evaporation)
P["p11"] = svg("#fff0c8", f'<rect width="600" height="600" fill="#fff0c8"/>' + sun(470, 110, 52) + f'<path d="M-10 400 Q150 330 300 380 Q450 300 610 360 V430 H-10 Z" fill="#e0a070" {O}/>'
    + f'<rect y="420" width="600" height="180" fill="#ecd29a"/><path d="M0 420 H600" stroke="{K}" stroke-width="5"/>' + puddle(280, 520, 170, 40) + wavy_up([(200, 490), (280, 470), (360, 490)]))

# p12 invisible water in the air gets cold and makes clouds; the tiny drops get bigger and fall as rain (over the desert)
P["p12"] = svg("#b8c4d4", f'<rect width="600" height="600" fill="#b8c4d4"/>' + cloud(300, 150, 2.4, "#8a96a8") + raindrops(150, 450, 220, 450, 22)
    + f'<path d="M-10 470 Q300 450 610 470 V610 H-10 Z" fill="#d9c08a" {O}/>' + saguaro(90, 560, .6) + saguaro(520, 540, .5))

# p13 Water Is Important: rain keeps plants alive, we fight fires with water, animals take baths in water
P["p13"] = svg("#d8f2ff", f'<rect width="600" height="600" fill="#d8f2ff"/>' + cloud(150, 110, 1.6, "#9aa8b8") + raindrops(60, 240, 190, 330, 12, 5)
    + f'<path d="M-10 440 Q300 420 610 440 V610 H-10 Z" fill="#8bd46a" {O}/>' + "".join(fireweed(fx, 520, .8) for fx in (80, 150, 220))
    + birdbath(420, 580, 1.0) + A.bird(420, 390, .4, "#8a7a6e", "#e8e0d4", "#5a4a40", "#ffb627", flapping=True)
    + part("drift", "".join(f'<circle cx="{dx}" cy="{dy}" r="8" fill="#9fd8ff" stroke="{K}" stroke-width="3"/>' for dx, dy in ((350, 370), (490, 360), (470, 330)))))

# p14 take care of Earth's water: polluted water makes people, plants and animals sick (murky water beside clear water)
P["p14"] = svg("#e8f0f0", f'<rect x="0" y="0" width="300" height="600" fill="#a08a5a"/><rect x="300" y="0" width="300" height="600" fill="{WATER}"/><path d="M300 0 V600" stroke="{K}" stroke-width="8"/>'
    + trash(130, 200, 1.4) + trash(200, 430, 1.1) + fish(120, 380, .5, "#9a9a8a", "#c9c9b8") + f'<path d="M150 360 q10 10 20 0" fill="none" stroke="{K}" stroke-width="4"/>'
    + fish(450, 220, .55, "#ffb627", "#ffe14a", True) + fish(420, 430, .5, "#ff7aa8", "#ffd0e0") + ripples([(340, 120), (480, 330)]) + "".join(f'<ellipse cx="{px}" cy="580" rx="30" ry="16" fill="#8a96a0" {O4}/>' for px in (340, 420, 520)))

save("earths-water", P)

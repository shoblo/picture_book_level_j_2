"""Spring Is Here — new pictures for Picture books 9th part 2.
The book is photographs, so every page is a new cartoon of spring: a kid feeling the warm sun, tulips coming up
from bulbs (a cut-away of the soil shows the round white bulbs), robins with brown grass and a nest of chicks
(make6_countryanimals.robin, make6_cityanimals.nest), a branch with buds opening into leaves and caterpillars
nibbling, a cricket (make_wecount.cricket) with "chirp" lines, mountains with melting snow and a full stream,
a bear walking out of her den (b6lib biped bear, make9_animals.den), a mother deer and fawn, a new gopher with
dirt piles and dandelions, turtles on a log in the sun (make_pets.turtle, make5_froghungry.log) and a frog
on a lily pad (make5_busypond.lilypad).
Moving parts: eyes blink, birds' wings flap, worms wiggle (tilt), caterpillars crawl (tilt), chirp lines and
ribbit lines twinkle, water and clouds drift.  The sun never moves."""
from b9blib import *

robin = borrow9("make6_countryanimals.py", ["robin"])["robin"]
nest = borrow9("make6_cityanimals.py", ["nest"])["nest"]
cricket = borrow9("make_wecount.py", ["cricket"])["cricket"]
den = borrow9("make9_animals.py", ["den"])["den"]
turtle = borrow9("make_pets.py", ["turtle"])["turtle"]
log = borrow9("make5_froghungry.py", ["log"])["log"]
lilypad = borrow9("make5_busypond.py", ["lilypad"])["lilypad"]
tulip = borrow9("make_itspring.py", ["tulip"])["tulip"]

def meadow(sky="#cfeeff", gy=450, sun_at=(510, 80), grass="#8bd46a"):
    return f'<rect width="600" height="600" fill="{sky}"/>' + (sun(*sun_at, 38) if sun_at else "") + part("drift", cloud(140, 90, .5)) + f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="{grass}" {O}/>'

def soilcut(gy=380):
    """garden soil seen from the side, with round white bulbs and roots under each shoot"""
    g = f'<rect width="600" height="600" fill="#cfeeff"/>' + sun(510, 80, 36) + f'<rect y="{gy}" width="600" height="230" fill="#8a5a34" {O}/><path d="M-10 {gy} H610" stroke="#5bbf4a" stroke-width="16"/>'
    for k, bx in enumerate((110, 240, 370, 500)):
        g += f'<ellipse cx="{bx}" cy="{gy + 110}" rx="34" ry="30" fill="#fff6e4" {O}/><path d="M{bx - 20} {gy + 140} l-10 30 M{bx} {gy + 140} v34 M{bx + 20} {gy + 140} l10 30" stroke="#e8d4b0" stroke-width="5"/>'
        g += f'<path d="M{bx} {gy + 80} V{gy - 20 - k * 30}" stroke="#3fae49" stroke-width="10"/>'
    return g

def budbranch(x, y, s=1):
    leaves = "".join(f'<path d="M{lx} {ly} q30 -40 70 -10 q-30 40 -70 10 Z" fill="#5bbf4a" {O4}/>' for lx, ly in ((60, -30), (200, -10), (330, -40)))
    buds = "".join(f'<ellipse cx="{bx}" cy="{by}" rx="12" ry="18" fill="#9bd35a" {O4}/>' for bx, by in ((140, -30), (270, -30), (400, -20)))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 Q200 -40 450 -20" fill="none" stroke="{K}" stroke-width="30" stroke-linecap="round"/>'
            f'<path d="M0 0 Q200 -40 450 -20" fill="none" stroke="#8a5a34" stroke-width="20" stroke-linecap="round"/>{leaves}{buds}</g>')

def chirps(x, y, c="#7c4dff"):
    return part("twinkle", f'<path d="M{x} {y} q14 -14 28 0 M{x + 10} {y - 24} q14 -14 28 0 M{x + 20} {y - 48} q14 -14 28 0" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>')

def snowmount(gy=420):
    return (f'<rect width="600" height="600" fill="#cfeeff"/>' + sun(520, 80, 34)
            + f'<path d="M-40 {gy} L150 120 L340 {gy} Z" fill="#9aa8c9" {O}/><path d="M150 120 L104 210 L130 200 L150 220 L172 196 L196 210 Z" fill="#ffffff" {O4}/>'
            + f'<path d="M220 {gy} L420 150 L640 {gy} Z" fill="#8a96b8" {O}/><path d="M420 150 L374 230 L400 220 L420 240 L444 216 L466 228 Z" fill="#ffffff" {O4}/>'
            + f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="#8bd46a" {O}/>'
            + part("drift", f'<path d="M150 220 Q170 320 260 {gy} Q300 500 230 610 H370 Q420 500 360 {gy} Q330 330 420 240" fill="none" stroke="#5ac8f5" stroke-width="40" stroke-linecap="round"/>'))

def gopher(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 0 Q-40 -50 0 -54 Q40 -50 70 0 Z" fill="#8a5a34" {O}/>'
            f'<ellipse cx="0" cy="-80" rx="40" ry="48" fill="#b07a4a" {O}/><circle cx="-26" cy="-124" r="10" fill="#b07a4a" {O4}/><circle cx="26" cy="-124" r="10" fill="#b07a4a" {O4}/>'
            f'<ellipse cx="-22" cy="-74" rx="18" ry="14" fill="#e0b88a"/><ellipse cx="22" cy="-74" rx="18" ry="14" fill="#e0b88a"/>'
            + part("blink", f'<circle cx="-14" cy="-100" r="6" fill="{K}"/><circle cx="14" cy="-100" r="6" fill="{K}"/>')
            + f'<rect x="-8" y="-66" width="16" height="12" fill="#ffffff" {O4}/><circle cx="0" cy="-82" r="6" fill="{K}"/></g>')

def dandelion(x, y, s=1):
    petals = "".join(f'<ellipse cx="{12 * math.cos(a):.1f}" cy="{12 * math.sin(a):.1f}" rx="12" ry="5" fill="#ffd23f" transform="rotate({a * 57.3:.0f} {12 * math.cos(a):.1f} {12 * math.sin(a):.1f})"/>' for a in [i * .52 for i in range(12)])
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-70" stroke="#3fae49" stroke-width="6"/><path d="M0 -10 q-30 -10 -40 -30 q20 0 40 20 M0 -10 q30 -10 40 -30 q-20 0 -40 20" fill="#5bbf4a" {O4}/>'
            f'<g transform="translate(0 -80)">{petals}<circle cx="0" cy="0" r="10" fill="#ffb627" {O4}/></g></g>')

def pond(sky="#cfeeff", top=330):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + sun(510, 80, 38) + f'<path d="M-10 {top} Q300 {top - 20} 610 {top} V610 H-10 Z" fill="#5ab8e6" {O}/>'
            + part("drift", "".join(f'<path d="M{x} {y} q20 -10 40 0 t40 0" fill="none" stroke="#ffffff" stroke-width="5"/>' for x, y in ((60, top + 140), (380, top + 200), (200, top + 250))))
            + "".join(f'<path d="M{rx} {top + 10} V{top - 70}" stroke="#3f8a3a" stroke-width="8"/><ellipse cx="{rx}" cy="{top - 80}" rx="8" ry="22" fill="#8a5a34"/>' for rx in (30, 60, 560)))

P = {}
# cover: tulips, a robin and a butterfly under the spring sun
P["cover"] = svg("#cfeeff", meadow() + "".join(tulip(tx, 520, .8, c) for tx, c in ((120, "#ef4b3c"), (220, "#ffd23f"), (320, "#ff5fa2"), (420, "#7c4dff")))
    + robin(500, 430, .5, flip=True) + monarch(300, 250, .5, 10))

# p3 The Warmer Days of Spring: remember the sun on the first warm day; each day grows longer and warmer
P["p3"] = svg("#cfeeff", meadow("#d8f2ff", 460, (480, 110)) + person("nina", 230, 600, .68, "happy", wave="both")
    + part("twinkle", "".join(f'<path d="M{480 + 90 * math.cos(a):.0f} {110 + 90 * math.sin(a):.0f} L{480 + 130 * math.cos(a):.0f} {110 + 130 * math.sin(a):.0f}" stroke="#ffd23f" stroke-width="6" stroke-linecap="round"/>' for a in (2.0, 2.4, 2.8))))

# p4 the plants and animals feel it grow warmer, too
P["p4"] = svg("#cfeeff", meadow() + flower(90, 470, .7, "#ff5fa2") + flower(160, 480, .6, "#ffd23f") + A.rabbit(330, 560, .5) + robin(480, 520, .45, flip=True) + monarch(250, 250, .45, -10))

# p5 The Garden: flowers send up shoots from round white bulbs; soon the garden will be filled with color
P["p5"] = svg("#cfeeff", soilcut(380) + tulip(500, 380, .9, "#ef4b3c"))

# p6 the robins are back at work: brown grass for a nest; soon they will feed wiggly worms to hungry babies
P["p6"] = svg("#cfeeff", meadow() + budbranch(-20, 300, 1.2) + nest(330, 270, 1.5, eggs=0) + robin(470, 230, .45, flip=True)
    + robin(160, 520, .45) + part("tilt", worm(240, 550, .6), "50% 100%"))

# p7 The Woods: the trees grow again; fat buds grow into big, flat leaves; caterpillars nibble on them
P["p7"] = svg("#dff3e8", f'<rect width="600" height="600" fill="#dff3e8"/>' + budbranch(-20, 330, 1.35) + part("tilt", caterpillar(240, 330, .55), "50% 100%") + part("tilt", caterpillar(420, 320, .45, "#ffd23f", "#e0a020"), "50% 100%"))

# p8 the cricket comes out from underground and rubs its wings: "chirp, chirp"
P["p8"] = svg("#e9f7e0", meadow("#e9f7e0", 430, None) + f'<ellipse cx="200" cy="520" rx="90" ry="26" fill="#5a3414" {O}/>' + cricket(330, 500, 1.7) + chirps(470, 360))

# p9 The Mountains: snow melts away; streams fill with water
P["p9"] = svg("#cfeeff", snowmount())

# p10 the bear comes out from her underground den; she is hungry
P["p10"] = svg("#cfeeff", meadow("#dff3ff", 470) + den(160, 500, 1.0) + biped(380, 600, .6, "bear", ((-80, -100), (34, -160)), "look"))

# p11 The Meadow: a baby deer drinks its mother's milk; soon it will eat soft spring grass
P["p11"] = svg("#e9f7e0", meadow("#e9f7e0") + deer(300, 560, .7) + deer(370, 590, .38, flip=True, head_down=True) + flower(100, 560, .6, "#ff5fa2"))

# p12 gophers kick up piles of brown soil and nibble on dandelion leaves
P["p12"] = svg("#e9f7e0", meadow("#e9f7e0", 440) + gopher(280, 560, 1.2) + f'<path d="M420 580 Q470 510 520 580 Z M60 580 Q110 520 160 580 Z" fill="#8a5a34" {O}/>' + dandelion(400, 560, 1.1) + dandelion(180, 570, .9))

# p13 The Pond: it's warmer at the pond; the turtles lie on a log in the sun
P["p13"] = svg("#cfeeff", pond() + log(300, 450, 380) + turtle(220, 430, .55) + turtle(380, 430, .5))

# p14 a frog sits on a water lily leaf: "ribbet, ribbet." Spring is here
P["p14"] = svg("#cfeeff", pond() + lilypad(300, 500, 160, flower=True) + frog(300, 470, .6) + chirps(400, 330, "#3fae49"))

save("spring-is-here", P)

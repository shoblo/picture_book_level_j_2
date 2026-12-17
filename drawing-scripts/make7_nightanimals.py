"""Night Animals — new pictures for Picture books 7th.
A raccoon asleep in a tree by day and out foraging by night; a big-eared fennec fox with glowing eyes; an
owl swooping on a mouse; a fruit bat hanging upside down with a fig; a nurse shark gliding over the sea
floor towards a crab; a hermit crab finding a worm on moonlit rocks; a tiger prowling under the moon; and a
child asleep in bed beside a child playing in the sun.  Borrowed: the owl
(make_birdcolors.py), the crab (make_coast.py); shark, hermit, bigcat and flybat come from the shared libs.
Moving parts: eyes blink, stars twinkle, the bat swings (tilt), wings flap, water drifts."""
from b7lib import *

owl = borrow7("make_birdcolors.py", ["owl"])["owl"]
crab = borrow7("make_coast.py", ["crab"])["crab"]

def nightsky(cid, top="#1c1640", bot="#3a2f7a", moon_at=(500, 90)):
    r = random.Random(sum(map(ord, cid)))
    return (f'<defs><linearGradient id="{cid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs><rect width="600" height="600" fill="url(#{cid})"/>'
            + part("twinkle", "".join(f'<circle cx="{r.randint(10, 590)}" cy="{r.randint(10, 360)}" r="{r.choice((2, 3))}" fill="#fff"/>' for _ in range(40)))
            + (moon(*moon_at, 40) if moon_at else ""))

def branch(y, x0=-10, x1=420):
    return f'<path d="M{x0} {y} Q{(x0 + x1) / 2} {y - 30} {x1} {y + 10}" stroke="{K}" stroke-width="40" fill="none" stroke-linecap="round"/><path d="M{x0} {y} Q{(x0 + x1) / 2} {y - 30} {x1} {y + 10}" stroke="#7a5236" stroke-width="28" fill="none" stroke-linecap="round"/>'

def fennec(x, y, s=1, flip=False):
    """a pale fennec fox with huge ears and big night eyes, sitting, feet at x,y"""
    f = -1 if flip else 1
    c, light = "#f2d3a2", "#fff4e0"
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">' + part("wag", f'<path d="M50 -20 Q140 -10 150 -80 Q120 -50 60 -50 Z" fill="{c}" {O}/><path d="M140 -70 q10 -10 10 -14" stroke="{K}" stroke-width="10" stroke-linecap="round"/>', "0% 100%")
            + f'<ellipse cx="0" cy="-70" rx="60" ry="70" fill="{c}" {O}/><ellipse cx="0" cy="-60" rx="34" ry="50" fill="{light}"/>'
            f'<path d="M-30 -10 v10 M30 -10 v10" stroke="{K}" stroke-width="18" stroke-linecap="round"/>'
            f'<path d="M-40 -170 L-120 -330 L-10 -210 Z M40 -170 L120 -330 L10 -210 Z" fill="{c}" {O} stroke-linejoin="round"/><path d="M-40 -190 L-100 -300 L-24 -214 Z M40 -190 L100 -300 L24 -214 Z" fill="#ffc2c2"/>'
            f'<ellipse cx="0" cy="-170" rx="62" ry="54" fill="{c}" {O}/><path d="M-30 -150 Q0 -110 30 -150 Q0 -128 -30 -150 Z" fill="{light}"/>'
            + part("blink", f'<circle cx="-24" cy="-178" r="15" fill="#ffd23f" stroke="{K}" stroke-width="4"/><circle cx="24" cy="-178" r="15" fill="#ffd23f" stroke="{K}" stroke-width="4"/><circle cx="-24" cy="-178" r="7" fill="{K}"/><circle cx="24" cy="-178" r="7" fill="{K}"/>', "50% 50%")
            + f'<ellipse cx="0" cy="-140" rx="9" ry="7" fill="{K}"/></g>')

def sleepy_raccoon(x, y, s=1, awake=False):
    """a raccoon lying curled up, bottom at y: grey body, a black mask band and a ringed tail; asleep unless awake"""
    rings = "".join(f'<path d="M{dx} -54 v30" stroke="#2b2b38" stroke-width="12"/>' for dx in (90, 120, 150))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M40 -40 Q120 -80 170 -40 Q140 -10 60 -14 Z" fill="#9aa0a8" {O}/>'
            f'<clipPath id="rtail{int(x)}"><path d="M40 -40 Q120 -80 170 -40 Q140 -10 60 -14 Z"/></clipPath><g clip-path="url(#rtail{int(x)})">{rings}</g>'
            f'<ellipse cx="0" cy="-40" rx="100" ry="44" fill="#9aa0a8" {O}/><circle cx="-80" cy="-84" r="16" fill="#9aa0a8" {O4}/><circle cx="-20" cy="-88" r="16" fill="#9aa0a8" {O4}/>'
            f'<ellipse cx="-50" cy="-56" rx="52" ry="40" fill="#c9ced4" {O}/><path d="M-96 -62 Q-50 -86 -4 -62 Q-4 -46 -50 -48 Q-96 -46 -96 -62 Z" fill="#2b2b38"/>'
            + (part("blink", f'<circle cx="-68" cy="-60" r="9" fill="#fff"/><circle cx="-32" cy="-60" r="9" fill="#fff"/><circle cx="-66" cy="-60" r="5" fill="{K}"/><circle cx="-30" cy="-60" r="5" fill="{K}"/>', "50% 50%") if awake
               else f'<path d="M-76 -58 q8 6 16 0 M-40 -58 q8 6 16 0" fill="none" stroke="#fff" stroke-width="4"/>')
            + f'<ellipse cx="-50" cy="-30" rx="8" ry="6" fill="{K}"/></g>')

def fig(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -26 Q26 -20 26 6 Q22 30 0 30 Q-22 30 -26 6 Q-26 -20 0 -26 Z" fill="#8a3a8a" {O4}/><path d="M0 -26 v-12" stroke="#3f8f3a" stroke-width="5"/></g>'

def hangbat(x, y, s=1):
    """a fruit bat hanging upside down from a branch at y (feet up), wings wrapped, holding a fig"""
    c, wing = "#7a5236", "#3d2f2a"
    return part("tilt", f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 0 v30 M14 0 v30" stroke="{K}" stroke-width="7"/>'
                f'<path d="M-60 30 Q-80 120 -40 200 Q0 230 40 200 Q80 120 60 30 Q0 10 -60 30 Z" fill="{wing}" {O}/><ellipse cx="0" cy="120" rx="40" ry="70" fill="{c}" {O4}/>'
                f'<circle cx="0" cy="230" r="44" fill="{c}" {O}/><path d="M-30 260 L-44 290 L-14 266 Z M30 260 L44 290 L14 266 Z" fill="{c}" {O4}/>'
                + part("blink", f'<circle cx="-16" cy="226" r="7" fill="{K}"/><circle cx="16" cy="226" r="7" fill="{K}"/>', "50% 50%")
                + f'<ellipse cx="0" cy="206" rx="12" ry="8" fill="{K}"/>' + fig(0, 160, 1.2) + '</g>', "50% 0%")

def worm_(x, y, s=1):
    return worm(x, y, s)

def kidbed(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-200" y="-130" width="30" height="140" rx="8" fill="#a8692f" {O}/><rect x="-170" y="-60" width="360" height="60" fill="#fff" {O}/>'
            f'<ellipse cx="-120" cy="-74" rx="60" ry="26" fill="#fff" {O}/></g>')

P = {}
# cover: an owl on a branch under the moon, a bat flying past and a fennec fox below
P["cover"] = svg("#1c1640", nightsky("nac") + branch(250, 300, 610) + owl(450, 240, .8) + part("flap", flybat(130, 140, .5, "#5a4a7a"), "50% 50%")
    + f'<path d="M-10 500 Q300 460 610 500 V610 H-10 Z" fill="#2f4a3a" {O}/>' + fennec(200, 580, .9))

# p3 by day the raccoon sleeps in a tree; at night it comes down to look for food (two halves)
half = lambda x, inner, bg, cid: (f'<clipPath id="{cid}"><rect x="{x}" y="10" width="285" height="580" rx="20"/></clipPath><g clip-path="url(#{cid})"><rect x="{x}" y="10" width="285" height="580" fill="{bg}"/>{inner}</g>'
                                  f'<rect x="{x}" y="10" width="285" height="580" rx="20" fill="none" {O}/>')
day = sun(100, 80, 40, True) + branch(360, -10, 300) + sleepy_raccoon(150, 348, .9) + part("drift", text(220, 200, "Z z z", 34, "#7c4dff"))
night = (f'<rect x="305" y="10" width="285" height="580" fill="#1c1640"/>' + moon(520, 80, 30) + f'<rect x="305" y="470" width="285" height="120" fill="#2f4a3a"/>'
         + bush(360, 480, .5, "#2f6f3a") + sleepy_raccoon(470, 575, .85, awake=True) + worm(380, 560, .4))
P["p3"] = svg("#fff8e8", f'<rect width="600" height="600" fill="#fff8e8"/>' + half(10, day, "#bfe6ff", "dy") + half(305, night, "#1c1640", "nt"))

# p4 special eyes, big ears, a good nose: a fennec fox listens in the desert night
P["p4"] = svg("#2a2350", nightsky("na4", "#2a2350", "#4a3f7a", (100, 90)) + f'<path d="M-10 480 Q150 430 300 470 Q450 500 610 450 V610 H-10 Z" fill="#c9a06a" {O}/>'
    + fennec(300, 590, 1.25) + part("bob", f'<path d="M120 230 q-20 30 0 60 M90 220 q-30 40 0 80" fill="none" stroke="#ffd23f" stroke-width="5"/><path d="M480 230 q20 30 0 60 M510 220 q30 40 0 80" fill="none" stroke="#ffd23f" stroke-width="5"/>'))

# p5 in the air: the owl swoops down on a mouse in the dark field
P["p5"] = svg("#1c1640", nightsky("na5") + f'<path d="M-10 470 Q300 440 610 470 V610 H-10 Z" fill="#2f4a3a" {O}/>' + "".join(f'<path d="M{x} 470 l6 -30 l6 30" fill="#3f6f4a"/>' for x in range(20, 600, 40))
    + part("flap", owl(260, 360, .9), "50% 50%") + mouse(470, 560, .6))

# p6 the fruit bat hangs upside down from a branch, eating a fig
P["p6"] = svg("#241b4a", nightsky("na6", "#241b4a", "#3d2f6a", (480, 90)) + branch(150, -10, 610) + hangbat(300, 150, 1.05) + fig(130, 210, .8) + fig(470, 230, .8)
    + f'<path d="M130 180 v-24 M470 200 v-44" stroke="{K}" stroke-width="4"/>')

# p7 in water: a nurse shark glides over the sea floor towards a crab
P["p7"] = svg("#0f2f5a", f'<rect width="600" height="600" fill="#0f2f5a"/>' + part("drift", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#7cc7ff" stroke-width="3"/>' for x, y, r in ((80, 100, 8), (120, 60, 5), (520, 140, 7), (480, 80, 5))))
    + f'<path d="M-10 480 Q300 450 610 480 V610 H-10 Z" fill="#c9a06a" {O}/>' + "".join(f'<path d="M{x} 480 q-14 -60 6 -120 M{x + 10} 480 q14 -50 -4 -100" fill="none" stroke="#3faf6a" stroke-width="8"/>' for x in (40, 540))
    + shark(260, 360, .9) + crab(470, 540, .6))

# p8 the hermit crab creeps over the moonlit rocks and finds a little worm
P["p8"] = svg("#1c1640", nightsky("na8") + f'<rect y="430" width="600" height="170" fill="#3f6fa8"/>' + rock(140, 560, 1.6, "#6a6a7a") + rock(470, 560, 1.4, "#5a5a6a")
    + hermit(300, 560, 1.4, "#ffb86b") + worm_(440, 520, .6))

# p9 on land: the tiger prowls through the jungle under the moon
P["p9"] = svg("#1c2a3a", nightsky("na9", "#1c2a3a", "#2f4a5a", (110, 90)) + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#24503a" {O4}/>' for x, y, r in ((40, 300, 90), (560, 280, 100), (300, 330, 70)))
    + f'<rect y="440" width="600" height="160" fill="#2f5a3a"/><path d="M0 440 H600" stroke="{K}" stroke-width="6"/>' + bigcat(300, 540, .95, "tiger"))

# p10 are you active at night or during the day?  one child asleep in bed at night, one out walking in the sun
night_child = (f'<rect x="10" y="10" width="285" height="580" fill="#1c1640"/>' + moon(220, 80, 28) + f'<rect x="30" y="130" width="120" height="110" fill="#3a2f7a" {O4}/>'
               + f'<rect x="20" y="400" width="24" height="150" rx="6" fill="#a8692f" {O}/><rect x="40" y="480" width="240" height="60" fill="#fff" {O}/><ellipse cx="90" cy="466" rx="48" ry="22" fill="#fff" {O}/>'
               + bust("kai", 100, 440, .36, "sleepy") + f'<rect x="40" y="480" width="240" height="90" fill="#fff" {O}/><path d="M120 452 H276 V570 H70 V480 Q90 470 120 452 Z" fill="#7c9cf0" {O}/>' + part("drift", text(200, 370, "Z z", 34, "#ffd23f")))
day_child = sun(540, 80, 34, True) + f'<rect x="305" y="470" width="285" height="120" fill="#9ad66a"/>' + runkid("mia", 450, 580, .5)
P["p10"] = svg("#fff8e8", f'<rect width="600" height="600" fill="#fff8e8"/>' + half(10, night_child, "#1c1640", "c1") + half(305, day_child, "#bfe6ff", "c2"))

save("night-animals", P)

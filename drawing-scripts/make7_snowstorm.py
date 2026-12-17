"""The Snowstorm — new pictures for Picture books 7th.
Jamal (roster jack, red bobble hat, orange puffer coat once it is cold) and his sister Isha (roster mia,
teal bobble hat, yellow coat) watch the weather change outside a blue house: windy autumn leaves, a hallway
with coat hooks, the first flakes, catching snow on their tongues, fast snow, snow up to their knees, a hard
wind, and finally warming up by a fireplace with cocoa.
Moving parts: eyes blink, snowflakes and leaves drift, the fire flickers (bob), steam drifts."""
from b7lib import *

def beanie(c, pom="#fff"):
    return (f'<path d="M-100 -30 Q-104 -128 0 -132 Q104 -128 100 -30 Z" fill="{c}" {O}/><rect x="-108" y="-46" width="216" height="30" rx="12" fill="{c}" {O4}/>'
            + "".join(f'<path d="M{dx} -44 v26" stroke="#fff" stroke-opacity=".4" stroke-width="6"/>' for dx in range(-90, 100, 24)) + f'<circle cx="0" cy="-136" r="22" fill="{pom}" {O4}/>')

TONGUE = f'<path d="M-20 34 Q0 76 20 34 Z" fill="#ff6b8a" {O4}/>'
ZIP = f'<path d="M0 -390 V-200" stroke="{K}" stroke-width="4"/><path d="M-70 -300 H70" stroke="#fff" stroke-opacity=".5" stroke-width="6"/>'

def jamal(x, y, s=.58, expr="happy", wave=False, coat=True, tongue=False):
    cols = dict(shirt="#ff8a1f" if coat else "#ffd23f", pants="#2f6fb5", shoes="#ef3b2c")
    return person("jack", x, y, s, expr, wave=wave, hat=beanie("#ef3b2c") + (TONGUE if tongue else ""), over=ZIP if coat else "", colors=cols)

def isha(x, y, s=.5, expr="happy", wave=False, coat=True, tongue=False):
    cols = dict(shirt="#ffd23f" if coat else "#ff5fa2", pants="#7a4a22", shoes="#2f9be1")
    return person("mia", x, y, s, expr, wave=wave, hat=beanie("#2ec4b6") + (TONGUE if tongue else ""), over=ZIP if coat else "", colors=cols)

def flakes(n, seed, y0=10, y1=560, big=False):
    r = random.Random(seed)
    return part("drift", "".join(f'<circle cx="{r.randint(10, 590)}" cy="{r.randint(y0, y1)}" r="{r.choice((5, 7, 9) if big else (4, 5, 6))}" fill="#fff" stroke="#bcd" stroke-width="1.5"/>' for _ in range(n)))

def leaves(n, seed):
    r = random.Random(seed)
    cols = ("#ef4b3c", "#ff8a1f", "#ffd23f", "#c9783a")
    return part("drift", "".join(f'<ellipse cx="{r.randint(20, 580)}" cy="{r.randint(20, 400)}" rx="14" ry="8" fill="{cols[i % 4]}" stroke="{K}" stroke-width="3" transform="rotate({r.randint(0, 180)} 300 300)"/>' for i in range(n)))

def bluehouse(x, y, s=1, snow=0):
    roofsnow = f'<path d="M-180 -200 L0 -330 L180 -200 Q90 -216 0 -300 Q-90 -216 -180 -200 Z" fill="#fff" {O4}/>' if snow else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-160" y="-200" width="320" height="200" fill="#5a8fd8" {O}/>'
            f'<path d="M-190 -196 L0 -330 L190 -196 Z" fill="#3d4b5c" {O}/>{roofsnow}' + "".join(f'<rect x="{wx}" y="-160" width="56" height="56" fill="#fff6b0" {O4}/>' for wx in (-130, 74))
            + f'<rect x="-30" y="-110" width="60" height="110" fill="#ef3b2c" {O4}/></g>')

def bare(x, y, s=1):
    br = "M0 0 V-220 M0 -120 L-90 -200 M0 -160 L100 -240 M0 -220 L-30 -300 M0 -220 L40 -310"
    return f'<g transform="translate({x} {y}) scale({s})"><path d="{br}" stroke="{K}" stroke-width="30" fill="none" stroke-linecap="round"/><path d="{br}" stroke="#6a4a32" stroke-width="18" fill="none" stroke-linecap="round"/></g>'

def yard(sky, ground, gy=470):
    return f'<rect width="600" height="600" fill="{sky}"/><rect y="{gy}" width="600" height="{600 - gy}" fill="{ground}"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="6"/>'

def wind(y0=140, n=3):
    return part("drift", "".join(f'<path d="M{20 + k * 70} {y0 + k * 80} q70 -26 140 0 t140 0 q26 0 26 -22 q0 -18 -18 -18" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>' for k in range(n)))

def fireplace(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-140" y="-240" width="280" height="240" fill="#c94a3a" {O}/><rect x="-160" y="-260" width="320" height="30" fill="#8a5a33" {O4}/>'
            f'<path d="M-80 0 V-140 Q0 -190 80 -140 V0 Z" fill="#2b2b38" {O4}/>'
            + part("bob", f'<path d="M-50 -10 Q-60 -80 -20 -110 Q-20 -70 0 -60 Q10 -110 40 -120 Q60 -60 50 -10 Z" fill="#ff8a1f" {O4}/><path d="M-24 -14 Q-20 -60 0 -70 Q22 -54 22 -14 Z" fill="#ffd23f"/>') + '</g>')

def mug(x, y, c="#ef3b2c"):
    return (f'<rect x="{x - 22}" y="{y - 40}" width="44" height="40" rx="8" fill="{c}" {O4}/><path d="M{x + 22} {y - 30} q16 0 16 12 q0 12 -16 12" fill="none" stroke="{K}" stroke-width="5"/>'
            + part("drift", f'<path d="M{x - 8} {y - 50} q-8 -14 0 -28 M{x + 8} {y - 50} q8 -14 0 -28" fill="none" stroke="#fff" stroke-width="5"/>'))

P = {}
# cover: both children catch snowflakes on their tongues
P["cover"] = svg("#b9cfe0", yard("#b9cfe0", "#fff", 470) + bare(80, 480, .9) + bluehouse(470, 470, .6, 1)
    + cut_below(bust("jack", 380, 330, .95, "lookup", hat=beanie("#ef3b2c") + TONGUE), 600, "c1") + cut_below(bust("mia", 170, 400, .75, "lookup", hat=beanie("#2ec4b6") + TONGUE), 600, "c2")
    + flakes(40, 1, big=True))

# p3 it is getting cold outside; the wind blows the autumn leaves
P["p3"] = svg("#cfe3f0", yard("#cfe3f0", "#9fbf5a") + bare(520, 480, 1.0) + bluehouse(250, 470, .75) + leaves(14, 3) + wind(120, 2)
    + jamal(120, 600, .55, "scared", coat=False) + isha(380, 600, .48, "scared", coat=False))

# p4 Jamal and Isha run into the house and get their coats from the hooks
P["p4"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470, None) + f'<rect x="60" y="140" width="300" height="20" rx="6" fill="#8a5a33" {O4}/>'
    + "".join(f'<path d="M{x} 160 v20 q0 12 12 12" fill="none" stroke="#5a6470" stroke-width="6"/>' for x in (100, 200, 300))
    + f'<path d="M180 180 H230 L250 320 H160 Z" fill="#ffd23f" {O}/><rect x="440" y="120" width="120" height="350" fill="#ef3b2c" {O}/><circle cx="460" cy="300" r="8" fill="#ffd23f"/>'
    + jamal(370, 600, .6, "excited", coat=True, wave=True) + isha(130, 600, .5, "excited", coat=False, wave=True))

# p5 they come back outside; white flakes begin to fall
P["p5"] = svg("#c9d6e3", yard("#c9d6e3", "#9fbf5a") + bluehouse(470, 470, .6) + bare(120, 480, .9) + flakes(16, 5)
    + jamal(250, 600, .56, "lookup", wave=True) + isha(400, 600, .48, "lookup"))

# p6 they open their mouths and catch snow on their tongues (close-up)
P["p6"] = svg("#b9cfe0", f'<rect width="600" height="600" fill="#b9cfe0"/>' + cut_below(bust("jack", 400, 300, 1.2, "lookup", hat=beanie("#ef3b2c") + TONGUE), 600, "j6")
    + cut_below(bust("mia", 160, 380, 1.0, "lookup", hat=beanie("#2ec4b6") + TONGUE), 600, "i6") + flakes(36, 6, big=True))

# p7 the snow begins to fall fast, faster and faster; Jamal makes a snowball
P["p7"] = svg("#b9cfe0", yard("#b9cfe0", "#fff", 470) + bluehouse(470, 470, .6, 1) + bare(90, 480, .8) + flakes(70, 7)
    + jamal(240, 600, .58, "excited", wave=True) + f'<circle cx="314" cy="320" r="18" fill="#fff" {O4}/>' + isha(420, 600, .48, "excited"))

# p8 the snow gets deeper and deeper: they stand in it up to their knees
drift_ = f'<path d="M-10 510 Q150 480 300 505 Q450 530 610 490 V610 H-10 Z" fill="#fff" {O}/>'
P["p8"] = svg("#c2d3e2", yard("#c2d3e2", "#fff", 440) + bluehouse(300, 440, .5, 1) + flakes(50, 8)
    + jamal(170, 560, .55, "excited", wave=True) + isha(430, 565, .47, "excited", wave=True) + drift_)

# p9 the wind blows harder; it gets colder and colder (they hug themselves and shiver)
P["p9"] = svg("#aebfd0", yard("#aebfd0", "#fff", 470) + bare(500, 480, .9) + wind(100, 3) + flakes(50, 9)
    + jamal(200, 600, .58, "scared") + isha(380, 600, .5, "scared") + part("bob", text(300, 300, "brrr!", 40, "#2f6fb5")))

# p10 they go inside; it feels good to be warm by the fire with cocoa
P["p10"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470, None) + fireplace(420, 470, .9) + f'<ellipse cx="300" cy="560" rx="240" ry="40" fill="#7c4dff" {O}/><ellipse cx="300" cy="560" rx="160" ry="26" fill="none" stroke="#3fae49" stroke-width="10"/>'
    + person("jack", 150, 600, .55, "happy", colors=dict(shirt="#ffd23f", pants="#2f6fb5", shoes="#ef3b2c"), over=mug(-92, -200))
    + person("mia", 280, 600, .48, "happy", colors=dict(shirt="#ff5fa2", pants="#7a4a22", shoes="#2f9be1"), over=mug(92, -200, "#2f9be1")))

save("the-snowstorm", P)

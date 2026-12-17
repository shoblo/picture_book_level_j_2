"""Fantastic Flying Machines — new pictures for Picture books 10th part 1 (a photo book: every picture is a new
drawing; no real aircraft, airline or person is copied).  Borrowed, unchanged: plane from vehicles.py (with
roster faces at the windows), hotair from make_goingaway.py, flybird from make_openclose.py, truck from
make7_trucking.py.
New: a side-view plane builder (jet, four-propeller or cargo plane, with spinning propellers), an old biplane,
flapping wooden wings strapped to a man, a paper with an old spiral-helicopter sketch, an early glider, a
helicopter (rescue or ambulance colours, spinning rotor), a rooftop helipad, a rescue rope and a little boat,
a blimp, a hang glider, jet trails.
Moving parts: eyes blink, rotors and propellers spin, balloons, boats and the blimp bob, wings flap, clouds and
the glider drift.  The sun never moves."""
from b10lib import *

vplane = borrow10("vehicles.py", ["plane", "head"], kid=KD.kid)["plane"]
hotair = borrow10("make_goingaway.py", ["hotair"])["hotair"]
flybird = borrow10("make_openclose.py", ["flybird"])["flybird"]
truck = borrow10("make7_trucking.py", ["truck", "cab", "wheel"])["truck"]

def sky(c="#9fd8ff", sun_at=(520, 80), clouds=((130, 90, .5), (420, 170, .4))):
    return f'<rect width="600" height="600" fill="{c}"/>' + (sun(*sun_at, 34) if sun_at else "") + "".join(part("drift", cloud(cx, cy, cs)) for cx, cy, cs in clouds)

def prop(x, y, r=40):
    return part("spin", f'<path d="M{x} {y - r} L{x} {y + r} M{x - r} {y} L{x + r} {y}" stroke="#5a5a5a" stroke-width="8" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="8" fill="#5a5a5a" {O4}/>', f"{x}px {y}px")

def airplane(x, y, s=1, kind="jet", c="#ffffff", stripe="#ef4b3c", flip=False, wheels=False):
    """side view facing right: kind jet | prop (four propellers on the wing, seen from the side as two) | cargo | fighter"""
    f = -1 if flip else 1
    body = (f'<path d="M-220 -20 Q-230 -60 -180 -60 H160 Q230 -60 240 -20 Q230 20 160 20 H-180 Q-220 20 -220 -20 Z" fill="{c}" {O}/>'
            if kind != "fighter" else f'<path d="M-200 -10 L-160 -40 H120 L240 -10 L120 14 H-180 Z" fill="#9aa6b2" {O}/>')
    if kind == "cargo":
        body = f'<path d="M-230 -10 Q-230 -90 -150 -90 H120 Q250 -90 250 -10 Q240 30 140 30 H-180 Q-230 30 -230 -10 Z" fill="#8a96a0" {O}/>'
    tail = f'<path d="M-180 -56 L-230 -150 H-190 L-120 -60 Z" fill="{stripe if kind != "fighter" else "#9aa6b2"}" {O}/>'
    wing = f'<path d="M-40 0 L60 0 L-20 90 H-80 Z" fill="#c9ced6" {O}/>'
    wins = "".join(f'<circle cx="{wx}" cy="-28" r="9" fill="#cfeaff" {O4}/>' for wx in range(-150, 150, 34)) if kind in ("jet", "prop") else ""
    cock = f'<path d="M190 -50 Q215 -46 226 -28 H190 Z" fill="#2f4f6f" {O4}/>' if kind != "fighter" else f'<path d="M90 -36 Q130 -60 170 -24 H100 Z" fill="#2f4f6f" {O4}/>'
    eng = (f'<rect x="-40" y="40" width="80" height="34" rx="16" fill="#9aa6b2" {O4}/>' if kind in ("jet", "cargo") else "")
    props = (prop(70, 60, 46) + f'<ellipse cx="40" cy="60" rx="34" ry="16" fill="#9aa6b2" {O4}/>' if kind == "prop" else "")
    gear = f'<path d="M-120 {30 if kind == "cargo" else 20} V70 M120 {30 if kind == "cargo" else 20} V70" stroke="{K}" stroke-width="8"/><circle cx="-120" cy="74" r="16" fill="#3a3a3a" {O4}/><circle cx="120" cy="74" r="16" fill="#3a3a3a" {O4}/>' if wheels else ""
    flame = f'<path d="M-200 -10 L-280 -24 L-260 -10 L-290 4 Z" fill="#ff8a1f" {O4}/>' if kind == "fighter" else ""
    stripe_ = f'<path d="M-200 0 H200" stroke="{stripe}" stroke-width="8"/>' if kind in ("jet", "prop") else ""
    return f'<g transform="translate({x} {y}) scale({f * s} {s})">{gear}{flame}{tail}{body}{stripe_}{wins}{cock}{wing}{eng}{props}</g>'

def biplane(x, y, s=1):
    struts = "".join(f'<path d="M{sx} -70 V0" stroke="{K}" stroke-width="5"/>' for sx in (-120, -40, 40, 120))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-170" y="-84" width="340" height="16" rx="6" fill="#f2ead8" {O4}/>{struts}'
            f'<rect x="-170" y="-6" width="340" height="16" rx="6" fill="#f2ead8" {O4}/><path d="M-60 0 H60 L50 20 H-50 Z" fill="#c9a77a" {O4}/>'
            f'<path d="M-170 0 L-240 -10 M-170 0 L-240 20" stroke="{K}" stroke-width="4"/><rect x="-270" y="-24" width="40" height="44" fill="#f2ead8" {O4}/>'
            + prop(180, 0, 36) + '</g>')

def helicopter(x, y, s=1, c="#ef4b3c", c2="#ffffff", flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({f * s} {s})"><path d="M-60 -10 L-230 -30 V-60 H-200 L-180 -34 L-50 -40 Z" fill="{c}" {O}/>'
            f'<ellipse cx="20" cy="-30" rx="110" ry="70" fill="{c}" {O}/><path d="M40 -90 Q120 -86 126 -30 H40 Z" fill="#cfeaff" {O4}/><path d="M-80 -10 H100" stroke="{c2}" stroke-width="12"/>'
            f'<path d="M-50 40 L-60 70 M70 40 L80 70 M-100 70 H130" stroke="{K}" stroke-width="8" stroke-linecap="round"/><rect x="0" y="-116" width="20" height="20" fill="#5a5a5a" {O4}/>'
            + part("spin", f'<path d="M-170 -118 H190" stroke="#3a3a3a" stroke-width="10" stroke-linecap="round"/>', "10px -118px")
            + part("spin", f'<path d="M-215 -78 V-12 M-248 -45 H-182" stroke="#3a3a3a" stroke-width="6" stroke-linecap="round"/>', "-215px -45px") + '</g>')

def blimp(x, y, s=1):
    return part("bob", f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="230" ry="80" fill="#f2f2ea" {O}/><path d="M-226 -10 Q0 -60 226 -10 Q0 30 -226 -10 Z" fill="#2f6fd0"/>'
                f'<ellipse cx="0" cy="0" rx="230" ry="80" fill="none" {O}/><path d="M-200 -20 L-270 -80 V80 L-200 20 Z" fill="#2f6fd0" {O}/><rect x="-40" y="70" width="90" height="36" rx="12" fill="#f2f2ea" {O}/>'
                + "".join(f'<circle cx="{wx}" cy="88" r="8" fill="#cfeaff" {O4}/>' for wx in (-20, 6, 32)) + '</g>')

def hangglider(x, y, s=1, who="dad"):
    return part("drift", f'<g transform="translate({x} {y}) scale({s})"><path d="M-220 0 L0 -90 L220 0 Q0 -30 -220 0 Z" fill="#ef4b3c" {O}/><path d="M-110 -45 L0 -90 L110 -45 Q0 -60 -110 -45 Z" fill="#ffd23f"/>'
                f'<path d="M0 -60 L0 60 M-60 80 L0 30 L60 80 Z" fill="none" stroke="{K}" stroke-width="5"/>'
                f'<g transform="translate(0 110) rotate(90)">{person(who, 0, 0, .25, "excited")}</g></g>')

def flapwings(who, x, y, s):
    wing = lambda sx: f'<path d="M{sx * 60} -400 L{sx * 400} -560 L{sx * 440} -300 L{sx * 80} -260 Z" fill="#c98a4b" {O}/>' + "".join(f'<path d="M{sx * 80} -380 L{sx * (300 + 40 * k)} {-520 + 80 * k}" stroke="#8a5a34" stroke-width="6"/>' for k in range(3))
    return person(who, x, y, s, "excited", over=part("flap", wing(-1), "100% 100%") + part("flapR", wing(1), "0% 100%"))

def sketchpaper(x, y, s=1):
    rings = "".join(f'<ellipse cx="0" cy="{-40 - k * 18}" rx="{120 - k * 18}" ry="22" fill="none" stroke="#8a6a3a" stroke-width="4"/>' for k in range(4))
    return (f'<g transform="translate({x} {y}) scale({s}) rotate(-4)"><rect x="-170" y="-170" width="340" height="250" fill="#f2e2b0" {O}/>{rings}'
            f'<path d="M0 -110 V40 M-60 40 H60 L40 0 H-40 Z" fill="none" stroke="#8a6a3a" stroke-width="4"/></g>')

def glider(x, y, s=1):
    return part("drift", f'<g transform="translate({x} {y}) scale({s})"><path d="M-200 0 Q0 -50 200 0 Q0 -20 -200 0 Z" fill="#f2ead8" {O}/><path d="M0 -14 L-60 60 H60 Z" fill="none" stroke="{K}" stroke-width="5"/>'
                f'<path d="M-30 60 L-150 70 L-200 40" fill="none" stroke="{K}" stroke-width="5"/><path d="M-200 40 L-230 10 V60 Z" fill="#f2ead8" {O4}/><circle cx="0" cy="34" r="16" fill="#f2c9a0" {O4}/></g>')

def sea(y=430):
    return f'<rect y="{y}" width="600" height="{620 - y}" fill="#2f86d0" {O}/>' + part("bob", "".join(f'<path d="M{x} {y + 40 + (x % 3) * 40} q20 -10 40 0" fill="none" stroke="#ffffff" stroke-width="5" opacity=".7"/>' for x in range(20, 600, 90)))

def boat(x, y, s=1):
    return part("bob", f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 0 H70 L50 34 H-50 Z" fill="#ffd23f" {O}/></g>')

def trails(pts):
    return "".join(f'<path d="M{x} {y} L{x - 260} {y + 120}" stroke="#ffffff" stroke-width="12" stroke-linecap="round" opacity=".85"/>' for x, y in pts)

def town(gy=470):
    return skyline(gy, seed=7) + f'<rect y="{gy}" width="600" height="{620 - gy}" fill="#9aa6b2" {O}/>'

def dunes():
    return f'<path d="M-10 470 Q150 400 300 460 Q450 400 610 450 V610 H-10 Z" fill="#f2d9a0" {O}/>'

P = {}
# cover: a plane, a balloon and a helicopter in the sky
P["cover"] = svg("#9fd8ff", sky() + hotair(470, 380, .55) + airplane(230, 160, .8) + helicopter(200, 450, .8))

# p3 Introduction. What if you could fly like a bird? Where would you go? What would you see?
P["p3"] = svg("#9fd8ff", sky() + f'<path d="M-10 520 Q300 420 610 520 V610 H-10 Z" fill="#8bd46a" {O}/>' + flybird(380, 180, .8, "#ffffff") + flybird(480, 250, .6, "#ffffff")
    + person("kai", 220, 600, .62, "excited", wave=True))

# p4 People always wanted to fly. Some made wings out of wood. One artist drew a plan for a helicopter hundreds of years ago!
P["p4"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/><rect y="470" width="600" height="140" fill="#c9a77a" {O}/>' + flapwings("uncle", 180, 600, .5) + sketchpaper(430, 330, .8))

# p5 History of Flight. Two brothers made the first hot-air balloon. Other people built strange gliders.
P["p5"] = svg("#9fd8ff", sky() + f'<path d="M-10 520 Q300 460 610 520 V610 H-10 Z" fill="#8bd46a" {O}/>' + hotair(170, 330, .65) + glider(430, 260, .8))

# p6 Airplanes use engines to stay in the air. The Wright brothers built the first airplane that worked.
P["p6"] = svg("#dfeef6", sky("#dfeef6") + dunes() + biplane(300, 300, 1) + person("ben", 500, 600, .4, "excited"))

# p7 Airplanes have changed a lot since the early days of flight. Now, large planes can carry your family on vacation.
P["p7"] = svg("#9fd8ff", sky() + vplane(300, 320, 1.1, faces=[(ROSTER[w][0], ROSTER[w][1]) for w in ("mom", "kai", "zoe", "dad")]))

# p8 Some planes today use strong jet engines. They help planes fly high and fast.
P["p8"] = svg("#2f6fd0", sky("#2f6fd0", None, ((150, 500, .4),)) + trails([(470, 210), (430, 250)]) + airplane(380, 220, .75, "jet", flip=True) + airplane(150, 430, .55, "fighter"))

# p9 Planes that fly low or slow often use propeller engines. Propeller blades spin like a fan's blades.
P["p9"] = svg("#9fd8ff", sky() + airplane(300, 300, 1, "prop", "#f2f2ea", "#2f6fd0"))

# p10 Planes carry things quickly over long distances. Planes carry cargo all around the world.
P["p10"] = svg("#9fd8ff", sky() + f'<rect y="440" width="600" height="170" fill="#9aa6b2" {O}/>' + airplane(360, 360, .9, "cargo", wheels=True) + truck(120, 560, .5))

# p11 Helicopters. They can fly in any direction, take off straight up and land almost anywhere.
P["p11"] = svg("#9fd8ff", sky() + town(520) + f'<rect x="160" y="330" width="300" height="290" fill="#8a96a0" {O}/><ellipse cx="310" cy="330" rx="120" ry="20" fill="#5a6a7a" {O4}/>'
    + text(310, 340, "H", 30, "#ffffff") + helicopter(310, 230, .8, "#ef4b3c", "#ffffff"))

# p12 Flying in a helicopter saves time. Helicopters quickly help people who are lost or hurt.
P["p12"] = svg("#9fd8ff", sky(sun_at=(80, 80), clouds=((470, 90, .5),)) + sea(400) + helicopter(320, 180, .8, "#ef6f1f", "#ffffff", flip=True) + f'<path d="M330 240 V470" stroke="{K}" stroke-width="4"/>' + boat(330, 490, .8))

# p13 Blimps and Balloons. Hot-air balloons are quiet. They are pushed by the wind. You can't steer them.
P["p13"] = svg("#9fd8ff", sky() + f'<path d="M-10 540 Q300 480 610 540 V610 H-10 Z" fill="#8bd46a" {O}/>' + hotair(150, 250, .5) + hotair(430, 330, .6) + hotair(320, 120, .3))

# p14 Blimps are like long balloons. Blimps have engines and are steered by pilots. Have you seen a blimp?
P["p14"] = svg("#9fd8ff", sky() + town(520) + blimp(300, 260, 1))

# p15 Other Ways to Fly. A hang glider drifts on a breeze. A balloon can take you for a ride. Airplanes fly everywhere.
P["p15"] = svg("#9fd8ff", sky() + sea(460) + f'<path d="M-10 460 L120 360 L220 460 Z" fill="#c9a06a" {O}/>' + hangglider(330, 260, .9) + hotair(470, 200, .3) + airplane(150, 120, .3))

save("fantastic-flying-machines", P)

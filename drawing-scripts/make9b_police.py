"""Police Officers — new pictures for Picture books 9th part 2 (the Level H reading of this book).
The friendly officers, hats, car, magnifier, notepad and boat come from the 6th site's version
(make6_police.py, borrowed, not changed), but the scenes are new: a town square with officers greeting people,
a calm officer listening to a worried neighbour, a training class with a law book, a first-aid lesson and a
target board (no guns are drawn), a uniform rack in blue, tan and green, a row of officers in the four kinds of
hat, a street with an officer on foot, a car and a new motorcycle, a park with an officer on a horse and one on
a bike, a new helicopter (its rotor only tilts, it never spins) and the boat, a crossing with an officer
directing traffic and a speed sign, and an officer kneeling to help a lost boy find his dad.
Moving parts: eyes blink, lights twinkle, the horse's tail wags, the rotor tilts, waves drift, car and bike and
motorcycle wheels spin.  The sun never moves."""
from b9blib import *

_P = borrow9("make6_police.py", ["campaignhat", "motohelmet", "ballcap", "officer", "policecar", "magnifier", "notepad", "policeboat", "BLUE", "TAN", "GREEN"])
campaignhat, motohelmet, ballcap, officer, policecar, notepad, policeboat = (_P[k] for k in ("campaignhat", "motohelmet", "ballcap", "officer", "policecar", "notepad", "policeboat"))
BLUE, TAN, GREEN = "#2f4f9a", "#c9a77a", "#4f7a3a"
RIDE_CUT = 392   # the rider on the horse is clipped where the horse's back is, so his legs never show through it

def town(sky="#cfeeff", gy=470, sun_at=(520, 80)):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + (sun(*sun_at, 36) if sun_at else "") + part("drift", cloud(140, 90, .5))
            + building(10, gy, 160, 250, "#f2c98a") + building(430, gy, 170, 280, "#9ab0d0") + f'<rect y="{gy}" width="600" height="140" fill="#d7dde3" {O}/>')

def heli(x, y, s=1):
    """a police helicopter; the rotor tilts a little (it never spins)"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M60 -40 H210 L230 -80 H250 L240 -20 H60 Z" fill="{BLUE}" {O}/>'
            f'<ellipse cx="0" cy="-40" rx="110" ry="66" fill="{BLUE}" {O}/><path d="M-96 -56 Q-70 -98 -10 -98 V-40 H-104 Z" fill="#cfeaff" {O4}/>'
            f'<path d="M-70 36 H90 M-40 10 V36 M60 10 V36" stroke="{K}" stroke-width="8"/><path d="M0 -106 V-126" stroke="{K}" stroke-width="10"/>'
            + part("tilt", f'<path d="M-170 -130 H170" stroke="{K}" stroke-width="12" stroke-linecap="round"/>', "50% 50%")
            + part("twinkle", f'<circle cx="0" cy="22" r="10" fill="#ef3b2c" {O4}/>') + '</g>')

def motorbike(x, y, s=1, rider=""):
    w = lambda cx: part("spin", f'<circle cx="{cx}" cy="0" r="44" fill="#2b2b2b" {O}/><circle cx="{cx}" cy="0" r="16" fill="#c9ced6"/>', f"{cx}px 0px")
    return (f'<g transform="translate({x} {y}) scale({s})">{w(-110)}{w(110)}<path d="M-110 0 L-40 -70 H60 L110 0" fill="none" stroke="{K}" stroke-width="12"/>'
            f'<path d="M-70 -70 Q0 -120 70 -70 Z" fill="#ffffff" {O}/><path d="M60 -70 L90 -120 H120" fill="none" stroke="{K}" stroke-width="10"/>'
            + part("twinkle", f'<rect x="-30" y="-110" width="26" height="16" rx="4" fill="#2f9be1" {O4}/>') + f'{rider}</g>')

def targetboard(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-8" y="0" width="16" height="120" fill="#8a5a34" {O4}/>'
            + "".join(f'<circle cx="0" cy="-30" r="{r}" fill="{c}" {O4}/>' for r, c in ((90, "#ffffff"), (66, "#ef3b2c"), (42, "#ffffff"), (18, "#ef3b2c"))) + '</g>')

def lawbook(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 L-110 -20 V-140 L0 -120 Z" fill="#ffffff" {O}/><path d="M0 0 L110 -20 V-140 L0 -120 Z" fill="#ffffff" {O}/>'
            + "".join(f'<path d="M{sx * 20} {-100 + k * 20} l{sx * 70} -12" stroke="#9fb0c8" stroke-width="5"/>' for sx in (-1, 1) for k in range(4))
            + f'<path d="M-112 -16 L0 6 L112 -16 V-6 L0 16 L-112 -6 Z" fill="#7a4a24" {O4}/></g>')

def bandage(hx, hy):
    return f'<g transform="translate({hx} {hy}) rotate(-30)"><rect x="-40" y="-14" width="80" height="28" rx="12" fill="#f2d3a6" {O4}/><rect x="-14" y="-14" width="28" height="28" fill="#ffe8c8"/></g>'

def rack(x, y):
    hang = lambda hx, c: f'<path d="M{hx} {y} l-10 18 h20 Z" fill="none" stroke="{K}" stroke-width="4"/><path d="M{hx - 50} {y + 20} H{hx + 50} L{hx + 40} {y + 180} H{hx - 40} Z" fill="{c}" {O}/><path d="M{hx} {y + 20} V{y + 180}" stroke="{K}" stroke-width="4"/><circle cx="{hx + 22}" cy="{y + 60}" r="10" fill="#ffd23f" {O4}/>'
    return f'<path d="M{x - 220} {y} H{x + 220}" stroke="{K}" stroke-width="12" stroke-linecap="round"/>' + hang(x - 140, BLUE) + hang(x, TAN) + hang(x + 140, GREEN)

def speedsign(x, y):
    return (f'<rect x="{x - 6}" y="{y - 200}" width="12" height="200" fill="#8a96a0" {O4}/><rect x="{x - 50}" y="{y - 290}" width="100" height="110" rx="8" fill="#ffffff" {O}/>'
            f'<text x="{x}" y="{y - 216}" text-anchor="middle" font-size="46" fill="#2b2118" {FONT}>30</text>')

def crossing(gy=430):
    return (f'<rect y="{gy}" width="600" height="180" fill="#6a6f78" {O}/>' + "".join(f'<rect x="{x}" y="{gy + 60}" width="40" height="110" fill="#ffffff"/>' for x in range(150, 470, 70)))

P = {}
# cover: two friendly officers beside their police car
P["cover"] = svg("#cfeeff", town("#cfeeff") + policecar(300, 560, .9) + officer("uncle", 110, 600, .6, BLUE, wave=True) + officer("aunt", 490, 600, .58, BLUE))

# p3 Introduction: around the world, police officers help people, keep them safe, make sure people follow laws and solve crimes
P["p3"] = svg("#d8f2ff", town("#d8f2ff") + officer("dad", 160, 600, .64, BLUE, wave=True) + person("nina", 300, 600, .4, "happy", wave=True)
    + officer("aunt", 450, 600, .6, BLUE, over=notepad(-92, -226)))

# p4 Becoming a Police Officer: care about people, solve problems and stay calm at all times
P["p4"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/><rect y="470" width="600" height="140" fill="#c9a77a" {O}/>'
    + officer("uncle", 170, 600, .7, BLUE, expr="smile") + person("grandpa", 420, 600, .66, "sorry") + heart(300, 160, .7))

# p5 some officers train at special schools: they learn about laws, to be safe, and to help people who are hurt
P["p5"] = svg("#e8f0ff", f'<rect width="600" height="600" fill="#e8f0ff"/><rect y="470" width="600" height="140" fill="#c9a77a" {O}/>'
    + lawbook(160, 300, 1.0) + targetboard(470, 330, .8) + officer("mom", 160, 600, .5, BLUE, hat="", over=bandage(92, -226))
    + person("ben", 320, 600, .4, "smile", over=bandage(-92, -226)) + officer("dad", 480, 600, .5, BLUE, hat=""))

# p6 Police Uniforms: many are dark blue, but in some countries they are tan or green
P["p6"] = svg("#fff6e8", f'<rect width="600" height="600" fill="#fff6e8"/><rect y="470" width="600" height="140" fill="#c9a77a" {O}/>' + rack(300, 90)
    + officer("aunt", 110, 600, .46, BLUE) + officer("uncle", 300, 600, .48, TAN, hat=campaignhat("#8a5a33")) + officer("dad", 490, 600, .48, GREEN, hat=ballcap(GREEN)))

# p7 small hats, big hats for troopers and rangers, helmets and baseball caps
P["p7"] = svg("#e8f6ff", f'<rect width="600" height="600" fill="#e8f6ff"/>' + "".join(f'<g transform="translate({x} {y}) scale(.7)">{h}</g>' for x, y, h in
    ((150, 230, policecap()), (450, 230, campaignhat()), (150, 470, motohelmet()), (450, 470, ballcap(BLUE)))))

# p8 the pictures show some of the hats police officers wear
P["p8"] = svg("#fff1d6", f'<rect width="600" height="600" fill="#fff1d6"/><rect y="470" width="600" height="140" fill="#c9a77a" {O}/>'
    + officer("uncle", 90, 600, .5, TAN, hat=campaignhat()) + officer("dad", 230, 600, .5, BLUE, hat=motohelmet()) + officer("aunt", 370, 600, .5, BLUE, hat=ballcap(BLUE))
    + officer("mom", 510, 600, .5, BLUE))

# p9 How Police Officers Get Around: some walk, others ride in cars, some ride motorcycles
P["p9"] = svg("#cfeeff", town("#cfeeff", 430) + officer("aunt", 70, 540, .4, BLUE) + policecar(250, 530, .55)
    + motorbike(440, 570, .55) + officer("uncle", 545, 590, .42, BLUE, hat=motohelmet()))

# p10 some ride horses or bicycles, some fly in helicopters, and some ride in boats
P["p10"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + heli(420, 150, .6) + f'<rect y="300" width="250" height="310" fill="#8bd46a" {O}/><rect x="250" y="300" width="360" height="310" fill="#5ac8f5" {O}/>'
    + part("drift", "".join(f'<path d="M{x} {y} q20 -10 40 0 t40 0" fill="none" stroke="#ffffff" stroke-width="5"/>' for x, y in ((300, 360), (450, 420), (320, 580))))
    + f'<clipPath id="rd"><rect x="0" y="0" width="600" height="{RIDE_CUT}"/></clipPath><g clip-path="url(#rd)">{officer("dad", 120, 440, .32, BLUE, hat=campaignhat())}</g>'
    + horse(120, 470, .5) + V.bike(130, 575, .4) + policeboat(430, 520, .7))

# p11 How Police Officers Help People: they stop crimes, some direct traffic, and they stop speeders
P["p11"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + sun(520, 80, 34) + crossing(430) + speedsign(80, 430)
    + officer("aunt", 300, 560, .55, BLUE, wave=True) + policecar(470, 600, .5))

# p12 others help lost children find their parents; what other ways do police officers help people?
P["p12"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/>' + tree(520, 450, .6) + f'<path d="M-10 450 Q300 430 610 450 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + officer("mom", 200, 600, .6, BLUE) + person("leo", 330, 600, .36, "sorry") + person("papa", 500, 600, .56, "happy", wave=True))

save("police-officers", P)

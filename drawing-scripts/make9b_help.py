"""The Day I Needed Help — new pictures for Picture books 9th part 2.
The storyteller is roster boy Sam; Mom and Dad are the roster grown-ups.  Goldie is a golden search dog
(b3lib.sniffer with make8_dogsatwork's gold coat) in an orange vest; the rescuer is a roster grown-up in a big
blue jacket.  New props: a woods trail with a picnic blanket and basket, a big blue butterfly (b5lib.monarch in
blue), a tree root to trip on, a dusk sky, a stretcher carried by two ambulance workers, an ambulance, an air
splint on the ankle, a hospital room, the doctor (make7_community.doctor), a nurse and an X-ray picture of a foot.
Nothing gory is drawn: the sprain is just a puffy, slightly pink ankle.
Moving parts: eyes blink, the butterfly flaps (flutter by the page), the dog's tail wags, ambulance lights
twinkle, its wheels spin, leaves drift.  The sun never moves."""
from b9blib import *

doctor = borrow9("make7_community.py", ["doctor"])["doctor"]
ME = "sam"
GOLD = ("#e0a84a", "#b8742a")
JACKET = dict(shirt="#2f6fd0", pants="#3d4b5c")

def goldie(x, y, s=.5, flip=False, vest=True):
    g = sniffer(0, 0, 1, False, c=GOLD[0], patch=GOLD[1])
    if vest:
        g += f'<path d="M-60 -150 Q0 -170 60 -150 L60 -96 Q0 -80 -60 -96 Z" fill="#ff8a1f" {O4}/><path d="M-60 -124 H60" stroke="#ffffff" stroke-width="8"/>'
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{g}</g>'

def woods(sky="#d8f2ff", gy=470, sun_at=(300, 70), dusk=False):
    if dusk:
        sky = "#3a3a7a"
    trees = "".join(f'<rect x="{tx}" y="{gy - 330}" width="40" height="330" fill="#8a5a34" {O}/>' for tx in (20, 540))
    canopy = blob([(40, gy - 340, 90), (160, gy - 380, 70), (440, gy - 380, 70), (560, gy - 340, 90)], "#3f9a3a" if not dusk else "#2a5a3a", w=6)
    g = f'<rect width="600" height="600" fill="{sky}"/>' + ("" if dusk or not sun_at else sun(*sun_at, 34)) + trees + canopy
    g += f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="{"#7cbf5a" if not dusk else "#3f6a3a"}" {O}/>'
    g += f'<path d="M180 610 Q260 520 300 {gy} H350 Q330 540 430 610 Z" fill="{"#d9c7a0" if not dusk else "#8a7a5a"}" {O}/>'
    if dusk:
        g += moon(300, 90, 30) + part("twinkle", stars([(200, 60, .5), (420, 100, .5)], "#fff36b"))
    return g

def blanket(x, y, s=1):
    checks = "".join(f'<rect x="{-150 + i * 50}" y="{-40 + j * 40}" width="25" height="40" fill="#ef4b3c"/>' for i in range(6) for j in range(2))
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-150" y="-40" width="300" height="80" fill="#ffffff" {O}/>{checks}<rect x="-150" y="-40" width="300" height="80" fill="none" {O}/></g>'

def root(x, y):
    return f'<path d="M{x - 80} {y} Q{x - 20} {y - 50} {x + 40} {y - 10} Q{x + 80} {y + 10} {x + 110} {y - 6}" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M{x - 80} {y} Q{x - 20} {y - 50} {x + 40} {y - 10} Q{x + 80} {y + 10} {x + 110} {y - 6}" fill="none" stroke="#8a5a34" stroke-width="12" stroke-linecap="round"/>'

def lying(who, x, y, s=.5, expr="sorry", splint=False):
    """the storyteller lying on his back (head at the left), x = feet end, y = the ground"""
    body = person(who, 0, 0, 1, expr)
    sp = f'<rect x="-50" y="-30" width="100" height="70" rx="26" fill="#cfeeff" fill-opacity=".85" stroke="{K}" stroke-width="5"/>' if splint else f'<ellipse cx="-36" cy="-14" rx="30" ry="22" fill="#f4b3a8" {O4}/>'
    return f'<g transform="translate({x} {y - 104 * s}) scale({s}) rotate(-90)">{body}<g transform="rotate(90)">{sp}</g></g>'

def stretcher(x, y, s=1, rider=""):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-220 -40 H230" stroke="{K}" stroke-width="12"/><rect x="-200" y="-60" width="400" height="26" rx="10" fill="#ef4b3c" {O}/>'
            f'{rider}</g>')

def ambulance(x, y, s=1):
    w = lambda cx: part("spin", f'<circle cx="{cx}" cy="0" r="40" fill="#2b2b2b" {O}/><circle cx="{cx}" cy="0" r="14" fill="#c9ced6"/>', f"{cx}px 0px")
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-230" y="-230" width="300" height="200" rx="14" fill="#ffffff" {O}/><path d="M70 -170 H170 L220 -100 V-30 H70 Z" fill="#ffffff" {O}/>'
            f'<path d="M90 -160 H160 L196 -110 H90 Z" fill="#cfeaff" {O4}/><path d="M-230 -110 H220" stroke="#ef3b2c" stroke-width="16"/>'
            f'<path d="M-110 -200 V-140 M-140 -170 H-80" stroke="#ef3b2c" stroke-width="18"/>'
            + part("twinkle", f'<rect x="20" y="-256" width="44" height="26" rx="6" fill="#ef3b2c" {O4}/>') + f'<rect x="-40" y="-256" width="44" height="26" rx="6" fill="#2f9be1" {O4}/>' + w(-150) + w(130) + '</g>')

def hospital(wall="#e8f6ff"):
    return f'<rect width="600" height="600" fill="{wall}"/><rect y="470" width="600" height="140" fill="#c9d3df" {O}/><rect x="380" y="70" width="180" height="140" rx="10" fill="#cfeaff" {O}/><path d="M470 70 V210 M380 140 H560" stroke="#ffffff" stroke-width="8"/>'

def hospbed(x, y, s=1, rider=""):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-230 0 V-150 M230 0 V-110" stroke="#9aa3ad" stroke-width="16"/><rect x="-230" y="-120" width="460" height="40" rx="10" fill="#ffffff" {O}/>'
            f'{rider}<rect x="-230" y="-100" width="460" height="30" rx="10" fill="#7cc7ff" {O}/></g>')

def xray(x, y, s=1):
    bones = "".join(f'<path d="M{bx} -110 V-30" stroke="#ffffff" stroke-width="12" stroke-linecap="round"/>' for bx in (-40, -16, 8, 32)) + '<path d="M-60 -30 Q0 20 60 -30" fill="none" stroke="#ffffff" stroke-width="14"/><path d="M-20 -110 V-200 M20 -110 V-200" stroke="#ffffff" stroke-width="18"/>'
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-110" y="-230" width="220" height="270" rx="10" fill="#1c2a4a" {O}/>{bones}</g>'

P = {}
# cover: the storyteller hugs Goldie the search dog
P["cover"] = svg("#d8f2ff", woods() + goldie(370, 590, .7, flip=True) + person(ME, 180, 600, .62, "excited", wave="both"))

# p3 Mom, Dad and I like to walk in the woods, find new trails and new places to picnic
P["p3"] = svg("#d8f2ff", woods() + blanket(460, 560, .6) + basket(500, 530, .6) + person("mom", 150, 600, .56, "happy") + person(ME, 270, 600, .42, "happy", wave=True) + person("dad", 390, 600, .58, "happy"))

# p4 I walk down a trail after lunch and see a big blue butterfly: "Look!" Mom and Dad don't hear me
P["p4"] = svg("#d8f2ff", woods() + blanket(500, 520, .4) + person("mom", 470, 520, .3, "smile") + person("dad", 540, 520, .32, "smile")
    + monarch(340, 170, .7, -10, "#2f9be1") + person(ME, 190, 600, .6, "excited", wave=True))

# p5 this butterfly is beautiful; I'll follow it; which way is it going? Oops! I tripped!
P["p5"] = svg("#d8f2ff", woods() + root(260, 580) + monarch(460, 200, .6, 20, "#2f9be1")
    + f'<g transform="translate(330 560) rotate(50)">{person(ME, 0, 0, .5, "scared", wave="both")}</g>')

# p6 the sky looks dark; have I been asleep? I tripped and fell; I see a man in a big blue jacket
P["p6"] = svg("#3a3a7a", woods(dusk=True) + lying(ME, 320, 600, .45, "sleepy") + person("uncle", 480, 600, .6, "happy", colors=JACKET))

# p7 "Your mom and dad called Search and Rescue. They let Goldie smell your jacket. Goldie followed your smell."
P["p7"] = svg("#3a3a7a", woods(dusk=True) + f'<rect x="60" y="430" width="90" height="70" rx="14" fill="#ff5fa2" {O4} transform="rotate(-10 105 465)"/>' + goldie(260, 600, .55)
    + person("uncle", 440, 600, .66, "smile", colors=JACKET, wave=True))

# p8 the ambulance team finds us; they put me on a stretcher and carry me to the ambulance; Goldie comes too
carrier = lambda x: person("dad" if x < 300 else "aunt", x, 600, .5, "happy", colors=dict(shirt="#ef3b2c", pants="#3d4b5c"))
P["p8"] = svg("#3a3a7a", woods(dusk=True) + carrier(110) + carrier(490) + stretcher(300, 500, .9, lying(ME, 190, -40, .32, "smile")) + goldie(300, 600, .35))

# p9 my ankle looks big; the ambulance man puts an air splint round it: "We'll ride to the hospital"
P["p9"] = svg("#2a2e5e", f'<rect width="600" height="600" fill="#2a2e5e"/>' + moon(520, 80, 30) + f'<rect y="470" width="600" height="140" fill="#5a5f6a" {O}/>' + ambulance(420, 480, .6)
    + stretcher(200, 580, .7, lying(ME, 190, -40, .34, "smile", splint=True)) + person("dad", 80, 600, .44, "smile", colors=dict(shirt="#ef3b2c", pants="#3d4b5c")))

# p10 the doctor meets us at the hospital; Mom and Dad and the doctor look at my ankle: "I don't think you broke it"
P["p10"] = svg("#e8f6ff", hospital() + person("mom", 90, 600, .5, "sorry") + hospbed(300, 600, .8, lying(ME, 210, -120, .3, "smile")) + doctor(500, 600, .55))

# p11 the nurse helps me get an X-ray; I didn't break it, but I have a bad sprain
P["p11"] = svg("#e8f6ff", hospital() + xray(450, 380, 1.0) + person("aunt", 220, 600, .62, "smile", colors=dict(shirt="#3fbf7f", pants="#3fbf7f")) + person(ME, 90, 600, .42, "happy"))

# p12 my ankle will get better; Mom and Dad thank everyone who helped me; we stop to thank Goldie, too!
P["p12"] = svg("#d8f2ff", f'<rect width="600" height="600" fill="#d8f2ff"/>' + sun(510, 80, 34) + f'<path d="M-10 470 Q300 450 610 470 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + person("mom", 80, 600, .5, "happy") + person(ME, 200, 600, .42, "excited", wave="both") + goldie(330, 600, .45) + person("uncle", 520, 600, .56, "happy", colors=JACKET) + heart(300, 200, .7))

save("the-day-i-needed-help", P)

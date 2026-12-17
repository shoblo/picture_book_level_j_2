"""My Day — new pictures for Picture books 8th.
A girl (roster Zoe, in her green T-shirt and blue trousers; star-print pyjamas at night) goes through one day
while the sun climbs and sinks: sunrise at her window, breakfast with juice, lunch and play at school at noon,
a snack after school in the afternoon, dinner with the family in the evening, TV and books, Dad reading a
story under the moon, and sleep with Teddy.  The sky colour and the sun's height change on every page.
Moving parts: eyes blink, the moon and stars twinkle, the swing tilts, Zzz drift."""
from b8lib import *

bed8 = borrow8("make8_baddream.py", ["bed8"])["bed8"]
tv = borrow8("make6_fathersday.py", ["tv"])["tv"]
swingset = borrow8("make6_cityplaces.py", ["swingset"])["swingset"]
juicebox = borrow8("make6_carlos.py", ["juicebox"])["juicebox"]
glass = borrow8("make6_lemonade.py", ["glass", "halflemon"])["glass"]

ME = "zoe"
DAY = dict(pants="#2f6fb5", shoes="#ff5fa2")   # Zoe's own green T-shirt (so her busts match), blue trousers
PJ = dict(shirt="#9ec9ff", pants="#9ec9ff", shoes="#ffffff")
HR, HL, UP = (92, -226), (-92, -226), (128, -478)

def me(x, y, s=.55, expr="happy", over="", wave=False, pj=False):
    dots = "".join(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#fff"/>' for cx, cy in ((-40, -340), (20, -320), (-10, -270), (40, -280), (-30, -150), (30, -110))) if pj else ""
    return person(ME, x, y, s, expr=expr, over=dots + over, wave=wave, colors=PJ if pj else DAY)

def sunny(x, y, r=40):
    return sun(x, y, r)

def sky_hills(sky, sx, sy, sr=40, hill="#8bd46a", hill2="#6fbf55"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + sunny(sx, sy, sr)
            + f'<path d="M-10 420 Q150 360 320 410 T610 400 V610 H-10 Z" fill="{hill2}" {O}/><path d="M-10 470 Q300 430 610 470 V610 H-10 Z" fill="{hill}" {O}/>')

def room(wall, floor, sky, inner, wx=360):
    """a room with a window (x wx..wx+180, y 70..250) showing the sky"""
    return (f'<rect width="600" height="600" fill="{wall}"/><rect x="{wx}" y="70" width="180" height="180" rx="8" fill="{sky}" {O}/>'
            f'<clipPath id="win"><rect x="{wx + 4}" y="74" width="172" height="172"/></clipPath><g clip-path="url(#win)">{inner}</g>'
            f'<path d="M{wx + 90} 70 V250 M{wx} 160 H{wx + 180}" stroke="{K}" stroke-width="6"/>'
            f'<rect y="470" width="600" height="130" fill="{floor}"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>')

def openbook(x, y, s=1, c="#ef4b3c"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 Q-40 -16 -80 -6 V-66 Q-40 -76 0 -60 Z" fill="#fff" {O4}/>'
            f'<path d="M0 0 Q40 -16 80 -6 V-66 Q40 -76 0 -60 Z" fill="#fff" {O4}/><path d="M-80 -6 Q-40 -16 0 0 Q40 -16 80 -6 V4 Q40 -6 0 10 Q-40 -6 -80 4 Z" fill="{c}" {O4}/></g>')

def teddy(x, y, s=1):
    return biped(x, y, s, "bear", expr="sleepy")

P = {}
# cover: the girl waves in front of her house on a sunny day
house_ = f'<rect x="330" y="260" width="220" height="190" fill="#ffd27a" {O}/><path d="M310 262 L440 160 L570 262 Z" fill="#ef6f6c" {O}/><rect x="410" y="350" width="60" height="100" fill="#2f9be1" {O4}/><rect x="350" y="290" width="50" height="44" fill="#cfeaff" {O4}/>'
P["cover"] = svg("#bfe6ff", sky_hills("#bfe6ff", 110, 100) + house_ + me(220, 590, .66, wave=True))

# p3 morning: the sun rises early; my day begins when the sun rises (she stretches at her window at sunrise)
dawn = f'<rect width="600" height="600" fill="#ffd9a8"/>' + sunny(450, 240, 34) + f'<path d="M300 236 Q450 210 600 236 V300 H300 Z" fill="#6fbf55"/>'
P["p3"] = svg("#ffe9d6", room("#ffe9d6", "#c9a77a", "#ffd9a8", dawn) + bed8(170, 590, 300, quilt="#ff8fb1", check="#ff5fa2") + me(430, 590, .6, expr="sleepy", wave=True, pj=True))

# p4 I get up, wash my face, brush my hair, get dressed; I eat breakfast and drink my juice
morning = f'<rect width="600" height="600" fill="#cfeeff"/>' + sunny(470, 170, 30)
P["p4"] = svg("#fff4dc", room("#fff4dc", "#e0b47a", "#cfeeff", morning) + f'<clipPath id="tb"><rect width="600" height="420"/></clipPath><g clip-path="url(#tb)">{bust(ME, 280, 300, .62, expr="happy")}</g>'
    + table(280, 590, 440, 170) + bowl(250, 410, .55, "#ff8fb1", "#ffe08a") + glass(390, 412, .6) + f'<rect x="50" y="110" width="120" height="120" fill="#fff" {O4}/>' + clockface(110, 170, 46, h=7, m=0))

# p5 noon: the sun is high; it is lunchtime at school; I eat lunch and play with my friends
P["p5"] = svg("#9fd8ff", sky_hills("#9fd8ff", 300, 60, 44) + swingset(450, 560) + person("mia", 520, 600, .42, expr="excited", wave=True)
    + me(160, 590, .55, over=juicebox(*HR, .9)) + person("kai", 290, 590, .5, expr="happy"))

# p6 afternoon: the sun begins to go down; home from school I eat a snack and play with my friends
P["p6"] = svg("#bfe0ff", sky_hills("#bfe0ff", 470, 160, 40, "#9bd46a", "#7cc25a") + house_ + me(150, 590, .55, over=apple(HR[0], HR[1] - 10, 26)) + person("leo", 280, 590, .5, wave=True))

# p7 evening: the sun is lower in the sky and it's getting darker; I eat dinner with my family
evening = f'<rect width="600" height="600" fill="#ffb27a"/>' + sunny(450, 220, 34) + f'<path d="M300 236 Q450 214 600 236 V300 H300 Z" fill="#5a8a4a"/>'
fam = f'<clipPath id="fam"><rect width="600" height="420"/></clipPath><g clip-path="url(#fam)">' + "".join(bust(w, x, 300, .5) for w, x in (("mom", 100), (ME, 230), ("dad", 360), ("leo", 490))) + "</g>"
P["p7"] = svg("#ffe2c9", room("#ffe2c9", "#c98a4b", "#ffb27a", evening, 380) + fam + table(300, 590, 560, 170, cloth="#fff")
    + bowlfood(180, 420, .55, "#7cc7ff") + bowlfood(300, 420, .55, "#ff8fb1") + bowlfood(420, 420, .55, "#3fbf7f"))

# p8 after dinner I like to watch television and read my favourite books; then I get ready for bed
dusk = f'<rect width="600" height="600" fill="#5a4a8a"/>' + stars([(420, 120, .6), (500, 160, .5)])
P["p8"] = svg("#e8e0ff", room("#e8e0ff", "#9a8acb", "#5a4a8a", dusk, 380) + tv(160, 440, 210, 150) + f'<rect x="90" y="440" width="140" height="30" fill="#a0683a" {O4}/>'
    + me(420, 590, .55, pj=True, over=openbook(0, HR[1] + 10, 1.1)))

# p9 night comes after the sun has set; the moon and stars are out; Dad reads me a story in bed
night = f'<rect width="600" height="600" fill="#1f2a5c"/>' + part("twinkle", moon(470, 140, 28)) + stars([(400, 110, .6), (520, 200, .5), (420, 220, .5)])
dad_ = f'<clipPath id="dad"><rect width="600" height="480"/></clipPath><g clip-path="url(#dad)">{bust("dad", 470, 330, .55, expr="happy")}</g>' + openbook(470, 440, 1.1, "#2f9be1")
kidbed = f'<clipPath id="kb"><rect width="600" height="420"/></clipPath><g clip-path="url(#kb)">{bust(ME, 160, 370, .45, expr="happy")}</g>'
P["p9"] = svg("#3a3f7a", room("#3a3f7a", "#5a4a8a", "#1f2a5c", night) + bed8(220, 590, 340, quilt="#9ec9ff", check="#7cb0f0", front=False) + kidbed
    + bed8(220, 590, 340, quilt="#9ec9ff", check="#7cb0f0") + dad_)

# p10 then I go to sleep in my bed; Teddy goes to sleep in my bed, too. ZZZZZ
sleeper = f'<clipPath id="sl"><rect width="600" height="430"/></clipPath><g clip-path="url(#sl)">{bust(ME, 200, 380, .45, expr="sleepy")}</g>'
P["p10"] = svg("#2b2f5a", room("#2b2f5a", "#3f3a6a", "#141c44", night) + bed8(270, 590, 400, quilt="#9ec9ff", check="#7cb0f0", front=False) + sleeper
    + teddy(300, 440, .3) + bed8(270, 590, 400, quilt="#9ec9ff", check="#7cb0f0") + part("drift", text(330, 230, "Z Z Z", 50, "#ffd23f")))

save("my-day", P)

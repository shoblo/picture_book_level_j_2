"""Loose Tooth — new pictures for Picture books 8th (the RAZ book "Loose Tooth", not "Bonk's Loose Tooth").
The boy (roster Kai, in a red T-shirt with white stripes) has a wiggly front tooth (a little white tooth drawn on his
smile, with wobble lines) and imagines all the ways he might lose it: eating corn on the cob, a messy lunchroom,
his friend Sam (roster Sam) pulling it with a string from the school bus, tripping on the sidewalk, the toy
avalanche in his closet, a piggyback with his little sister (roster Mia), sleepwalking into the mailbox, and a
chat with the tooth fairy.  Moving parts: eyes blink, the ? and the fairy bob, flying food drifts, Zzz drifts."""
from b8lib import *

HR, HL = (92, -226), (-92, -226)
BOY = dict(pants="#c9a070", shoes="#2f9be1")          # Kai's red shirt (so busts match) with white stripes, khaki trousers

def tooth_on(dx=10, dy=44):
    """the loose tooth on the boy's smile (head coordinates) with wobble lines"""
    return part("tilt", f'<rect x="{dx - 7}" y="{dy - 2}" width="14" height="16" rx="3" fill="#fff" stroke="{K}" stroke-width="3"/>', "50% 40%") + f'<path d="M{dx - 18} {dy + 4} q-6 4 -10 0 M{dx + 18} {dy + 4} q6 4 10 0" fill="none" stroke="{K}" stroke-width="3"/>'

def stripes():
    return "".join(f'<path d="M-50 {y} H50" stroke="#fff" stroke-width="12"/>' for y in (-350, -310, -270))

def boy(x, y, s=.55, expr="happy", over="", wave=False):
    return person("kai", x, y, s, expr=expr, over=stripes() + over, wave=wave, hat=tooth_on(), colors=BOY)

def boy_bust(x, y, s=.6, expr="happy"):
    return bust("kai", x, y, s, expr=expr, hat=tooth_on())

def bedroom(wall="#dfe8ff", floor="#7c9ad8"):
    return (f'<rect width="600" height="600" fill="{wall}"/>' + "".join(f'<path d="M{x} 0 V470" stroke="#c9d6f6" stroke-width="22"/>' for x in range(30, 600, 70))
            + f'<rect x="380" y="70" width="160" height="140" rx="10" fill="#cfeaff" {O}/><path d="M460 70 V210 M380 140 H540" stroke="{K}" stroke-width="6"/>'
            + f'<rect y="470" width="600" height="130" fill="{floor}"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>')

def corn(x, y, s=1, rot=0):
    kern = "".join(f'<circle cx="{kx}" cy="{ky}" r="7" fill="#ffd23f" stroke="#d9a01a" stroke-width="2"/>' for kx in range(-70, 80, 16) for ky in (-12, 0, 12))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><ellipse rx="86" ry="26" fill="#ffe27a" {O}/>{kern}<path d="M-86 0 Q-120 -30 -130 10 Q-110 0 -86 10" fill="#8ad45a" {O4}/></g>'

def lunchroom():
    return (f'<rect width="600" height="600" fill="#fff6e0"/><rect y="470" width="600" height="130" fill="#cfe8ff"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<rect x="{x}" y="470" width="60" height="130" fill="#fff" opacity=".5"/>' for x in range(0, 600, 120)))

def flying(x, y, kind):
    shapes = {"peas": "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="9" fill="#5bbf4a" {O4}/>' for dx, dy in ((0, 0), (20, 10), (-16, 16), (8, 26))),
              "milk": f'<rect x="{x - 18}" y="{y - 30}" width="36" height="52" fill="#fff" {O4}/><path d="M{x - 18} {y - 30} L{x} {y - 50} L{x + 18} {y - 30}" fill="#7cc7ff" {O4}/>',
              "drum": f'<path d="M{x} {y} L{x + 50} {y - 30}" stroke="{K}" stroke-width="18" stroke-linecap="round"/><ellipse cx="{x + 56}" cy="{y - 34}" rx="22" ry="18" fill="#d9a066" {O4}/>',
              "bread": f'<path d="M{x - 30} {y} Q{x} {y - 40} {x + 30} {y} Z" fill="#f2c46a" {O4}/>'}
    return part("drift", shapes[kind])

def bus(x, y):
    return (f'<rect x="{x}" y="{y - 260}" width="420" height="220" rx="30" fill="#ffd23f" {O}/>' + "".join(f'<rect x="{x + 30 + k * 95}" y="{y - 230}" width="75" height="70" rx="8" fill="#cfeaff" {O4}/>' for k in range(4))
            + f'<rect x="{x}" y="{y - 120}" width="420" height="18" fill="{K}"/>' + "".join(f'<circle cx="{x + cx}" cy="{y - 30}" r="40" fill="#3d4651" {O}/><circle cx="{x + cx}" cy="{y - 30}" r="14" fill="#b8c0ca"/>' for cx in (90, 320)))

def sidewalk_():
    return (f'<rect width="600" height="600" fill="#d8f2ff"/>' + cloud(470, 80, .7) + f'<path d="M-10 330 H610 V610 H-10 Z" fill="#8bd46a" {O}/>'
            + f'<path d="M-10 420 L610 380 V520 L-10 560 Z" fill="#d7dde3" {O}/>' + "".join(f'<path d="M{x} {420 - x * 40 / 600:.0f} L{x} {560 - x * 40 / 600:.0f}" stroke="#aab4bf" stroke-width="5"/>' for x in range(80, 600, 120)))

def hose():
    return f'<path d="M-10 500 Q100 450 160 520 Q220 590 300 530" fill="none" stroke="{K}" stroke-width="22"/><path d="M-10 500 Q100 450 160 520 Q220 590 300 530" fill="none" stroke="#3fbf7f" stroke-width="12"/>'

def closet():
    toys = (f'<circle cx="250" cy="160" r="40" fill="#ef4b3c" {O}/><rect x="320" y="120" width="80" height="60" fill="#2f9be1" {O4}/><path d="M200 260 L280 200" stroke="{K}" stroke-width="20" stroke-linecap="round"/><path d="M200 260 L280 200" stroke="#e0b070" stroke-width="12" stroke-linecap="round"/>'
            + biped(380, 300, .25, "bear") + f'<rect x="230" y="300" width="70" height="50" fill="#ffd23f" {O4}/><circle cx="430" cy="380" r="30" fill="#ff8fa3" {O4}/>')
    return (f'<rect width="600" height="600" fill="#fff1d6"/><rect x="140" y="40" width="320" height="430" fill="#7a4a22" {O}/><path d="M460 40 L560 60 V500 L460 470 Z" fill="#c98a4b" {O}/>'
            + f'<rect y="470" width="600" height="130" fill="#c9a77a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>' + part("drift", toys))

def night():
    return (f'<rect width="600" height="600" fill="#24306a"/>' + stars([(60, 60, 1), (180, 110, .7), (420, 50, .8), (540, 130, .6)]) + moon(500, 80, 34)
            + f'<path d="M-10 420 Q300 390 610 420 V610 H-10 Z" fill="#3f6a5a" {O}/>')

def mailbox(x, y):
    return f'<rect x="{x - 8}" y="{y - 190}" width="16" height="190" fill="#8a5626" {O4}/><path d="M{x - 60} {y - 180} V{y - 250} Q{x - 60} {y - 290} {x} {y - 290} Q{x + 60} {y - 290} {x + 60} {y - 250} V{y - 180} Z" fill="#7c9ad8" {O}/><path d="M{x + 60} {y - 270} h20 v30 h-20" fill="#ef3b2c" {O4}/>'

def fairy(x, y, s=1):
    wings = part("flap", f'<ellipse cx="-30" cy="-60" rx="30" ry="16" fill="#e8f7ff" fill-opacity=".9" {O4}/><ellipse cx="30" cy="-60" rx="30" ry="16" fill="#e8f7ff" fill-opacity=".9" {O4}/>', "50% 70%")
    body = (f'<path d="M-14 -50 L-24 0 H24 L14 -50 Z" fill="#ff8fb1" {O4}/><circle cx="0" cy="-66" r="16" fill="#f2c9a0" {O4}/><circle cx="-5" cy="-68" r="2.5" fill="{K}"/><circle cx="5" cy="-68" r="2.5" fill="{K}"/>'
            + f'<path d="M20 -40 L40 -80" stroke="{K}" stroke-width="3"/>' + part("twinkle", f'<path d="M40 -92 l4 10 10 1 -8 6 3 10 -9 -6 -9 6 3 -10 -8 -6 10 -1 Z" fill="#ffd23f" {O4}/>'))
    return part("bob", f'<g transform="translate({x} {y}) scale({s})">{wings}{body}</g>')

P = {}
# cover: the boy wiggles his loose tooth in his messy bedroom
toys_floor = f'<circle cx="480" cy="540" r="34" fill="#ff8fa3" {O}/><rect x="80" y="520" width="80" height="50" fill="#ffd23f" {O4}/><path d="M190 580 L300 520" stroke="{K}" stroke-width="20" stroke-linecap="round"/><path d="M190 580 L300 520" stroke="#e0b070" stroke-width="12" stroke-linecap="round"/>'
P["cover"] = svg("#dfe8ff", bedroom() + toys_floor + boy(300, 590, .72))

# p3 my tooth is really getting wiggly; I think I'm going to lose it soon. I wonder how?
P["p3"] = svg("#dfe8ff", bedroom() + boy_bust(260, 330, .8) + f'<rect x="-10" y="440" width="620" height="170" fill="#c98a4b" {O}/>' + part("bob", text(450, 300, "?", 100, "#7c4dff")))

# p4 maybe I'll lose my tooth eating corn on the cob (Mum brings a big pile of corn)
pile = "".join(corn(cx, cy, .7, r) for cx, cy, r in ((230, 470, -10), (360, 470, 10), (290, 430, 0), (190, 420, 15), (410, 420, -15)))
P["p4"] = svg("#fff4dc", f'<rect width="600" height="600" fill="#fff4dc"/>' + boy_bust(150, 300, .6) + bust("mom", 470, 260, .55) + f'<ellipse cx="300" cy="500" rx="240" ry="50" fill="#fff" {O}/>' + pile
    + corn(140, 400, .8, -30))

# p5 maybe I'll lose my tooth at school: the lunchroom gets a little crazy (flying peas, milk, bread)
P["p5"] = svg("#fff6e0", lunchroom() + f'<rect x="40" y="400" width="520" height="30" rx="8" fill="#ff9f6b" {O}/>' + boy(170, 600, .55, expr="excited")
    + kid("leo", 430, 600, .5) + flying(260, 180, "peas") + flying(380, 140, "milk") + flying(490, 230, "bread") + flying(120, 120, "drum"))

# p6 maybe I'll lose my tooth on the school bus: Sam pulls with a string (I helped pull his last tooth)
# Sam leans out of the bus window holding the string; the other end is tied to the boy's tooth
win = f'<clipPath id="win"><rect x="285" y="260" width="75" height="70" rx="8"/></clipPath>'
string = f'<path d="M318 318 Q260 300 180 347" fill="none" stroke="{K}" stroke-width="3"/>'
P["p6"] = svg("#d8f2ff", f'<rect width="600" height="600" fill="#d8f2ff"/><rect y="480" width="600" height="120" fill="#c9ced6"/>' + bus(160, 520)
    + win + f'<g clip-path="url(#win)">{bust("sam", 322, 300, .26, expr="excited")}</g>' + boy(170, 590, .55, expr="scared") + string)

# p7 maybe I'll lose my tooth when I least expect it: I could trip on the sidewalk
P["p7"] = svg("#d8f2ff", sidewalk_() + hose() + f'<g transform="rotate(-60 300 470)">{boy(300, 590, .5, expr="excited")}</g>' + runpup(470, 400, .5, "#c98a4b", "#ef4b3c")
    + soundword(450, 150, "Whoa!", 44))

# p8 maybe I'll lose my tooth when I open my closet door (I never go in there unless I have to)
spill = f'<circle cx="300" cy="560" r="26" fill="#3fbf7f" {O}/><rect x="380" y="530" width="60" height="44" fill="#ef4b3c" {O4}/><path d="M220 590 L280 540" stroke="{K}" stroke-width="16" stroke-linecap="round"/><path d="M220 590 L280 540" stroke="#7cc7ff" stroke-width="9" stroke-linecap="round"/>'
P["p8"] = svg("#fff1d6", closet() + spill + boy(130, 600, .55, expr="scared"))

# p9 maybe I'll lose my tooth while I'm playing with my little sister (a piggyback ride)
P["p9"] = svg("#ffefd6", f'<rect width="600" height="600" fill="#ffefd6"/>' + sun(500, 90, 40) + f'<path d="M-10 430 Q300 400 610 430 V610 H-10 Z" fill="#e0c07a" {O}/>'
    + f'<clipPath id="sis"><rect width="600" height="280"/></clipPath><g clip-path="url(#sis)">{bust("mia", 290, 200, .32, expr="excited")}</g>'
    + f'<circle cx="252" cy="272" r="11" fill="{ROSTER["mia"][1]}" {O4}/><circle cx="348" cy="272" r="11" fill="{ROSTER["mia"][1]}" {O4}/>'
    + boy(300, 590, .6, expr="happy"))

# p10 maybe I'll lose it while walking in my sleep — I'll wake up when I run into the mailbox
P["p10"] = svg("#24306a", night() + mailbox(420, 560) + person("kai", 260, 590, .55, expr="sleepy", over=stripes(), hat=b_nightcap("#7cc7ff") + tooth_on(), colors=dict(BOY, shirt="#7cc7ff", pants="#7cc7ff")) + part("drift", text(180, 200, "Z z z", 40, "#ffd23f")))

# p11 what if I really lose my tooth and can't find it? Then I'll have a talk with the tooth fairy
bed_ = f'<rect x="60" y="380" width="300" height="110" rx="14" fill="#7c9ad8" {O}/><rect x="50" y="300" width="26" height="200" rx="10" fill="#a0683a" {O}/>'
stand_ = f'<rect x="420" y="380" width="120" height="110" fill="#c98a4b" {O}/>'
P["p11"] = svg("#dfe8ff", bedroom() + f'<clipPath id="bedboy"><rect width="600" height="400"/></clipPath><g clip-path="url(#bedboy)">{boy_bust(200, 320, .5, "lookdown")}</g>' + bed_ + stand_ + fairy(480, 380, 1.2))

# p12 or maybe I just worry too much (he grins, tooth still wiggling)
P["p12"] = svg("#dfe8ff", bedroom() + toys_floor + boy(300, 590, .72, expr="happy", wave=True))

save("loose-tooth", P)

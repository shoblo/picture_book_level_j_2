"""Community Workers — new pictures for Picture books 7th.
A guessing game, like the book: first a worker appears as a dark mystery shape holding a tool (a
thermometer, a fire hose, a mail bag), then the next page shows who it is - a doctor (roster mom in a white
coat), a firefighter (uncle in a yellow coat and red helmet) and a mail carrier (ben with a sky-blue cap and
a big bag).  The introduction shows a recycling collector by her truck, and the last page shows them all.
The mystery shapes are the same drawings passed through an SVG colour filter.
Moving parts: eyes blink, water drifts, flames and question marks bob, the truck's lights twinkle."""
from b7lib import *

_d = borrow7("make6_doctorjen.py", ["clinic", "exambed", "thermometer"])
clinic, exambed, thermometer = _d["clinic"], _d["exambed"], _d["thermometer"]

def mystery(content, fid):
    """draw content as a dark slate-blue shape (fid must be unique in the picture)"""
    defs = (f'<filter id="{fid}"><feColorMatrix type="matrix" values="0 0 0 0 .22  0 0 0 0 .25  0 0 0 0 .38  0 0 0 1 0"/></filter>')
    return f'<defs>{defs}</defs><g filter="url(#{fid})">{content}</g>'

def qmarks(pts):
    return "".join(part("bob", text(x, y, "?", size, "#7c4dff")) for x, y, size in pts)

def doctor(x, y, s=.62, wave=False, held=""):
    return person("mom", x, y, s, expr="happy", wave=wave, over=coat() + stethoscope() + held, colors=dict(shirt="#7cc7ff", pants="#5aa9e6"))

def fireman(x, y, s=.62, held="", wave=False):
    jacket = coat("#ffc83a") + f'<path d="M-72 -250 H-26 M26 -250 H72 M-72 -230 H-26 M26 -230 H72" stroke="#c9d1d9" stroke-width="8"/>'
    return person("uncle", x, y, s, expr="happy", hat=firehelmet(), over=jacket + held, wave=wave, colors=dict(pants="#3d4b5c", shoes="#2b2118"))

def mailbag():
    return (f'<path d="M-60 -380 L70 -230" stroke="{K}" stroke-width="18"/><path d="M-60 -380 L70 -230" stroke="#5a3a24" stroke-width="10"/>'
            f'<path d="M30 -250 H130 Q140 -160 120 -150 H40 Q20 -160 30 -250 Z" fill="#2f5bd9" {O}/><path d="M30 -250 H130 L120 -206 H40 Z" fill="#244aa8" {O4}/>'
            f'<rect x="58" y="-262" width="44" height="24" fill="#fff" {O4}/>')

def capblue():
    return policecap("#6fb7ff")

def mailman(x, y, s=.62, wave=False, held=""):
    return person("ben", x, y, s, expr="happy", hat=capblue(), wave=wave, over=mailbag() + held, colors=dict(shirt="#cfe6ff", pants="#2f5bd9", shoes="#2b2118"))

def recycler(x, y, s=.62, wave=True):
    return person("aunt", x, y, s, expr="happy", hat=hardhat("#3fbf7f"), wave=wave, over=vest("#ff8a1f", "#fff36b"), colors=dict(shirt="#3d4b5c", pants="#3d4b5c", shoes="#2b2118"))

def letter(x, y, rot=0, s=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-34" y="-22" width="68" height="44" rx="4" fill="#fff" {O4}/><path d="M-34 -22 L0 4 L34 -22" fill="none" stroke="{K}" stroke-width="4"/><rect x="16" y="-16" width="12" height="12" fill="#ef4b3c"/></g>'

def truck(x, y, s=1):
    """a green recycling truck facing left, wheels on y"""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-230" width="280" height="190" rx="14" fill="#3fbf7f" {O}/>'
            f'<path d="M-60 -170 H-140 L-180 -110 V-40 H-60 Z" fill="#2f9f6a" {O}/><path d="M-130 -160 H-74 V-110 H-164 Z" fill="#cfeaff" {O4}/>'
            + "".join(f'<path d="M{dx} -220 V-50" stroke="#2f9f6a" stroke-width="8"/>' for dx in (0, 60, 120, 180))
            + f'<path d="M30 -170 a30 30 0 1 1 1 0" fill="none" stroke="#fff" stroke-width="8"/><path d="M50 -150 l12 -16 l6 18 Z" fill="#fff"/>'
            + wheel4(-120, -30, 36) + wheel4(60, -30, 36) + wheel4(160, -30, 36)
            + part("twinkle", f'<circle cx="-170" cy="-100" r="10" fill="#ffd23f" {O4}/>') + '</g>')

def bin_(x, y, c="#2f9be1"):
    return f'<path d="M{x - 40} {y - 110} H{x + 40} L{x + 34} {y} H{x - 34} Z" fill="{c}" {O}/><rect x="{x - 46}" y="{y - 124}" width="92" height="18" rx="6" fill="{c}" {O4}/><circle cx="{x - 20}" cy="{y + 4}" r="10" fill="{K}"/>'

def town(sky="#dff3ff", gy=470):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + building(20, gy, 130, 260, "#ffd27a") + building(160, gy, 120, 330, "#9bb7d4") + building(450, gy, 140, 290, "#f2a2b9")
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#d7dde3"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="6"/>')

def fire_shed(x, y):
    return (f'<rect x="{x - 90}" y="{y - 150}" width="180" height="150" fill="#c98a4b" {O}/><path d="M{x - 110} {y - 150} L{x} {y - 230} L{x + 110} {y - 150} Z" fill="#8a5a33" {O}/>'
            + part("bob", f'<path d="M{x - 50} {y - 180} Q{x - 70} {y - 250} {x - 30} {y - 300} Q{x - 30} {y - 250} {x} {y - 240} Q{x + 10} {y - 300} {x + 40} {y - 330} Q{x + 70} {y - 260} {x + 40} {y - 180} Z" fill="#ff8a1f" {O4}/>'
                           f'<path d="M{x - 20} {y - 190} Q{x - 20} {y - 240} {x + 10} {y - 260} Q{x + 30} {y - 220} {x + 20} {y - 190} Z" fill="#ffd23f"/>')
            + part("drift", "".join(f'<circle cx="{x + dx}" cy="{y - 340 + dy}" r="{r}" fill="#9aa3ad" opacity=".7"/>' for dx, dy, r in ((-20, 0, 30), (20, -40, 36), (60, -90, 40)))))

def hose_spray(x0, y0, x1, y1):
    return part("drift", f'<path d="M{x0} {y0} Q{(x0 + x1) / 2} {min(y0, y1) - 120} {x1} {y1}" fill="none" stroke="#7cc7ff" stroke-width="22" stroke-linecap="round" opacity=".85"/>'
                + "".join(f'<circle cx="{x1 + dx}" cy="{y1 + dy}" r="9" fill="#bfe6ff" stroke="#5ab8e6" stroke-width="3"/>' for dx, dy in ((-20, 10), (10, 20), (24, -6), (-6, -20))))

def hose_held():
    """the hose in the firefighter's hands (body coordinates) with the nozzle pointing right"""
    return (f'<path d="M-92 -226 Q-60 -120 -140 0" fill="none" stroke="{K}" stroke-width="30"/><path d="M-92 -226 Q-60 -120 -140 0" fill="none" stroke="#ef3b2c" stroke-width="20"/>'
            f'<path d="M-92 -226 L92 -226 L170 -250" fill="none" stroke="{K}" stroke-width="30"/><path d="M-92 -226 L92 -226 L170 -250" fill="none" stroke="#ef3b2c" stroke-width="20"/>'
            f'<rect x="160" y="-268" width="50" height="30" rx="6" fill="#c9d1d9" {O4} transform="rotate(-16 185 -253)"/>')

def fence(y, c="#fff"):
    return "".join(f'<path d="M{x} {y} V{y - 130} l15 -20 l15 20 V{y} Z" fill="{c}" {O4}/>' for x in range(0, 600, 44)) + f'<path d="M0 {y - 90} H600 M0 {y - 40} H600" stroke="{K}" stroke-width="5"/>'

def neighbor_garden():
    return (f'<rect width="600" height="600" fill="#e3f4ff"/><rect y="460" width="600" height="140" fill="#8bd46a"/><path d="M0 460 H600" stroke="{K}" stroke-width="6"/>'
            + house(380, 460, 220, 200, "#ffd27a", "#ef6f6c") + fence(500) + "".join(flower(x, 590, .5, c, 70) for x, c in ((40, "#ffd23f"), (90, "#ff8a1f"), (540, "#ffd23f"), (580, "#ff5fa2"))))

def patient():
    """Zoe sitting on the exam bed: her legs are hidden behind it"""
    return cut_below(person("zoe", 410, 548, .56, expr="happy"), 425, "patient") + exambed(410, 560, 300)

P = {}
# cover: the doctor, the firefighter and the mail carrier wave in front of the town
P["cover"] = svg("#dff3ff", town() + doctor(140, 590, .55, wave=True) + fireman(300, 590, .58) + mailman(460, 590, .55, wave=True))

# p3 introduction: a recycling collector waves by her big green truck
P["p3"] = svg("#dff3ff", town() + truck(380, 570, .9) + bin_(110, 580) + recycler(200, 590, .6))

# p4 who is this?  a mystery shape takes Zoe's temperature with a thermometer
P["p4"] = svg("#e6f7f0", clinic() + patient() + mystery(doctor(180, 590, .64, wave=True, held=thermometer(128, -478, 60)), "silcw4")
    + qmarks([(70, 300, 70), (290, 230, 54)]))

# p5 a doctor! she checks Zoe's temperature and smiles
P["p5"] = svg("#e6f7f0", clinic() + patient() + doctor(180, 590, .64, wave=True, held=thermometer(128, -478, 60)) + heart(520, 300, .5))

# p6 who is this?  a mystery shape points a hose at a burning shed
P["p6"] = svg("#ffe9c4", f'<rect width="600" height="600" fill="#ffe9c4"/><rect y="480" width="600" height="120" fill="#9ad66a"/><path d="M0 480 H600" stroke="{K}" stroke-width="6"/>'
    + fire_shed(470, 490) + mystery(fireman(150, 590, .64, held=hose_held()), "silcw6") + hose_spray(270, 430, 430, 330) + qmarks([(70, 180, 70)]))

# p7 a firefighter! he sprays water and puts the fire out
P["p7"] = svg("#ffe9c4", f'<rect width="600" height="600" fill="#ffe9c4"/><rect y="480" width="600" height="120" fill="#9ad66a"/><path d="M0 480 H600" stroke="{K}" stroke-width="6"/>'
    + fire_shed(470, 490) + fireman(150, 590, .64, held=hose_held()) + hose_spray(270, 430, 430, 330))

# p8 who is this?  a mystery shape with a big bag hands a letter over the fence
P["p8"] = svg("#e3f4ff", neighbor_garden() + mystery(mailman(220, 600, .66, wave=True, held=letter(128, -490, -10, 1.4)), "silcw8")
    + cut_below(bust("grandpa", 440, 350, .55, expr="happy"), 400, "nbr8") + qmarks([(80, 200, 70), (330, 150, 50)]))

# p9 a mail carrier! he hands Grandpa a letter
P["p9"] = svg("#e3f4ff", neighbor_garden() + mailman(220, 600, .66, wave=True, held=letter(128, -490, -10, 1.4))
    + cut_below(bust("grandpa", 440, 350, .55, expr="happy"), 400, "nbr9"))

# p10 conclusion: all the workers together in the town square
P["p10"] = svg("#dff3ff", town("#fff4c9") + recycler(80, 590, .5, False) + doctor(210, 590, .5, wave=True) + fireman(350, 590, .52) + mailman(490, 590, .5, wave=True)
    + qmarks([(560, 120, 50)]))

save("community-workers", P)

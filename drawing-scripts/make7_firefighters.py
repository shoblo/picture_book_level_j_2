"""Firefighters — new pictures for Picture books 7th.
A non-fiction tour: the fire truck racing to a fire, a fire-safety class at school, firefighters spraying a
burning factory, a tall building and a plane dropping red fire-stopper on a forest, the tools (hose, mask and
air tank, axe, ladder), a pumper truck spraying beside a silver tanker, a long ladder truck, trainees taking
their test, and a team waving after keeping a family safe.  The firefighters are the same as in Community
Workers (borrowed from make7_community.py), plus a second one (aunt) in the same gear.  The fire truck and
the ladder come from make5_caretakers.py and make5_helpers.py.
Moving parts: eyes blink, flames bob, water and smoke drift, wheels spin, lights twinkle."""
from b7lib import *

_c = borrow7("make7_community.py", ["fireman", "hose_held", "hose_spray", "fire_shed", "town"])
fireman, hose_held, hose_spray, fire_shed, town = (_c[k] for k in ("fireman", "hose_held", "hose_spray", "fire_shed", "town"))
firetruck = borrow7("make5_caretakers.py", ["firetruck"])["firetruck"]
ladder = borrow7("make5_helpers.py", ["ladder"])["ladder"]

def firewoman(x, y, s=.62, held="", wave=False, expr="happy"):
    jacket = coat("#ffc83a") + f'<path d="M-72 -250 H-26 M26 -250 H72 M-72 -230 H-26 M26 -230 H72" stroke="#c9d1d9" stroke-width="8"/>'
    return person("aunt", x, y, s, expr=expr, hat=firehelmet("#ffd23f"), over=jacket + held, wave=wave, colors=dict(pants="#3d4b5c", shoes="#2b2118"))

def flames(x, y, s=1):
    return part("bob", f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 0 Q-90 -80 -40 -140 Q-40 -80 -10 -70 Q-10 -160 40 -200 Q30 -120 70 -90 Q100 -60 60 0 Z" fill="#ff8a1f" {O4}/>'
                f'<path d="M-30 0 Q-40 -50 -10 -80 Q0 -40 20 -40 Q30 -70 40 -90 Q60 -40 30 0 Z" fill="#ffd23f"/></g>')

def smoke(x, y, s=1):
    return part("drift", "".join(f'<circle cx="{x + dx * s:.0f}" cy="{y + dy * s:.0f}" r="{r * s:.0f}" fill="#9aa3ad" opacity=".75"/>' for dx, dy, r in ((0, 0, 40), (40, -50, 48), (90, -110, 56), (10, -120, 36))))

def speedlines(x, y):
    return f'<path d="M{x} {y} h-90 M{x + 10} {y + 30} h-120 M{x} {y + 60} h-80" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'

def kidsit(who, x, y, s=.4):
    return cut_below(person(who, x, y + 100 * s, s, expr="lookup"), y, f"ks{who}{x}")

def tower(x, y, w, h, c="#9bb7d4", burning=False):
    g = building(x, y, w, h, c)
    if burning:
        g += flames(x + w * .3, y - h * .6, .6) + flames(x + w * .7, y - h * .3, .5) + smoke(x + w * .5, y - h - 20, .9)
    return g

def plane(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-160 0 Q-120 -30 100 -24 Q150 -20 160 0 Q150 16 100 18 L-140 16 Z" fill="#ffd23f" {O}/>'
            f'<path d="M-20 -10 L-80 -90 H-40 L40 -10 Z M-20 10 L-60 70 H-26 L30 12 Z" fill="#ef3b2c" {O4}/><path d="M-150 0 L-190 -50 H-160 L-120 -10 Z" fill="#ef3b2c" {O4}/>'
            + "".join(f'<circle cx="{wx}" cy="-6" r="7" fill="#cfeaff" {O4}/>' for wx in (40, 70, 100)) + '</g>')

def forest(gy=600):
    return "".join(pine(x, gy - 40, .5, "#3f8f3a") for x in range(20, 600, 70))

def hosecoil(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<ellipse cx="0" cy="0" rx="{r}" ry="{r * .45:.0f}" fill="none" stroke="{K}" stroke-width="20"/><ellipse cx="0" cy="0" rx="{r}" ry="{r * .45:.0f}" fill="none" stroke="#ffad3a" stroke-width="12"/>' for r in (110, 85, 60))
            + f'<rect x="100" y="-14" width="50" height="28" rx="6" fill="#c9d1d9" {O4}/></g>')

def mask_tank():
    """a breathing mask and an air tank on the firefighter (head coordinates for the mask)"""
    return f'<ellipse cx="0" cy="20" rx="70" ry="66" fill="#cfeaff" fill-opacity=".6" stroke="{K}" stroke-width="6"/><circle cx="0" cy="70" r="20" fill="#3d4b5c" {O4}/>'

def airtank():
    return f'<rect x="-150" y="-420" width="54" height="180" rx="24" fill="#ffd23f" {O}/><path d="M-123 -420 V-440" stroke="{K}" stroke-width="8"/><path d="M-100 -300 Q-60 -330 -20 -420" fill="none" stroke="{K}" stroke-width="6"/>'

def axe(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-10" y="-200" width="20" height="230" rx="8" fill="#ef3b2c" {O4}/>'
            f'<path d="M-10 -200 L-80 -220 Q-96 -170 -80 -130 L-10 -150 Z" fill="#c9d1d9" {O4}/><path d="M10 -196 L44 -186 L10 -160 Z" fill="#c9d1d9" {O4}/></g>')

def tanker(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-220" y="-150" width="300" height="110" rx="55" fill="#d7dde3" {O}/><path d="M-200 -110 H60" stroke="#fff" stroke-width="10"/>'
            f'<path d="M80 -150 H150 Q190 -150 190 -100 V-30 H80 Z" fill="#ef3b2c" {O}/><rect x="100" y="-136" width="66" height="48" rx="6" fill="#cfeaff" {O4}/>'
            + text(-70, -80, "WATER", 30, "#2f5bd9") + "".join(part("spin", f'<circle cx="{wx}" cy="-30" r="30" fill="#3d4b5c" {O}/><circle cx="{wx}" cy="-30" r="11" fill="#d7dde3"/><path d="M{wx - 18} -30 H{wx + 18}" stroke="{K}" stroke-width="4"/>') for wx in (-170, -60, 130)) + '</g>')

def laddertruck(x, y, s=1, angle=-35, length=520):
    a = math.radians(angle)
    x2, y2 = -60 + length * math.cos(a), -170 + length * math.sin(a)
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-300" y="-150" width="420" height="120" rx="10" fill="#ef3b2c" {O}/>'
            f'<path d="M120 -150 H190 Q230 -150 230 -100 V-30 H120 Z" fill="#ef3b2c" {O}/><rect x="140" y="-136" width="70" height="50" rx="6" fill="#cfeaff" {O4}/>'
            + ladder(-60, -170, x2, y2, 50) + f'<rect x="-90" y="-190" width="60" height="40" rx="8" fill="#3d4b5c" {O4}/><path d="M-280 -80 H110" stroke="#fff" stroke-width="10"/>'
            + "".join(part("spin", f'<circle cx="{wx}" cy="-30" r="32" fill="#3d4b5c" {O}/><circle cx="{wx}" cy="-30" r="12" fill="#d7dde3"/><path d="M{wx - 20} -30 H{wx + 20}" stroke="{K}" stroke-width="4"/>') for wx in (-240, -130, 160)) + '</g>')

def classroom(wall="#fff4e0"):
    return room(wall, "#c9a77a", 440, None) + f'<rect x="60" y="60" width="480" height="200" rx="10" fill="#2f6b4a" {O}/>'

P = {}
# cover: a firefighter stands in front of the red truck; a building smokes behind
P["cover"] = svg("#ffe2c4", f'<rect width="600" height="600" fill="#ffe2c4"/>' + tower(360, 470, 200, 330, "#c9a0a0", True) + f'<rect y="470" width="600" height="130" fill="#9aa3ad"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + firetruck(250, 560, 1.0) + fireman(450, 590, .62, wave=True))

# p3 the fire truck races down the street toward smoke
P["p3"] = svg("#dff3ff", town() + smoke(500, 120, 1.2) + firetruck(280, 560, 1.15) + speedlines(40, 440))

# p4 a fire-safety class: a firefighter shows the kids a smoke alarm
alarm = f'<g transform="translate(450 150)"><circle r="54" fill="#fff" {O}/><circle r="20" fill="#d7dde3" {O4}/><circle cx="34" cy="-20" r="7" fill="#ef3b2c"/></g>' + text(220, 170, "STOP  DROP  ROLL", 34, "#fff")
P["p4"] = svg("#fff4e0", classroom() + alarm + firewoman(300, 520, .62, wave=True)
    + kidsit("leo", 110, 600, .42) + kidsit("mia", 220, 600, .42) + kidsit("kai", 380, 600, .42) + kidsit("zoe", 490, 600, .42))

# p5 a factory on fire: two firefighters spray water to save it
P["p5"] = svg("#ffe2c4", f'<rect width="600" height="600" fill="#ffe2c4"/>' + tower(300, 470, 280, 300, "#b9a0e8", True) + f'<rect y="470" width="600" height="130" fill="#9aa3ad"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + fireman(110, 590, .55, held=hose_held()) + hose_spray(215, 445, 360, 260) + firewoman(230, 600, .5, held=hose_held()) + hose_spray(325, 465, 470, 330))

# p6 two kinds of fire: a tall building (left) and a forest, where a plane drops red fire-stopper
half = lambda x, bg, inner, cid: (f'<clipPath id="{cid}"><rect x="{x}" y="10" width="285" height="580" rx="20"/></clipPath><g clip-path="url(#{cid})"><rect x="{x}" y="10" width="285" height="580" fill="{bg}"/>{inner}</g>'
                                  f'<rect x="{x}" y="10" width="285" height="580" rx="20" fill="none" {O}/>')
P["p6"] = svg("#fff", f'<rect width="600" height="600" fill="#fff8e8"/>'
    + half(10, "#dff3ff", tower(60, 600, 180, 480, "#9bb7d4", True), "ff6a")
    + half(305, "#ffe9c4", forest() + flames(380, 540, .6) + flames(500, 550, .5) + plane(450, 150, .7) + part("drift", f'<path d="M420 170 Q400 300 360 420 L520 420 Q480 300 470 170 Z" fill="#ef3b2c" opacity=".55"/>'), "ff6b"))

# p7 the tools: a coiled hose, and a firefighter wearing a mask and an air tank
P["p7"] = svg("#eef4ff", f'<rect width="600" height="600" fill="#eef4ff"/><rect y="480" width="600" height="120" fill="#d7dde3"/><path d="M0 480 H600" stroke="{K}" stroke-width="6"/>'
    + hosecoil(160, 500, .9) + person("uncle", 420, 590, .66, expr="happy", hat=firehelmet() + f'<g transform="translate(0 0)">{mask_tank()}</g>',
      under=airtank(), over=coat("#ffc83a"), colors=dict(pants="#3d4b5c", shoes="#2b2118")))

# p8 an axe for breaking down doors, a ladder for reaching high windows
P["p8"] = svg("#ffe9c4", f'<rect width="600" height="600" fill="#ffe9c4"/>' + building(330, 520, 240, 500, "#f2a2b9") + f'<rect y="520" width="600" height="80" fill="#9aa3ad"/><path d="M0 520 H600" stroke="{K}" stroke-width="6"/>'
    + ladder(250, 520, 430, 70, 56) + fireman(130, 590, .62, held=axe(92, -226, 1, 20)))

# p9 the pumper truck sprays water; a silver tanker truck brings more water
P["p9"] = svg("#ffe2c4", f'<rect width="600" height="600" fill="#ffe2c4"/>' + fire_shed(480, 360) + f'<rect y="430" width="600" height="170" fill="#9aa3ad"/><path d="M0 430 H600" stroke="{K}" stroke-width="6"/>'
    + tanker(170, 470, .6) + firetruck(260, 580, .8) + f'<rect x="230" y="420" width="20" height="40" fill="#3d4b5c" {O4}/>' + hose_spray(240, 420, 440, 230))

# p10 a ladder truck with its very long ladder stretched up into the sky
P["p10"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + smallcloud(120, 90) + smallcloud(500, 60, .7) + building(420, 480, 170, 420, "#ffd27a")
    + f'<rect y="480" width="600" height="120" fill="#9aa3ad"/><path d="M0 480 H600" stroke="{K}" stroke-width="6"/>' + laddertruck(300, 570, .9, -48, 560))

# p11 firefighter school: trainees at their desks take a test
desk = lambda x: f'<rect x="{x - 70}" y="470" width="140" height="20" rx="6" fill="#c98a4b" {O4}/><rect x="{x - 60}" y="490" width="14" height="110" fill="#8a5a33" {O4}/><rect x="{x + 46}" y="490" width="14" height="110" fill="#8a5a33" {O4}/><rect x="{x - 30}" y="456" width="56" height="18" fill="#fff" {O4}/>'
P["p11"] = svg("#fff4e0", classroom("#e8f6ff") + text(300, 140, "TEST", 70, "#fff") + text(300, 210, "1. ✔   2. ✔   3. ✔", 36, "#ffd23f")
    + cut_below(fireman(160, 560, .5), 470, "tr1") + cut_below(firewoman(440, 560, .5), 470, "tr2") + desk(160) + desk(440)
    + f'<path d="M190 440 l20 20" stroke="{K}" stroke-width="6"/><path d="M470 440 l20 20" stroke="{K}" stroke-width="6"/>')

# p12 the team waves in front of a safe house and family: firefighters help keep us safe
P["p12"] = svg("#dff3ff", yard("#dff3ff", 440) + house(330, 440, 240, 200, "#ffd27a", "#ef6f6c") + firewoman(110, 590, .55, wave=True) + fireman(240, 590, .58)
    + person("mom", 410, 590, .5, "smile") + person("leo", 500, 590, .4, "excited", wave=True) + heart(300, 120, .7) + heart(470, 120, .5))

save("firefighters", P)

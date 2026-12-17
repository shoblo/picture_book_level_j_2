"""Josh Gets Glasses — new pictures for Picture books 7th.
Josh (a new kid built from the roster kid shapes: dark brown skin, short black hair, a yellow-and-teal
striped T-shirt) is told by the eye doctor (roster aunt in a white coat and red glasses) that he needs
glasses.  She shows him all the people who wear them: a basketball player, a firefighter, a police officer
at a crossing, an airline pilot, a cowboy rounding up cattle, his classmates - and finally Josh himself.
Glasses on the roster people are drawn in the kid head coordinates, as kids.py draws them.
Moving parts: eyes blink, the ball and the plane bob, the hose water drifts, the horse's tail wags."""
from b7lib import *

def gl(c="#2f7de1"):
    """glasses in head coordinates (head centre 0,0, radius 98) - the same shape kids.py uses"""
    return (f'<g fill="#fff" fill-opacity=".3" stroke="{c}" stroke-width="6"><circle cx="-36" cy="-4" r="24"/><circle cx="36" cy="-4" r="24"/></g>'
            f'<path d="M-12 -6 Q0 -14 12 -6 M-60 -8 L-94 -16 M60 -8 L94 -16" fill="none" stroke="{c}" stroke-width="6"/>')

JOSH_P = ROSTER["kai"][0]
JOSH_SKIN = "#6b4226"
STRIPES = "".join(f'<path d="M-66 {yy} H66" stroke="#2ec4b6" stroke-width="12"/>' for yy in (-356, -320, -284))

def josh(x, y, s=.6, expr="happy", glasses=False, wave=False):
    wear = ("shirt", "pants", "shoes") + (("glasses",) if glasses else ())
    body = KD.fullkid(0, 0, 1, JOSH_P, JOSH_SKIN, wear=wear, expr=expr, wave=wave, colors=dict(shirt="#ffd23f", pants="#3d4b5c", shoes="#ef4b3c"))
    return f'<g transform="translate({x} {y}) scale({s})">{body}{STRIPES}</g>'

def josh_bust(x, y, s=1, expr="happy", glasses=False):
    head = KD.kid(JOSH_P, JOSH_SKIN, expr, x, y, s, hat=gl() if glasses else "")
    return head

def doctor(x, y, s=.62, expr="happy", wave=False, over=""):
    return person("aunt", x, y, s, expr, wave=wave, hat=gl("#ef3b2c"), over=coat() + over, colors=dict(shirt="#7cc7ff", pants="#3d4b5c"))

def eyechart(x, y):
    rows = [("E", 54), ("F P", 40), ("T O Z", 30), ("L P E D", 22)]
    return f'<rect x="{x - 80}" y="{y}" width="160" height="230" rx="8" fill="#fff" {O}/>' + "".join(text(x, y + 60 + k * 48, t, sz) for k, (t, sz) in enumerate(rows))

def office():
    return room("#e6f4f1", "#c9d6d3", 470, None) + eyechart(480, 90)

def specs(x, y, s=1, c="#2f7de1"):
    return f'<g transform="translate({x} {y}) scale({s})">{gl(c)}</g>'

def portrait(x, y, who, cid, c):
    return (f'<rect x="{x - 60}" y="{y - 70}" width="120" height="140" rx="10" fill="{c}" {O}/><clipPath id="{cid}"><rect x="{x - 56}" y="{y - 66}" width="112" height="132" rx="8"/></clipPath>'
            f'<g clip-path="url(#{cid})">{bust(who, x, y + 10, .45, "happy", hat=gl())}</g>')

def hoop(x, y):
    return (f'<rect x="{x - 8}" y="{y}" width="16" height="400" fill="#9aa3ad" {O4}/><rect x="{x - 90}" y="{y - 110}" width="180" height="120" rx="8" fill="#fff" {O}/><rect x="{x - 40}" y="{y - 70}" width="80" height="60" fill="none" stroke="#ef3b2c" stroke-width="6"/>'
            f'<ellipse cx="{x}" cy="{y + 10}" rx="50" ry="12" fill="none" stroke="#ef6f1f" stroke-width="8"/>' + "".join(f'<path d="M{x - 46 + k * 18} {y + 14} L{x - 36 + k * 14} {y + 70}" stroke="#fff" stroke-width="3"/>' for k in range(6)))

def bball(x, y, r=34):
    return part("bob", f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ef8a1f" {O4}/><path d="M{x - r} {y} H{x + r} M{x} {y - r} V{y + r}" stroke="{K}" stroke-width="3"/><path d="M{x - r * .7:.0f} {y - r * .7:.0f} Q{x} {y} {x - r * .7:.0f} {y + r * .7:.0f}" fill="none" stroke="{K}" stroke-width="3"/>')

def cockpit():
    return (f'<rect width="600" height="600" fill="#3d4b5c"/><path d="M0 60 Q300 0 600 60 V300 H0 Z" fill="#bfe6ff" {O}/>' + smallcloud(150, 150, .7) + smallcloud(450, 120, .5)
            + part("bob", f'<g transform="translate(300 220) scale(.4)"><path d="M-160 0 Q-120 -30 100 -24 Q150 -20 160 0 Q150 16 100 18 L-140 16 Z" fill="#fff" {O}/><path d="M-20 -10 L-80 -90 H-40 L40 -10 Z" fill="#2f9be1" {O4}/></g>')
            + f'<path d="M0 300 H600 V600 H0 Z" fill="#5a6478"/><rect x="150" y="320" width="300" height="120" rx="12" fill="#2b2b38" {O}/>'
            + "".join(f'<circle cx="{x}" cy="{yy}" r="16" fill="#ffd23f" {O4}/>' for x in (200, 260, 340, 400) for yy in (360,)) + "".join(f'<rect x="{x}" y="400" width="30" height="20" rx="4" fill="{c}" {O4}/>' for x, c in ((190, "#3fbf7f"), (240, "#ef3b2c"), (330, "#2f9be1"), (380, "#3fbf7f"))))

def headset():
    return f'<path d="M-100 -10 Q-100 -130 0 -132 Q100 -130 100 -10" fill="none" stroke="{K}" stroke-width="12"/><rect x="-118" y="-30" width="30" height="50" rx="10" fill="#3d4b5c" {O4}/><rect x="88" y="-30" width="30" height="50" rx="10" fill="#3d4b5c" {O4}/><path d="M-100 20 Q-80 70 -30 70" fill="none" stroke="{K}" stroke-width="6"/>'

def cowboyhat(c="#c98a4b"):
    return f'<path d="M-150 -40 Q-150 -10 -110 -40 Q0 -70 110 -40 Q150 -10 150 -40 Q120 -70 80 -60 Q80 -140 0 -140 Q-80 -140 -80 -60 Q-120 -70 -150 -40 Z" fill="{c}" {O}/><path d="M-80 -70 H80" stroke="#7a4a22" stroke-width="10"/>'

def crosswalk(y=470):
    return f'<rect y="{y}" width="600" height="{600 - y}" fill="#7d8794"/>' + "".join(f'<rect x="{x}" y="{y + 20}" width="40" height="110" fill="#fff"/>' for x in range(60, 600, 80))

def desk(x, y=560):
    return f'<rect x="{x - 80}" y="{y - 100}" width="160" height="20" rx="6" fill="#c98a4b" {O4}/><rect x="{x - 70}" y="{y - 80}" width="14" height="80" fill="#8a5a33" {O4}/><rect x="{x + 56}" y="{y - 80}" width="14" height="80" fill="#8a5a33" {O4}/><rect x="{x - 40}" y="{y - 112}" width="60" height="14" fill="#fff" {O4}/>'

P = {}
# cover: Josh in his new glasses, the eye doctor smiling behind him
P["cover"] = svg("#e6f4f1", office() + doctor(150, 590, .55) + josh(370, 590, .66, "excited", glasses=True, wave=True))

# p3 "No way. I will look silly": Josh shakes his head while the doctor holds up the glasses
P["p3"] = svg("#e6f4f1", office() + doctor(170, 590, .62, "smile", wave=True, over=specs(128, -500, .6)) + josh(390, 590, .62, "mad") + bubble(390, 120, "No way!", 36, "right"))

# p4 lots of people wear glasses: a wall of smiling portraits, all in glasses
P["p4"] = svg("#e6f4f1", f'<rect width="600" height="600" fill="#e6f4f1"/>' + portrait(90, 110, "grandpa", "pt1", "#ffd27a") + portrait(230, 120, "teacher", "pt2", "#ff8fb1") + portrait(370, 110, "uncle", "pt3", "#7cc7ff")
    + portrait(510, 120, "mom", "pt4", "#8bd46a") + portrait(160, 290, "ben", "pt5", "#b06cff") + portrait(300, 300, "mia", "pt6", "#ffd23f") + portrait(440, 290, "dad", "pt7", "#ef8a3a")
    + f'<rect y="470" width="600" height="130" fill="#c9d6d3"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>' + cut_below(josh(300, 700, .55, "lookup"), 600, "jl4"))

# p5 a basketball player in glasses jumps to score a basket
P["p5"] = svg("#ffe9c4", f'<rect width="600" height="600" fill="#ffe9c4"/><rect y="480" width="600" height="120" fill="#e0a86a"/><path d="M0 480 H600" stroke="{K}" stroke-width="6"/>' + hoop(450, 160)
    + part("bob", person("billy", 220, 560, .62, "excited", hat=gl(), wave="both", wear=("shirt", "shorts", "shoes"), colors=dict(shirt="#ef3b2c", shorts="#ef3b2c", shoes="#fff"))) + bball(320, 150))

# p6 a firefighter in glasses sprays water on a fire
P["p6"] = svg("#ffe2c4", f'<rect width="600" height="600" fill="#ffe2c4"/>' + building(360, 480, 220, 300, "#c9a0a0") + part("bob", f'<path d="M400 280 Q380 220 420 170 Q430 220 460 200 Q470 250 440 280 Z" fill="#ff8a1f" {O4}/>')
    + f'<rect y="480" width="600" height="120" fill="#9aa3ad"/><path d="M0 480 H600" stroke="{K}" stroke-width="6"/>'
    + person("ben", 160, 590, .62, "happy", hat=gl() + firehelmet(), over=coat("#ffc83a") + f'<path d="M-92 -226 L92 -226 L180 -260" fill="none" stroke="{K}" stroke-width="28"/><path d="M-92 -226 L92 -226 L180 -260" fill="none" stroke="#ef3b2c" stroke-width="18"/>', colors=dict(pants="#3d4b5c", shoes="#2b2118"))
    + part("drift", f'<path d="M275 430 Q350 260 420 240" fill="none" stroke="#7cc7ff" stroke-width="20" stroke-linecap="round" opacity=".85"/>'))

# p7 a police officer in glasses keeps the crossing safe
P["p7"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + tree(80, 470, .6) + crosswalk() + person("mom", 160, 590, .62, "happy", hat=gl() + policecap(), wave=True, colors=dict(shirt="#2f5bd9", pants="#24407a", shoes="#2b2118"))
    + person("zoe", 380, 580, .42, "happy") + person("leo", 470, 585, .42, "happy"))

# p8 an airline pilot in glasses flies safely
P["p8"] = svg("#3d4b5c", cockpit() + cut_below(person("uncle", 130, 700, .7, "happy", hat=gl() + headset(), wave=True, wear=("shirt", "pants", "shoes", "jacket"), colors=dict(jacket="#24407a", shirt="#fff")), 600, "pil"))

# p9 a cowboy in glasses rounds up cattle on his horse
P["p9"] = svg("#ffe9b0", f'<rect width="600" height="600" fill="#ffe9b0"/>' + hills(420) + f'<rect y="440" width="600" height="160" fill="#e8c86a"/><path d="M0 440 H600" stroke="{K}" stroke-width="6"/>'
    + A.baby(470, 520, .3, "cow") + A.baby(560, 500, .25, "cow", True)
    + cut_below(person("grandpa", 235, 585, .5, "happy", hat=gl() + cowboyhat(), colors=dict(shirt="#3fbf7f")), 480, "cwb") + horse(240, 590, .7))

# p10 even some of Josh's friends wear glasses to read and write and do math
P["p10"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470, None) + f'<rect x="60" y="40" width="480" height="150" rx="10" fill="#2f6b4a" {O}/>' + text(300, 130, "2 + 3 = 5", 54, "#fff")
    + cut_below(person("nina", 150, 560, .5, "happy", hat=gl()), 460, "fr1") + cut_below(person("sam", 300, 560, .5, "smile", hat=gl("#ef3b2c")), 460, "fr2") + cut_below(person("zoe", 450, 560, .5, "happy"), 460, "fr3")
    + desk(150) + desk(300) + desk(450))

# p11 lots of people wear glasses - they look just like... (everyone together)
P["p11"] = svg("#e6f4f1", f'<rect width="600" height="600" fill="#e6f4f1"/>' + bust("grandpa", 90, 140, .5, hat=gl() + cowboyhat()) + bust("ben", 230, 130, .5, hat=gl() + firehelmet()) + bust("mom", 370, 140, .5, hat=gl() + policecap())
    + bust("uncle", 510, 130, .5, hat=gl() + headset()) + bust("billy", 160, 330, .5, hat=gl()) + bust("nina", 300, 320, .5, hat=gl()) + bust("sam", 440, 330, .5, hat=gl("#ef3b2c"))
    + f'<rect y="470" width="600" height="130" fill="#c9d6d3"/>' + part("bob", text(300, 540, "just like ...", 44, "#2f5bd9")))

# p12 "...me!": Josh in his new glasses, grinning, with the doctor at the door
P["p12"] = svg("#e6f4f1", office() + f'<rect x="30" y="150" width="160" height="320" fill="#fff" {O}/><rect x="40" y="160" width="140" height="310" fill="#a8692f"/>' + doctor(110, 590, .5, "smile")
    + josh_bust(380, 350, 1.3, "excited", glasses=True))

save("josh-gets-glasses", P)

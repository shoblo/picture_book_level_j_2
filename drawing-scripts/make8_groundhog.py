"""Groundhog Goes Outside — new pictures for Picture books 8th.
Gus the groundhog (a b6lib beaver-type biped recoloured groundhog brown, with buck teeth) lives in a cosy burrow
with Dad (a felt hat), Mom (an apron) and his sister Grace (a pink bow).  He looks everywhere for his shadow.
When he finally goes outside — in a green knitted hat and a yellow scarf — a crowd cheers and takes photos,
and there on the snow is his shadow.  Moving parts: eyes blink, the fire and camera flashes twinkle, snow drifts,
the ? bobs."""
from b8lib import *

HOG = ("#a8743f", "#e8c79a", "#6e4a22")
GRACE = ("#b8844a", "#f0d6b0", "#7a5428")
HR, HL = (80, -100), (-80, -100)

def hog(x, y, s=.6, expr="happy", hat="", over="", hands=(HL, HR), held="", flip=False, colors=HOG):
    return biped(x, y, s, "beaver", hands, expr, hat=hat, over=over, held=held, flip=flip, colors=colors)

def knit_hat():
    return (f'<path d="M-72 -30 Q-76 -110 0 -112 Q76 -110 72 -30 Z" fill="#3fae49" {O}/><rect x="-76" y="-42" width="152" height="26" rx="10" fill="#2f8f3a" {O4}/>'
            f'<circle cx="0" cy="-116" r="18" fill="#fff" {O4}/>' + "".join(f'<path d="M{dx} -100 v50" stroke="#2f8f3a" stroke-width="5"/>' for dx in (-40, -14, 14, 40)))

def scarf():
    return f'<path d="M-66 -200 Q0 -176 66 -200 L64 -176 Q0 -152 -64 -176 Z" fill="#ffd23f" {O4}/><path d="M30 -180 L44 -110 L70 -116 L54 -184 Z" fill="#ffd23f" {O4}/><path d="M38 -130 H62" stroke="#ef9f1c" stroke-width="5"/>'

def pj():
    return f'<path d="M-60 -196 Q0 -210 60 -196 L66 -60 Q0 -46 -66 -60 Z" fill="#cfe8ff" {O4}/>' + "".join(f'<path d="M{dx} -196 V-54" stroke="#7cc7ff" stroke-width="6"/>' for dx in (-36, -12, 12, 36))

def felthat():
    return f'<ellipse cx="0" cy="-48" rx="96" ry="18" fill="#8a5626" {O}/><path d="M-56 -50 Q-58 -118 0 -120 Q58 -118 56 -50 Z" fill="#8a5626" {O}/><path d="M-56 -66 H56" stroke="#ef4b3c" stroke-width="8"/>'

def apron():
    return f'<path d="M-50 -190 H50 L60 -40 H-60 Z" fill="#fff" {O4}/><path d="M-30 -120 H30" stroke="#ff8fa3" stroke-width="6"/>'

def bow():
    return f'<g transform="translate(40 -60)"><path d="M0 0 L-28 -18 V18 Z M0 0 L28 -18 V18 Z" fill="#ff5fa2" {O4}/><circle r="8" fill="#ff5fa2" {O4}/></g>'

def burrow(c="#d9a066"):
    """the inside of the burrow: earthy round walls, roots poking through, a wooden floor"""
    roots = "".join(f'<path d="M{rx} 0 q10 40 -6 70" fill="none" stroke="#8a5626" stroke-width="6" stroke-linecap="round"/>' for rx in (90, 260, 480))
    return (f'<rect width="600" height="600" fill="#8a5a32"/><path d="M-10 610 V200 Q-10 30 300 30 Q610 30 610 200 V610 Z" fill="{c}" {O}/>' + roots
            + f'<rect y="480" width="600" height="120" fill="#b07a44"/><path d="M0 480 H600" stroke="{K}" stroke-width="6"/>')

def fireplace(x, y):
    return (f'<path d="M{x - 90} {y} V{y - 150} Q{x} {y - 220} {x + 90} {y - 150} V{y} Z" fill="#b8b0a6" {O}/><path d="M{x - 50} {y} V{y - 110} Q{x} {y - 150} {x + 50} {y - 110} V{y} Z" fill="#3a2a20"/>'
            + part("twinkle", f'<path d="M{x - 30} {y} Q{x - 30} {y - 60} {x} {y - 90} Q{x + 30} {y - 60} {x + 30} {y} Z" fill="#ff9f1c" {O4}/><path d="M{x - 12} {y} Q{x - 10} {y - 30} {x} {y - 50} Q{x + 12} {y - 30} {x + 12} {y} Z" fill="#ffd23f"/>'))

def rounddoor(x, y, r=110, open_=False):
    if open_:
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#eef6ff" {O}/><path d="M{x - r} {y + 30} Q{x} {y - 10} {x + r} {y + 30} V{y + r * .8:.0f} H{x - r} Z" fill="#fff"/>' + cloud(x, y - 40, .4)
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#a0683a" {O}/>' + "".join(f'<path d="M{x + dx} {y - r * .9:.0f} V{y + r * .9:.0f}" stroke="#7a4a22" stroke-width="5"/>' for dx in (-60, -20, 20, 60)) + f'<circle cx="{x + 60}" cy="{y}" r="10" fill="#ffd23f" {O4}/>'

def snowfield(sky="#dfe9ff"):
    flakes = part("drift", "".join(f'<circle cx="{fx}" cy="{fy}" r="5" fill="#fff" stroke="#b8c4d8" stroke-width="2"/>' for fx, fy in ((60, 80), (180, 140), (300, 60), (420, 120), (540, 70), (120, 240), (480, 220), (360, 200))))
    return f'<rect width="600" height="600" fill="{sky}"/>' + flakes + f'<path d="M-10 380 Q300 340 610 380 V610 H-10 Z" fill="#ffffff" {O}/>'

def crowd(y=330, n=6, flash=True):
    who = ("mom", "kai", "zoe", "dad", "mia", "aunt", "jack", "nina")
    g = "".join(bust(who[k % len(who)], 60 + k * 96, y + (k % 2) * 16, .34, expr="happy") for k in range(n))
    cam = (f'<rect x="200" y="{y + 10}" width="50" height="34" rx="6" fill="#3d4651" {O4}/><circle cx="225" cy="{y + 27}" r="10" fill="#cfeaff" {O4}/>' + part("twinkle", f'<path d="M225 {y - 20} l6 14 14 2 -10 10 4 14 -14 -8 -14 8 4 -14 -10 -10 14 -2 Z" fill="#fff36b" {O4}/>')) if flash else ""
    return g + cam + f'<path d="M-10 {y + 70} Q300 {y + 40} 610 {y + 70} V610 H-10 Z" fill="#fff" {O}/>'

def shadow_of(x, y, s=1):
    return f'<ellipse cx="{x + 70 * s:.0f}" cy="{y}" rx="{120 * s:.0f}" ry="{22 * s:.0f}" fill="#8a94a8" opacity=".55"/>'

P = {}
# cover: Gus outside in his green hat and yellow scarf, smiling, with the cheering crowd behind
P["cover"] = svg("#dfe9ff", snowfield() + crowd(300) + shadow_of(300, 588, 1.2) + hog(300, 590, .95, "happy", hat=knit_hat(), over=scarf()))

# p3 it was the deep of winter; Gus was worried: he couldn't find his shadow (by the fire, in striped pyjamas)
P["p3"] = svg("#8a5a32", burrow() + fireplace(140, 480) + hog(370, 590, .8, "upset", over=pj()) + part("bob", text(520, 180, "?", 80, "#7c4dff")))

# p4 "Have you seen my shadow?" Gus asked Dad, at the burrow door in his hat and coat
P["p4"] = svg("#8a5a32", burrow("#e0ac74") + rounddoor(460, 330) + hog(150, 590, .65, "upset", over=pj()) + hog(380, 590, .85, "look", hat=felthat(), over=f'<path d="M-62 -196 L-70 -40 H70 L62 -196 Z" fill="#2f7de1" {O4}/>'))

# p5 Gus asked Mom: "Go back, step by step, until you find it" (Mom stirs a pot in the kitchen)
stove = f'<rect x="380" y="330" width="180" height="150" fill="#5d6670" {O}/><rect x="400" y="300" width="100" height="40" rx="8" fill="#ef4b3c" {O4}/><path d="M440 300 q10 -30 0 -50 M470 300 q10 -30 0 -50" fill="none" stroke="#fff" stroke-width="5" opacity=".8"/>'
P["p5"] = svg("#8a5a32", burrow("#e8b880") + stove + hog(320, 590, .8, "happy", over=apron(), hands=(HL, (90, -160))) + hog(120, 590, .6, "upset", over=pj()))

# p6 Gus asked Grace: "Try looking where you left it" (both brushing their teeth at the sink)
sink = f'<rect x="200" y="380" width="220" height="100" fill="#fff" {O}/><ellipse cx="310" cy="384" rx="100" ry="16" fill="#cfeaff" {O4}/><path d="M310 340 v30" stroke="#b8c0ca" stroke-width="10"/><rect x="250" y="140" width="120" height="150" rx="40" fill="#cfeaff" {O}/>'
brush = lambda hx, hy: f'<path d="M{hx} {hy} L{hx - 10} {hy - 80}" stroke="{K}" stroke-width="12"/><path d="M{hx} {hy} L{hx - 10} {hy - 80}" stroke="#2f9be1" stroke-width="6"/>'
P["p6"] = svg("#8a5a32", burrow("#f0c896") + sink + hog(140, 590, .66, "upset", over=pj(), hands=(HL, (60, -180)), held=brush(60, -180)) + hog(470, 590, .62, "look", hat=bow(), colors=GRACE, hands=((-60, -180), HR), held=brush(-60, -180)))

# p7 Gus stopped looking and began to shout: "HAS ANYBODY SEEN MY SHADOW?"
P["p7"] = svg("#8a5a32", burrow() + hog(150, 560, .5, "surprised", hat=felthat()) + hog(260, 560, .5, "surprised", over=apron()) + hog(370, 560, .45, "surprised", hat=bow(), colors=GRACE)
    + hog(480, 600, .7, "surprised", over=pj(), hands=((-60, -260), (60, -260))) + soundword(300, 130, "SHADOW?!", 56))

# p8 "Have you tried looking outside?" asked Dad; Gus dreams of his shadow out in the sunshine
dream = f'<rect x="250" y="90" width="300" height="190" fill="#bfe6ff"/><rect x="250" y="220" width="300" height="60" fill="#fff"/>' + sun(500, 130, 26) + shadow_of(380, 250, .5) + hog(370, 255, .3, "happy")
P["p8"] = svg("#8a5a32", burrow() + thought(400, 180, 300, 210, dream, (205, 350)) + hog(170, 590, .75, "look", over=pj()))

# p9 Gus left the burrow and went outside: people cheered, children waved and jumped, people shot photos
hole = f'<ellipse cx="300" cy="520" rx="110" ry="34" fill="#5a3a1a" {O}/>'
P["p9"] = svg("#dfe9ff", snowfield() + crowd(260, 6) + hole + hog(300, 520, .6, "surprised", hat=knit_hat(), over=scarf()) + kid("kai", 80, 600, .4, wave=True) + kid("mia", 530, 600, .4, wave=True))

# p10 Gus forgot about his shadow: Gus was a star! (there it is, right behind him on the snow)
P["p10"] = svg("#e9e2ff", snowfield("#e9e2ff") + crowd(270) + shadow_of(300, 588, 1.3) + hog(300, 590, 1.0, "proud", hat=knit_hat(), over=scarf())
    + stars([(110, 110, 1.4), (500, 90, 1.2), (440, 200, .8)]))

# p11 back in the burrow his family gathered around him; Gus grinned: "Did you find it?" asked Mom
P["p11"] = svg("#8a5a32", burrow() + rounddoor(300, 300, 110, open_=True) + hog(300, 590, .7, "proud", hat=knit_hat(), over=scarf())
    + hog(110, 590, .55, "look", over=apron()) + hog(490, 590, .6, "look", hat=felthat()) + bubble(190, 170, "Did you find it?", 30, "left"))

# p12 "Find what?" asked Gus (the whole family laughs together)
P["p12"] = svg("#ffe9d0", burrow("#f0c896") + hog(120, 590, .58, "happy", hat=felthat()) + hog(240, 590, .55, "happy", over=apron()) + hog(370, 590, .62, "proud", hat=knit_hat(), over=scarf())
    + hog(490, 590, .48, "happy", hat=bow(), colors=GRACE) + bubble(370, 160, "Find what?", 34, "left") + heart(130, 230, .5) + heart(500, 260, .5))

save("groundhog-goes-outside", P)

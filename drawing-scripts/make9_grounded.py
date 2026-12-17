"""Grounded to Earth — new pictures for Picture books 9th.
Zorb and his parents are new aliens drawn here: mint-green skin, a big round head with three bobbing
antennae, large dark eyes, silver jumpsuits with coloured belts (Zorb's suit is red, Mom's purple, Dad's
blue).  Not the book's design.  On Earth Zorb wears a "kid suit": he is a roster kid (Jack) with one tiny green
antenna peeking from his hair; at the end Mom and Dad are roster grown-ups (Aunt, Uncle) with the same tiny
antennae.  The other kids are roster kids (Ben, Nina, Kai, Zoe).  New props: the spaceship cabin (round
windows with stars, a control panel, a joystick, the big red button, a spilled cup), the ship in the sky with
a beam down to the park, a kickball, a home plate and a fence.  Moving parts: eyes blink, antennae twinkle,
panel lights twinkle, the ball bobs, the beam glows, clouds drift.  The sun never moves."""
from b9lib import *

SKIN, SKIN2 = "#9ee6b8", "#d8f8e4"

def alien(x, y, s=1, suit="#ef4b3c", expr="happy", hands=((-90, -120), (90, -120)), flip=False, held="", seat=False):
    """an alien standing (feet at x,y, about 380 tall at s=1); seat=True draws no legs (sitting in a chair)"""
    f = -1 if flip else 1
    legs = "" if seat else (f'<rect x="-46" y="-130" width="34" height="120" rx="14" fill="#c9ced6" {O}/><rect x="12" y="-130" width="34" height="120" rx="14" fill="#c9ced6" {O}/>'
                            f'<ellipse cx="-30" cy="-10" rx="34" ry="16" fill="{suit}" {O}/><ellipse cx="30" cy="-10" rx="34" ry="16" fill="{suit}" {O}/>')
    body = (f'<path d="M-60 -250 Q-70 -120 -56 -110 H56 Q70 -120 60 -250 Q0 -276 -60 -250 Z" fill="#dfe4ea" {O}/>'
            f'<rect x="-60" y="-150" width="120" height="22" fill="{suit}" {O4}/><circle cx="0" cy="-200" r="14" fill="{suit}" {O4}/>')
    arms = "".join(f'<path d="M{sx * 54} -236 Q{(sx * 54 + hx) / 2 + sx * 20} {(-236 + hy) / 2} {hx} {hy}" fill="none" stroke="{K}" stroke-width="26" stroke-linecap="round"/>'
                   f'<path d="M{sx * 54} -236 Q{(sx * 54 + hx) / 2 + sx * 20} {(-236 + hy) / 2} {hx} {hy}" fill="none" stroke="#dfe4ea" stroke-width="15" stroke-linecap="round"/>'
                   f'<circle cx="{hx}" cy="{hy}" r="18" fill="{SKIN}" {O4}/>' for sx, (hx, hy) in zip((-1, 1), hands))
    ants = "".join(f'<path d="M{ax * .4:.0f} -400 Q{ax} -450 {ax} -480" fill="none" stroke="{K}" stroke-width="7"/>' for ax in (-50, 0, 50)) + part(
        "twinkle", "".join(f'<circle cx="{ax}" cy="-484" r="11" fill="#ffd23f" {O4}/>' for ax in (-50, 0, 50)))
    head = (f'<ellipse cx="0" cy="-330" rx="96" ry="84" fill="{SKIN}" {O}/><ellipse cx="0" cy="-300" rx="56" ry="34" fill="{SKIN2}"/>'
            f'<path d="M-96 -330 q-30 -10 -34 -40 q24 6 34 16 M96 -330 q30 -10 34 -40 q-24 6 -34 16" fill="{SKIN}" {O4}/>')
    if expr == "mad":
        eyes = (f'<ellipse cx="-36" cy="-344" rx="22" ry="26" fill="{K}"/><ellipse cx="36" cy="-344" rx="22" ry="26" fill="{K}"/>'
                f'<path d="M-64 -382 L-14 -366 M64 -382 L14 -366" stroke="{K}" stroke-width="9" stroke-linecap="round"/>')
    else:
        eyes = part("blink", f'<ellipse cx="-36" cy="-344" rx="22" ry="28" fill="{K}"/><ellipse cx="36" cy="-344" rx="22" ry="28" fill="{K}"/>'
                    f'<circle cx="-28" cy="-354" r="7" fill="#fff"/><circle cx="44" cy="-354" r="7" fill="#fff"/>')
    mouth = {"happy": f'<path d="M-24 -300 Q0 -278 24 -300" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/>',
             "shout": f'<ellipse cx="0" cy="-292" rx="22" ry="18" fill="#c0392b" {O4}/>',
             "mad": f'<path d="M-22 -290 Q0 -306 22 -290" fill="none" stroke="{K}" stroke-width="7" stroke-linecap="round"/>',
             "calm": f'<path d="M-16 -296 h32" stroke="{K}" stroke-width="6" stroke-linecap="round"/>',
             "surprised": f'<ellipse cx="0" cy="-292" rx="12" ry="16" fill="#3d2a1a" {O4}/>'}[expr]
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{legs}{body}{ants}{head}{eyes}{mouth}{arms}{held}</g>'

def tiny_antenna():
    """the one tiny alien antenna peeking out of a 'kid suit' (person head coordinates)"""
    return f'<path d="M20 -96 Q34 -140 26 -170" fill="none" stroke="{K}" stroke-width="9"/>' + part("twinkle", f'<circle cx="26" cy="-176" r="15" fill="#9ee6b8" {O4}/>')

ZORB = "jack"
def zorbkid(x, y, s=.62, expr="happy", wave=False, over=""):
    return person(ZORB, x, y, s, expr, hat=tiny_antenna(), wave=wave, over=over, colors=dict(shirt="#dfe4ea", pants="#ef4b3c"))

def cabin(wall="#3a2a5a"):
    wins = "".join(f'<circle cx="{wx}" cy="130" r="62" fill="#1a1440" {O}/>' + stars([(wx - 20, 110, .3), (wx + 24, 150, .25)], "#fff36b") for wx in (110, 300, 490))
    lights = part("twinkle", "".join(f'<circle cx="{lx}" cy="500" r="12" fill="{c}" {O4}/>' for lx, c in ((90, "#ef3b2c"), (140, "#ffd23f"), (190, "#3fbf7f"), (420, "#2f9be1"), (470, "#ffd23f"), (520, "#ef3b2c"))))
    return (f'<rect width="600" height="600" fill="{wall}"/>' + wins + f'<path d="M0 460 H600 V600 H0 Z" fill="#5a4a8a" {O}/><path d="M0 460 L60 430 H540 L600 460" fill="#8a7ac0" {O}/>' + lights)

def chair(x, y, s=1, c="#ffb627"):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-100 -260 Q-110 -60 -80 -20 H80 Q110 -60 100 -260 Q0 -300 -100 -260 Z" fill="{c}" {O}/><rect x="-14" y="-20" width="28" height="40" fill="#5a4a8a" {O4}/></g>'

def joystick(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-40" y="-20" width="80" height="24" rx="8" fill="#2b2b36" {O4}/><path d="M0 -20 L20 -90" stroke="{K}" stroke-width="12"/><circle cx="22" cy="-96" r="18" fill="#ef3b2c" {O4}/></g>'

def redbutton(x, y, s=1, pressed=False):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-70" y="-30" width="140" height="40" rx="10" fill="#9aa3ad" {O}/>'
            f'<ellipse cx="0" cy="{-34 if not pressed else -26}" rx="52" ry="{26 if not pressed else 16}" fill="#ef3b2c" {O}/></g>')

def spill(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-20 -10 L20 -10 L30 30 L-10 40 Z" fill="#fff" {O4} transform="rotate(-60)"/>'
            + part("drift", '<path d="M10 20 Q40 50 90 40 Q60 70 10 50 Z" fill="#9be07a" stroke="#2b2118" stroke-width="3"/>') + '</g>')

def ufo(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-30" rx="70" ry="54" fill="#bfe9ff" fill-opacity=".8" {O}/><ellipse cx="0" cy="0" rx="170" ry="44" fill="#9aa3ad" {O}/>'
            + part("twinkle", "".join(f'<circle cx="{lx}" cy="6" r="10" fill="#ffd23f" {O4}/>' for lx in (-110, -55, 0, 55, 110))) + '</g>')

def park(sky="#fff6c0", gy=420, fence=True, sun_at=(510, 90)):
    g = f'<rect width="600" height="600" fill="{sky}"/>' + (sun(*sun_at, 40) if sun_at else "") + part("drift", cloud(140 if not sun_at or sun_at[0] > 300 else 420, 90, .5))
    g += "".join(tree(tx, gy, .6) for tx in (40, 560))
    if fence:
        g += f'<path d="M80 {gy} V{gy - 110} M520 {gy} V{gy - 110}" stroke="{K}" stroke-width="8"/><rect x="80" y="{gy - 110}" width="440" height="110" fill="none" stroke="#8a96a0" stroke-width="5" stroke-dasharray="10 10"/>'
    return g + f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="#8bd46a" {O}/>'

def kball(x, y, r=26):
    return part("bob", f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ef3b2c" {O}/><path d="M{x - r * .6:.0f} {y - r * .4:.0f} q{r * .6:.0f} {r * .3:.0f} {r * 1.2:.0f} 0" fill="none" stroke="#fff" stroke-width="4" opacity=".7"/>')

def plate(x, y, s=1):
    return f'<path d="M{x - 50 * s} {y} L{x - 50 * s} {y - 20 * s} L{x} {y - 40 * s} L{x + 50 * s} {y - 20 * s} L{x + 50 * s} {y} Z" fill="#ffffff" {O4}/>'

P = {}
# cover: Zorb, in his kid suit, kicks the ball in the park; the spaceship hovers in the sky
P["cover"] = svg("#fff6c0", park() + ufo(300, 120, .6) + zorbkid(300, 590, .72, "excited", wave="both") + kball(420, 560, 30))

# p3 Zorb wanted to take over Earth: "We have blasters!" Zorb said (stomping in the cabin)
P["p3"] = svg("#3a2a5a", cabin() + alien(150, 590, .55, "#7c4dff", "calm") + alien(300, 590, .62, "#ef4b3c", "shout", ((-90, -120), (110, -330))) + alien(460, 590, .6, "#2f9be1", "surprised"))

# p4 "Take a deep breath.  Count to ten.  You need to leave Earth alone," his mom said
P["p4"] = svg("#3a2a5a", cabin() + chair(380, 560, .9) + alien(380, 600, .52, "#ef4b3c", "mad", ((-40, -170), (40, -170)), seat=True)
    + alien(170, 590, .62, "#7c4dff", "calm", ((-90, -120), (120, -330))))

# p5 Zorb jumped over his dad and grabbed the controls: "You need to learn a lesson," his dad said
P["p5"] = svg("#3a2a5a", cabin() + chair(200, 560, .8, "#9be07a") + alien(200, 600, .5, "#2f9be1", "surprised", ((-110, -300), (110, -300)), seat=True)
    + joystick(420, 470, 1) + alien(380, 440, .45, "#ef4b3c", "shout", ((80, -60), (120, -90))) + spill(100, 470, .9))

# p6 his dad pushed a big red button; Zorb was sent to a park on Earth, where kids were playing kickball
P["p6"] = svg("#fff6c0", park(sun_at=None) + ufo(300, 110, .55)
    + f'<path d="M260 140 L150 560 H450 L340 140 Z" fill="#fff36b" opacity=".45"/>' + part("twinkle", f'<path d="M260 140 L150 560 H450 L340 140 Z" fill="none" stroke="#ffd23f" stroke-width="6" stroke-dasharray="14 12"/>')
    + zorbkid(300, 588, .62, "scared") + person("ben", 520, 520, .35, "happy") + person("nina", 80, 520, .35, "happy") + kball(470, 500, 16))

# p7 "I am Zorb, the ruler of Earth!" Zorb said; the kids stopped their game
P["p7"] = svg("#fff6c0", park() + person("nina", 90, 590, .55, "scared") + person("ben", 210, 520, .4, "lookup")
    + zorbkid(340, 588, .7, "excited", wave="both") + person("kai", 520, 588, .55, "scared") + kball(430, 560, 22))

# p8 they looked at Zorb and started to laugh: "You're just a little kid," a boy said
P["p8"] = svg("#fff6c0", park() + person("kai", 90, 588, .62, "excited") + zorbkid(270, 588, .55, "mad") + person("ben", 420, 588, .66, "happy", wave=True) + person("zoe", 535, 588, .5, "excited"))

# p9 Zorb looked at himself: he was inside a suit that made him look just like a kid
P["p9"] = svg("#e8ffd8", park("#e8ffd8", fence=False, sun_at=(90, 90)) + zorbkid(300, 588, .92, "lookdown"))

# p10 "I have blasters!" Zorb said.  The kids started to play again
P["p10"] = svg("#fff6c0", park() + plate(330, 480, .8) + person("nina", 330, 470, .38, "happy") + person("kai", 470, 460, .34, "happy") + kball(400, 430, 14)
    + zorbkid(140, 588, .7, "mad", wave=True))

# p11 Zorb was mad; he took a deep breath and counted to ten.  "Can I play?"  "Sure," the boy said
P["p11"] = svg("#e8ffd8", park("#e8ffd8") + plate(300, 590, 1.2) + person("ben", 200, 590, .78, "smile") + zorbkid(400, 590, .62, "happy"))

# p12 Zorb hadn't played kickball before; the kids taught him; no one made fun of him
P["p12"] = svg("#fff6c0", park() + person("ben", 75, 588, .52, "happy") + person("zoe", 185, 588, .5, "happy") + zorbkid(300, 588, .54, "excited")
    + person("kai", 415, 588, .5, "happy") + person("nina", 525, 588, .5, "excited") + kball(300, 200, 26))

# p13 a boy rolled the ball; Zorb kicked it over the fence; the team cheered
P["p13"] = svg("#fff6c0", park() + kball(470, 150, 26) + part("drift", '<path d="M330 500 Q400 300 460 180" fill="none" stroke="#ef4b3c" stroke-width="6" stroke-dasharray="8 14" stroke-linecap="round"/>')
    + plate(300, 600, 1.0) + zorbkid(300, 590, .62, "excited", wave="both") + person("nina", 110, 590, .5, "excited", wave="both") + person("kai", 500, 590, .5, "excited", wave=True))

# p14 Zorb saw two people watching the game: "Did you learn your lesson?"  "Dad, Mom, is that you?"
P["p14"] = svg("#e8ffd8", park("#e8ffd8") + person("aunt", 130, 560, .55, "smile", hat=tiny_antenna()) + person("uncle", 250, 560, .6, "smile", hat=tiny_antenna())
    + zorbkid(440, 588, .7, "lookup"))

# p15 "Do you still want to take over Earth?"  "No.  I just want to take over this game," Zorb said
P["p15"] = svg("#fff6c0", park() + person("aunt", 120, 590, .7, "happy", hat=tiny_antenna()) + person("uncle", 470, 590, .75, "happy", hat=tiny_antenna())
    + zorbkid(300, 588, .6, "excited") + kball(380, 560, 22))

save("grounded-to-earth", P)

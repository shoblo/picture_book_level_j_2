"""Moose on the Move — new pictures for Picture books 9th part 2.
The moose is new here: a tall brown moose seen from the side, long legs, a hump, a long droopy nose, a little
beard ("bell") and big flat antlers.  The others are borrowed: squirrel and deer (make_forest.py and b5lib),
beaver (make_pondlife.py), a standing bear (b6lib biped), a bird soaring (make9_legs.soarbird), and a new mole
with pink nose and paws peeking out of its molehill.  Forest backgrounds use make_forest's woods and stream.
Moving parts: eyes blink, tails wag, the bird's wings flap, leaves and ripples drift, Zzz drift, the stream
ripples, hearts bob.  The sun never moves."""
from b9blib import *

_F = borrow9("make_forest.py", ["woods", "stream", "squirrel", "oak"])
woods, stream, squirrel, oak = _F["woods"], _F["stream"], _F["squirrel"], _F["oak"]
beaver = borrow9("make_pondlife.py", ["beaver"])["beaver"]
soarbird = borrow9("make9_legs.py", ["soarbird"])["soarbird"]
BR, BR2, BR3 = "#8a5a34", "#6a4426", "#d9b98a"

def moose(x, y, s=1, flip=False, expr="happy", head_down=False, lying=False):
    """the moose, side view facing left, feet at x,y (about 420 tall at s=1, 480 long).
    expr: happy, sad, worried, sleepy, grin.  lying: legs folded under (resting in the grass)."""
    f = -1 if flip else 1
    if lying:
        legs = f'<ellipse cx="-80" cy="-24" rx="70" ry="24" fill="{BR2}" {O}/><ellipse cx="110" cy="-24" rx="70" ry="24" fill="{BR2}" {O}/>'
        by = 100
    else:
        legs = "".join(f'<path d="M{lx} -170 L{lx + dx} -90 L{lx} 0" fill="none" stroke="{K}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'
                       f'<path d="M{lx} -170 L{lx + dx} -90 L{lx} 0" fill="none" stroke="{BR2}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>'
                       f'<rect x="{lx - 14}" y="-14" width="28" height="18" rx="4" fill="#3d2a1a" {O4}/>' for lx, dx in ((-120, -6), (-70, 6), (90, -6), (140, 6)))
        by = 0
    body = (part("wag", f'<path d="M190 -{230 - by} l26 -10 l-10 30 Z" fill="{BR2}" {O4}/>', "0% 50%")
            + f'<path d="M-160 -{190 - by} Q-150 -{300 - by} -60 -{310 - by} Q40 -{300 - by} 120 -{290 - by} Q200 -{280 - by} 200 -{200 - by} Q190 -{140 - by} 100 -{140 - by} H-120 Q-170 -{140 - by} -160 -{190 - by} Z" fill="{BR}" {O}/>')
    def antler(ax, ay, sc):
        return (f'<g transform="translate({ax} {ay}) scale({sc})"><path d="M0 0 Q20 -40 60 -60 Q90 -90 80 -120 Q100 -100 110 -80 Q120 -110 140 -112 Q140 -80 120 -56 Q150 -70 170 -60 Q150 -30 100 -24 Q60 -10 20 10 Z" fill="{BR3}" {O}/></g>')
    hy = (60 if head_down else 0) - (0 if not lying else -by)
    head = f'<g transform="translate(0 {hy})">' + antler(-170, -336, .8)   # the far antler, behind the head
    head += (f'<path d="M-150 -{270} Q-190 -{330} -230 -{320} Q-290 -{310} -300 -{250} Q-300 -{215} -270 -{210} Q-220 -{215} -190 -{230} Q-160 -{240} -150 -{270} Z" fill="{BR}" {O}/>'
             f'<path d="M-200 -{220} q6 40 -10 54 q-14 -20 -8 -50 Z" fill="{BR2}" {O4}/><ellipse cx="-284" cy="-{238}" rx="8" ry="6" fill="#3d2a1a"/>'
             f'<path d="M-190 -{320} q-20 -36 -40 -30 q10 26 28 40 Z" fill="{BR2}" {O4}/>')
    head += antler(-200, -326, 1)              # the near antler, in front of the head
    if expr == "sleepy":
        eye = f'<path d="M-250 -{290} q10 8 20 0" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'
    else:
        eye = part("blink", f'<circle cx="-240" cy="-{290}" r="11" fill="#fff" stroke="{K}" stroke-width="3"/><circle cx="-243" cy="-{289}" r="6" fill="{K}"/>')
        if expr in ("sad", "worried"):
            eye += f'<path d="M-258 -{312} L-228 -{304}" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'
    mouth = {"happy": f'<path d="M-290 -{224} q16 12 34 2" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round"/>',
             "grin": f'<path d="M-292 -{226} q18 20 40 2 Z" fill="#fff" stroke="{K}" stroke-width="4"/>',
             "sad": f'<path d="M-290 -{216} q16 -10 34 -2" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round"/>',
             "worried": f'<path d="M-290 -{220} q8 -6 16 0 q8 6 16 0" fill="none" stroke="{K}" stroke-width="4"/>',
             "sleepy": f'<path d="M-290 -{222} q16 8 30 0" fill="none" stroke="{K}" stroke-width="4"/>'}[expr]
    head += eye + mouth + '</g>'
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{legs}{body}{head}</g>'

def mole(x, y, s=1):
    """a mole peeking out of its molehill, hill base at y"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 0 Q-60 -80 0 -84 Q60 -80 110 0 Z" fill="#8a5a34" {O}/>'
            f'<ellipse cx="0" cy="-90" rx="50" ry="44" fill="#4a3a3a" {O}/><ellipse cx="0" cy="-74" rx="16" ry="12" fill="#ff9fb0" {O4}/>'
            f'<path d="M-24 -100 q6 4 12 0 M12 -100 q6 4 12 0" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'
            f'<ellipse cx="-50" cy="-60" rx="24" ry="14" fill="#ff9fb0" {O4}/><ellipse cx="50" cy="-60" rx="24" ry="14" fill="#ff9fb0" {O4}/></g>')

def bigleaves(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<path d="M0 0 Q{30 * math.cos(a):.0f} {30 * math.sin(a) - 20:.0f} {60 * math.cos(a):.0f} {60 * math.sin(a):.0f} Q{20 * math.cos(a):.0f} {20 * math.sin(a) + 10:.0f} 0 0 Z" fill="#5bbf4a" {O4}/>' for a in (-2.6, -1.9, -1.2, -.5)) + '</g>'

def clearing(sky="#dff3ff", gy=460):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + sun(510, 80, 36) + part("drift", cloud(140, 90, .5))
            + pine(40, gy, .8) + pine(560, gy, .9) + f'<path d="M-10 {gy} Q300 {gy - 24} 610 {gy} V610 H-10 Z" fill="#8bd46a" {O}/>')

def bear_fishing(x, y, s=.6, expr="happy"):
    fishy = f'<g transform="translate(110 -170) rotate(20)"><path d="M-50 0 Q0 -30 50 0 Q0 30 -50 0 Z" fill="#7cc7ff" {O4}/><path d="M50 0 l24 -18 v36 Z" fill="#7cc7ff" {O4}/><circle cx="-30" cy="-4" r="5" fill="{K}"/></g>'
    return biped(x, y, s, "bear", ((-80, -110), (110, -170)), expr, held=fishy)

P = {}
# cover: the moose walks into his new forest with a bundle of leaves in his mouth's reach and a smile
P["cover"] = svg("#dff3ff", clearing() + moose(330, 560, .85, expr="happy") + part("drift", cloud(430, 140, .4)))

# p3 a moose moved to a new forest; he decided to go meet the other animals
P["p3"] = svg("#e6f4ff", woods("#e6f4ff", 470) + oak(470, 470, .6) + f'<path d="M150 610 Q240 520 300 470 H360 Q330 540 420 610 Z" fill="#d9c7a0" {O}/>'
    + moose(330, 590, .72, expr="grin"))

# p4 he met a squirrel running on a branch: "I bet you're good at climbing trees"
branch = f'<path d="M600 210 Q450 220 330 250" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M600 210 Q450 220 330 250" stroke="#a0683a" stroke-width="18" stroke-linecap="round"/>' + bigleaves(360, 236, .8)
P["p4"] = svg("#e6f4ff", woods("#e6f4ff", 480) + branch + squirrel(450, 212, .6) + moose(260, 600, .7, expr="happy"))

# p5 "I can't climb trees with hooves like these," said the moose
hoof = f'<g transform="translate(420 300)"><circle cx="0" cy="0" r="120" fill="#ffffff" {O}/><path d="M-50 -100 V20 Q-50 60 -10 60 H0 V-10 H10 V60 Q50 60 50 20 V-100" fill="{BR2}" {O}/><path d="M-56 30 Q0 80 56 30 L56 70 H-56 Z" fill="#3d2a1a" {O4}/></g>'
P["p5"] = svg("#e6f4ff", woods("#e6f4ff", 480) + moose(230, 600, .72, expr="sad") + hoof)

# p6 he met a beaver at the stream: "You could build a big dam"
dam = "".join(f'<rect x="{dx}" y="{dy}" width="150" height="22" rx="10" fill="#a0683a" {O4} transform="rotate({r} {dx + 75} {dy})"/>' for dx, dy, r in ((380, 470, -6), (400, 490, 4), (370, 510, -3), (410, 450, 8)))
P["p6"] = svg("#e6f4ff", woods("#e6f4ff", 420) + stream(420) + dam + beaver(470, 440, .55) + moose(220, 560, .66, expr="happy"))

# p7 "I can swim, but I can't build a dam," replied the moose (swimming in the stream)
water = f'<rect y="420" width="600" height="190" fill="#5ac8f5"/>' + part("drift", "".join(f'<path d="M{x} {yy} q20 -10 40 0 t40 0" fill="none" stroke="#fff" stroke-width="5"/>' for x, yy in ((60, 480), (360, 520), (470, 450), (180, 570))))
P["p7"] = svg("#e6f4ff", f'<rect width="600" height="600" fill="#e6f4ff"/>' + pine(60, 340, .7) + pine(540, 340, .7) + moose(330, 600, .75, expr="happy") + water
    + f'<path d="M0 420 Q300 410 600 420" fill="none" stroke="#ffffff" stroke-width="8" opacity=".7"/>')

# p8 he met a bear fishing nearby: "Would you like some fish?"
P["p8"] = svg("#e6f4ff", woods("#e6f4ff", 420) + stream(420) + bear_fishing(470, 470, .6, "happy") + moose(200, 560, .62, expr="happy"))

# p9 "Thank you, but I only eat plants and twigs," said the moose
bush = blob([(90, 520, 70), (150, 500, 60), (40, 500, 50)], "#4caa3a", w=6) + "".join(bigleaves(bx, by, .5) for bx, by in ((80, 470), (150, 455)))
P["p9"] = svg("#e9f7e0", clearing("#e9f7e0") + moose(380, 590, .74, expr="grin", head_down=True) + bush)

# p10 he almost stepped on a mole: "You must sleep in a big hole"
P["p10"] = svg("#e6f4ff", woods("#e6f4ff", 470) + moose(280, 590, .7, expr="worried") + mole(470, 590, .7))

# p11 "No, I sleep on the ground," replied the moose
P["p11"] = svg("#2a3a6a", f'<rect width="600" height="600" fill="#2a3a6a"/>' + moon(500, 90, 34) + part("twinkle", stars([(80, 80, .6), (260, 60, .5), (400, 150, .5)], "#fff36b"))
    + pine(60, 460, .8) + f'<path d="M-10 460 Q300 440 610 460 V610 H-10 Z" fill="#4a7a4a" {O}/>' + moose(330, 560, .7, expr="sleepy", lying=True) + zzz(140, 270, .9))

# p12 he saw a bird flying in the sky: "Use your wings to fly up here"
P["p12"] = svg("#bfe9ff", clearing("#bfe9ff", 480) + soarbird(300, 150, .7, "#ff8a1f", "#c0392b") + moose(260, 600, .66, expr="happy"))

# p13 "My antlers aren't wings, and I can't fly," the moose called back
P["p13"] = svg("#bfe9ff", clearing("#bfe9ff", 480) + soarbird(240, 110, .45, "#ff8a1f", "#c0392b", flip=True) + moose(300, 600, .72, expr="sad"))

# p14 the moose was getting more and more upset: none of the others seemed to understand him
P["p14"] = svg("#c8d4e4", woods("#c8d4e4", 470) + moose(320, 600, .74, expr="sad", head_down=True)
    + f'<path d="M132 452 q-8 16 0 22 q8 -6 0 -22 Z" fill="#7cc7ff" stroke="{K}" stroke-width="3"/>')

# p15 then he met some deer in a clearing: "I love your big antlers." "Would you like some leaves?" "Come play with us!"
P["p15"] = svg("#e9f7e0", clearing("#e9f7e0") + moose(230, 600, .66, expr="grin") + deer(470, 520, .34, flip=True) + deer(390, 590, .4, flip=True) + deer(540, 590, .4, flip=True))

# p16 they played together until they fell asleep in the grass; the moose decided he was going to like his new home
P["p16"] = svg("#ffc89a", f'<rect width="600" height="600" fill="#ffc89a"/><rect y="200" width="600" height="300" fill="#ffd9a0"/>' + sun(300, 330, 60)
    + pine(40, 450, .8) + pine(560, 450, .8) + f'<path d="M-10 450 Q300 430 610 450 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + moose(300, 580, .66, expr="sleepy", lying=True) + deer(520, 590, .4, flip=True) + heart(470, 380, .6) + zzz(120, 330, .7))

save("moose-on-the-move", P)

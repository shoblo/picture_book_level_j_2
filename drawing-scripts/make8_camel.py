"""The Camel and the Pig — new pictures for Picture books 8th.
Two animals drawn here: camel8, a tall one-humped camel with a red-and-yellow blanket over her hump and a long
neck that can stand up, bend down or stretch right over a wall; and pig8, a short round pig with brown
patches, little ears and a curly tail.  The road runs past palm trees; the garden has a stone wall with a
barred gate (locked with a padlock, with a gap under it) and rows of cabbages, carrots and tomatoes.
Moving parts: eyes blink, tails wag, palm leaves sway (tilt), sparkles twinkle, leaves drift."""
from b8lib import *

TAN, TAN2 = "#e8b064", "#c98a3a"
PINK, PINK2 = "#ffb8c6", "#e88aa0"

def camel8(x, y, s=.6, expr="happy", neck="up", flip=False, held=""):
    """a one-humped camel facing right, feet at x,y (about 470 tall at s=1 with the neck up)"""
    legs = "".join(f'<path d="M{lx} -220 L{lx + dx} -16" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M{lx} -220 L{lx + dx} -16" stroke="{TAN}" stroke-width="18" stroke-linecap="round"/>'
                   f'<ellipse cx="{lx + dx + 6}" cy="-10" rx="20" ry="10" fill="{TAN2}" {O4}/>' for lx, dx in ((-90, -6), (-50, 8), (70, -6), (104, 8)))
    tail = part("wag", f'<path d="M-130 -270 Q-160 -230 -150 -180" fill="none" stroke="{K}" stroke-width="10"/><path d="M-158 -186 l8 22 l10 -20 Z" fill="{TAN2}" {O4}/>', "0% 0%")
    body = (f'<ellipse cx="0" cy="-260" rx="140" ry="72" fill="{TAN}" {O}/><path d="M-90 -300 Q-40 -420 30 -310 Z" fill="{TAN}" {O}/>'
            f'<path d="M-96 -296 Q-40 -380 36 -304 L30 -284 Q-40 -350 -90 -276 Z" fill="#ef4b3c" {O4}/>'
            + "".join(f'<path d="M{fx} {fy} v14" stroke="#ffd23f" stroke-width="6"/>' for fx, fy in ((-84, -282), (-60, -306), (-30, -318), (0, -312), (24, -296))))
    heads = {"up": ("M100 -290 Q140 -330 150 -420 L190 -420 Q190 -320 130 -230 Z", 170, -450, 0),
             "down": ("M100 -290 Q170 -300 210 -230 L230 -250 Q190 -320 130 -230 Z", 240, -230, 40),
             "reach": ("M100 -290 Q190 -360 250 -440 L280 -420 Q220 -340 130 -230 Z", 290, -460, 10)}
    nd, hx, hy, hr = heads[neck]
    if expr == "laugh":
        mouth = f'<path d="M{hx + 34} {hy + 14} Q{hx + 50} {hy + 36} {hx + 64} {hy + 12} Z" fill="#e05050" {O4}/>'
        eye = f'<path d="M{hx + 4} {hy - 6} q10 -10 20 0" fill="none" stroke="{K}" stroke-width="5"/>'
    elif expr == "chew":
        mouth = f'<path d="M{hx + 40} {hy + 18} q10 6 22 -2" fill="none" stroke="{K}" stroke-width="4"/>' + "".join(f'<path d="M{hx + 52 + dx} {hy + 20} l12 18 l8 -14 Z" fill="#5bbf4a" {O4}/>' for dx in (0, 14))
        eye = part("blink", f'<circle cx="{hx + 14}" cy="{hy - 6}" r="6" fill="{K}"/>')
    else:
        mouth = f'<path d="M{hx + 36} {hy + 16} q12 8 26 -2" fill="none" stroke="{K}" stroke-width="4"/>'
        eye = part("blink", f'<circle cx="{hx + 14}" cy="{hy - 6}" r="6" fill="{K}"/><circle cx="{hx + 16}" cy="{hy - 8}" r="2" fill="#fff"/>')
    head = (f'<path d="{nd}" fill="{TAN}" {O}/><g transform="rotate({hr} {hx} {hy})"><path d="M{hx - 30} {hy - 10} Q{hx - 20} {hy - 40} {hx + 20} {hy - 30} Q{hx + 70} {hy - 20} {hx + 70} {hy + 10} Q{hx + 60} {hy + 30} {hx + 20} {hy + 24} Q{hx - 30} {hy + 20} {hx - 30} {hy - 10} Z" fill="{TAN}" {O}/>'
            f'<path d="M{hx - 16} {hy - 26} l-8 -20 l18 10" fill="{TAN2}" {O4}/><circle cx="{hx + 58}" cy="{hy - 2}" r="4" fill="{K}"/>' + eye + mouth + '</g>')
    g = tail + legs + body + head + held
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{g}</g>'

def pig8(x, y, s=.6, expr="happy", flip=False, squash=1.0):
    """a short round pig facing left, feet at x,y (about 150 tall at s=1); squash < 1 flattens him"""
    legs = "".join(f'<rect x="{lx}" y="-40" width="22" height="40" rx="6" fill="{PINK}" {O4}/><rect x="{lx}" y="-10" width="22" height="10" fill="#7a4a3a"/>' for lx in (-60, -24, 20, 50))
    tail = part("wag", f'<path d="M84 -90 q24 -10 18 10 q-8 14 -20 -2 q-4 -12 12 -14" fill="none" stroke="{K}" stroke-width="5"/>', "0% 50%")
    body = (f'<ellipse cx="0" cy="-80" rx="90" ry="58" fill="{PINK}" {O}/><ellipse cx="30" cy="-100" rx="26" ry="18" fill="#b06a4a" opacity=".8"/><ellipse cx="50" cy="-60" rx="16" ry="12" fill="#b06a4a" opacity=".8"/>')
    if expr == "laugh":
        mouth = f'<path d="M-116 -70 Q-100 -46 -84 -70 Z" fill="#e05050" {O4}/>'; eye = f'<path d="M-96 -116 q8 -8 16 0" fill="none" stroke="{K}" stroke-width="5"/>'
    elif expr == "chew":
        mouth = f'<path d="M-114 -66 q12 8 24 0" fill="none" stroke="{K}" stroke-width="4"/>' + f'<path d="M-130 -62 q-20 10 -12 30 q14 -6 12 -30 Z" fill="#5bbf4a" {O4}/>'
        eye = part("blink", f'<circle cx="-88" cy="-114" r="6" fill="{K}"/>')
    elif expr == "look":
        mouth = f'<path d="M-112 -68 q10 6 20 0" fill="none" stroke="{K}" stroke-width="4"/>'; eye = part("blink", f'<circle cx="-88" cy="-118" r="6" fill="{K}"/><circle cx="-86" cy="-121" r="2" fill="#fff"/>')
    else:
        mouth = f'<path d="M-114 -70 q12 10 24 0" fill="none" stroke="{K}" stroke-width="4"/>'; eye = part("blink", f'<circle cx="-88" cy="-114" r="6" fill="{K}"/><circle cx="-86" cy="-117" r="2" fill="#fff"/>')
    head = (f'<circle cx="-84" cy="-100" r="44" fill="{PINK}" {O}/><path d="M-70 -138 l10 -26 l14 22 Z M-104 -136 l-6 -24 l20 14 Z" fill="{PINK2}" {O4}/>'
            f'<ellipse cx="-124" cy="-92" rx="18" ry="16" fill="{PINK2}" {O4}/><circle cx="-130" cy="-94" r="3" fill="{K}"/><circle cx="-120" cy="-94" r="3" fill="{K}"/>'
            f'<ellipse cx="-72" cy="-86" rx="9" ry="6" fill="#ff7a90" opacity=".6"/>' + eye + mouth)
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s * squash})">{tail}{legs}{body}{head}</g>'

def palm(x, y, s=1):
    trunk = "".join(f'<path d="M{-10 + k * 2} {-k * 40} l24 -6" stroke="#8a5626" stroke-width="5"/>' for k in range(1, 7))
    leaves = part("tilt", "".join(f'<path d="M0 -270 Q{dx * .6:.0f} {-330 + dy * .3:.0f} {dx} {dy - 250}" fill="none" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M0 -270 Q{dx * .6:.0f} {-330 + dy * .3:.0f} {dx} {dy - 250}" fill="none" stroke="#3fae49" stroke-width="20" stroke-linecap="round"/>' for dx, dy in ((-130, 40), (130, 40), (-90, -40), (90, -40), (0, -70))), "50% 100%")
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-16 0 Q-10 -150 0 -270 L16 -270 Q10 -150 16 0 Z" fill="#a8743a" {O}/>{trunk}{leaves}</g>'

def road(sky="#cfeeff"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + sun(520, 80, 34) + f'<path d="M-10 320 Q150 280 300 310 T610 300 V610 H-10 Z" fill="#a8d06a" {O}/>'
            + f'<path d="M-10 470 Q300 430 610 470 V560 Q300 520 -10 560 Z" fill="#f2d48a" {O4}/>' + palm(70, 360, .8) + palm(540, 350, .7))

def sparkle(x, y):
    return part("twinkle", f'<path d="M{x} {y - 24} l6 18 18 6 -18 6 -6 18 -6 -18 -18 -6 18 -6 Z" fill="#fff36b" {O4}/>')

def veg_rows(y0=330):
    out = ""
    for k, yy in enumerate(range(y0, y0 + 120, 40)):
        for x in range(30, 600, 70):
            if k == 0:
                out += f'<circle cx="{x}" cy="{yy}" r="18" fill="#7cd65a" {O4}/><path d="M{x - 10} {yy} q10 -10 20 0" fill="none" stroke="#3fae49" stroke-width="3"/>'
            elif k == 1:
                out += f'<path d="M{x} {yy + 14} l-8 -28 h16 Z" fill="#ff8a1f" {O4}/><path d="M{x} {yy - 14} l-8 -12 M{x} {yy - 14} l8 -12" stroke="#3fae49" stroke-width="4"/>'
            else:
                out += f'<circle cx="{x}" cy="{yy}" r="12" fill="#ef3b2c" {O4}/>'
    return out

def wall(gate_x=300, gx_w=150, wy=320, ground=470, gap=44):
    """the garden wall from wy to the ground, with a barred gate (a gap of `gap` under it) and a padlock"""
    stones = "".join(f'<path d="M0 {y} H600" stroke="#9a8f80" stroke-width="3"/>' for y in range(wy + 34, ground, 34))
    bars = "".join(f'<path d="M{x} {wy + 10} V{ground - gap}" stroke="{K}" stroke-width="9"/>' for x in range(int(gate_x - gx_w / 2 + 14), int(gate_x + gx_w / 2), 22))
    return (f'<clipPath id="wallc"><path d="M0 {wy} H{gate_x - gx_w / 2} V{ground} H{gate_x + gx_w / 2} V{wy} H600 V{ground} H0 Z"/></clipPath>'
            f'<g clip-path="url(#wallc)"><rect y="{wy}" width="600" height="{ground - wy}" fill="#d8cfc0"/>{stones}</g>'
            f'<path d="M0 {wy} H{gate_x - gx_w / 2} V{ground} M{gate_x + gx_w / 2} {ground} V{wy} H600" fill="none" stroke="{K}" stroke-width="6"/>'
            + bars + f'<path d="M{gate_x - gx_w / 2} {wy + 20} H{gate_x + gx_w / 2} M{gate_x - gx_w / 2} {ground - gap} H{gate_x + gx_w / 2}" stroke="{K}" stroke-width="9"/>'
            + f'<rect x="{gate_x - 14}" y="{(wy + ground) / 2 - 10}" width="28" height="24" rx="4" fill="#ffd23f" {O4}/><path d="M{gate_x - 8} {(wy + ground) / 2 - 10} v-10 a8 8 0 0 1 16 0 v10" fill="none" stroke="{K}" stroke-width="4"/>')

def gardenscene(sky="#cfeeff"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + sun(80, 70, 30) + f'<rect y="200" width="600" height="270" fill="#8bd46a"/>' + veg_rows(230)
            + palm(520, 210, .5) + f'<path d="M-10 470 H610 V610 H-10 Z" fill="#f2d48a" {O}/>')

P = {}
# cover: the tall camel and the short pig on the road between palm trees
P["cover"] = svg("#cfeeff", road() + camel8(330, 560, .78, "happy") + pig8(180, 580, .7, "happy", flip=True))

# p3 a camel and a pig meet on a road
P["p3"] = svg("#cfeeff", road() + camel8(200, 560, .7, "happy", "down") + pig8(470, 580, .7, "look"))

# p4 "You are very tall!" said the pig. "You are very short!" said the camel (dashed lines show the heights)
marks = (f'<path d="M40 160 H580" stroke="#7c4dff" stroke-width="4" stroke-dasharray="14 10"/><path d="M40 470 H580" stroke="#7c4dff" stroke-width="4" stroke-dasharray="14 10"/>'
         + text(50, 150, "tall", 30, "#7c4dff", "start") + text(50, 460, "short", 30, "#7c4dff", "start"))
P["p4"] = svg("#cfeeff", road() + marks + camel8(220, 560, .8, "happy", "up") + pig8(470, 580, .66, "look"))

# p5 "Being tall is the best," laughed the camel. "Being short is the best," laughed the pig
P["p5"] = svg("#cfeeff", road() + camel8(210, 560, .74, "laugh", "up") + pig8(460, 580, .72, "laugh"))

# p6 "I'll bet you my hump it's better to be tall," said the camel (her hump sparkles)
P["p6"] = svg("#cfeeff", road() + camel8(260, 570, .88, "happy", "up") + sparkle(270, 200) + sparkle(160, 230) + pig8(500, 590, .55, "look"))

# p7 "I'll bet you my curly tail it's better to be short," said the pig (his tail sparkles)
P["p7"] = svg("#cfeeff", road() + camel8(100, 560, .55, "happy", "up") + pig8(420, 590, 1.0, "happy") + sparkle(540, 470) + sparkle(510, 420))

# p8 they walk along the road together; soon they become very hungry (tummies rumble)
P["p8"] = svg("#ffe9c9", road("#ffe9c9") + camel8(260, 560, .68, "happy", "up") + pig8(160, 580, .55, "look", flip=True)
    + part("drift", text(300, 140, "rumble!", 34, "#a0683a") + text(130, 420, "rumble!", 26, "#a0683a")))

# p9 the road passes a garden full of vegetables; a wall keeps everyone out; the gate is locked
P["p9"] = svg("#cfeeff", gardenscene() + wall() + camel8(110, 590, .5, "happy", "up") + pig8(480, 590, .55, "look", flip=True))

# p10 "Watch this!" — the camel reaches her long neck right over the wall and begins to eat
P["p10"] = svg("#cfeeff", gardenscene() + wall(450) + camel8(110, 600, .66, "chew", "reach") + pig8(360, 600, .5, "look", flip=True))

# p11 "Watch this!" — the pig squeezes under the gate and begins to eat ("I told you it was better to be short!")
inside = f'<clipPath id="ins"><rect width="600" height="470"/></clipPath>'
P["p11"] = svg("#cfeeff", gardenscene() + inside + f'<g clip-path="url(#ins)">{pig8(330, 430, .55, "chew")}</g>' + wall(300, 150, 320, 470, 44)
    + camel8(480, 600, .48, "happy", "up", flip=True) + part("drift", "".join(f'<path d="M{x} {y} q10 -14 20 0 q-10 14 -20 0 Z" fill="#5bbf4a" {O4}/>' for x, y in ((260, 380), (400, 360)))))

# p12 the camel keeps her hump and the pig keeps his curly tail: sometimes it's good to be tall, sometimes short
P["p12"] = svg("#ffe9c9", road("#ffe9c9") + camel8(330, 560, .74, "laugh", "up") + pig8(170, 580, .7, "laugh", flip=True) + sparkle(300, 210) + sparkle(250, 470))

save("the-camel-and-the-pig", P)

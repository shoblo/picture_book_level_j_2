"""Beanie and the Missing Bear — new pictures for Picture books 8th.
Beanie (roster Mia in a purple detective cap and orange vest, with a magnifying glass and notebook) solves her
first mystery at home: little sister Clare (roster Zoe, small) has lost her teddy bear.  Not on Dad's green
armchair, not in the bed of Chomps (our white pup with tan ears, who runs off with a sock) — it is rolled up
in baby brother Danny's (roster Jack, small) old green blanket.
Moving parts: eyes blink, Chomps's tail wags, the ? and hearts bob, the magnifier glints (twinkle)."""
from b8lib import *
import animals as A

_p = borrow8("make7_stars.py", ["puppy_sit"]); puppy_sit = _p["puppy_sit"]
BEANIE = dict(shirt="#ff9f43", pants="#3f6fb5", shoes="#7c4dff")

def detcap():
    """a purple detective cap with a short brim (head coordinates)"""
    return (f'<path d="M-100 -46 Q-104 -134 0 -136 Q104 -134 100 -46 Z" fill="#7c4dff" {O}/><path d="M-30 -132 Q0 -150 30 -132" fill="none" stroke="{K}" stroke-width="5"/>'
            f'<path d="M40 -54 Q120 -60 150 -36 Q100 -24 40 -36 Z" fill="#5a2fd0" {O}/><circle cx="0" cy="-140" r="12" fill="#ffd23f" {O4}/>')

def glass(hx, hy, r=40, up=True):
    """a magnifying glass held at hx,hy (body coordinates), lens above the hand"""
    lx, ly = hx + 20, hy - 90 if up else hy + 90
    return (f'<path d="M{hx} {hy} L{lx} {ly + r * (1 if up else -1)}" stroke="{K}" stroke-width="18" stroke-linecap="round"/><path d="M{hx} {hy} L{lx} {ly + r * (1 if up else -1)}" stroke="#a0683a" stroke-width="10" stroke-linecap="round"/>'
            f'<circle cx="{lx}" cy="{ly}" r="{r}" fill="#dff3ff" fill-opacity=".7" {O}/>' + part("twinkle", f'<path d="M{lx - r * .5:.0f} {ly - r * .2:.0f} q{r * .2:.0f} {-r * .4:.0f} {r * .5:.0f} {-r * .45:.0f}" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'))

def notebook(hx, hy):
    return f'<rect x="{hx - 40}" y="{hy - 70}" width="70" height="90" rx="6" fill="#ef4b3c" {O4}/><path d="M{hx - 28} {hy - 50} H{hx + 18} M{hx - 28} {hy - 30} H{hx + 18} M{hx - 28} {hy - 10} H{hx + 8}" stroke="#fff" stroke-width="4"/>'

def beanie(x, y, s=.55, expr="happy", over="", wave=False):
    return person("mia", x, y, s, expr=expr, hat=detcap(), over=over, wave=wave, colors=BEANIE)

def clare(x, y, s=.42, expr="happy", over="", wave=False):
    return person("zoe", x, y, s, expr=expr, over=over, wave=wave, colors=dict(shirt="#ff5fa2", pants="#7cc7ff", shoes="#3fbf7f"))

def danny(x, y, s=.32, expr="happy", over=""):
    return person("jack", x, y, s, expr=expr, over=over, colors=dict(shirt="#ffd23f", pants="#3fbf7f", shoes="#ef4b3c"))

def teddy(x, y, s=.2):
    return biped(x, y, s, "bear", expr="happy", over=f'<path d="M-30 -196 L0 -182 L30 -196 L30 -168 L0 -182 L-30 -168 Z" fill="#2f9be1" {O4}/>')

def toybunny(x, y, s=.4):
    return A.rabbit(x, y, s, "#c9ccd8", "#f2f2f6", "#ffb6c8")

def blanket(x, y, w=260, c="#2fae8a", c2="#1f8a6a", lump=True):
    bump = f'<path d="M{x - 40} {y - 40} Q{x} {y - 110} {x + 50} {y - 46}" fill="{c}" {O4}/>' if lump else ""
    return (f'<path d="M{x - w / 2} {y} Q{x - w / 2 - 20} {y - 60} {x - w / 3:.0f} {y - 70} Q{x} {y - 50} {x + w / 3:.0f} {y - 76} Q{x + w / 2 + 20} {y - 60} {x + w / 2} {y} Z" fill="{c}" {O}/>'
            + bump + "".join(f'<path d="M{x + dx} {y - 20} q14 -18 28 0" fill="none" stroke="{c2}" stroke-width="5"/>' for dx in (-90, -30, 30, 80)))

def sock(x, y, rot=0, s=1):
    return f'<path transform="translate({x} {y}) rotate({rot}) scale({s})" d="M-14 -50 H14 V0 Q14 20 -10 20 H-40 Q-54 20 -54 6 Q-54 -8 -40 -8 H-14 Z" fill="#fff" {O4}/><path transform="translate({x} {y}) rotate({rot}) scale({s})" d="M-14 -40 H14 M-14 -30 H14" stroke="#ef4b3c" stroke-width="5"/>'

def dogbed(x, y, w=230):
    return f'<ellipse cx="{x}" cy="{y - 30}" rx="{w / 2}" ry="50" fill="#ef4b3c" {O}/><ellipse cx="{x}" cy="{y - 40}" rx="{w / 2 - 26}" ry="30" fill="#ffd0c0" {O4}/>'

def living(wall="#fff3d6", floor="#c9a77a"):
    frames = "".join(f'<rect x="{fx}" y="70" width="80" height="70" rx="6" fill="#fff" {O4}/><circle cx="{fx + 40}" cy="105" r="18" fill="{c}"/>' for fx, c in ((90, "#ff8fb1"), (260, "#7cc7ff"), (430, "#8ad45a")))
    return f'<rect width="600" height="600" fill="{wall}"/>' + frames + f'<rect y="460" width="600" height="140" fill="{floor}"/><path d="M0 460 H600" stroke="{K}" stroke-width="6"/>'

def nope_x(x, y, r=26):
    return f'<path d="M{x - r} {y - r} L{x + r} {y + r} M{x + r} {y - r} L{x - r} {y + r}" stroke="#ef3b2c" stroke-width="12" stroke-linecap="round"/>'

HAND_L, HAND_R = (-92, -226), (92, -226)

P = {}
# cover: Beanie looks through her magnifier; Clare, Danny and Chomps peek too
P["cover"] = svg("#efe6ff", living("#efe6ff") + rug(300, 540, 260, 40, "#ffd23f", "#ef4b3c") + beanie(190, 590, .6, over=glass(*HAND_R, 46))
    + clare(370, 585) + danny(460, 590) + puppy_sit(545, 590, .45) + part("bob", text(330, 230, "?", 80, "#7c4dff")))

# p3 my name is Beanie, I am a detective: magnifier, notebook and a fingerprint kit
kit = f'<rect x="380" y="440" width="170" height="110" rx="14" fill="#7cc7ff" {O}/><rect x="440" y="420" width="50" height="26" rx="8" fill="none" {O}/><circle cx="440" cy="495" r="20" fill="none" stroke="{K}" stroke-width="4"/><circle cx="440" cy="495" r="12" fill="none" stroke="{K}" stroke-width="3"/><circle cx="500" cy="490" r="16" fill="none" stroke="{K}" stroke-width="4"/>'
P["p3"] = svg("#fff3d6", living() + kit + beanie(220, 590, .62, over=glass(*HAND_R, 48) + badge()))

# p4 my first mystery: Clare is sad on the sofa; Beanie takes notes; Danny crawls by with his blanket
P["p4"] = svg("#e8f6ff", living("#e8f6ff") + sofa(400, 520, 330, "#ffe4c0", "#e8c79a") + clare(400, 595, .44, expr="sad")
    + beanie(150, 590, .6, expr="happy", over=notebook(*HAND_R)) + blanket(470, 590, 150, "#2fae8a", "#1f8a6a", lump=False) + danny(560, 600, .26))

# p5 Clare points at Dad's chair: "I left my bear in that chair"
point = f'<path d="M80 -300 L170 -330" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M80 -300 L170 -330" stroke="#ff5fa2" stroke-width="18" stroke-linecap="round"/>'
P["p5"] = svg("#fff3d6", living() + armchair(400, 560, 1.05, "#5bbf4a", "#3f9a3a") + beanie(80, 595, .56, expr="happy") + clare(215, 595, .42, over=point) + bubble(250, 140, "In that chair!", 34))

# p6 on, under and behind the chair: no bear (red Xs at each spot)
P["p6"] = svg("#e8f6ff", living("#e8f6ff") + armchair(300, 540, 1.05, "#5bbf4a", "#3f9a3a") + beanie(520, 600, .45, expr="sad", over=glass(*HAND_L, 40))
    + nope_x(300, 330) + nope_x(300, 530) + nope_x(160, 260) + text(300, 200, "No bear.", 40, "#ef3b2c") + puppy_sit(90, 590, .45))

# p7 did you see that? Chomps runs off with a sock in his mouth
P["p7"] = svg("#fff3d6", living() + beanie(160, 590, .58, expr="excited") + runpup(400, 560, .8, "#c98a4b", "#2f9be1")
    + sock(530, 470, 30, .8) + '<path d="M290 470 h-40 M300 510 h-50 M290 550 h-40" stroke="#7aa0c0" stroke-width="6" stroke-linecap="round"/>')

# p8 in Chomps's bed: a sock, a ball and Danny's rabbit — but no bear
P["p8"] = svg("#efe6ff", living("#efe6ff") + dogbed(330, 570, 300) + puppy_sit(250, 540, .6) + sock(380, 535, -60, .7)
    + f'<circle cx="440" cy="520" r="22" fill="#ffd23f" {O4}/>' + toybunny(470, 540, .32) + beanie(80, 600, .5, expr="happy", over=glass(*HAND_R, 40)) + nope_x(520, 300))

# p9 Danny sits in his chair with the rabbit in a new blanket; the old green blanket lies on the floor
chair_ = f'<rect x="80" y="250" width="160" height="150" rx="16" fill="#a0683a" {O}/><rect x="70" y="390" width="180" height="40" rx="10" fill="#a0683a" {O}/><rect x="80" y="430" width="20" height="130" fill="#a0683a" {O4}/><rect x="220" y="430" width="20" height="130" fill="#a0683a" {O4}/>'
newblanket = f'<path d="M100 420 Q160 320 230 420 Z" fill="#7cc7ff" {O}/>'
P["p9"] = svg("#fff3d6", living() + chair_ + danny(150, 430, .4) + newblanket + toybunny(205, 395, .26) + blanket(420, 570, 280) + puppy_sit(540, 470, .38))

# p10 something strange about the old blanket: one little brown ear pokes out
ear = f'<circle cx="505" cy="548" r="18" fill="#c98a4b" {O4}/><circle cx="505" cy="548" r="9" fill="#f0cf9e"/>'
P["p10"] = svg("#e8f6ff", living("#e8f6ff") + blanket(380, 580, 300) + ear + beanie(150, 590, .55, expr="excited", over=glass(*HAND_R, 40))
    + clare(555, 595, .34) + part("bob", text(500, 460, "?", 60, "#7c4dff")))

# p11 I open the old blanket: "Hello, Bear!" — Danny had it
openbl = f'<path d="M100 580 Q80 470 180 450 Q300 430 420 450 Q520 470 500 580 Z" fill="#2fae8a" {O}/>'
P["p11"] = svg("#fff3d6", living() + openbl + teddy(300, 560, .3) + bubble(300, 150, "Hello, Bear!", 40) + danny(520, 590, .32, expr="happy"))

# p12 now Clare thinks I'm the best detective in the world: Clare hugs her bear, Chomps naps
P["p12"] = svg("#ffe9f2", living("#ffe9f2") + rug(300, 550, 260, 40, "#ffd23f", "#ef4b3c") + beanie(180, 590, .6, expr="happy", over=badge(-40, -336, "#ffd23f"))
    + clare(390, 590, .45) + teddy(390, 505, .13) + heart(390, 240, .6) + heart(450, 270, .4) + dogbed(520, 600, 150) + puppy_sit(520, 575, .35))

save("beanie-and-the-missing-bear", P)

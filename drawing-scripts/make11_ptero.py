"""Can You Say Pterodactyl? — new pictures for Picture books 11th part 1 (our own drawings, not the book's).
New: our own teal pterodactyl (ptero: perched with folded wings, or flying with flapping wings; faces happy, sad,
scrunch, puff, laugh), a tree trunk at the picture's edge with a branch growing out of it (limb), a torn paper,
a thumbtack, a tall pine, teacups, a burp cloud.
From the shared library: owl, birdie (Wren, and Duck as a yellow bird with an orange beak), flyer, moon, stars,
pine, cloud, bubble, soundword, think.
Moving parts: eyes blink, wings flap, stars twinkle, steam bobs, clouds drift."""
from b11lib import *

TEAL, BELLY, WING = "#4fc3a1", "#d9f5ea", "#2f9f80"


def ptero(x, y, s=1, pose="perch", expr="happy", flip=False):
    """our pterodactyl, feet at x,y, facing right (flip faces left); about 300*s tall perched"""
    if pose == "fly":
        wings = part("flap", f'<path d="M-30 -120 L-230 -190 Q-200 -110 -150 -100 Q-110 -80 -70 -90 Q-50 -70 -20 -80 Z" fill="{WING}" {O}/>', "100% 60%")
        wings2 = part("flapR", f'<path d="M30 -120 L200 -230 Q200 -150 160 -120 Q130 -90 90 -96 Q60 -70 30 -84 Z" fill="{WING}" {O}/>', "0% 60%")
        legs = f'<path d="M-14 -46 L-40 -20 M10 -46 L-14 -16" stroke="{K}" stroke-width="7"/>'
    else:
        wings = f'<path d="M-46 -170 Q-90 -110 -60 -20 Q-40 -60 -30 -110 Z" fill="{WING}" {O}/>'
        wings2 = f'<path d="M46 -170 Q90 -110 60 -20 Q40 -60 30 -110 Z" fill="{WING}" {O}/>'
        legs = (f'<path d="M-18 -40 V0 M18 -40 V0" stroke="{K}" stroke-width="8"/>'
                f'<path d="M-32 0 h28 M4 0 h28" stroke="{K}" stroke-width="7"/>')
    body = f'<ellipse cx="0" cy="-100" rx="52" ry="70" fill="{TEAL}" {O}/><ellipse cx="0" cy="-90" rx="32" ry="48" fill="{BELLY}"/>'
    hx, hy = 10, -200
    head = (f'<path d="M{hx - 30} {hy - 10} L{hx - 120} {hy - 60} L{hx - 30} {hy - 34} Z" fill="{TEAL}" {O}/>'
            f'<circle cx="{hx}" cy="{hy}" r="40" fill="{TEAL}" {O}/>')
    open_ = expr in ("laugh", "talk")
    beak = (f'<path d="M{hx + 30} {hy - 10} L{hx + 160} {hy + 4} L{hx + 30} {hy + 12} Z" fill="#ffd23f" {O}/>'
            + (f'<path d="M{hx + 30} {hy + 14} L{hx + 130} {hy + 34} L{hx + 28} {hy + 28} Z" fill="#ffb020" {O}/>' if open_ else ""))
    if expr == "scrunch":
        face = f'<path d="M{hx - 8} {hy - 16} l12 6 l-12 6" fill="none" stroke="{K}" stroke-width="5"/><path d="M{hx + 40} {hy + 14} q8 8 16 0 q8 -8 16 0 q8 8 16 0" fill="none" stroke="{K}" stroke-width="4"/>'
    elif expr == "puff":
        face = eyes([(hx + 4, hy - 10)], 8) + f'<circle cx="{hx + 14}" cy="{hy + 16}" r="16" fill="#ff9fb8" {O4}/>'
    else:
        face = eyes([(hx + 4, hy - 10)], 8)
        if expr == "sad":
            face += f'<path d="M{hx - 10} {hy - 28} l18 6" stroke="{K}" stroke-width="4"/><path d="M{hx + 10} {hy + 22} q10 -8 20 0" fill="none" stroke="{K}" stroke-width="4"/>'
        else:
            face += f'<circle cx="{hx - 6}" cy="{hy + 14}" r="8" fill="#ff9fb8"/>'
    flipT = " scale(-1 1)" if flip else ""
    return f'<g transform="translate({x} {y}){flipT} scale({s})">{wings}{legs}{body}{wings2}{head}{beak}{face}</g>'


def limb(y, side="right", reach=380, droop=20, leaves=True):
    """a tree trunk at one edge of the picture with a strong branch growing out of it at height y"""
    if side == "right":
        trunk = f'<path d="M520 640 Q510 300 530 -40 H640 V640 Z" fill="#8a5a34" {O}/>'
        d = f"M530 {y} Q{530 - reach / 2} {y - 30 + droop} {530 - reach} {y + droop}"
        tipx = 530 - reach
    else:
        trunk = f'<path d="M80 640 Q90 300 70 -40 H-40 V640 Z" fill="#8a5a34" {O}/>'
        d = f"M70 {y} Q{70 + reach / 2} {y - 30 + droop} {70 + reach} {y + droop}"
        tipx = 70 + reach
    br = f'<path d="{d}" fill="none" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#a0683a" stroke-width="20" stroke-linecap="round"/>'
    lv = "".join(leaf(lx, y + droop + dy, .9, rot, "#5bbf4a") for lx, dy, rot in ((tipx, 10, 30), (tipx + (40 if side == "right" else -40), 22, -20))) if leaves else ""
    return trunk + br + lv


def wren(x, y, s=.45, fly=False, flip=False):
    return birdie(x, y, s, "#a0683a", "#f2e2cc", flip=flip, fly=fly)


def duck_(x, y, s=.6, fly=False, flip=False):
    return birdie(x, y, s, "#ffd84a", "#fff3b0", flip=flip, fly=fly, beak="#ff8a1f")


def teacup(x, y, s=1, c="#ffffff"):
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("bob", '<path d="M-6 -40 q-8 -12 0 -24" fill="none" stroke="#c9d1d9" stroke-width="4"/>')
            + f'<path d="M-20 -26 H20 Q18 0 0 2 Q-18 0 -20 -26 Z" fill="{c}" {O4}/><path d="M20 -20 q12 0 10 10 q-2 8 -12 6" fill="none" stroke="{K}" stroke-width="4"/></g>')


def tornpaper(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 -60 H-6 L4 -40 L-8 -20 L6 0 L-6 20 L4 40 L-4 60 H-80 Z" fill="#fff" {O}/>'
            f'<path d="M14 -60 H80 V60 H8 L18 40 L6 20 L18 0 L4 -20 L16 -40 Z" fill="#fff" {O}/></g>')


def tack(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-20" r="22" fill="#ef3b2c" {O}/><path d="M0 0 V30" stroke="{K}" stroke-width="5"/></g>'


def burp(x, y):
    return part("twinkle", "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="{r}" fill="#e8f8d0" {O4}/>' for dx, dy, r in ((0, 0, 26), (34, -18, 20), (60, 6, 16))))


def sky():
    return f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(140, 80, .6) + cloud(300, 520, .5))


P = {}
# cover: the pterodactyl on a strong branch with Wren on her head and Duck beside her
P["cover"] = svg("#bfe9ff", sky() + limb(470, "right", 520, 10) + duck_(140, 470, .6) + ptero(300, 470, 1.0, "perch", "happy", flip=True)
                 + wren(292, 236, .36))

# p3 A very rare creature called a pterodactyl: big, leathery wings, a big, bony beak.
NIGHT = (nightsky("#2f2a6b") + moon(500, 100, 44) + stars([(80, 80, .8), (200, 140, .6), (380, 60, .7), (560, 220, .6), (120, 300, .5)])
         + f'<path d="M0 540 Q300 460 600 540 V600 H0 Z" fill="#3f8f5a" {O}/>' + pine(120, 560, .7) + pine(470, 560, .6))
P["p3"] = svg("#2f2a6b", NIGHT + ptero(300, 420, 1.0, "fly", "happy"))

# p4 She couldn't say "Pterodactyl" ... she would scrunch up her beak and blurt, "Patero Whack Datal!"
P["p4"] = svg("#bfe9ff", sky() + ptero(220, 640, 2.0, "perch", "scrunch") + bubble(380, 110, "Patero Whack Datal!", 24, "left"))

# p5 One day, as she was flying along, she met a duck. "Hi, I'm Duck. Who are you?"
P["p5"] = svg("#bfe9ff", sky() + ptero(220, 470, .95, "fly", "happy") + duck_(490, 220, .7, fly=True, flip=True) + bubble(320, 90, "Hi, I'm Duck!", 30, "right"))

# p6 She scrunched up her beak: "Patero Patero-Whack Whack-Datal!" The duck flew away.
P["p6"] = svg("#bfe9ff", sky() + ptero(230, 520, 1.0, "fly", "scrunch") + duck_(500, 150, .5, fly=True) + "".join(f'<path d="M{430 - k * 10} {170 + k * 26} h-50" stroke="{K}" stroke-width="6" stroke-linecap="round" opacity=".5"/>' for k in range(3)))

# p7 Later that day, she happened upon a small bird in a tree. "Hi, I'm Wren. Who are you?"
P["p7"] = svg("#bfe9ff", sky() + limb(430, "right", 480, 10) + ptero(360, 438, 1.0, "perch", "happy", flip=True) + wren(150, 446, .5)
              + bubble(180, 340, "Hi, I'm Wren!", 28, "left"))

# p8 The pterodactyl took a really big breath. This time she was going to make a friend.
P["p8"] = svg("#bfe9ff", sky() + limb(430, "right", 480, 10) + ptero(360, 438, 1.05, "perch", "puff", flip=True) + wren(150, 446, .5))

# p9 She said her name louder and worse ... she burped ... she blasted the little bird right off the branch.
P["p9"] = svg("#bfe9ff", sky() + limb(430, "right", 480, 10) + ptero(380, 438, 1.0, "perch", "laugh", flip=True) + burp(180, 260)
              + f'<g transform="rotate(-40 120 180)">{wren(120, 220, .45, fly=True, flip=True)}</g>' + soundword(300, 110, "BURP!", 50))

# p10 She had been sitting for a time when an owl landed beside her. "Who are you?" he asked.
P["p10"] = svg("#bfe9ff", sky() + limb(430, "right", 500, 10) + ptero(380, 438, 1.0, "perch", "sad", flip=True) + owl(160, 438, .7))

# p11 "I'm nobody because I can't pronounce my name." "But you must be somebody, because I know your name."
P["p11"] = svg("#bfe9ff", sky() + limb(430, "right", 500, 10) + ptero(380, 438, 1.0, "perch", "sad", flip=True) + owl(160, 438, .7)
               + bubble(160, 150, "I'm nobody!", 32, "right"))

# p12 "When you rip something, what do you do?" "You tear it." "And you use what to pin a paper to the wall?" "A tack."
P["p12"] = svg("#bfe9ff", sky() + limb(430, "right", 500, 10) + ptero(380, 438, 1.0, "perch", "talk", flip=True) + owl(160, 438, .7)
               + think(220, 120, 280, 140, tornpaper(160, 120, .6) + tack(290, 130, .9), (340, 186)))

# p13 "Now make the T in tack a D and set it next to this tree, which is really what?" "Tall!" she laughed.
P["p13"] = svg("#bfe9ff", sky() + f'<path d="M0 500 Q300 470 600 500 V600 H0 Z" fill="#8bd46a" {O}/>' + pine(470, 520, 1.5)
               + ptero(170, 520, 1.0, "perch", "laugh") + bubble(140, 130, "Tall!", 48, "right"))

# p14 "Now put it all together." "Tear-A-Dack-Tall." "You got it," laughed Owl as he flew away.
P["p14"] = svg("#bfe9ff", sky() + limb(470, "right", 440, 10) + ptero(400, 478, 1.0, "perch", "laugh", flip=True)
               + flyer(120, 290, .6, "#a0683a", "#e8c79a", "#7a4a22") + bubble(330, 90, "Tear-A-Dack-Tall!", 28, "right"))

# p15 From then on, she had lots of friends. Together they sat on the bending branch and sipped tea.
P["p15"] = svg("#bfe9ff", sky() + limb(430, "right", 600, 30) + owl(80, 450, .5) + teacup(150, 446, .9)
               + duck_(230, 446, .45) + teacup(285, 440, .8) + wren(345, 436, .34) + teacup(385, 434, .7)
               + ptero(460, 432, .85, "perch", "happy", flip=True))

# p16 "You are Wren. You are Duck. I am the Tear Tear-A A-Dack Dack-Tall, Pterodactyl!"
P["p16"] = svg("#bfe9ff", sky() + f'<path d="M0 520 Q300 490 600 520 V600 H0 Z" fill="#8bd46a" {O}/>' + duck_(150, 560, .8)
               + ptero(370, 560, 1.15, "perch", "laugh", flip=True) + wren(342, 280, .45))

save("can-you-say-pterodactyl", P)

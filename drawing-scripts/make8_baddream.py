"""Bonk's Bad Dream — new pictures for Picture books 8th.
Our own monster friends from the 6th and 7th sites (b6lib monster bipeds, colours borrowed from make6_snag.py):
pink Bonk with yellow antennae and little orange Snag.  Bonk wears a striped nightcap; his bad dream is a big
green T-Rex with sharp teeth (our own design), the happy movie T-Rex picks daisies, and the toy-store T-Rex is a
soft plush one.  Moving parts: eyes blink, tails wag, dream clouds and the idea bulb bob, Zzz drifts,
stars twinkle, the shaking lines buzz."""
from b8lib import *

_s = borrow8("make6_snag.py", ["MON"]); MON = _s["MON"]

def monny(who, x, y, s=.6, expr="happy", cap="", hands=((-80, -100), (80, -100)), held="", flip=False, tilt=0):
    """a monster with an extra hat (e.g. a nightcap) on top of its horns"""
    cols, horns_ = MON[who]
    return biped(x, y, s, "monster", hands, expr, hat=horns_ + cap, held=held, flip=flip, tilt=tilt, colors=cols)

def cap_bonk():
    return f'<g transform="translate(0 -40)">{b_nightcap("#3fbf7f", "#ffd23f")}</g>'

def trex(x, y, s=1, mood="scary", flip=False, flowers=False):
    """a green T-Rex standing, facing right, feet at y (mood: scary = big teeth and angry brows | happy)"""
    f = -1 if flip else 1
    teeth = "".join(f'<path d="M{tx} -300 l8 18 l8 -18 Z" fill="#fff" {O4}/>' for tx in range(70, 190, 18)) if mood == "scary" else ""
    mouth = (f'<path d="M60 -300 H200 Q190 -250 120 -250 Q70 -256 60 -300 Z" fill="#c9302a" {O}/>{teeth}' if mood == "scary"
             else f'<path d="M80 -300 Q140 -262 196 -300" fill="none" stroke="{K}" stroke-width="7" stroke-linecap="round"/>')
    brow = f'<path d="M90 -378 L134 -360" stroke="{K}" stroke-width="9" stroke-linecap="round"/>' if mood == "scary" else ""
    hand = (f'<path d="M110 -200 l40 10 M110 -200 l34 26" stroke="{K}" stroke-width="9" stroke-linecap="round"/>'
            + (flower(150, -210, .5, "#fff", 0) + flower(160, -180, .45, "#ffd23f", 0) if flowers else ""))
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})">'
            + part("wag", f'<path d="M-60 -160 Q-200 -150 -260 -40 Q-160 -110 -40 -90 Z" fill="#4fbf6a" {O}/>', "100% 30%")
            + f'<rect x="-50" y="-90" width="46" height="90" rx="14" fill="#3f9f58" {O}/><rect x="30" y="-90" width="46" height="90" rx="14" fill="#3f9f58" {O}/>'
            f'<ellipse cx="10" cy="-170" rx="100" ry="110" fill="#4fbf6a" {O}/><ellipse cx="30" cy="-150" rx="56" ry="74" fill="#c8f0a0"/>'
            f'<path d="M20 -250 Q40 -400 130 -400 Q210 -400 210 -330 Q210 -296 196 -296 H60 Q30 -280 20 -250 Z" fill="#4fbf6a" {O}/>'
            + mouth + brow + part("blink", f'<circle cx="120" cy="-352" r="14" fill="#fff" {O4}/><circle cx="124" cy="-352" r="6" fill="{K}"/>', "50% 50%")
            + "".join(f'<path d="M{dx} {-404 + abs(dx - 60) * .2:.0f} l14 -26 l14 26 Z" fill="#ffd23f" {O4}/>' for dx in (20, 52, 84))
            + f'<path d="M100 -210 L110 -200" stroke="{K}" stroke-width="16" stroke-linecap="round"/>' + hand + '</g>')

def plush(x, y, s=1):
    """a soft stuffed T-Rex toy: round, smiling, with a red bow"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -40 Q-110 -30 -120 10 Q-70 -6 -30 -10 Z" fill="#7fd88a" {O4}/>'
            f'<ellipse cx="0" cy="-50" rx="54" ry="56" fill="#7fd88a" {O}/><circle cx="16" cy="-120" r="44" fill="#7fd88a" {O}/>'
            f'<circle cx="30" cy="-128" r="7" fill="{K}"/><path d="M14 -102 q16 12 34 0" fill="none" stroke="{K}" stroke-width="4"/>'
            f'<path d="M-6 -80 l-20 -12 v24 Z M-6 -80 l20 -12 v24 Z" fill="#ef4b3c" {O4}/><ellipse cx="0" cy="-40" rx="28" ry="30" fill="#d8f5c8"/></g>')

def dreamcloud(x, y, w, h, inner, tail):
    return part("bob", thought(x, y, w, h, inner, tail))

def bedroom(wall="#2b3a78", floor="#7a5a9a", night=True):
    win = (f'<rect x="420" y="70" width="140" height="130" rx="10" fill="#1a2350" {O}/><path d="M490 70 V200 M420 135 H560" stroke="{K}" stroke-width="6"/>' + moon(520, 110, 22)) if night else ""
    return f'<rect width="600" height="600" fill="{wall}"/>' + win + f'<rect y="470" width="600" height="130" fill="{floor}"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'

def bed8(x, y, w=380, quilt="#3fbf7f", check="#2f9f6a", front=True):
    """a wooden bed, bottom-centre x,y; quilt with checks; draw whoever sleeps in it between back and front"""
    if not front:
        return (f'<rect x="{x - w / 2 - 20}" y="{y - 240}" width="40" height="240" rx="14" fill="#a0683a" {O}/>'
                f'<rect x="{x - w / 2}" y="{y - 110}" width="{w}" height="60" fill="#fff" {O}/><ellipse cx="{x - w / 2 + 70}" cy="{y - 116}" rx="60" ry="26" fill="#fff" {O}/>')
    checks = "".join(f'<rect x="{x - w / 2 + 60 + k * 60}" y="{y - 120}" width="30" height="70" fill="{check}" opacity=".6"/>' for k in range(int((w - 60) // 60)))
    return (f'<path d="M{x - w / 2 + 30} {y - 130} Q{x} {y - 170} {x + w / 2} {y - 130} V{y - 50} H{x - w / 2 + 30} Z" fill="{quilt}" {O}/>' + checks
            + f'<rect x="{x - w / 2}" y="{y - 60}" width="{w}" height="40" fill="#c98a4b" {O}/><rect x="{x + w / 2 - 20}" y="{y - 170}" width="40" height="170" rx="14" fill="#a0683a" {O}/>'
            + f'<rect x="{x - w / 2 + 10}" y="{y - 24}" width="24" height="24" fill="#a0683a" {O4}/>')

def shakes(x, y):
    return part("twinkle", f'<path d="M{x - 70} {y - 20} q-14 20 0 40 M{x - 90} {y - 30} q-18 30 0 60 M{x + 70} {y - 20} q14 20 0 40 M{x + 90} {y - 30} q18 30 0 60" fill="none" stroke="#fff36b" stroke-width="6" stroke-linecap="round"/>')

def zzz(x, y):
    return part("drift", text(x, y, "Z z z", 40, "#ffd23f"))

def bulb(x, y):
    return part("bob", f'<circle cx="{x}" cy="{y}" r="34" fill="#fff36b" {O}/><rect x="{x - 16}" y="{y + 30}" width="32" height="24" rx="6" fill="#b8c0ca" {O4}/>'
                + "".join(f'<path d="M{x + 52 * math.cos(a):.0f} {y + 52 * math.sin(a):.0f} l{14 * math.cos(a):.0f} {14 * math.sin(a):.0f}" stroke="#ffb627" stroke-width="6" stroke-linecap="round"/>' for a in (-2.6, -1.57, -.5, .1, 3.2)))

def lounge(wall="#ffe9c8"):
    return f'<rect width="600" height="600" fill="{wall}"/><rect y="460" width="600" height="140" fill="#d9a066"/><path d="M0 460 H600" stroke="{K}" stroke-width="6"/>'

def tv(x, y, inner):
    return (f'<rect x="{x - 160}" y="{y - 120}" width="320" height="220" rx="18" fill="#3d4651" {O}/><clipPath id="tvscreen"><rect x="{x - 140}" y="{y - 100}" width="280" height="180" rx="10"/></clipPath>'
            f'<rect x="{x - 140}" y="{y - 100}" width="280" height="180" rx="10" fill="#bfe6ff"/><g clip-path="url(#tvscreen)">{inner}</g>'
            f'<rect x="{x - 40}" y="{y + 100}" width="80" height="30" fill="#3d4651" {O4}/>')

P = {}
# cover: Bonk asleep in his bed, a dream cloud with the big T-Rex above him
P["cover"] = svg("#2b3a78", bedroom() + bed8(300, 590, 440, front=False) + monny("bonk", 170, 560, .5, "sleepy", cap_bonk(), tilt=-20)
    + bed8(300, 590, 440) + dreamcloud(360, 170, 260, 200, trex(360, 270, .48), tail=(205, 405)) + stars([(80, 80, 1), (200, 60, .7), (300, 120, .6)]))

# p3 Bonk gets ready for bed: "I hope I have a good dream"
P["p3"] = svg("#2b3a78", bedroom() + bed8(380, 590, 360, front=False) + bed8(380, 590, 360) + monny("bonk", 150, 590, .62, "sleepy", cap_bonk(), hands=((-80, -100), (60, -270)))
    + bubble(190, 90, "Good dreams!", 34, "left"))

# p4 Bonk dreams about a T-Rex with long, sharp teeth, and wakes up shaking
P["p4"] = svg("#2b3a78", bedroom("#24306a") + bed8(300, 590, 440, front=False) + monny("bonk", 190, 560, .52, "surprised", cap_bonk()) + bed8(300, 590, 440)
    + shakes(190, 380) + dreamcloud(400, 160, 260, 210, trex(390, 270, .5), tail=(225, 395)))

# p5 Bonk goes over to Snag's house: "It is the middle of the night," says Snag
door = f'<rect x="300" y="160" width="190" height="320" fill="#ffe9a8" {O}/><rect x="490" y="160" width="40" height="320" fill="#ef6f6c" {O}/>'
P["p5"] = svg("#1c2450", f'<rect width="600" height="600" fill="#1c2450"/>' + stars([(60, 60, 1), (180, 110, .7), (540, 60, .9), (420, 100, .6)]) + moon(110, 170, 40)
    + f'<rect x="250" y="100" width="360" height="400" fill="#ffb03a" {O}/>' + door + f'<rect y="480" width="600" height="120" fill="#3f6a3a"/><path d="M0 480 H600" stroke="{K}" stroke-width="6"/>'
    + monny("snag", 395, 480, .46, "sleepy", f'<g transform="translate(0 -40)">{b_nightcap("#ff5fa2", "#fff")}</g>') + monny("bonk", 150, 590, .55, "upset", cap_bonk()))

# p6 "I had a bad dream about a T-Rex." "That's too bad." They play checkers
board = ('<g transform="translate(300 438) scale(1 .38) translate(-100 -100)">' + f'<rect x="0" y="0" width="200" height="200" fill="#fff" {O}/>'
         + "".join(f'<rect x="{i * 25}" y="{j * 25}" width="25" height="25" fill="{K}"/>' for i in range(8) for j in range(8) if (i + j) % 2)
         + "".join(f'<circle cx="{i * 25 + 12}" cy="{j * 25 + 12}" r="9" fill="{c}" stroke="#fff" stroke-width="2"/>' for i, j, c in ((1, 0, "#ef3b2c"), (3, 0, "#ef3b2c"), (5, 1, "#ef3b2c"), (2, 7, "#ffd23f"), (4, 7, "#ffd23f"), (6, 6, "#ffd23f"))) + '</g>')
P["p6"] = svg("#ffe9c8", lounge() + monny("bonk", 120, 590, .55, "upset", cap_bonk(), hands=((-80, -100), (80, -170))) + monny("snag", 480, 590, .5, "happy", hands=((-80, -170), (80, -100)), flip=True)
    + f'<rect x="170" y="450" width="260" height="30" fill="#a0683a" {O}/><rect x="190" y="480" width="24" height="110" fill="#a0683a" {O4}/><rect x="386" y="480" width="24" height="110" fill="#a0683a" {O4}/>' + board)

# p7 soon Bonk is yawning; Snag makes a bed for Bonk on the floor
sleepbag = f'<rect x="210" y="500" width="290" height="80" rx="40" fill="#ff8a1f" {O}/><circle cx="260" cy="540" r="34" fill="#fff" {O}/>' + "".join(f'<path d="M{sx} 520 q14 20 0 40" fill="none" stroke="#ffd23f" stroke-width="6"/>' for sx in (330, 380, 430, 470))
P["p7"] = svg("#2b3a78", bedroom("#3a2f7a", "#5a4a8a") + sleepbag + monny("bonk", 120, 590, .58, "sleepy", cap_bonk(), hands=((-80, -100), (40, -280))) + monny("snag", 545, 590, .42, "happy", hands=((-90, -150), (80, -100)), flip=True))

# p8 T-Rex again: this time it reaches out from under Snag's bed; Bonk wakes Snag up
P["p8"] = svg("#24306a", bedroom("#24306a") + bed8(380, 590, 360, "#ff8a1f", "#ffd23f", front=False) + monny("snag", 330, 560, .42, "sleepy", tilt=-20)
    + bed8(380, 590, 360, "#ff8a1f", "#ffd23f") + monny("bonk", 110, 590, .55, "surprised", cap_bonk(), hands=((-80, -100), (90, -170)))
    + dreamcloud(320, 140, 300, 170, tail=(140, 420), inner=f'<rect x="200" y="140" width="240" height="90" fill="#7a5a9a"/><path d="M190 150 Q300 120 450 150" stroke="#a0683a" stroke-width="20"/>'
                 + f'<g transform="translate(250 220) scale(.6)"><path d="M0 0 Q60 -40 120 -10" fill="none" stroke="{K}" stroke-width="40" stroke-linecap="round"/><path d="M0 0 Q60 -40 120 -10" fill="none" stroke="#4fbf6a" stroke-width="28" stroke-linecap="round"/><path d="M120 -10 l30 -20 M120 -10 l34 0 M120 -10 l26 18" stroke="{K}" stroke-width="8" stroke-linecap="round"/></g>')
    + shakes(110, 400))

# p9 "Did you watch a scary T-Rex movie?" Bonk nods yes. "I have an idea," says Snag
P["p9"] = svg("#3a2f7a", bedroom("#3a2f7a", "#5a4a8a") + monny("bonk", 170, 590, .58, "upset", cap_bonk()) + monny("snag", 420, 590, .5, "proud", hands=((-80, -100), (70, -260)), flip=True)
    + bulb(430, 300))

# p10 they watch a happy T-Rex movie: "T-Rex does not pick daisies"
screen = f'<rect x="160" y="110" width="280" height="180" fill="#bfe6ff"/><rect x="160" y="240" width="280" height="60" fill="#8bd46a"/>' + trex(260, 280, .42, "happy", flowers=True)
P["p10"] = svg("#ffe9c8", lounge() + tv(300, 210, screen) + sofa(300, 590, 440, "#7c4dff", "#5a2fd0")
    + monny("bonk", 220, 520, .38, "proud", cap_bonk()) + monny("snag", 380, 520, .34, "happy") + text(110, 330, "Silly!", 40, "#ef3b2c"))

# p11 the next day at the toy store, Snag buys Bonk a stuffed T-Rex: "This T-Rex isn't scary"
shelf = (f'<rect x="30" y="120" width="540" height="20" fill="#a0683a" {O}/><rect x="30" y="270" width="540" height="20" fill="#a0683a" {O}/>'
         + plush(100, 120, .5) + plush(200, 120, .5) + f'<rect x="270" y="60" width="70" height="60" fill="#ef4b3c" {O4}/><circle cx="460" cy="90" r="30" fill="#2f9be1" {O4}/>'
         + f'<rect x="80" y="220" width="80" height="50" rx="10" fill="#ffd23f" {O4}/><circle cx="260" cy="244" r="26" fill="#ff5fa2" {O4}/><rect x="400" y="200" width="60" height="70" fill="#3fbf7f" {O4}/>')
P["p11"] = svg("#fff3e6", lounge("#fff3e6") + shelf + monny("bonk", 160, 590, .55, "proud", hands=((-80, -100), (90, -170)))
    + monny("snag", 420, 590, .5, "happy", hands=((-90, -170), (80, -100)), held=plush(-120, -150, .7), flip=True))

# p12 that night Bonk hugs his new T-Rex tight and dreams of a happy T-Rex picking daisies
P["p12"] = svg("#2b3a78", bedroom() + bed8(300, 590, 440, front=False) + monny("bonk", 170, 560, .5, "sleepy", cap_bonk(), tilt=-20)
    + bed8(300, 590, 440) + plush(250, 478, .5) + dreamcloud(400, 170, 260, 200, tail=(205, 405), inner=f'<rect x="270" y="210" width="260" height="60" fill="#8bd46a"/>' + trex(380, 260, .42, "happy", flowers=True))
    + zzz(120, 330) + stars([(70, 70, 1), (200, 50, .7)]))

save("bonks-bad-dream", P)

"""Goldilocks and the Other Three Bears — new pictures for Picture books 10th part 1.
The twist: Goldilocks is a golden bear cub (b6lib's standing bear in golden colours), and "the Bears" are a human
family called Bear - new roster people Papa, Mama and Baby Bear (our own looks).  The cottage, bowls, chairs and
beds are borrowed unchanged from make10_threebears.py (woods, cottage, bowl, kitchen, chair, bed).
New: a bear cub lying in bed (clipped at the quilt), a berry basket, a bear cub knocking with lines, a running cub.
Moving parts: eyes blink, steam bobs, zzz drift, splinters twinkle, leaves drift.  The sun never moves."""
from b10lib import *

_G = borrow10("make10_threebears.py", ["woods", "cottage", "bowl", "kitchen", "chair", "bed", "path_home"])
woods, cottage, bowl, kitchen, chair, bed, path_home = (_G[n] for n in ("woods", "cottage", "bowl", "kitchen", "chair", "bed", "path_home"))
GOLD = ("#e8b84a", "#fff0b8", "#a87a20")
ROSTER.update({
    "papabear": (KD.P(style="short", hair="#5a3a1c", shirt="#c9583a", beard=True), SKINS["light"], dict(shirt="#c9583a", pants="#3f6fb5", shoes="#5a3a24")),
    "mamabear": (KD.P(style="long", hair="#e8c070", shirt="#ff8fc0", glasses=True), SKINS["light"], dict(shirt="#ff8fc0", pants="#9a86c8", shoes="#5a3a24")),
    "babybear": (KD.P(style="short", hair="#f2c040", shirt="#ff8a1f"), SKINS["light"], dict(shirt="#ff8a1f", pants="#3d4b5c", shoes="#ef4b3c")),
})

def goldi(x, y, s=.62, hands=DOWN, expr="happy", **k):
    return biped(x, y, s, "bear", hands, expr, colors=GOLD, **k)

def cub_in_bed(x, y, w, expr="sleepy"):
    cid = f"cb{x}{y}"
    return f'<clipPath id="{cid}"><rect x="0" y="0" width="600" height="{y - 110}"/></clipPath><g clip-path="url(#{cid})">{goldi(x + w / 2 - 90, y + 30, .55, DOWN, expr)}</g>'

def berries(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 -40 H70 L56 20 H-56 Z" fill="#c98a4b" {O}/>'
            + "".join(f'<circle cx="{bx}" cy="-44" r="13" fill="#3a4fa0" {O4}/>' for bx in range(-50, 60, 22)) + '</g>')

P = {}
# cover: Goldilocks the bear cub leaps off the bed
P["cover"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#ffe680"/><rect y="470" width="600" height="140" fill="#b0c88a" {O}/>'
    + bed(300, 600, 420, "#3fbf7f") + goldi(300, 490, .75, UP, "surprised"))

# p3 Once upon a time ... Goldilocks ... found a house, knocked on the door. No one answered, so she walked in.
P["p3"] = svg("#cfeaff", woods() + cottage() + goldi(240, 600, .7, ((-80, -100), (150, -260)), "happy")
    + part("twinkle", f'<path d="M300 360 l20 -10 M300 380 h24 M300 400 l20 10" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'))

# p4 Three bowls of porridge: too hot, too cold, just right - and she ate it all.
P["p4"] = svg("#fff1d6", kitchen() + bowl(150, 370, 1.1, "#7c4dff", hot=True) + bowl(300, 370, .9, "#ff8fb1") + bowl(430, 370, .7, "#ffd23f", empty=True)
    + goldi(480, 600, .6, ((-34, -160), (34, -160)), "proud"))

# p5 Three chairs: too big, still too big, just right. Then the chair broke! "Oh well."
P["p5"] = svg("#e9f0c8", f'<rect width="600" height="600" fill="#e9f0c8"/><rect y="470" width="600" height="140" fill="#c98a4b" {O}/>'
    + chair(110, 560, 1.2, "#a0683a") + chair(260, 560, .9, "#c98a4b") + chair(430, 590, .7, "#d9a066", broken=True) + goldi(440, 560, .55, OUT, "surprised", tilt=20))

# p6 Goldilocks was sleepy ... the big bed was too hard; the medium bed was too soft.
P["p6"] = svg("#5a6a9a", f'<rect width="600" height="600" fill="#6a7ab0"/><rect y="470" width="600" height="140" fill="#8a7a6a" {O}/>'
    + bed(170, 330, 300, "#7cc7ff", "#a0683a", goldi(170, 260, .4, UP, "upset")) + bed(380, 580, 360, "#c96fd8", "#a0683a"))

# p7 She lay down on the small bed, and it was just right. "Zzzzz."
P["p7"] = svg("#5a6a9a", f'<rect width="600" height="600" fill="#6a7ab0"/><rect y="470" width="600" height="140" fill="#8a7a6a" {O}/>'
    + bed(300, 580, 460, "#ffd23f", "#c98a4b", cub_in_bed(300, 580, 460)) + zzz(200, 260, 1.2))

# p8 The owners of the house returned. "Someone's been eating my porridge" ... "And it's all gone!"
P["p8"] = svg("#fff1d6", kitchen() + bowl(420, 370, .9, "#7c4dff") + bowl(520, 370, .7, "#ffd23f", empty=True)
    + person("papabear", 110, 610, .7, "mad", over=berries(0, -230, .6)) + person("mamabear", 260, 610, .62, "scared") + person("babybear", 380, 610, .46, "sad"))

# p9 The hungry Bears saw their chairs ... "And it's broken!"
P["p9"] = svg("#e9f0c8", f'<rect width="600" height="600" fill="#e9f0c8"/><rect y="470" width="600" height="140" fill="#c98a4b" {O}/>'
    + chair(480, 560, 1, "#a0683a") + chair(360, 600, .7, "#d9a066", broken=True)
    + person("papabear", 100, 610, .7, "mad") + person("mamabear", 230, 610, .62, "scared") + person("babybear", 520, 610, .44, "sad"))

# p10 The Bears went upstairs ... "And she's still there!" "Shhh!" said Goldilocks.
P["p10"] = svg("#5a6a9a", f'<rect width="600" height="600" fill="#6a7ab0"/><rect y="470" width="600" height="140" fill="#8a7a6a" {O}/>'
    + person("papabear", 95, 610, .64, "mad") + person("mamabear", 200, 610, .6, "scared") + person("babybear", 300, 610, .44, "sad")
    + bed(470, 580, 260, "#ffd23f", "#c98a4b", cub_in_bed(470, 580, 260, "look")))

# p11 Goldilocks jumped out of bed, ran all the way home, and never again went to the home of the three Bears.
P["p11"] = svg("#cfeaff", woods(440, (80, 80)) + path_home() + cottage(470, 380, .4) + goldi(260, 600, .72, ((-150, -260), (150, -260)), "surprised"))

save("goldilocks-and-the-other-three-bears", P)

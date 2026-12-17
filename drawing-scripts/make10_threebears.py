"""Goldilocks and the Three Bears — new pictures for Picture books 10th part 1.
Goldilocks is a new roster girl (yellow hair, blue dress-coloured clothes); Papa, Mama and Baby Bear are b6lib's
standing bears in clothes from this script (overalls, a dress with an apron, a striped shirt), with b10lib's
body-coordinate rules.  New: a cottage in the woods with a round door, three bowls of porridge (steaming, cold,
just right), three chairs (big, medium, small) and a broken small chair, three beds, a girl lying in bed (a bust
clipped at the quilt), a sleeping "Zzzzz", a winding path home.
These helpers are borrowed by make10_otherbears.py.
Moving parts: eyes blink, steam bobs, zzz drift, splinters twinkle, leaves drift.  The sun never moves."""
from b10lib import *

ROSTER.update({"goldi": (KD.P(style="long", hair="#ffd23f", shirt="#3fa9e0"), SKINS["light"], dict(shirt="#3fa9e0", pants="#3fa9e0", shoes="#a0522d"))})
FOREST = "#e9f7e0"

def overalls(c="#3f6fb5"):
    return f'<path d="M-70 -150 H70 Q84 -90 70 -40 Q0 -10 -70 -40 Q-84 -90 -70 -150 Z M-50 -150 L-56 -200 M50 -150 L56 -200" fill="{c}" stroke="{K}" stroke-width="5"/><circle cx="-50" cy="-140" r="7" fill="#ffd23f"/><circle cx="50" cy="-140" r="7" fill="#ffd23f"/>'

def dress(c="#ff8a6b", apron="#ffffff"):
    return (f'<path d="M-62 -196 Q0 -186 62 -196 Q100 -100 84 -30 Q0 -6 -84 -30 Q-100 -100 -62 -196 Z" fill="{c}" {O}/>'
            f'<path d="M-40 -130 H40 Q50 -80 36 -40 Q0 -30 -36 -40 Q-50 -80 -40 -130 Z" fill="{apron}" {O4}/>')

def tee(c="#3fbf7f", c2="#ffd23f"):
    return f'<path d="M-66 -196 Q0 -186 66 -196 Q86 -130 74 -96 H-74 Q-86 -130 -66 -196 Z" fill="{c}" {O}/><path d="M-76 -150 H76 M-76 -120 H76" stroke="{c2}" stroke-width="8"/>'

def papa(x, y, s=1, hands=DOWN, expr="happy", **k):
    return biped(x, y, s, "bear", hands, expr, over=overalls(), **k)

def mama(x, y, s=.9, hands=DOWN, expr="happy", **k):
    return biped(x, y, s, "bear", hands, expr, over=dress(), hat='<path d="M30 -70 l30 -20 l4 30 Z M30 -70 l30 20 l4 -30" fill="#ef4b3c" stroke="#2b2118" stroke-width="4"/>', **k)

def baby(x, y, s=.62, hands=DOWN, expr="happy", **k):
    return biped(x, y, s, "bear", hands, expr, over=tee(), **k)

def woods(gy=440, sun_at=(520, 80)):
    trees = "".join(f'<rect x="{tx - 14}" y="{gy - 160}" width="28" height="170" fill="#8a5a34" {O4}/>' + blob([(tx, gy - 190, 60), (tx - 40, gy - 150, 46), (tx + 40, gy - 150, 46)], "#3f9a3a") for tx in (60, 540))
    return f'<rect width="600" height="600" fill="#cfeaff"/>' + (sun(*sun_at, 32) if sun_at else "") + trees + f'<rect y="{gy}" width="600" height="{620 - gy}" fill="#8bd46a" {O}/>'

def cottage(x=330, y=470, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-200" y="-240" width="400" height="240" fill="#ffc9a0" {O}/>'
            f'<path d="M-240 -230 L0 -390 L240 -230 Z" fill="#d9a84a" {O}/><path d="M-40 0 V-130 Q0 -170 40 -130 V0 Z" fill="#9ac24a" {O}/><circle cx="26" cy="-64" r="7" fill="#c9d1d9" {O4}/>'
            f'<rect x="-160" y="-190" width="80" height="70" fill="#7cc7ff" {O}/><rect x="90" y="-190" width="80" height="70" fill="#7cc7ff" {O}/></g>')

def bowl(x, y, s=1, c="#7c4dff", hot=False, empty=False):
    st = part("bob", '<path d="M-30 -40 q-12 -24 0 -48 M0 -44 q12 -24 0 -48 M30 -40 q-12 -24 0 -48" fill="none" stroke="#b0b0b0" stroke-width="6" stroke-linecap="round"/>') if hot else ""
    por = "" if empty else '<ellipse cx="0" cy="-10" rx="64" ry="14" fill="#f2e2b0"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{st}<path d="M-70 -12 Q-66 40 0 40 Q66 40 70 -12 Z" fill="{c}" {O}/>{por}<ellipse cx="0" cy="-12" rx="70" ry="16" fill="none" {O4}/></g>'

def kitchen(table_y=380):
    return (f'<rect width="600" height="600" fill="#fff1d6"/><rect y="470" width="600" height="140" fill="#c98a4b" {O}/>'
            f'<rect x="40" y="{table_y}" width="520" height="30" rx="8" fill="#a0683a" {O}/><rect x="70" y="{table_y + 30}" width="24" height="{470 - table_y + 10}" fill="#a0683a" {O4}/><rect x="506" y="{table_y + 30}" width="24" height="{470 - table_y + 10}" fill="#a0683a" {O4}/>')

def chair(x, y, s=1, c="#ff8a3a", broken=False):
    if broken:
        return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 0 L-20 -30 M10 -6 L70 -40 M-60 -60 L20 -20" stroke="{K}" stroke-width="22" stroke-linecap="round"/>'
                f'<path d="M-70 0 L-20 -30 M10 -6 L70 -40 M-60 -60 L20 -20" stroke="{c}" stroke-width="12" stroke-linecap="round"/><rect x="-60" y="-16" width="100" height="24" rx="6" fill="{c}" {O4} transform="rotate(14)"/></g>'
                + part("twinkle", stars([(x - 80 * s, y - 80 * s, .5), (x + 80 * s, y - 90 * s, .45)], "#ffd23f")))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-70" y="-260" width="140" height="160" rx="30" fill="{c}" {O}/>'
            f'<rect x="-80" y="-110" width="160" height="40" rx="12" fill="{c}" {O}/><path d="M-60 -70 V0 M60 -70 V0" stroke="{K}" stroke-width="18" stroke-linecap="round"/><path d="M-60 -70 V0 M60 -70 V0" stroke="{c}" stroke-width="8" stroke-linecap="round"/></g>')

def bed(x, y, w=300, quilt="#7cc7ff", wood="#a0683a", sleeper="", front_only=False):
    """a bed seen from the front-side: headboard at the right, quilt on top; sleeper is drawn between frame and quilt"""
    back = (f'<rect x="{x + w / 2 - 20}" y="{y - 190}" width="36" height="190" rx="10" fill="{wood}" {O}/><rect x="{x - w / 2}" y="{y - 110}" width="26" height="110" rx="8" fill="{wood}" {O}/>'
            f'<ellipse cx="{x + w / 2 - 70}" cy="{y - 120}" rx="60" ry="24" fill="#ffffff" {O}/>')
    front = (f'<path d="M{x - w / 2 + 10} {y - 110} Q{x} {y - 140} {x + w / 2 - 30} {y - 110} V{y - 40} H{x - w / 2 + 10} Z" fill="{quilt}" {O}/>'
             f'<rect x="{x - w / 2}" y="{y - 50}" width="{w}" height="26" fill="{wood}" {O}/>')
    return back + sleeper + front

def inbed_girl(x, y, w, expr="sleepy"):
    """Goldilocks's head on the pillow of bed(x, y, w): a bust clipped at the quilt"""
    cid = f"ib{x}{y}"
    return f'<clipPath id="{cid}"><rect x="0" y="0" width="600" height="{y - 110}"/></clipPath><g clip-path="url(#{cid})">{bust("goldi", x + w / 2 - 90, y - 150, .32, expr)}</g>'

def path_home():
    return f'<path d="M180 610 Q260 520 220 470 Q180 420 300 380" fill="none" stroke="#e8c088" stroke-width="60" stroke-linecap="round"/>'

P = {}
# cover: Goldilocks at the cottage door
P["cover"] = svg("#cfeaff", woods() + cottage() + person("goldi", 220, 600, .55, "happy", wave=True))

# p3 Once upon a time ... Goldilocks ... found a house and knocked on the door. No one answered, so she walked in.
P["p3"] = svg("#cfeaff", woods() + cottage(330, 470, 1) + person("goldi", 230, 600, .55, "smile")
    + part("twinkle", f'<path d="M300 360 l20 -10 M300 380 h24 M300 400 l20 10" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'))

# p4 Three bowls of porridge: too hot, too cold, just right - and she ate it all.
P["p4"] = svg("#fff1d6", kitchen() + bowl(150, 370, 1.1, "#7c4dff", hot=True) + bowl(300, 370, .9, "#ff8fb1") + bowl(430, 370, .7, "#ffd23f", empty=True)
    + person("goldi", 470, 620, .5, "happy"))

# p5 Goldilocks saw three chairs. Big chair too big; medium chair still too big.
P["p5"] = svg("#ffe6f0", f'<rect width="600" height="600" fill="#ffe6f0"/><rect y="470" width="600" height="140" fill="#c98a4b" {O}/>'
    + chair(130, 560, 1.4, "#ff8a3a") + chair(320, 560, 1, "#ff6f6f") + chair(480, 560, .6, "#2f9be1") + person("goldi", 130, 470, .3, "sad"))

# p6 She sat in the small chair. "Just right." Then the chair broke! "Oh well."
P["p6"] = svg("#ffd23f", f'<rect width="600" height="600" fill="#ffd23f"/>' + "".join(f'<path d="M300 300 L{300 + 420 * math.cos(a):.0f} {300 + 420 * math.sin(a):.0f}" stroke="#ffe680" stroke-width="30"/>' for a in [k * math.pi / 8 for k in range(16)])
    + chair(300, 560, .9, "#2f9be1", broken=True) + f'<g transform="rotate(-30 300 440)">{person("goldi", 300, 560, .5, "scared")}</g>')

# p7 Goldilocks was sleepy. She climbed the stairs ... lay down on the big bed. But it was too hard.
P["p7"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/><rect y="470" width="600" height="140" fill="#b0c88a" {O}/>'
    + bed(300, 520, 480, "#c96fd8", "#a0683a", inbed_girl(300, 520, 480, "sad")))

# p8 She lay down on the medium bed: too soft. On the small bed, just right. "Zzzzz."
P["p8"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/><rect y="470" width="600" height="140" fill="#b0c88a" {O}/>'
    + bed(160, 360, 260, "#7cc7ff") + bed(380, 560, 360, "#ffd23f", "#c98a4b", inbed_girl(380, 560, 360)) + zzz(450, 300, .8))

# p9 The owners of the house returned. "Someone's been eating my porridge" ... "And it's all gone!"
P["p9"] = svg("#fff1d6", kitchen() + papa(120, 600, .9, ((-150, -230), (80, -100)), "mean") + mama(270, 600, .8, OUT, "surprised")
    + bowl(410, 370, 1, "#7c4dff") + bowl(510, 370, .8, "#ff8fb1") + baby(470, 600, .55, ((-34, -160), (34, -160)), "upset", held=bowl(0, -160, .6, "#ffd23f", empty=True)))

# p10 The hungry bears saw their chairs ... "And it's broken!"
P["p10"] = svg("#ffe6f0", f'<rect width="600" height="600" fill="#ffe6f0"/><rect y="470" width="600" height="140" fill="#c98a4b" {O}/>'
    + chair(110, 560, 1.2, "#ff8a3a") + chair(260, 560, .9, "#ff6f6f") + papa(400, 600, .78, DOWN, "mean") + mama(515, 600, .66, DOWN, "surprised")
    + chair(300, 590, .6, "#2f9be1", broken=True) + baby(170, 610, .45, ((-150, -230), (150, -230)), "upset"))

# p11 The bears went upstairs ... "And she's still there!" "Shhh!" said Goldilocks.
P["p11"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/><rect y="470" width="600" height="140" fill="#b0c88a" {O}/>'
    + papa(90, 600, .8, DOWN, "mean") + mama(200, 600, .72, DOWN, "surprised") + baby(300, 600, .5, ((-80, -100), (150, -230)), "upset")
    + bed(475, 560, 240, "#ffd23f", "#c98a4b", inbed_girl(475, 560, 240, "mad")))

# p12 Goldilocks jumped out of bed, ran all the way home, and never again went to the home of the three bears.
P["p12"] = svg("#cfeaff", woods(440, (80, 80)) + path_home() + cottage(470, 380, .4) + person("goldi", 240, 600, .6, "scared", wave=True))

save("goldilocks-and-the-three-bears", P)

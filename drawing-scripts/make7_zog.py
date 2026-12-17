"""Hide and Seek with Zog — new pictures for Picture books 7th.
Lilac Jupe (the monster from make6_snag.py) and a new shy monster of our own, Zog: sky blue with white
pointy horns, a yellow belly and a little red scarf.  Zog hides in her toy box, behind the drapes and behind
the sofa while Jupe leaves an apple, flowers and a present at the door; then a giggling bush, two funny hands,
a tea party for two and, at last, a game of hide and seek.
Moving parts: eyes blink, tails wag, the bush and the drapes sway (tilt), notes and hearts bob."""
from b7lib import *

mon = borrow7("make6_snag.py", ["mon"])["mon"]
ZOG = ("#7cb8ff", "#fff1a8", "#3f7fd0")

def zog(x, y, s=.7, hands=((-80, -100), (80, -100)), expr="happy", held="", flip=False, tilt=0):
    sc = f'<path d="M-50 -200 Q0 -176 50 -200 L44 -178 Q0 -160 -44 -178 Z" fill="#ef3b2c" {O4}/><path d="M20 -180 L40 -130 L10 -136 Z" fill="#ef3b2c" {O4}/>'
    return biped(x, y, s, "monster", hands, expr, hat=horns("#ffffff"), over=sc, held=held, flip=flip, tilt=tilt, colors=ZOG)

def jupe(x, y, s=.7, hands=((-80, -100), (80, -100)), expr="happy", held="", flip=False, tilt=0):
    return mon("jupe", x, y, s, hands, expr, held, flip, tilt)

def peek_zog(x, y, s=.7, flip=False, expr="look"):
    """only Zog's head and eyes peeking up from behind something whose top edge is at y"""
    return cut_below(zog(x, y + 210 * s, s, expr=expr, flip=flip), y, f"pz{int(x)}{int(y)}")

def bigbush(x, y, s=1, c="#4fae4a"):
    return part("tilt", f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" {O}/>' for cx, cy, r in ((-110, -70, 80), (110, -70, 80), (-50, -150, 90), (60, -150, 90), (0, -60, 100)))
                + f'<rect x="-190" y="-60" width="380" height="64" fill="{c}"/><path d="M-190 4 H190" stroke="{K}" stroke-width="6"/></g>', "50% 100%")

def fence_bg(sky="#cfeaff", gy=450):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + smallcloud(110, 80, .8) + smallcloud(480, 110, .6)
            + "".join(f'<rect x="{x}" y="{gy - 220}" width="56" height="220" fill="#e8b47a" {O4}/>' for x in range(0, 600, 60))
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#8bd46a"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="6"/>')

def frontdoor(x, y, open_=False):
    g = f'<rect x="{x - 80}" y="{y - 280}" width="160" height="280" fill="#fff" {O}/>'
    if open_:
        return g + f'<rect x="{x - 70}" y="{y - 270}" width="140" height="270" fill="#bfe6ff"/><rect x="{x - 70}" y="{y - 80}" width="140" height="80" fill="#8bd46a"/><path d="M{x - 70} {y - 270} L{x - 120} {y - 250} V{y + 10} L{x - 70} {y} Z" fill="#ef6f6c" {O}/>'
    return g + f'<rect x="{x - 70}" y="{y - 270}" width="140" height="270" fill="#ef6f6c" {O4}/><circle cx="{x + 46}" cy="{y - 130}" r="9" fill="#ffd23f" {O4}/>'

def house_front(wall="#ffe9a8", gy=480):
    return (f'<rect width="600" height="600" fill="#cfeaff"/><rect x="0" y="60" width="600" height="{gy - 60}" fill="{wall}"/>' + "".join(f'<path d="M0 {yy} H600" stroke="#f2d88a" stroke-width="4"/>' for yy in range(90, gy, 40))
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#8bd46a"/><path d="M0 {gy} H600 M0 60 H600" stroke="{K}" stroke-width="6"/><rect x="0" y="{gy - 20}" width="600" height="20" fill="#c9a77a" {O4}/>')

def toybox(x, y, s=1, lid=True):
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-120" y="-120" width="240" height="120" rx="10" fill="#c98a4b" {O}/><path d="M-60 -60 q60 -40 120 0 q-60 40 -120 0" fill="none" stroke="#8a5a33" stroke-width="6"/>'
    if lid:
        g += f'<path d="M-120 -120 L-110 -190 L130 -170 L120 -120 Z" fill="#d9a35a" {O}/>'
    return g + '</g>'

def drapes(x, y, w=200, h=320):
    return part("tilt", f'<path d="M{x} {y} H{x + w} V{y + h} Q{x + w * .7} {y + h - 20} {x + w * .5} {y + h} Q{x + w * .3} {y + h - 20} {x} {y + h} Z" fill="#7c9cf0" {O}/>'
                + "".join(f'<path d="M{x + k} {y + 10} V{y + h - 20}" stroke="#5a7ad0" stroke-width="6"/>' for k in range(30, w, 40)), "50% 0%")

def apple_(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><circle r="26" fill="#e53935" {O4}/><path d="M0 -26 Q4 -40 10 -44" stroke="#5a3a24" stroke-width="5" fill="none"/><path d="M6 -36 Q24 -46 28 -32 Q14 -26 6 -36 Z" fill="#5bbf4a" {O4}/></g>'

def flowerpot(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + flower(-20, -40, .5, "#ff5fa2", 70) + flower(16, -40, .5, "#ffd23f", 90) + f'<path d="M-40 -40 H40 L30 0 H-30 Z" fill="#e0763a" {O4}/></g>'

def sofa_back(x, y, w=380):
    return f'<rect x="{x - w / 2}" y="{y - 160}" width="{w}" height="110" rx="30" fill="#3fbf7f" {O}/><rect x="{x - w / 2 - 20}" y="{y - 90}" width="{w + 40}" height="90" rx="20" fill="#2f9f6a" {O}/>'

def two_panels(left, right, lbg, rbg, cid):
    out = ""
    for k, (inner, bg) in enumerate(((left, lbg), (right, rbg))):
        x = 10 + k * 295
        out += (f'<clipPath id="{cid}{k}"><rect x="{x}" y="10" width="285" height="580" rx="20"/></clipPath><g clip-path="url(#{cid}{k})"><rect x="{x}" y="10" width="285" height="580" fill="{bg}"/>'
                f'{inner}</g><rect x="{x}" y="10" width="285" height="580" rx="20" fill="none" {O}/>')
    return out

def funnyhand(x, y, rot=0, wave=True):
    """one of Jupe's lilac arms reaching out of the bush"""
    hand = f'<path d="M0 0 Q40 -10 90 -40" fill="none" stroke="{K}" stroke-width="36"/><path d="M0 0 Q40 -10 90 -40" fill="none" stroke="#c9a2e8" stroke-width="24"/><circle cx="96" cy="-44" r="20" fill="#c9a2e8" {O4}/>'
    g = f'<g transform="translate({x} {y}) rotate({rot})">{hand}</g>'
    return part("tilt", g, "0% 50%") if wave else g

def tea_set(x, y):
    blanket = f'<path d="M{x - 200} {y} L{x - 160} {y - 70} H{x + 160} L{x + 200} {y} Z" fill="#ffd0e0" {O}/>' + "".join(f'<path d="M{x - 180 + k * 40} {y} L{x - 145 + k * 36} {y - 70}" stroke="#ff8fb1" stroke-width="6"/>' for k in range(10))
    cup = lambda cx: f'<path d="M{cx - 18} {y - 52} h36 l-4 28 h-28 Z" fill="#fff" {O4}/><path d="M{cx + 18} {y - 46} q12 4 0 14" fill="none" stroke="{K}" stroke-width="4"/>'
    plate = lambda cx: f'<ellipse cx="{cx}" cy="{y - 24}" rx="30" ry="9" fill="#fff" {O4}/><circle cx="{cx}" cy="{y - 30}" r="12" fill="#d9a35a" {O4}/>'
    pot = f'<path d="M{x - 30} {y - 40} Q{x - 40} {y - 100} {x} {y - 100} Q{x + 40} {y - 100} {x + 30} {y - 40} Z" fill="#7cc7ff" {O4}/><path d="M{x + 32} {y - 80} l26 -16" stroke="{K}" stroke-width="8"/>'
    return blanket + cup(x - 110) + cup(x + 110) + plate(x - 60) + plate(x + 70) + pot

P = {}
# cover: Zog peeks over a bush in the garden while Jupe waves from the fence
P["cover"] = svg("#cfeaff", fence_bg() + jupe(470, 590, .62, ((-150, -280), (80, -100)), "happy", flip=True) + peek_zog(220, 420, .78) + bigbush(220, 590, 1.0))

# p3 a new monster moves in next to Jupe: Zog hides behind the moving boxes as Jupe waves
boxes = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#d9a35a" {O}/><path d="M{x} {y + 20} H{x + w}" stroke="#a8692f" stroke-width="5"/>' for x, y, w, h in ((80, 440, 180, 140), (110, 330, 130, 110), (270, 480, 120, 100)))
P["p3"] = svg("#cfeaff", house_front() + frontdoor(470, 480, True) + jupe(470, 470, .45, ((-150, -280), (80, -100)), "happy", flip=True)
    + peek_zog(170, 330, .62) + boxes)

# p4 Zog hides inside her toy box (left); Jupe puts an apple by the door (right)
P["p4"] = svg("#fff", f'<rect width="600" height="600" fill="#fff8e8"/>' + two_panels(
    f'<rect x="10" y="400" width="285" height="190" fill="#c9a77a"/>' + peek_zog(150, 430, .55, expr="surprised") + toybox(150, 560, 1.0) + teddy(250, 410, .3),
    frontdoor(500, 470) + f'<rect x="305" y="470" width="285" height="120" fill="#8bd46a"/>' + jupe(400, 590, .55, ((-80, -100), (110, -150)), "happy") + apple_(470, 560, .9),
    "#ffe9f0", "#ffe9a8", "zp4"))

# p5 the next day: Zog hides behind the drapes; Jupe brings flowers
P["p5"] = svg("#fff", f'<rect width="600" height="600" fill="#fff8e8"/>' + two_panels(
    f'<rect x="20" y="80" width="200" height="300" fill="#bfe6ff" {O}/>' + f'<rect x="10" y="440" width="285" height="150" fill="#c9a77a"/>' + zog(150, 560, .55, ((-60, -200), (60, -200)), "look") + drapes(70, 60, 200, 470),
    frontdoor(500, 470) + f'<rect x="305" y="470" width="285" height="120" fill="#8bd46a"/>' + jupe(400, 590, .55, ((-40, -170), (110, -150)), "happy") + flowerpot(480, 590, .9),
    "#ffe9f0", "#ffe9a8", "zp5"))

# p6 for many days Jupe knocks; this time she leaves a present.  Zog peeks out of the window
P["p6"] = svg("#cfeaff", house_front() + frontdoor(240, 480) + f'<rect x="380" y="140" width="160" height="140" fill="#bfe6ff" {O}/>' + peek_zog(470, 280, .5)
    + f'<path d="M380 210 H540 M460 140 V280" stroke="{K}" stroke-width="5"/>' + gift(360, 560, .55, "#2f9be1", "#ef4b3c") + jupe(120, 590, .55, ((-80, -100), (110, -260)), "happy"))

# p7 one day a knock: Zog hides behind the sofa (left), then opens the door - nobody there (right)
P["p7"] = svg("#fff", f'<rect width="600" height="600" fill="#fff8e8"/>' + two_panels(
    f'<rect x="10" y="440" width="285" height="150" fill="#c9a77a"/>' + peek_zog(150, 380, .6, expr="surprised") + sofa_back(150, 540, 240) + soundword(150, 110, "KNOCK", 30, "#fff36b", -8, "#ff8a1f"),
    frontdoor(450, 470, True) + f'<rect x="305" y="470" width="285" height="120" fill="#8bd46a"/>' + zog(370, 590, .5, ((-80, -100), (90, -230)), "look") + part("bob", text(470, 160, "?", 70, "#7c4dff")),
    "#ffe9f0", "#ffe9a8", "zp7"))

# p8 Zog tiptoes round the house and the yard; a giggle comes from the bush
P["p8"] = svg("#cfeaff", fence_bg() + f'<path d="M40 470 l30 -30 h40 l20 30 Z" fill="#9aa8b8" {O4}/>' + zog(200, 590, .62, ((-110, -200), (110, -220)), "look", tilt=6)
    + bigbush(450, 590, .9) + part("bob", text(450, 300, "hee hee!", 36, "#ff5fa2")) + notes([(380, 340, .7), (520, 330, .6)]))

# p9 Zog steps closer to the bush; it giggles again.  Do bushes giggle?
P["p9"] = svg("#cfeaff", fence_bg() + zog(160, 590, .7, ((-60, -170), (110, -260)), "surprised") + bigbush(420, 590, 1.0) + part("bob", text(430, 290, "hee hee!", 36, "#ff5fa2"))
    + thought(170, 110, 180, 110, bigbush(170, 160, .3) + text(225, 110, "?", 40, "#7c4dff"), (180, 250)))

# p10 a funny hand pops out of the bush and waves; another pats Zog on the head
P["p10"] = svg("#cfeaff", fence_bg() + zog(180, 590, .72, ((-80, -100), (80, -100)), "surprised") + funnyhand(330, 470, 200) + funnyhand(320, 380, 215, False) + bigbush(440, 590, 1.0))

# p11 Zog is scared!  The hands have gone; she leans over to peek behind the bush
P["p11"] = svg("#cfeaff", fence_bg() + part("bob", text(110, 150, "!", 80, "#ef3b2c")) + zog(170, 590, .7, ((-150, -260), (60, -180)), "upset", tilt=-6) + bigbush(420, 590, 1.0))

# p12 "It's me!": Jupe has set up a tea party on the grass, with two of everything
P["p12"] = svg("#cfeaff", fence_bg() + tea_set(300, 590) + jupe(470, 600, .65, ((-150, -290), (150, -290)), "proud", flip=True) + zog(110, 600, .55, ((-80, -100), (80, -100)), "surprised")
    + bubble(430, 120, "It's me!", 36, "right"))

# p13 the tea party: Zog and Jupe sip tea; the friend is Zog
P["p13"] = svg("#cfeaff", fence_bg() + tea_set(300, 590) + zog(130, 600, .62, ((40, -190), (110, -150)), "happy") + jupe(470, 600, .62, ((-40, -190), (-110, -150)), "happy", flip=True)
    + heart(300, 200, .7))

# p14 the fun game is hide and seek: Zog counts against the fence, smiling, while Jupe tiptoes to the bush
P["p14"] = svg("#cfeaff", fence_bg() + zog(160, 590, .68, ((-30, -270), (30, -270)), "proud", tilt=-8) + text(160, 170, "1, 2, 3 ...", 34, "#3f7fd0")
    + jupe(370, 600, .55, ((-130, -200), (110, -200)), "happy", tilt=8) + bigbush(500, 600, .7))

save("hide-and-seek-with-zog", P)

"""Childhood Stories of George Washington — new pictures for Picture books 10th part 1.
Old folk tales, drawn as a made-up colonial family: young George, his father and mother, the stableman and
George's friends are new roster people in 1700s-style clothes (tricorn hats from make5_notscared.py, borrowed
unchanged).  No likeness of the real George Washington: page 3 shows a flag-like banner, a green bill with a
plain oval portrait frame, and our own boy George.  The horse is b3lib's galloping horse; the fox is b5lib's.
New: a cherry tree with a chopped stump version, a little hatchet, a stable with a hay pile and a bucket, a rail
fence, a stone wall, a rider sitting on the horse (a bust clipped at the saddle), a fallen horse lying down.
Moving parts: eyes blink, tails wag, leaves and clouds drift, dust and hearts twinkle or bob.  The sun never
moves."""
from b10lib import *

tricorn = borrow10("make5_notscared.py", ["tricorn"])["tricorn"]
ROSTER.update({
    "george": (KD.P(style="short", hair="#8a5a2a", shirt="#2f6fd0", neck="collar"), SKINS["light"], dict(shirt="#2f6fd0", pants="#e8dcc0", shoes="#2b2118")),
    "gfather": (KD.P(style="short", hair="#d9d9d9", shirt="#a0683a", neck="collar"), SKINS["light"], dict(shirt="#a0683a", pants="#5a3a24", shoes="#2b2118")),
    "gmother": (KD.P(style="bun", hair="#6a4a2a", shirt="#b7a3e0", neck="collar"), SKINS["light"], dict(shirt="#b7a3e0", pants="#9a86c8", shoes="#2b2118")),
    "stableman": (KD.P(style="short", hair="#2b2118", shirt="#7a5a3a"), SKINS["brown"], dict(shirt="#7a5a3a", pants="#4a3a2a", shoes="#2b2118")),
    "friend1": (KD.P(style="short", hair="#c09060", shirt="#3fbf7f"), SKINS["light"], dict(shirt="#3fbf7f", pants="#e8dcc0", shoes="#2b2118")),
    "friend2": (KD.P(style="short", hair="#3b2414", shirt="#9a86c8"), SKINS["tan"], dict(shirt="#9a86c8", pants="#e8dcc0", shoes="#2b2118")),
})
HAT = tricorn()

def bonnet():
    """a white cap with a frill, for George's mother (head coordinates)"""
    return f'<path d="M-104 -40 Q-110 -150 0 -150 Q110 -150 104 -40 Q60 -90 0 -96 Q-60 -90 -104 -40 Z" fill="#ffffff" {O}/>' + "".join(f'<circle cx="{fx}" cy="{fy}" r="12" fill="#ffffff" {O4}/>' for fx, fy in ((-100, -50), (-80, -110), (-30, -146), (30, -146), (80, -110), (100, -50)))

def farm(gy=430, sun_at=(520, 80)):
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + (sun(*sun_at, 34) if sun_at else "") + part("drift", cloud(150, 90, .5))
            + blob([(40, gy - 30, 70), (140, gy - 20, 60), (480, gy - 30, 70), (580, gy - 20, 60)], "#4f9e3a") + f'<rect y="{gy}" width="600" height="{620 - gy}" fill="#8bd46a" {O}/>')

def cherrytree(x, y, s=1):
    cherries = "".join(f'<circle cx="{cx}" cy="{cy}" r="9" fill="#d8102a" {O4}/>' for cx, cy in ((-90, -260), (-40, -300), (20, -320), (80, -270), (110, -220), (-110, -200), (40, -230), (-20, -240), (60, -180), (-70, -160)))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-22" y="-160" width="44" height="160" fill="#8a5a34" {O}/>'
            + part("drift", blob([(-80, -230, 70), (0, -270, 90), (80, -230, 70), (0, -190, 70)], "#3fa046") + cherries) + '</g>')

def stump(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 V-60 L-16 -50 L-4 -66 L10 -50 L24 -62 L30 -50 V0 Z" fill="#8a5a34" {O}/></g>')

def fallentree(x, y, s=1):
    cherries = "".join(f'<circle cx="{cx}" cy="{cy}" r="8" fill="#d8102a" {O4}/>' for cx, cy in ((80, -40), (140, -70), (200, -30), (240, -60), (120, -10)))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="0" y="-30" width="170" height="34" rx="10" fill="#8a5a34" {O}/>'
            + blob([(180, -50, 60), (250, -40, 50), (140, -60, 44)], "#3fa046") + cherries + '</g>')

def hatchet(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-6" y="-110" width="12" height="120" rx="5" fill="#a0683a" {O4}/>'
            f'<path d="M-6 -110 L-50 -120 Q-58 -94 -50 -74 L-6 -84 Z" fill="#c9d1d9" {O4}/></g>')

def fence(y=420, c="#a0683a"):
    posts = "".join(f'<rect x="{x}" y="{y - 70}" width="16" height="90" fill="{c}" {O4}/>' for x in range(20, 600, 140))
    return posts + f'<rect x="-10" y="{y - 60}" width="620" height="14" fill="{c}" {O4}/><rect x="-10" y="{y - 30}" width="620" height="14" fill="{c}" {O4}/>'

def stonewall(y=520):
    return "".join(f'<ellipse cx="{x + (r % 2) * 30}" cy="{y - r * 30}" rx="34" ry="18" fill="#b8b0a6" {O4}/>' for r in range(2) for x in range(-10, 620, 60))

def stable():
    return (f'<rect width="600" height="600" fill="#bfe9ff"/><rect x="0" y="60" width="600" height="420" fill="#a0522d" {O}/>'
            + "".join(f'<path d="M{x} 60 V480" stroke="#7a3a1a" stroke-width="5"/>' for x in range(40, 600, 60))
            + f'<rect x="360" y="140" width="200" height="340" fill="#5a2a12" {O}/><rect y="470" width="600" height="140" fill="#c9a77a" {O}/>'
            + blob([(80, 470, 60), (140, 460, 50)], "#e8c84a") + f'<path d="M210 470 L220 400 H280 L290 470 Z" fill="#8a5a34" {O}/>')

def rider(who, x, y, s, expr="excited", hat=HAT):
    """a roster person sitting on a galloping horse at (x, y): the horse's back hides the legs"""
    cid = f"rd{x}{y}"
    return (f'<clipPath id="{cid}"><rect x="0" y="0" width="600" height="{y - 150 * s}"/></clipPath><g clip-path="url(#{cid})">'
            + bust(who, x - 10 * s, y - 300 * s, .42 * s, expr, hat=hat) + '</g>')

def ridden(x, y, s, who="george", expr="excited", c="#a8643a", mane="#4a2a14"):
    return rider(who, x, y, s, expr) + horse(x, y, s, c=c, mane=mane)

def lyinghorse(x, y, s=1, c="#a8643a", mane="#4a2a14"):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-50" rx="140" ry="54" fill="{c}" {O}/>'
            f'<path d="M-60 -10 l-60 10 M40 -6 l80 8" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M-60 -10 l-60 10 M40 -6 l80 8" stroke="{c}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M120 -70 Q190 -80 220 -30 Q200 -10 150 -20 Z" fill="{c}" {O}/><path d="M110 -96 Q150 -110 170 -70" fill="none" stroke="{mane}" stroke-width="18" stroke-linecap="round"/>'
            f'<path d="M-140 -60 q-40 0 -50 40" fill="none" stroke="{mane}" stroke-width="16" stroke-linecap="round"/><path d="M186 -54 q6 4 12 0" fill="none" stroke="{K}" stroke-width="4"/></g>')

def flagband():
    st = "".join(f'<rect x="0" y="{y}" width="600" height="26" fill="#d8302a"/>' for y in range(60, 340, 52))
    stars_ = "".join(f'<path transform="translate({sx} {sy}) scale(.9)" d="M0 -16 L4 -5 L16 -5 L6 2 L10 14 L0 7 L-10 14 L-6 2 L-16 -5 L-4 -5 Z" fill="#ffffff"/>' for sx, sy in ((40, 90), (90, 120), (140, 90), (40, 160), (140, 160), (90, 190)))
    return f'<rect width="600" height="600" fill="#ffffff"/>{st}<rect x="0" y="60" width="190" height="160" fill="#2f4fa0"/>{stars_}'

def bill(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-180" y="-80" width="360" height="160" rx="10" fill="#cfe8c0" {O}/>'
            f'<rect x="-166" y="-66" width="332" height="132" rx="6" fill="none" stroke="#3a7a3a" stroke-width="4"/><ellipse cx="0" cy="0" rx="50" ry="60" fill="#e8f4e0" stroke="#3a7a3a" stroke-width="5"/>'
            f'<path d="M-30 50 Q-34 -20 0 -30 Q34 -20 30 50 Z" fill="#9cc48a"/><circle cx="0" cy="-10" r="24" fill="#9cc48a"/>'
            + text(-120, 12, "1", 52, "#3a7a3a") + text(120, 12, "1", 52, "#3a7a3a") + '</g>')

P = {}
# cover: young George rides a galloping horse past a stone wall
P["cover"] = svg("#bfe9ff", farm(400) + stonewall(560) + ridden(300, 520, 1))

# p3 America's first president ... his picture on the dollar bill ... many stories about his childhood.
P["p3"] = svg("#ffffff", flagband() + bill(300, 200, .8) + f'<rect y="440" width="600" height="170" fill="#8bd46a" {O}/>' + person("george", 300, 600, .5, "happy", hat=HAT, wave=True))

# p4 The most famous story is about a cherry tree. George's father gave him a little hatchet.
P["p4"] = svg("#bfe9ff", farm() + cherrytree(150, 450, .95) + person("gfather", 320, 600, .7, "happy", hat=HAT, over=hatchet(120, -230, .8, 20))
    + person("george", 480, 600, .5, "excited", hat=HAT))

# p5 But there was a pretty cherry tree in the garden. George swung his hatchet. He chopped the tree down, crash!
P["p5"] = svg("#bfe9ff", farm() + stump(150, 460) + fallentree(20, 500, 1.2) + person("george", 420, 600, .55, "excited", hat=HAT, over=hatchet(-100, -240, .8, -40))
    + soundword(330, 160, "CRASH!", 46, "#ffd23f", -8, "#ff8a1f"))

# p6 George's father was very angry ... But George said, "I did, and I cannot tell a lie."
P["p6"] = svg("#bfe9ff", farm() + stump(80, 450) + fallentree(-60, 480, 1) + person("gfather", 400, 600, .74, "mad", hat=HAT) + person("george", 220, 600, .52, "sorry", hat=HAT))

# p7 Another story is about a horse. George went to the stable and asked the stableman for the best horse.
P["p7"] = svg("#bfe9ff", stable() + horse(470, 560, .6) + person("stableman", 300, 600, .66, "scared") + person("george", 130, 600, .5, "excited", hat=HAT))

# p8 George took the horse out. He joined a big fox hunt. But the horse hurt its foot.
P["p8"] = svg("#bfe9ff", farm(400) + stonewall(560) + fox(520, 520, .7) + ridden(250, 540, .95) + part("twinkle", stars([(150, 560, .6), (210, 590, .5)], "#ffd23f")))

# p9 George's mother saw the limping horse ... angry at the stableman ... "I made him do it, Mother."
P["p9"] = svg("#bfe9ff", farm() + fence() + person("gmother", 100, 600, .7, "mad", hat=bonnet()) + person("george", 240, 600, .5, "sorry", hat=HAT)
    + person("stableman", 360, 600, .64, "scared") + horse(510, 560, .45, flip=True))

# p10 Here is another horse story. George's mother had a wild horse. George and his friends decided to try.
P["p10"] = svg("#bfe9ff", farm(400, (520, 70)) + horse(360, 400, .7) + fence(470) + bust("friend1", 100, 400, .5, "excited") + bust("george", 260, 400, .5, "excited", hat=HAT) + bust("friend2", 420, 420, .5, "happy"))

# p11 George hopped on the horse. The horse bucked and tumbled. George hung on tight.
P["p11"] = svg("#bfe9ff", farm(420) + fence(470) + f'<g transform="rotate(-24 300 520)">{ridden(300, 540, 1, expr="scared")}</g>' + part("twinkle", stars([(110, 520, .7), (480, 540, .6)], "#e8d4b0")))

# p12 But the horse had a bad heart. The horse fell over and couldn't get up. George and his friends were very upset.
P["p12"] = svg("#bfe9ff", farm(420, None) + lyinghorse(380, 560, .9) + person("friend1", 70, 600, .45, "sad") + person("george", 170, 600, .48, "sad", hat=HAT))

# p13 George's mother came home ... "I'm so sorry. I hurt the horse," George said. George's mother was mad.
P["p13"] = svg("#bfe9ff", farm() + fence() + person("gmother", 180, 600, .74, "mad", hat=bonnet()) + person("george", 390, 600, .54, "sorry", hat=HAT))

# p14 But she was also proud of George ... George Washington was very honest.
P["p14"] = svg("#bfe9ff", farm() + fence() + person("gmother", 240, 600, .74, "happy", hat=bonnet()) + person("george", 380, 600, .54, "happy", hat=HAT) + heart(310, 110, .9))

save("childhood-stories-of-george-washington", P)

"""Arthur's Bad-News Day — new pictures for Picture books 10th part 1.
Arthur, his mom, dad and grandma, his friend Jeff and Jeff's parents are new roster people (our own looks and
clothes, not the book's).  Borrowed, unchanged: baby from make5_caretakers.py, car from make9_city.py.
New: a bed with feet poking out from the quilt, a stack of pancakes with a syrup smiley (no cartoon-character
shape), a big cookie and a star-patterned cup with a curly straw, a changing table, a crib, a framed family photo,
stink lines, a checked sofa and a two-panel page.
Moving parts: eyes blink, toes wiggle and laugh lines twinkle, steam and hearts bob, the ball spins, stink lines
drift, car wheels spin.  The sun never moves."""
from b10lib import *

baby = borrow10("make5_caretakers.py", ["baby"])["baby"]
car = borrow10("make9_city.py", ["car"])["car"]
DARK, BROWN = SKINS["dark"], SKINS["brown"]
ROSTER.update({
    "arthur": (KD.P(style="short", hair="#2b2118", shirt="#9fd0f0", neck="collar"), DARK, dict(shirt="#9fd0f0", pants="#3f6fb5", shoes="#ef4b3c")),
    "armom": (KD.P(style="long", hair="#3b2414", shirt="#7ccf6a"), DARK, dict(shirt="#7ccf6a", pants="#3d4b5c", shoes="#7c4dff")),
    "ardad": (KD.P(style="short", hair="#2b2118", shirt="#ffc14a"), BROWN, dict(shirt="#ffc14a", pants="#3f6fb5", shoes="#5a3a24")),
    "argran": (KD.P(style="bun", hair="#b9b9b9", shirt="#3f6fb5", neck="collar"), DARK, dict(shirt="#3f6fb5", pants="#3d4b5c", shoes="#2b2b2b")),
    "jeff": (KD.P(style="short", hair="#8a5a2a", shirt="#3fbf7f"), SKINS["light"], dict(shirt="#3fbf7f", pants="#3d4b5c", shoes="#ffd23f")),
    "jeffmom": (KD.P(style="long", hair="#a0522d", shirt="#ff8a6b"), SKINS["light"], dict(shirt="#ff8a6b", pants="#3d4b5c", shoes="#2b2b2b")),
    "jeffdad": (KD.P(style="short", hair="#c09060", shirt="#7cc7ff"), SKINS["light"], dict(shirt="#7cc7ff", pants="#5a4a3a", shoes="#2b2b2b")),
})
BABYSKIN = "#a8734a"

def home(wall="#fff1d6", floor="#d9a066"):
    return room(wall, floor, 470)

def clip_at(content, y, cid):
    """only the part of content above y"""
    return f'<clipPath id="{cid}"><rect x="0" y="0" width="600" height="{y}"/></clipPath><g clip-path="url(#{cid})">{content}</g>'

def bed_feet(x=330, y=560, who="arthur", expr="excited"):
    """Arthur in bed, head on the pillow at the left and his bare feet poking out at the right end"""
    toes = part("twinkle", f'<g transform="translate({x + 206} {y - 110})">' + "".join(f'<ellipse cx="{tx}" cy="{ty}" rx="20" ry="30" fill="{DARK}" {O4}/>' for tx, ty in ((0, 0), (36, 10))) + '</g>')
    return (f'<rect x="{x - 260}" y="{y - 230}" width="36" height="230" rx="12" fill="#a0683a" {O}/><ellipse cx="{x - 160}" cy="{y - 150}" rx="80" ry="30" fill="#ffffff" {O}/>'
            + clip_at(bust(who, x - 150, y - 200, .4, expr), y - 120, "bf")
            + f'<path d="M{x - 230} {y - 130} Q{x} {y - 180} {x + 200} {y - 140} V{y - 50} H{x - 230} Z" fill="#3fae49" {O}/>'
            + f'<rect x="{x - 250}" y="{y - 60}" width="480" height="40" fill="#c98a4b" {O}/>' + toes)

def pancakes(x, y, s=1):
    cakes = "".join(f'<ellipse cx="0" cy="{-k * 22}" rx="110" ry="30" fill="#e8a84a" {O4}/>' for k in range(4))
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="20" rx="160" ry="40" fill="#ffffff" {O}/>{cakes}'
            f'<ellipse cx="0" cy="-70" rx="96" ry="22" fill="#c97a1a"/><rect x="-22" y="-94" width="44" height="26" rx="4" fill="#fff3b0" {O4}/>'
            f'<circle cx="-34" cy="-72" r="5" fill="{K}"/><circle cx="34" cy="-72" r="5" fill="{K}"/><path d="M-30 -62 Q0 -46 30 -62" fill="none" stroke="{K}" stroke-width="4"/>'
            + part("bob", '<path d="M-50 -110 q-10 -20 0 -40 M0 -116 q10 -20 0 -40 M50 -110 q-10 -20 0 -40" fill="none" stroke="#e8a84a" stroke-width="6" stroke-linecap="round"/>') + '</g>')

def starcup(x, y, s=1):
    st = "".join(f'<path transform="translate({sx} {sy}) scale(.5)" d="M0 -16 L4 -5 L16 -5 L6 2 L10 14 L0 7 L-10 14 L-6 2 L-16 -5 L-4 -5 Z" fill="#ef3b2c"/>' for sx, sy in ((-22, -70), (14, -40), (-10, -20), (24, -88)))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M10 -150 q30 -20 10 -40 q-20 -20 10 -40" fill="none" stroke="#2f9be1" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M-50 -130 H50 L40 0 H-40 Z" fill="#ffd23f" {O}/>{st}<rect x="-56" y="-142" width="112" height="20" rx="8" fill="#ef3b2c" {O4}/></g>')

def bigcookie(x, y, s=1):
    chips = "".join(f'<circle cx="{cx}" cy="{cy}" r="9" fill="#5a3414"/>' for cx, cy in ((-30, -20), (20, -34), (36, 10), (-10, 20), (-40, 20), (6, -4)))
    return f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="0" r="64" fill="#e8b062" {O}/>{chips}</g>'

def ball(x, y, r=34):
    return part("spin", f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" {O}/><path d="M{x} {y - 12} l12 9 l-5 14 h-14 l-5 -14 Z" fill="{K}"/>', f"{x}px {y}px")

def changing(x, y):
    return f'<rect x="{x - 150}" y="{y - 150}" width="300" height="30" rx="8" fill="#ffd23f" {O}/><rect x="{x - 140}" y="{y - 120}" width="280" height="120" fill="#ffffff" {O}/><path d="M{x - 140} {y - 60} H{x + 140}" stroke="{K}" stroke-width="4"/>'

def stink(x, y):
    return part("drift", "".join(f'<path d="M{x + dx} {y} q-12 -20 0 -40 q12 -20 0 -40" fill="none" stroke="#6aa84f" stroke-width="7" stroke-linecap="round"/>' for dx in (-30, 0, 30)))

def crib(x, y, s=1):
    bars = "".join(f'<path d="M{bx} -160 V-40" stroke="{K}" stroke-width="5"/>' for bx in range(-100, 110, 25))
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-120" y="-170" width="240" height="16" rx="6" fill="#ffffff" {O4}/>{bars}<rect x="-120" y="-50" width="240" height="20" rx="6" fill="#ffffff" {O4}/><rect x="-124" y="-176" width="16" height="176" rx="6" fill="#ffffff" {O4}/><rect x="108" y="-176" width="16" height="176" rx="6" fill="#ffffff" {O4}/></g>'

def photo(x, y):
    fam = bust("armom", x + 40, y + 60, .2, "happy") + bust("arthur", x + 80, y + 80, .16, "happy") + bust("ardad", x + 120, y + 60, .2, "happy")
    return (f'<rect x="{x}" y="{y}" width="160" height="120" rx="10" fill="#e8b062" {O}/>' + clip_at(f'<rect x="{x + 12}" y="{y + 12}" width="136" height="96" fill="#cfeaff"/>' + fam, y + 108, "ph"))

def blanketbundle(x, y, s=1, peek=False):
    face = f'<circle cx="0" cy="-30" r="26" fill="{BABYSKIN}" {O4}/>' if peek else ""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 -40 Q-90 50 0 56 Q90 50 80 -40 Q40 -70 0 -66 Q-40 -70 -80 -40 Z" fill="#ffb3cf" {O}/>{face}<path d="M-70 -20 Q0 10 70 -20" fill="none" stroke="#ffffff" stroke-width="6"/></g>'

def checksofa(x, y, w=380):
    sq = "".join(f'<rect x="{x - w / 2 + i * 38}" y="{y - 170}" width="38" height="40" fill="{"#9a7ad8" if i % 2 else "#c9b3f0"}"/>' for i in range(int(w // 38)))
    return (f'<rect x="{x - w / 2}" y="{y - 170}" width="{w}" height="120" rx="20" fill="#c9b3f0" {O}/>{sq}<rect x="{x - w / 2}" y="{y - 170}" width="{w}" height="120" rx="20" fill="none" {O}/>'
            f'<rect x="{x - w / 2 - 10}" y="{y - 80}" width="{w + 20}" height="60" rx="18" fill="#9a7ad8" {O}/>')

def panel(x, y, w, h, content, cid, bg="#ffffff"):
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18"/></clipPath>'
            f'<g clip-path="url(#{cid})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>{content}</g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="none" {O}/>')

def yard():
    return f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(520, 80, 36) + part("drift", cloud(160, 90, .5)) + f'<rect y="430" width="600" height="180" fill="#8bd46a" {O}/>'

P = {}
# cover: Arthur with Mom and Dad
P["cover"] = svg("#fff1d6", home() + person("armom", 140, 590, .78, "smile") + person("ardad", 450, 590, .82, "happy") + person("arthur", 300, 590, .58, "happy"))

# p3 Hey, sit down, and I'll tell you a story. My name is Arthur. I'm eight years old, and my life is great.
P["p3"] = svg("#fff1d6", home("#ffe8b8") + person("arthur", 300, 600, .9, "happy", wave=True) + part("twinkle", stars([(110, 150, .7), (490, 170, .7)])))

# p4 Every morning, Mom wakes me up by tickling my feet. It makes me laugh.
P["p4"] = svg("#fff1d6", home("#e9f7e0") + bed_feet(260, 560) + person("armom", 530, 600, .62, "happy"))

# p5 For breakfast, Dad makes pancakes. After school, Dad and I kick the ball until dinner.
P["p5"] = svg("#ffffff", panel(10, 10, 580, 280, f'<rect x="10" y="10" width="580" height="280" fill="#fff1d6"/>' + pancakes(300, 200, .9), "pa")
    + panel(10, 310, 580, 280, f'<rect x="10" y="310" width="580" height="280" fill="#bfe9ff"/><rect x="10" y="500" width="580" height="90" fill="#8bd46a"/>'
            + person("ardad", 150, 640, .55, "happy") + person("arthur", 420, 640, .45, "excited") + ball(300, 540, 26), "pb"))

# p6 For dessert, I always have a huge cookie with milk. I have my own special cup.
P["p6"] = svg("#ffe8d0", home("#ffe8d0") + clip_at(bust("arthur", 380, 280, .9, "happy"), 470, "a6")
    + table(300, 470, 560, 30) + starcup(140, 470, 1.1) + bigcookie(280, 300, 1.2))

# p7 But a few months ago, my parents told me some bad news: I'm going to have a little sister.
P["p7"] = svg("#fff1d6", home() + person("armom", 150, 590, .76, "smile") + person("ardad", 300, 590, .8, "smile") + person("arthur", 460, 590, .56, "sad"))

# p8 My friend Jeff got a baby sister. His parents are always busy changing the baby's stinky diapers! Yuck!
P["p8"] = svg("#ffe6f0", home("#ffe6f0") + changing(260, 470) + baby(260, 290, .8, "#c9b3f0", awake=True) + stink(260, 230)
    + person("jeffdad", 90, 600, .66, "happy") + person("jeffmom", 400, 600, .66, "happy") + person("jeff", 530, 600, .45, "sad"))

# p9 I will have to share my bedroom with the baby. She better not use my special cup. No way.
P["p9"] = svg("#ffe8b8", home("#ffe8b8") + crib(160, 470, .9) + person("arthur", 400, 590, .7, "mad", over=starcup(92, -220, .5)))

# p10 Today, Mom and Dad are coming home with my new sister. I'm going to tell them to take her back.
P["p10"] = svg("#fff1d6", home("#ffe8b8") + photo(380, 80) + table(300, 470, 560, 30) + clip_at(bust("arthur", 260, 330, .95, "sad"), 470, "a10"))

# p11 Well, here they are. Dad is carrying some pink blankets. Is the baby inside there? Is she that small?
P["p11"] = svg("#bfe9ff", yard() + car(130, 460, 1.4, "#2f9be1") + person("armom", 330, 600, .62, "happy") + person("ardad", 470, 600, .66, "happy", over=blanketbundle(40, -330, .8)))

# p12 Grandma hugs Mom and looks inside the pink blankets. I'm going to sit right here.
P["p12"] = svg("#bfe9ff", yard() + person("argran", 160, 600, .64, "excited") + person("armom", 320, 600, .66, "happy", over=blanketbundle(40, -330, .8, True))
    + f'<rect x="420" y="250" width="170" height="350" fill="#e8b062" {O}/><rect x="440" y="280" width="130" height="130" fill="#cfeaff" {O4}/>'
    + clip_at(bust("arthur", 505, 360, .32, "sad"), 410, "w12"))

# p13 Dad puts the baby in my lap. She reaches out and grabs my finger! She won't let go!
P["p13"] = svg("#f3ecff", home("#f3ecff", "#c9b3f0") + checksofa(300, 560, 420) + clip_at(bust("arthur", 300, 300, .8, "excited"), 480, "a13")
    + baby(300, 420, .9, "#ffb3cf", BABYSKIN) + heart(160, 160, .8) + heart(450, 140, .7))

# p14 I think she knows that I'm her big brother. Maybe having a sister won't be so bad. Enough love for both of us.
P["p14"] = svg("#fff6d8", f'<rect width="600" height="600" fill="#fff6d8"/>' + f'<circle cx="300" cy="600" r="300" fill="#ffd98a"/>' + bust("armom", 160, 250, .72, "happy") + bust("ardad", 430, 230, .76, "happy")
    + bust("arthur", 250, 400, .66, "excited") + baby(420, 420, .9, "#ffb3cf", BABYSKIN) + heart(300, 90, .9) + heart(90, 110, .6) + heart(520, 90, .6))

save("arthurs-bad-news-day", P)

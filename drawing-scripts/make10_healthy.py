"""Healthy Me — new pictures for Picture books 10th part 1.
The girl telling the story, her big brother Bill, Mom, Dad and her friends are new roster people (our own
looks).  Wilbur the dog is b4lib's standing dog in make7_seasons.py's colours (dog and DOG, borrowed
unchanged); sink and suds come from make6_timeforbed.py, the TV from make6_fathersday.py, the cereal bowl from
make9b_terell.py, the sandwich from make8_newrule.py (all borrowed unchanged).
New: a tennis racket and ball, a leash, a spinning soccer ball, a computer game screen, a milk carton, a lunch
table, a bowl of noodles with chopsticks, a bed with a night window and clock, a toothbrush and cup, a cosy sofa,
a fish tank with tropical fish.
Moving parts: eyes blink, tails wag, balls spin, suds and steam bob, fish and bubbles bob, the TV twinkles, zzz
drift, hearts bob.  The sun never moves."""
from b10lib import *

_D = borrow10("make7_seasons.py", ["dog", "DOG"])
dog = _D["dog"]
_S = borrow10("make6_timeforbed.py", ["sink", "suds"])
sink, suds = _S["sink"], _S["suds"]
tv = borrow10("make6_fathersday.py", ["tv"])["tv"]
cerealbowl = borrow10("make9b_terell.py", ["cerealbowl"])["cerealbowl"]
sandwich = borrow10("make8_newrule.py", ["sandwich"])["sandwich"]
ROSTER.update({
    "hgirl": (KD.P(style="long", hair="#1d1d2b", bow="#ff3fa0", shirt="#ef3b4c"), SKINS["tan"], dict(shirt="#ef3b4c", pants="#ff9fc0", shoes="#ffffff")),
    "bill": (KD.P(style="short", hair="#1d1d2b", shirt="#2f6fd0"), SKINS["tan"], dict(shirt="#2f6fd0", pants="#3d4b5c", shoes="#2b2b2b")),
    "hmom": (KD.P(style="long", hair="#2b2118", shirt="#ff3fa0", glasses=True), SKINS["tan"], dict(shirt="#ff3fa0", pants="#5a4a6a", shoes="#2b2b2b")),
    "hpal1": (KD.P(style="long", hair="#f2d060", shirt="#7c4dff"), SKINS["light"], dict(shirt="#7c4dff", pants="#3fa9e0", shoes="#2b2b2b")),
    "hpal2": (KD.P(style="braids", hair="#2b2118", bow="#ffd23f", shirt="#ff8a6b"), SKINS["dark"], dict(shirt="#ff8a6b", pants="#7c4dff", shoes="#2b2b2b")),
    "hpal3": (KD.P(style="short", hair="#a0522d", shirt="#7c4dff"), SKINS["light"], dict(shirt="#7c4dff", pants="#ffd23f", shoes="#2b2b2b")),
})

def clip(content, y):
    """only the part of content above y (people sitting behind a table or sofa)"""
    cid = f"hc{y}{len(content)}"
    return f'<clipPath id="{cid}"><rect x="0" y="0" width="600" height="{y}"/></clipPath><g clip-path="url(#{cid})">{content}</g>'

def racket(hx, hy, rot=-30):
    strings = "".join(f'<path d="M{dx} -150 V-50" stroke="#c9c9c9" stroke-width="3"/>' for dx in range(-30, 40, 15)) + "".join(f'<path d="M-40 {dy} H40" stroke="#c9c9c9" stroke-width="3"/>' for dy in range(-140, -50, 15))
    return (f'<g transform="translate({hx} {hy}) rotate({rot})"><rect x="-7" y="-50" width="14" height="70" rx="5" fill="#ef4b3c" {O4}/>'
            f'<ellipse cx="0" cy="-100" rx="46" ry="56" fill="#ffffff" fill-opacity=".3" stroke="{K}" stroke-width="8"/>{strings}<ellipse cx="0" cy="-100" rx="46" ry="56" fill="none" stroke="#a0683a" stroke-width="4"/></g>')

def ball(x, y, r=26, c="#d8ec3a", soccer=False):
    inner = f'<path d="M{x} {y - 10} l10 7 l-4 12 h-12 l-4 -12 Z" fill="{K}"/>' if soccer else f'<path d="M{x - r * .7:.0f} {y - r * .6:.0f} Q{x} {y} {x - r * .7:.0f} {y + r * .6:.0f}" fill="none" stroke="#ffffff" stroke-width="4"/>'
    return part("spin", f'<circle cx="{x}" cy="{y}" r="{r}" fill="{"#ffffff" if soccer else c}" {O}/>{inner}', f"{x}px {y}px")

def park(gy=440):
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(520, 80, 34) + part("drift", cloud(140, 90, .5))
            + f'<rect x="60" y="{gy - 220}" width="40" height="230" fill="#8a5a34" {O}/>' + blob([(80, gy - 250, 80), (30, gy - 200, 60), (140, gy - 200, 60)], "#3f9a3a")
            + f'<rect y="{gy}" width="600" height="{620 - gy}" fill="#8bd46a" {O}/>')

def home(wall="#fff1d6", floor="#d9a066"):
    return room(wall, floor, 470)

def carton(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 V-110 L0 -140 L30 -110 V0 Z" fill="#ffffff" {O}/><path d="M-30 -110 H30" stroke="{K}" stroke-width="4"/>'
            + text(0, -50, "MILK", 16, "#2f6fd0") + '</g>')

def noodles(x, y, s=1):
    lines = "".join(f'<path d="M{-60 + k * 14} -10 q10 -20 20 0 q10 20 20 0" fill="none" stroke="#f2d080" stroke-width="7"/>' for k in range(8))
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("bob", '<path d="M-20 -40 q-10 -20 0 -40 M20 -40 q10 -20 0 -40" fill="none" stroke="#c9c9c9" stroke-width="6" stroke-linecap="round"/>')
            + f'<path d="M-90 -20 Q-84 50 0 50 Q84 50 90 -20 Z" fill="#ef4b3c" {O}/><ellipse cx="0" cy="-20" rx="90" ry="20" fill="#fff1d6" {O4}/>{lines}'
            f'<path d="M30 -10 L120 -110 M46 -4 L130 -100" stroke="#a0683a" stroke-width="8" stroke-linecap="round"/></g>')

def bedroom_night():
    return (f'<rect width="600" height="600" fill="#6a7ab0"/><rect y="470" width="600" height="140" fill="#8a7a6a" {O}/>'
            + f'<rect x="60" y="70" width="160" height="130" rx="8" fill="#1e2650" {O}/>' + moon(170, 110, 22) + stars([(100, 100, .35), (110, 170, .3)], "#fff6b0")
            + f'<circle cx="470" cy="130" r="56" fill="#ffffff" {O}/><path d="M470 130 V94 M470 130 L494 140" stroke="{K}" stroke-width="7" stroke-linecap="round"/>')

def inbed(who, x, y, w=420, quilt="#c96fd8"):
    cid = f"hb{x}"
    return (f'<rect x="{x + w / 2 - 30}" y="{y - 190}" width="36" height="190" rx="10" fill="#c98a4b" {O}/><ellipse cx="{x + w / 2 - 90}" cy="{y - 120}" rx="70" ry="26" fill="#ffffff" {O}/>'
            f'<clipPath id="{cid}"><rect x="0" y="0" width="600" height="{y - 110}"/></clipPath><g clip-path="url(#{cid})">{bust(who, x + w / 2 - 110, y - 160, .38, "sleepy")}</g>'
            f'<path d="M{x - w / 2} {y - 110} Q{x} {y - 150} {x + w / 2 - 40} {y - 110} V{y - 40} H{x - w / 2} Z" fill="{quilt}" {O}/>'
            + "".join(f'<circle cx="{px}" cy="{y - 80 + (px % 3) * 12}" r="6" fill="#ffffff"/>' for px in range(int(x - w / 2 + 30), int(x + w / 2 - 50), 40))
            + f'<rect x="{x - w / 2 - 10}" y="{y - 50}" width="{w + 10}" height="26" fill="#c98a4b" {O}/>')

def bathroom(wall="#fff6c8"):
    return (f'<rect width="600" height="600" fill="{wall}"/><rect y="470" width="600" height="140" fill="#9fd0e0" {O}/>'
            f'<rect x="420" y="100" width="40" height="12" rx="6" fill="#a0683a" {O4}/><rect x="404" y="104" width="72" height="120" rx="8" fill="#2e8b57" {O}/>')

def toothbrush(hx, hy, rot=-60):
    return f'<g transform="translate({hx} {hy}) rotate({rot})"><rect x="-6" y="-90" width="12" height="100" rx="5" fill="#ffd23f" {O4}/><rect x="-10" y="-110" width="20" height="26" rx="4" fill="#ffffff" {O4}/></g>'

def fishtank(x0=40, y0=120, w=380, h=300):
    def fish(fx, fy, s, c, c2):
        return part("bob", f'<g transform="translate({fx} {fy}) scale({s})"><path d="M-50 0 Q0 -40 50 0 Q0 40 -50 0 Z M-50 0 L-80 -26 V26 Z" fill="{c}" {O4}/><path d="M-10 -30 V30 M14 -26 V26" stroke="{c2}" stroke-width="8"/><circle cx="30" cy="-6" r="5" fill="{K}"/></g>')
    return (f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="10" fill="#9fe0f0" {O}/><rect x="{x0}" y="{y0 + h - 40}" width="{w}" height="40" fill="#e8c088" {O4}/>'
            + "".join(f'<path d="M{px} {y0 + h - 40} q-20 -40 0 -80 q20 -40 0 -80" fill="none" stroke="#3fae49" stroke-width="10" stroke-linecap="round"/>' for px in (x0 + 60, x0 + w - 70))
            + fish(x0 + 120, y0 + 100, 1, "#ff8a1f", "#ffffff") + fish(x0 + 260, y0 + 180, .9, "#8bd34a", "#1d1d2b") + fish(x0 + 200, y0 + 60, .6, "#ef3b4c", "#ffd23f")
            + bubbles([(x0 + 300, y0 + 80, 10), (x0 + 310, y0 + 50, 7), (x0 + 90, y0 + 160, 8)]))

P = {}
# cover: she brushes her teeth at the bathroom sink
P["cover"] = svg("#fff6c8", bathroom() + sink(420, 470, .75) + person("hgirl", 230, 620, .62, "happy", over=toothbrush(70, -360)) + suds([(258, 372, 8), (272, 356, 6)]))

# p3 I like being healthy. When I am healthy, I feel good ... more energy. Everyone needs to stay healthy.
P["p3"] = svg("#bfe9ff", park() + person("hgirl", 270, 600, .66, "excited", over=racket(92, -226, -40)) + ball(470, 200, 22))

# p4 I like to be active ... I run, swim, and ride my bike. Walks with my big brother, Bill, and our dog, Wilbur.
P["p4"] = svg("#bfe9ff", park() + person("bill", 160, 600, .72, "happy") + person("hgirl", 310, 600, .56, "excited")
    + f'<path d="M362 470 Q420 500 460 500" fill="none" stroke="#ef4b3c" stroke-width="6"/>' + dog(490, 590, .55))

# p5 I like to play sports. Soccer is my favorite game. I also take hikes in the woods with my family.
P["p5"] = svg("#bfe9ff", park() + person("hpal1", 400, 560, .42, "happy") + person("hpal2", 520, 580, .44, "excited")
    + person("hgirl", 220, 610, .6, "excited") + ball(330, 570, 30, soccer=True))

# p6 I like television and computer games, but not for hours. Everyone needs to get up and move around.
P["p6"] = svg("#fff1d6", home() + tv(450, 420, 220, 160, show=False) + f'<rect x="370" y="450" width="160" height="20" fill="#ff8a3a" {O4}/>' + person("hgirl", 220, 600, .64, "excited", wave=True))

# p7 Eating well gives me energy. If I skip breakfast, I don't think very well. Everyone needs a good breakfast.
P["p7"] = svg("#e9f7c8", home("#e9f7c8") + clip(bust("hgirl", 300, 270, .75, "happy"), 470) + table(300, 470, 560, 30)
    + cerealbowl(300, 450, 1.2) + carton(470, 470, 1) + banana(150, 450, .9, -10))

# p8 I eat a good lunch at school. Peanut butter and jelly is my favorite sandwich. I drink lots of milk and water.
P["p8"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + clip(bust("hpal3", 110, 300, .55, "happy") + bust("hgirl", 300, 280, .62, "excited") + bust("hpal1", 490, 300, .55, "happy"), 470)
    + f'<rect y="460" width="600" height="150" fill="#ffc14a" {O}/>' + sandwich(300, 540, 3) + carton(440, 560, .7) + heart(220, 130, .6) + heart(380, 120, .5))

# p9 My favorite food is noodles. I also like other healthy foods such as apples. Everyone needs to eat healthy foods.
P["p9"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + clip(bust("hgirl", 300, 260, .7, "happy"), 470) + table(300, 470, 560, 30)
    + noodles(260, 440, 1) + apple(470, 420, 40))

# p10 I get plenty of rest ... earlier to bed and earlier up on school days ... 11 to 12 hours of sleep.
P["p10"] = svg("#6a7ab0", bedroom_night() + inbed("hgirl", 300, 580) + zzz(160, 340, .9))

# p11 I keep my body clean ... wash my hands before eating and after going to the restroom. Washing keeps germs away.
P["p11"] = svg("#fff6c8", bathroom() + sink(370, 470, .75) + person("hgirl", 230, 620, .62, "happy") + suds([(150, 470, 14), (310, 470, 12), (180, 440, 10), (290, 450, 9), (400, 300, 12)]))

# p12 I brush my teeth three times a day. Brushing kills germs that cause cavities. Baths and showers too.
P["p12"] = svg("#fff6c8", bathroom() + sink(430, 470, .75) + person("hgirl", 260, 620, .62, "smile", over=toothbrush(70, -360)) + suds([(288, 372, 8), (302, 356, 6)])
    + f'<path d="M500 280 H560 L552 330 H508 Z" fill="#3fbf7f" {O}/>' + "".join(f'<path d="M{tx} 280 L{tx + 4} 230" stroke="{c}" stroke-width="10" stroke-linecap="round"/>' for tx, c in ((518, "#ef4b3c"), (530, "#ffd23f"), (542, "#2f9be1"))))

# p13 I have many kinds of feelings ... Laughing makes me feel better ... I talk about them with Bill, Mom, or Dad.
P["p13"] = svg("#c8e8d0", f'<rect width="600" height="600" fill="#c8e8d0"/><rect y="470" width="600" height="140" fill="#a8c4b0" {O}/>'
    + sofa(300, 560, 520, "#ffd98a", "#e8b84a") + clip(bust("hmom", 200, 270, .75, "happy") + bust("hgirl", 410, 300, .62, "smile"), 450) + heart(300, 120, .8))

# p14 Sometimes I like quiet time. I watch my tropical fish and imagine floating through water.
P["p14"] = svg("#c8e8d0", f'<rect width="600" height="600" fill="#c8e8d0"/><rect y="470" width="600" height="140" fill="#a8c4b0" {O}/>'
    + f'<rect x="40" y="420" width="380" height="60" fill="#e8c088" {O}/>' + fishtank(40, 120, 380, 300) + person("hgirl", 500, 620, .6, "smile"))

save("healthy-me", P)

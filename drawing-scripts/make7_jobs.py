"""Jobs for James — new pictures for Picture books 7th.
James (roster jack, in a green hoodie) wants a big new cage with tubes for Hank, his golden-and-white
hamster.  He counts his money (fourteen dollars, the cage costs thirty), asks around for jobs, rakes leaves
for Grandpa, cleans the garage for Mom and pulls weeds for Mrs. Tom next door (roster teacher in a sun hat and glasses),
adds up what he earned in a notebook and buys the cage.  Falling leaves are borrowed from make6_seasons.py.
Moving parts: eyes blink, the hamster wheel spins, leaves fall, coins twinkle, Hank's nose wiggles."""
from b7lib import *

falling_leaves = borrow7("make6_seasons.py", ["falling_leaves"], fleaf=borrow6("make_fall.py", ["leaf"])["leaf"])["falling_leaves"]

def james(x, y, s=.55, expr="happy", wave=False, over=""):
    return person("jack", x, y, s, expr, wave=wave, over=over, wear=("shirt", "pants", "shoes", "jacket"), colors=dict(jacket="#3fbf7f", shirt="#3fbf7f", pants="#3f6fb5", shoes="#ef4b3c"))

def hamster(x, y, s=1, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><ellipse cx="0" cy="-36" rx="56" ry="40" fill="#f2b05a" {O}/><ellipse cx="10" cy="-26" rx="36" ry="22" fill="#fff4e0"/>'
            f'<circle cx="40" cy="-60" r="30" fill="#f2b05a" {O}/><circle cx="26" cy="-86" r="12" fill="#ffb3c6" {O4}/><circle cx="54" cy="-84" r="10" fill="#ffb3c6" {O4}/>'
            f'<ellipse cx="54" cy="-52" rx="16" ry="12" fill="#fff4e0"/>' + part("blink", f'<circle cx="46" cy="-66" r="5" fill="{K}"/>', "50% 50%")
            + part("bob", f'<circle cx="68" cy="-56" r="5" fill="#ff8fa3"/>', "50% 50%") + f'<path d="M-20 0 v-6 M14 0 v-6" stroke="#ff8fa3" stroke-width="6" stroke-linecap="round"/></g>')

def bigcage(x, y, s=1, with_hank=False):
    """the new cage: a box with two floors, a yellow tube, a purple tube and a wheel"""
    bars = "".join(f'<path d="M{dx} -200 V-10" stroke="#9aa8b8" stroke-width="4"/>' for dx in range(-150, 160, 20))
    g = (f'<g transform="translate({x} {y}) scale({s})"><rect x="-160" y="-10" width="320" height="30" rx="6" fill="#2f9be1" {O}/>' + bars
         + f'<rect x="-160" y="-210" width="320" height="200" fill="none" {O}/><rect x="-160" y="-110" width="160" height="14" fill="#7cc7ff" {O4}/>'
         + f'<path d="M-180 -60 Q-230 -150 -150 -240 H40 Q90 -240 110 -290" fill="none" stroke="{K}" stroke-width="40"/><path d="M-180 -60 Q-230 -150 -150 -240 H40 Q90 -240 110 -290" fill="none" stroke="#ffd23f" stroke-width="28" opacity=".9"/>'
         + f'<path d="M160 -60 Q230 -60 220 -160" fill="none" stroke="{K}" stroke-width="40"/><path d="M160 -60 Q230 -60 220 -160" fill="none" stroke="#b06cff" stroke-width="28" opacity=".9"/>'
         + part("spin", f'<circle cx="80" cy="-70" r="56" fill="#ff8fb1" fill-opacity=".7" {O4}/><path d="M80 -126 V-14 M24 -70 H136 M40 -110 L120 -30 M120 -110 L40 -30" stroke="#fff" stroke-width="4"/>')
         + (hamster(-80, -110, .8) if with_hank else "") + '</g>')
    return g

def oldcage(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-80" y="-6" width="160" height="16" fill="#9aa8b8" {O4}/>' + "".join(f'<path d="M{dx} -110 V-6" stroke="#9aa8b8" stroke-width="4"/>' for dx in range(-70, 80, 14))
            + f'<path d="M-80 -110 Q0 -150 80 -110" fill="none" stroke="{K}" stroke-width="5"/><rect x="-80" y="-110" width="160" height="104" fill="none" {O4}/>' + hamster(0, -6, .55) + '</g>')

def bill(x, y, rot=0, s=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-44" y="-22" width="88" height="44" rx="4" fill="#8bd46a" {O4}/><circle r="12" fill="none" stroke="#3f8f3a" stroke-width="4"/>' + text(0, 6, "$", 18, "#3f8f3a") + '</g>'

def coin(x, y, r=14):
    return part("twinkle", f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd23f" {O4}/><circle cx="{x}" cy="{y}" r="{r * .6:.0f}" fill="none" stroke="#d9a020" stroke-width="3"/>')

def pricetag(x, y, t):
    return f'<g transform="translate({x} {y}) rotate(-8)"><path d="M-50 -24 H40 L60 0 L40 24 H-50 Z" fill="#fff36b" {O4}/><circle cx="40" cy="0" r="5" fill="{K}"/>' + text(-6, 10, t, 26, "#ef3b2c") + '</g>'

def shop():
    return (f'<rect width="600" height="600" fill="#fff4e0"/>' + "".join(f'<rect x="20" y="{y}" width="560" height="14" fill="#c98a4b" {O4}/>' for y in (150, 300))
            + "".join(f'<rect x="{x}" y="{y - 70}" width="60" height="70" rx="6" fill="{c}" {O4}/>' for x, y, c in ((40, 150, "#7cc7ff"), (110, 150, "#ffd23f"), (440, 150, "#ff8fb1"), (510, 150, "#8bd46a"), (40, 300, "#b06cff"), (500, 300, "#ffd23f")))
            + f'<rect y="470" width="600" height="130" fill="#d9c09a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>' + text(300, 60, "PET SHOP", 44, "#ef4b3c"))

def yard_leaves():
    return yard("#dff3ff", 440) + tree(500, 440, .8, "#ff8a1f") + "".join(f'<ellipse cx="{x}" cy="{y}" rx="18" ry="9" fill="{c}" stroke="{K}" stroke-width="3" transform="rotate({x % 50} {x} {y})"/>' for x, y, c in ((120, 520, "#ef4b3c"), (200, 560, "#ff8a1f"), (330, 540, "#ffd23f"), (420, 580, "#ef8a1f"), (260, 500, "#c9583a")))

def rake(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 L60 -260" stroke="{K}" stroke-width="12"/><path d="M0 0 L60 -260" stroke="#c98a4b" stroke-width="6"/>'
            f'<path d="M-40 4 H40" stroke="{K}" stroke-width="8"/>' + "".join(f'<path d="M{dx} 4 v16" stroke="{K}" stroke-width="5"/>' for dx in range(-36, 41, 12)) + '</g>')

def notebook(x, y, s=1):
    rows = [("weeds", "$4 x 1 = $4"), ("garage", "$3 x 2 = $6"), ("leaves", "$2 x 3 = $6")]
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-150" y="-180" width="300" height="360" rx="10" fill="#fff" {O}/>' + "".join(f'<circle cx="-150" cy="{yy}" r="10" fill="#d7dde3" {O4}/>' for yy in range(-150, 180, 50))
    g += text(0, -130, "Money I Earned", 28, "#2f5bd9") + "".join(text(-120, -70 + k * 56, w, 24, K, "start") + text(130, -70 + k * 56, m, 24, K, "end") for k, (w, m) in enumerate(rows))
    g += f'<path d="M-120 104 H130" stroke="{K}" stroke-width="4"/>' + text(130, 146, "$16", 34, "#ef3b2c", "end") + '</g>'
    return g

P = {}
# cover: James holds Hank up beside the shiny new cage
P["cover"] = svg("#e8f6ff", room("#e8f6ff", "#c9a77a", 460, None) + bigcage(420, 520, .85) + james(170, 590, .58, "excited", over=hamster(128, -230, 1.3)))

# p3 at the pet shop James sees a cool new hamster cage with a $30 tag
P["p3"] = svg("#fff4e0", shop() + bigcage(380, 460, .8) + pricetag(470, 210, "$30") + james(140, 590, .58, "excited", wave=True))

# p4 Hank could run in all the tubes and rooms: the cage up close, with Hank pictured inside
P["p4"] = svg("#fff4e0", shop() + bigcage(370, 480, 1.05, True) + james(110, 590, .55, "excited", wave=True))

# p5 at home James counts his money: fourteen dollars; the cage costs thirty
P["p5"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 460, None) + oldcage(120, 330, .9) + f'<rect x="20" y="330" width="200" height="16" fill="#c98a4b" {O4}/>'
    + cut_below(james(330, 640, .62, "lookdown"), 450, "jm5") + table(330, 600, 400, 150, "#e8b468", "#fff1d6")
    + bill(260, 430, -8) + bill(330, 440, 6) + coin(400, 430) + coin(430, 440) + coin(415, 418)
    + f'<rect x="440" y="120" width="120" height="70" rx="8" fill="#fff" {O4}/>' + text(500, 166, "$14", 34, "#3f8f3a") + text(500, 240, "$30?", 34, "#ef3b2c"))

# p6 "I'll need to earn the money": James heads out of the door to ask for jobs
P["p6"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 460, None) + f'<rect x="380" y="140" width="170" height="320" fill="#fff" {O}/><rect x="390" y="150" width="150" height="310" fill="#bfe6ff"/><rect x="390" y="380" width="150" height="80" fill="#9ad66a"/>'
    + f'<path d="M390 150 L330 170 V470 L390 460 Z" fill="#a8692f" {O}/>' + james(250, 590, .58, "happy", wave=True) + thought(150, 110, 170, 100, rake(110, 160, .3) + f'<g transform="translate(180 100)">{bill(0, 0, 0, .8)}</g>', (200, 240)))

# p7 Grandpa: two dollars an hour to rake the leaves
P["p7"] = svg("#dff3ff", yard_leaves() + person("grandpa", 360, 590, .62, "happy", wear=("shirt", "pants", "shoes", "glasses"), colors=dict(shirt="#c9a06a", pants="#7a4a3a"), over=rake(92, -226, 1))
    + james(150, 590, .5, "lookup") + bubble(330, 120, "$2 an hour", 30, "left") + falling_leaves([(60, 90, 20), (560, 300, -30), (60, 300, 50)]))

# p8 Mom in the garage: three dollars an hour to clean it out
boxes = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#d9a35a" {O4}/><path d="M{x} {y + 16} H{x + w}" stroke="#a8692f" stroke-width="4"/>' for x, y, w, h in ((40, 400, 120, 80), (60, 330, 90, 70), (420, 420, 130, 60)))
P["p8"] = svg("#eef0f4", f'<rect width="600" height="600" fill="#eef0f4"/>' + "".join(f'<path d="M0 {y} H600" stroke="#d7dde3" stroke-width="5"/>' for y in range(40, 480, 50)) + f'<rect y="480" width="600" height="120" fill="#9aa3ad"/><path d="M0 480 H600" stroke="{K}" stroke-width="6"/>'
    + boxes + person("mom", 380, 590, .62, "happy", colors=dict(shirt="#ef4b3c", pants="#3f6fb5")) + james(220, 590, .5, "happy", over=f'<path d="M92 -226 L60 -10" stroke="{K}" stroke-width="10"/><path d="M30 -20 h70 l-10 30 h-50 Z" fill="#ffd23f" {O4}/>')
    + bubble(380, 120, "$3 an hour", 30, "right"))

# p9 Mrs. Tom next door: four dollars an hour to pull the weeds
sunhat = f'<path d="M-140 -40 Q0 -80 140 -40 Q0 -10 -140 -40 Z" fill="#f2c46a" {O}/><path d="M-80 -50 Q-80 -130 0 -132 Q80 -130 80 -50 Z" fill="#f2c46a" {O}/><path d="M-80 -56 H80" stroke="#ff5fa2" stroke-width="10"/>'
weeds = "".join(f'<path d="M{x} 560 l-10 -40 M{x} 560 l0 -50 M{x} 560 l12 -36" stroke="#5a8f3a" stroke-width="6" fill="none"/>' for x in (100, 160, 420, 480, 540))
P["p9"] = svg("#e6f7e0", yard("#e6f7e0", 440) + house(330, 440, 250, 180, "#ffd0e0", "#3fbf7f") + f'<rect x="0" y="520" width="600" height="80" fill="#8a5a33"/>' + weeds
    + person("teacher", 260, 590, .6, "happy", hat=sunhat, wear=("shirt", "pants", "shoes", "glasses"), colors=dict(shirt="#b06cff", pants="#3fbf7f")) + james(110, 590, .48, "happy") + flower(560, 520, .5, "#ff5fa2", 80) + bubble(300, 110, "$4 an hour", 30, "left"))

# p10 the notebook: one hour of weeds, two of the garage, three of leaves
P["p10"] = svg("#fff8e8", f'<rect width="600" height="600" fill="#fff8e8"/>' + notebook(380, 300, 1.15) + james(110, 590, .5, "lookup") + coin(140, 120, 20) + coin(90, 160, 16))

# p11 now he has the money: James jumps for joy with bills flying
P["p11"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 460, None) + part("bob", james(300, 560, .62, "excited", wave="both"))
    + part("drift", bill(120, 160, -20) + bill(480, 140, 20) + bill(170, 300, 10) + bill(440, 300, -15)) + coin(80, 400) + coin(520, 420) + text(300, 110, "$30!", 52, "#3f8f3a"))

# p12 Hank in his new home, James proud beside it
P["p12"] = svg("#e8f6ff", room("#e8f6ff", "#c9a77a", 460, None) + bigcage(360, 500, 1.05, True) + james(110, 590, .55, "excited") + heart(470, 120, .6) + heart(540, 180, .4))

save("jobs-for-james", P)

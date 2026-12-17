"""We Make Maple Syrup — new pictures for Picture books 10th part 2 (our own drawings, not the book's).
The family (the girl who tells the story, her brother, Mom, Dad, Grandma and Grandpa) are new roster people with
our own looks. From the shared library: person, bust, cut_below, kitchen_bg, room, table, moon, stars, sun,
cloud, sparkle, lines, heart, pine.
New: bare March maple trees, a sap-lines cut-away trunk, a hand drill, a spout with a hanging bucket, a sap drop,
the forty-buckets-make-one chart, a big sap bucket, a stone fire-pit with two boiling pans and steam, a night
sky full of steam, a calendar, a stack of pancakes with syrup, a syrup jug, warm hats.
Moving parts: eyes blink, drops and sparkles twinkle, steam drifts, flames bob. The sun never moves."""
from b10lib import *

ROSTER.update({
    "mgirl": (KD.P(style="braids", hair="#2b2118", bow="#c0307a", shirt="#9a5ad9"), SKINS["tan"], dict(shirt="#9a5ad9", pants="#2b2b3a", shoes="#9aa3ad")),
    "mboy": (KD.P(style="short", hair="#2b2118", shirt="#ffb627"), SKINS["tan"], dict(shirt="#ffb627", pants="#3d4b5c", shoes="#2b2b2b")),
    "mmom": (KD.P(style="long", hair="#2b2118", shirt="#3fae49"), SKINS["tan"], dict(shirt="#3fae49", pants="#2f4f8a", shoes="#5a3a24")),
    "mdad": (KD.P(style="short", hair="#1f1a17", shirt="#d9304a"), SKINS["brown"], dict(shirt="#d9304a", pants="#2b2b2b", shoes="#5a3a24")),
    "mgran": (KD.P(style="bun", hair="#c9c9c9", shirt="#2e8b57"), SKINS["light"], dict(shirt="#2e8b57", pants="#3a2a20", shoes="#2b2b2b")),
    "mgrandpa": (KD.P(style="short", hair="#d9d9d9", shirt="#4a6ad9", neck="collar"), SKINS["light"], dict(shirt="#4a6ad9", pants="#6b5a4a", shoes="#2b2b2b")),
})
SAP, SYRUP = "#f2e2b0", "#c0702a"


def hat(c="#c0307a", c2="#ffffff"):
    """a warm knit hat for person(hat=...) (head coordinates, head radius 98)"""
    return (f'<path d="M-94 -30 Q-96 -120 0 -126 Q96 -120 94 -30 Z" fill="{c}" {O}/><rect x="-100" y="-46" width="200" height="30" rx="12" fill="{c2}" {O4}/>'
            f'<circle cx="0" cy="-130" r="20" fill="{c2}" {O4}/>')


def maple(x, y, s=1, bare=True):
    """a March maple tree: a thick trunk and bare branches"""
    br = "M0 -240 Q-60 -300 -120 -330 M0 -260 Q50 -320 110 -350 M-30 -290 Q-40 -340 -20 -380 M40 -300 Q70 -340 60 -390"
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="{br}" fill="none" stroke="{K}" stroke-width="20" stroke-linecap="round"/><path d="{br}" fill="none" stroke="#7a6a5a" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M-40 0 L-26 -260 H26 L40 0 Z" fill="#7a6a5a" {O}/>' + "".join(f'<path d="M{dx} {dy} v-40" stroke="#5a4a3a" stroke-width="4"/>' for dx, dy in ((-14, -40), (10, -100), (-6, -170), (16, -210))) + '</g>')


def woods(gy=450, n=4):
    return (f'<rect width="600" height="600" fill="#dfe9f2"/><path d="M0 {gy} Q300 {gy - 30} 600 {gy} V600 H0 Z" fill="#a8b870" {O}/>'
            + "".join(maple(70 + k * 160, gy + 10, .8 - (k % 2) * .1) for k in range(n)) + "".join(f'<ellipse cx="{x}" cy="{gy + 60 + (x % 5) * 10}" rx="30" ry="8" fill="#f4f8ff"/>' for x in (60, 260, 450)))


def spout(x, y, s=1, drip=True, bucket=True):
    """a metal spout in a tree at (x, y) with a bucket hanging below it and a sap drop"""
    d = part("twinkle", f'<path d="M50 6 q-8 14 0 20 q8 -6 0 -20 Z" fill="{SAP}" stroke="#c9a06a" stroke-width="2"/>') if drip else ""
    b = (f'<path d="M10 20 L-10 70 M90 20 L110 70" stroke="{K}" stroke-width="4"/><path d="M-20 60 L0 170 H100 L120 60 Z" fill="#c9ced6" {O}/>'
         f'<ellipse cx="50" cy="60" rx="70" ry="14" fill="{SAP}" {O4}/>') if bucket else ""
    return f'<g transform="translate({x} {y}) scale({s})">{b}<path d="M0 0 H60 L56 8" fill="none" stroke="#9aa3ad" stroke-width="12" stroke-linecap="round"/>{d}</g>'


def drill(x, y, s=1):
    """a hand drill held at its handle (x, y), the bit pointing right"""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M10 0 H130" stroke="#9aa3ad" stroke-width="10"/>'
            f'<path d="M50 0 Q70 -60 100 -60 Q120 -60 120 -30" fill="none" stroke="{K}" stroke-width="8"/><rect x="-20" y="-14" width="34" height="28" rx="8" fill="#ff8a1f" {O4}/></g>')


def bigbucket(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-160 -200 L-120 0 H120 L160 -200 Z" fill="#c9ced6" {O}/>'
            f'<ellipse cx="0" cy="-200" rx="160" ry="34" fill="{SAP}" {O4}/><path d="M-120 -180 V-20" stroke="#fff" stroke-width="12" opacity=".7"/></g>')


def chart():
    """forty buckets of sap boil down to one bucket of syrup"""
    small = lambda x, y, c=SAP: f'<path d="M{x - 18} {y - 30} L{x - 12} {y} H{x + 12} L{x + 18} {y - 30} Z" fill="#c9ced6" {O4}/><ellipse cx="{x}" cy="{y - 30}" rx="18" ry="5" fill="{c}"/>'
    rows = "".join(small(70 + i * 48, 120 + j * 56) for i in range(10) for j in range(4))
    return (f'<rect width="600" height="600" fill="#e8f4d8"/><text x="300" y="60" text-anchor="middle" {FONT} font-size="34" fill="{K}">40 buckets of sap</text>' + rows
            + f'<path d="M300 340 V400" stroke="{K}" stroke-width="10"/><path d="M280 390 L300 420 L320 390 Z" fill="{K}"/>'
            + f'<g transform="translate(300 560) scale(.6)"><path d="M-160 -200 L-120 0 H120 L160 -200 Z" fill="#c9ced6" {O}/><ellipse cx="0" cy="-200" rx="160" ry="34" fill="{SYRUP}" {O4}/></g>'
            + f'<text x="470" y="520" text-anchor="middle" {FONT} font-size="30" fill="{SYRUP}">1 syrup!</text>')


def firepit(x, y, s=1, steam=True):
    flames = part("bob", "".join(f'<path d="M{fx} 0 Q{fx - 20} -40 {fx} -70 Q{fx + 20} -40 {fx} 0 Z" fill="#ff8a1f" {O4}/><path d="M{fx} 0 Q{fx - 8} -20 {fx} -36 Q{fx + 8} -20 {fx} 0 Z" fill="#ffd23f"/>' for fx in (-60, 0, 60)))
    st = part("drift", "".join(f'<path d="M{sx} -200 q-30 -40 0 -80 q30 -40 0 -80" fill="none" stroke="#e8eef4" stroke-width="16" stroke-linecap="round"/>' for sx in (-60, 20, 90))) if steam else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-180" y="-120" width="360" height="120" fill="#a8503a" {O}/>'
            f'<rect x="-120" y="-100" width="240" height="100" fill="#2b2b2b" {O4}/><g transform="translate(0 -6)">{flames}</g>'
            f'<rect x="-190" y="-170" width="180" height="50" rx="6" fill="#9aa3ad" {O}/><rect x="10" y="-170" width="180" height="50" rx="6" fill="#9aa3ad" {O}/>'
            f'<rect x="-180" y="-166" width="160" height="14" fill="{SAP}"/><rect x="20" y="-166" width="160" height="14" fill="#e8b870"/>{st}</g>')


def calendar(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-80" y="-90" width="160" height="180" fill="#fff" {O4}/><rect x="-80" y="-90" width="160" height="40" fill="#3fae49"/>'
            f'<text x="0" y="-62" text-anchor="middle" {FONT} font-size="24" fill="#fff">MARCH</text>'
            + "".join(f'<rect x="{-66 + i * 28}" y="{-36 + j * 28}" width="20" height="20" fill="#e8eef4"/>' for i in range(5) for j in range(4)) + '</g>')


def pancakes(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="90" ry="24" fill="#fff" {O4}/>'
            + "".join(f'<ellipse cx="0" cy="{-14 - k * 16}" rx="62" ry="16" fill="#e8b468" {O4}/>' for k in range(4))
            + f'<path d="M-40 -80 Q0 -96 40 -80 Q30 -60 20 -40 Q0 -70 -20 -50 Z" fill="{SYRUP}" opacity=".9"/>'
            + part("drift", f'<path d="M-20 -110 q-10 -20 0 -40 M20 -110 q-10 -20 0 -40" fill="none" stroke="#e8eef4" stroke-width="6"/>') + '</g>')


def jug(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 V-70 Q-30 -90 0 -90 Q30 -90 30 -70 V0 Z" fill="{SYRUP}" {O4}/><path d="M30 -60 Q56 -50 30 -24" fill="none" stroke="{K}" stroke-width="6"/></g>'


def night():
    return (f'<rect width="600" height="600" fill="#1e2650"/>' + moon(500, 80, 30) + stars([(80, 70, .6), (200, 50, .5), (330, 90, .6), (420, 160, .5), (120, 180, .5)], "#fff6b0")
            + f'<rect y="470" width="600" height="140" fill="#3a4a3a" {O}/>')


P = {}

# cover: brother and sister high-five over a big bucket of sap
P["cover"] = svg("#dfe9f2", woods() + person("mgirl", 180, 600, .5, "excited", hat=hat(), wave=True) + person("mboy", 420, 600, .5, "excited", hat=hat("#ffb627", "#2b2b2b"), wave=True)
    + bigbucket(300, 600, .8))

# p3 This is my family. Every March, we make maple syrup.
P["p3"] = svg("#fff6d8", room("#fff6d8", "#a8b8e0", 470) + calendar(110, 150, .8)
    + person("mgrandpa", 90, 600, .38, "happy") + person("mgran", 190, 600, .37, "happy") + person("mdad", 290, 600, .42, "happy")
    + person("mmom", 390, 600, .4, "happy") + person("mboy", 470, 600, .32, "happy") + person("mgirl", 545, 600, .3, "happy"))

# p4 Real maple syrup comes from maple sap. Sap is the juice in trees. It's sort of like the blood in us.
P["p4"] = svg("#cfeaff", f'<rect width="600" height="600" fill="#cfeaff"/><rect y="470" width="600" height="140" fill="#a8b870" {O}/>' + maple(300, 490, 1.3)
    + "".join(f'<path d="M{sx} 470 Q{sx + 6} 300 {sx * .5 + 150:.0f} 210" fill="none" stroke="{SAP}" stroke-width="8" stroke-linecap="round"/>' for sx in (280, 300, 320))
    + person("mgirl", 120, 600, .42, "happy", wave=True) + sparkle([(300, 260, .8), (330, 360, .6)]))

# p5 March is a good time to get the sap ... boots and hats ... the woods behind my grandparents' home. We look for maple trees.
P["p5"] = svg("#dfe9f2", woods() + person("mgrandpa", 460, 600, .45, "happy", hat=hat("#4a6ad9")) + person("mgirl", 150, 600, .38, "happy", hat=hat())
    + person("mmom", 260, 600, .44, "happy", hat=hat("#3fae49", "#ffd23f")))

# p6 To tap a tree, we drill a hole.
P["p6"] = svg("#dfe9f2", woods(450, 2) + maple(420, 600, 1.2) + person("mdad", 300, 600, .55, "happy", hat=hat("#3a7a3a", "#d9b04a")) + drill(352, 476, .9))

# p7 We push a spout in the hole. Then we hang a bucket under it to get the sap. We tap the big trees. Big trees have the most sap.
P["p7"] = svg("#dfe9f2", woods(450, 2) + maple(360, 620, 1.6) + spout(390, 300, 1.1) + person("mboy", 140, 600, .45, "happy", hat=hat("#ffb627", "#2b2b2b")))

# p8 We wait for the first drip. Ping! One more drip, and we're on to the next tree.
P["p8"] = svg("#dfe9f2", woods(450, 2) + maple(200, 640, 1.8) + spout(230, 300, 1.3) + soundword(430, 160, "Ping!", 50, "#ffd23f")
    + cut_below(bust("mgirl", 450, 380, .7, "excited", hat=hat()), 600, "mpl8"))

# p9 All that day, we let the sap drip ... a lot of sap, but we want more. Forty buckets of sap boil down to make one bucket of syrup!
P["p9"] = svg("#e8f4d8", chart())

# p10 The next day, we look again. Now we have what we want.
P["p10"] = svg("#dfe9f2", woods() + person("mgirl", 150, 600, .5, "excited", hat=hat(), wave=True) + person("mboy", 450, 600, .5, "excited", hat=hat("#ffb627", "#2b2b2b"), wave=True)
    + bigbucket(300, 600, .9))

# p11 We boil the sap outside in two large pans ... boils for hours, giving off a sticky steam. Now and then, we add more sap.
P["p11"] = svg("#dfe9f2", woods(450, 2) + firepit(330, 590, 1) + person("mgrandpa", 110, 600, .5, "happy", hat=hat("#4a6ad9")))

# p12 We let it boil some more. It boils all day under a blue sky. The sky grows dark. The stars come out.
P["p12"] = svg("#1e2650", night() + firepit(300, 590, .9) + part("drift", f'<path d="M200 300 Q260 200 360 220 Q460 240 420 140" fill="none" stroke="#e8eef4" stroke-width="30" stroke-linecap="round" opacity=".8"/>'))

# p13 From outside, Grandma calls, "Time for dinner! Make those pancakes!"
P["p13"] = svg("#1e2650", night() + f'<rect x="0" y="0" width="300" height="600" fill="#fff6d8"/><rect x="0" y="470" width="300" height="140" fill="#a8b8e0" {O}/>'
    + f'<rect x="230" y="100" width="70" height="370" fill="#fff" {O}/>' + person("mgirl", 130, 600, .45, "happy") + person("mgran", 440, 600, .52, "happy", wave=True))

# p14 We do. The syrup cools while the pancakes cook.
P["p14"] = svg("#fff1e0", kitchen_bg("#fff1e0", 430) + person("mmom", 160, 600, .55, "happy") + cut_below(bust("mboy", 420, 330, .55, "happy"), 470, "mpl14")
    + table(380, 600, 380, 130, "#ffd98a") + jug(460, 450, .9) + pancakes(330, 455, .8))

# p15 At last, we get to eat! The syrup takes work, but it's worth it.
P["p15"] = svg("#fff6d8", room("#fff6d8", "#c9a77a", 470)
    + cut_below(bust("mgran", 100, 300, .45, "happy") + bust("mdad", 220, 280, .5, "happy") + bust("mgirl", 340, 310, .42, "excited") + bust("mmom", 450, 290, .48, "happy") + bust("mboy", 550, 310, .42, "excited"), 420, "mpl15")
    + table(300, 600, 600, 180, "#ffd98a") + pancakes(180, 410, .7) + pancakes(420, 410, .7) + jug(300, 400, .8) + heart(300, 120, .6))

save("we-make-maple-syrup", P)

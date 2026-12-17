"""Blackbeard the Pirate — new pictures for Picture books 9th.
Blackbeard was a real person, so he is never drawn: the pictures tell his story with ships, flags, maps,
treasure and an original teal parrot with purple wings who watches from page to page (no pirate is drawn
either).  New here: a sailing ship with square sails and a choice of flag (the skeleton flag, a white
surrender flag, striped trading flags, the navy's blue flag), treasure chests of coins and pearls, an old sea
map, a sandbar, a calendar, cannon-smoke puffs, a stack of storybooks, and (for the "Do You Know?" box about
boys on ships) a ship's boy with a bucket and mop.  Sidebar ("Why did sailors become pirates?", "Do You Know?")
pages get their own pictures.  Moving parts: flags wave, waves bob, the parrot blinks and flaps, coins and
pearls twinkle, smoke drifts, the ship's wheel spins.  The sun never moves."""
import math, random
from b9lib import *
import animals as A

def parrot(x, y, s=1, flip=False, flapping=False):
    return A.bird(x, y, s, "#2fbfa8", "#bff2e6", "#7c4dff", "#ffb627", crest="#ffd23f", hook=True, tail="long", flip=flip, flapping=flapping)

def sea(sky="#bfe9ff", hz=330, sea_c="#3f8fd0", sun_at=(500, 80), clouds=True):
    g = f'<rect width="600" height="600" fill="{sky}"/>' + (sun(*sun_at, 38) if sun_at else "")
    if clouds:
        g += part("drift", cloud(140 if not sun_at or sun_at[0] > 300 else 420, 90, .6) + cloud(320, 150, .4))
    g += f'<rect y="{hz}" width="600" height="{600 - hz}" fill="{sea_c}"/><path d="M0 {hz} H600" stroke="{K}" stroke-width="5"/>'
    return g + waves_(hz)

def waves_(hz):
    r = random.Random(hz)
    return part("bob", "".join(f'<path d="M{x} {y} q20 -14 40 0 t40 0" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
                              for x, y in ((r.randint(0, 540), r.randint(hz + 30, 590)) for _ in range(7))))

def flag(kind, x, y, w=70, h=48):
    """a flag whose pole top is at x, y (it flies to the right)"""
    pole = f'<path d="M{x} {y} V{y + 70}" stroke="{K}" stroke-width="6"/>'
    if kind == "skel":
        cloth = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1e1e24" {O4}/>'
                 f'<circle cx="{x + w * .35:.0f}" cy="{y + h * .3:.0f}" r="{h * .14:.0f}" fill="#fff"/>'
                 f'<path d="M{x + w * .35:.0f} {y + h * .44:.0f} V{y + h * .74:.0f} M{x + w * .2:.0f} {y + h * .55:.0f} H{x + w * .5:.0f} M{x + w * .35:.0f} {y + h * .74:.0f} l-{w * .1:.0f} {h * .18:.0f} M{x + w * .35:.0f} {y + h * .74:.0f} l{w * .1:.0f} {h * .18:.0f}" stroke="#fff" stroke-width="{max(2, w / 24):.0f}" stroke-linecap="round"/>'
                 f'<path d="M{x + w * .72:.0f} {y + h * .62:.0f} l-{w * .1:.0f} -{h * .12:.0f} a{w * .05:.0f} {w * .05:.0f} 0 0 1 {w * .1:.0f} -{h * .08:.0f} a{w * .05:.0f} {w * .05:.0f} 0 0 1 {w * .1:.0f} {h * .08:.0f} Z" fill="#ef3b2c"/>')
    elif kind == "white":
        cloth = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" {O4}/>'
    elif kind == "navy":
        cloth = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#24407a" {O4}/><path d="M{x + w / 2} {y + 8} l6 12 h-12 Z" fill="#ffd23f"/>'
    else:   # striped trading flags in invented colours
        c1, c2 = {"red": ("#ef4b3c", "#ffd23f"), "green": ("#3fbf7f", "#ffffff"), "blue": ("#2f9be1", "#ffffff"), "orange": ("#ff9f1c", "#3d4b5c")}[kind]
        cloth = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c1}" {O4}/><rect x="{x + 2}" y="{y + h / 3:.0f}" width="{w - 4}" height="{h / 3:.0f}" fill="{c2}"/>'
    return pole + part("wag", cloth, "0% 50%")

def ship(x, y, s=1, flag_kind="skel", hull="#8a5626", sail="#fff6e4", flip=False, tilt=0, masts=3, sails=True):
    """a sailing ship side view, waterline at y, bow to the right"""
    f = -1 if flip else 1
    g = []
    mx = (-110, 0, 110)[:masts] if masts == 3 else (-60, 60)
    for k, m in enumerate(mx):
        top = -330 if m == 0 else -280
        g.append(f'<path d="M{m} -60 V{top}" stroke="{K}" stroke-width="12"/>')
        if sails:
            for j, (sy, sh) in enumerate(((top + 40, 70), (top + 120, 90))):
                wdt = 80 if j else 70
                g.append(f'<path d="M{m - wdt} {sy} Q{m} {sy - 14} {m + wdt} {sy} L{m + wdt - 6} {sy + sh} Q{m} {sy + sh + 16} {m - wdt + 6} {sy + sh} Z" fill="{sail}" {O4}/>')
        if k == len(mx) // 2:
            g.append(flag(flag_kind, m, top - 50, 90, 56))
    g.append(f'<path d="M170 -60 L250 -110" stroke="{K}" stroke-width="10"/>')
    g.append(f'<path d="M-210 -80 L-200 -10 Q0 40 200 -10 L240 -90 Z" fill="{hull}" {O}/>'
             f'<path d="M-206 -50 Q0 -10 226 -56" fill="none" stroke="#ffc94a" stroke-width="10"/>'
             + "".join(f'<circle cx="{px}" cy="-34" r="10" fill="#3d2a1a" {O4}/>' for px in (-120, -60, 0, 60, 120))
             + f'<path d="M-210 -80 L-230 -120 H-150 L-140 -80 Z" fill="{hull}" {O4}/>')
    return f'<g transform="translate({x} {y}) rotate({tilt}) scale({s * f} {s})">' + "".join(g) + '</g>'

def bobship(*a, **k):
    return part("bob", ship(*a, **k))

def coins(pts):
    return part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd23f" stroke="{K}" stroke-width="4"/><circle cx="{x}" cy="{y}" r="{r * .55:.0f}" fill="none" stroke="#e0a020" stroke-width="3"/>' for x, y, r in pts))

def chest(x, y, s=1, open_=True):
    """a treasure chest (base at y) heaped with gold coins and pearls"""
    lid = (f'<path d="M-130 -150 Q-120 -250 0 -260 Q120 -250 130 -150 Z" fill="#a0683a" {O}/><path d="M-130 -160 H130" stroke="#ffc94a" stroke-width="10"/>'
           if not open_ else f'<path d="M-130 -150 L-150 -300 Q0 -340 150 -300 L130 -150 Z" fill="#8a5626" {O}/><path d="M-140 -230 Q0 -270 140 -230" fill="none" stroke="#ffc94a" stroke-width="10"/>')
    heap = (f'<path d="M-130 -150 Q-100 -220 -40 -200 Q0 -240 50 -205 Q110 -220 130 -150 Z" fill="#ffd23f" {O4}/>' if open_ else "")
    body = (f'<rect x="-130" y="-150" width="260" height="150" rx="10" fill="#a0683a" {O}/><path d="M-130 -100 H130 M-60 -150 V0 M60 -150 V0" stroke="#ffc94a" stroke-width="10"/>'
            f'<rect x="-18" y="-128" width="36" height="40" rx="6" fill="#ffc94a" {O4}/><circle cx="0" cy="-112" r="6" fill="{K}"/>')
    extra = ""
    if open_:
        extra = coins([(-80, -190, 16), (-30, -214, 16), (30, -208, 16), (84, -186, 16), (0, -176, 14)]) + part("twinkle", "".join(f'<circle cx="{px}" cy="{py}" r="9" fill="#fff6f0" {O4}/>' for px, py in ((-100, -170), (-60, -226), (100, -168))))
        extra += f'<path d="M50 -230 l18 -22 l18 22 l-18 22 Z" fill="#ef3b2c" {O4}/><path d="M-20 -232 l14 -16 l14 16 l-14 16 Z" fill="#3fbf7f" {O4}/>'
    return f'<g transform="translate({x} {y}) scale({s})">{lid}{heap}{extra}{body}</g>'

def seamap(x, y, w=420, h=300, rot=-3):
    """an old sea map: two coasts, little islands, a dotted course and an X"""
    g = (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="10" fill="#f6e2b4" {O}/>'
         f'<path d="M{-w / 2} {-h / 2 + 40} Q{-w / 2 + 90} {-h / 2 + 60} {-w / 2 + 70} 0 Q{-w / 2 + 120} {h / 2 - 50} {-w / 2 + 50} {h / 2} H{-w / 2} Z" fill="#9ccf6a" {O4}/>'
         + "".join(f'<ellipse cx="{ix}" cy="{iy}" rx="{ir}" ry="{ir * .6:.0f}" fill="#9ccf6a" {O4}/>' for ix, iy, ir in ((60, -60, 34), (130, 40, 24), (20, 80, 18)))
         + f'<path d="M-90 -40 Q0 -100 50 -20 Q90 40 130 40" fill="none" stroke="#ef3b2c" stroke-width="6" stroke-dasharray="4 14" stroke-linecap="round"/>'
         + f'<path d="M118 28 l24 24 M142 28 l-24 24" stroke="#ef3b2c" stroke-width="9" stroke-linecap="round"/>'
         + f'<g transform="translate({w / 2 - 50} {-h / 2 + 50})"><circle r="30" fill="#fff6e4" {O4}/>' + part("tilt", '<path d="M0 -24 L6 0 L0 24 L-6 0 Z" fill="#ef3b2c"/>', "50% 50%") + '</g>')
    return f'<g transform="translate({x} {y}) rotate({rot})">{g}</g>'

def smoke(pts):
    return part("drift", "".join(blob([(x - 20 * s, y, 24 * s), (x + 10 * s, y - 14 * s, 30 * s), (x + 34 * s, y + 4 * s, 22 * s)], "#d7dde3", w=4) for x, y, s in pts))

def books_stack(x, y, s=1):
    cols = ("#ef4b3c", "#2f9be1", "#3fbf7f", "#ffb627")
    g = "".join(f'<rect x="{-130 + k * 8}" y="{-50 - k * 50}" width="{260 - k * 16}" height="50" rx="6" fill="{c}" {O}/><path d="M{-110 + k * 8} {-26 - k * 50} H{110 - k * 8}" stroke="#fff" stroke-width="5" opacity=".6"/>' for k, c in enumerate(cols))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

def calendar_pages(x, y, s=1):
    pages = "".join(f'<g transform="rotate({a} 0 0)"><rect x="-90" y="-100" width="180" height="200" rx="10" fill="#fff" {O}/><rect x="-90" y="-100" width="180" height="44" rx="10" fill="{c}" {O4}/>'
                    + "".join(f'<rect x="{-70 + cx * 36}" y="{-40 + cy * 32}" width="24" height="20" rx="3" fill="#dfe6ee"/>' for cx in range(4) for cy in range(4)) + '</g>'
                    for a, c in ((-14, "#3fbf7f"), (-4, "#2f9be1"), (8, "#ef4b3c")))
    return f'<g transform="translate({x} {y}) scale({s})">{pages}</g>'

def deck(top=380):
    planks = "".join(f'<path d="M0 {yy} H600" stroke="#8a5626" stroke-width="4"/>' for yy in range(top + 40, 600, 44))
    return (f'<rect width="600" height="{top}" fill="#bfe9ff"/><rect y="{top - 120}" width="600" height="120" fill="#3f8fd0"/>'
            f'<rect y="{top}" width="600" height="{600 - top}" fill="#c98a4b"/>{planks}'
            f'<rect y="{top - 60}" width="600" height="60" fill="#a0683a" {O}/>' + "".join(f'<rect x="{bx}" y="{top - 56}" width="22" height="52" rx="6" fill="#ffc94a" {O4}/>' for bx in range(30, 600, 70)))

def wheel(x, y, r=70):
    spokes = "".join(f'<path d="M{(r + 22) * math.cos(a):.0f} {(r + 22) * math.sin(a):.0f} L{-(r + 22) * math.cos(a):.0f} {-(r + 22) * math.sin(a):.0f}" stroke="{K}" stroke-width="14" stroke-linecap="round"/><path d="M{(r + 22) * math.cos(a):.0f} {(r + 22) * math.sin(a):.0f} L{-(r + 22) * math.cos(a):.0f} {-(r + 22) * math.sin(a):.0f}" stroke="#a0683a" stroke-width="7" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(4)])
    return f'<g transform="translate({x} {y})">' + part("spin", spokes + f'<circle r="{r}" fill="none" stroke="{K}" stroke-width="18"/><circle r="{r}" fill="none" stroke="#a0683a" stroke-width="10"/><circle r="16" fill="#ffc94a" {O4}/>', "50% 50%") + '</g>'

def mopbucket(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -70 H40 L32 0 H-32 Z" fill="#7cc7ff" {O}/><path d="M-40 -70 Q0 -110 40 -70" fill="none" stroke="{K}" stroke-width="5"/>'
            f'<path d="M60 0 L120 -240" stroke="{K}" stroke-width="12" stroke-linecap="round"/><path d="M60 0 L120 -240" stroke="#c98a4b" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M30 0 Q60 -30 90 0 Q60 20 30 0 Z" fill="#e8e0c8" {O4}/></g>')

def rope(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<ellipse cx="0" cy="{-k * 12}" rx="{60 - k * 6}" ry="{18 - k}" fill="none" stroke="{K}" stroke-width="14"/><ellipse cx="0" cy="{-k * 12}" rx="{60 - k * 6}" ry="{18 - k}" fill="none" stroke="#d9b070" stroke-width="7"/>' for k in range(4)) + '</g>'

def bandana(c="#ef4b3c"):
    """a sailor's head scarf (person head coordinates: centre 0,0, radius 98) with a knot on the side"""
    return (f'<path d="M-100 -20 Q-104 -110 0 -112 Q104 -110 100 -20 Q0 -50 -100 -20 Z" fill="{c}" {O}/>'
            + "".join(f'<circle cx="{dx}" cy="{dy}" r="7" fill="#fff"/>' for dx, dy in ((-50, -70), (0, -86), (50, -70), (-20, -50), (30, -52)))
            + f'<path d="M96 -30 l40 10 l-10 30 Z M96 -30 l36 -20 l6 30 Z" fill="{c}" {O4}/>')

def tinyhats(n_rows=5, n_cols=10, x0=60, y0=300, dx=50, dy=52):
    return "".join(f'<path d="M{x0 + c * dx - 20} {y0 + r * dy} Q{x0 + c * dx} {y0 + r * dy - 30} {x0 + c * dx + 20} {y0 + r * dy} Q{x0 + c * dx} {y0 + r * dy - 8} {x0 + c * dx - 20} {y0 + r * dy} Z" fill="{("#3d2a1a", "#ef4b3c", "#2f9be1", "#3d4b5c")[(r + c) % 4]}" {O4}/>'
                   for r in range(n_rows) for c in range(n_cols))

P = {}
# cover: a pirate ship under full sail with the skeleton flag; the parrot flies alongside
P["cover"] = svg("#bfe9ff", sea(sun_at=(90, 80)) + bobship(320, 470, .95) + parrot(500, 200, .45, flip=True, flapping=True))

# p3 The Real Pirate: pirate stories are fun to read, many about lost treasure (not about real pirates)
P["p3"] = svg("#ffe9c8", room("#ffe9c8", "#c98a4b", 470) + seamap(300, 230, 380, 260) + chest(190, 560, .7) + books_stack(450, 580, .55) + parrot(450, 438, .4, flip=True))

# p4 Blackbeard was a real pirate, over three hundred years ago, when ships from many countries sailed the world
P["p4"] = svg("#bfe9ff", sea("#bfe9ff", 250, sun_at=None) + bobship(140, 380, .4, "red") + bobship(450, 330, .35, "green", flip=True)
    + bobship(330, 520, .5, "blue") + bobship(100, 560, .3, "orange", flip=True) + globe(530, 110, 56))

# p5 Blackbeard got a job on a ship; he might have to fight off pirates (a trading ship in the harbor)
harbor = (f'<rect width="600" height="600" fill="#ffe8c8"/>' + "".join(building(bx, 330, 90, 170 + k * 20, c) for k, (bx, c) in enumerate(((10, "#d9a070"), (110, "#e8c49a"), (210, "#c9a07a"))))
          + f'<rect y="330" width="600" height="270" fill="#3f8fd0"/><path d="M0 330 H600" stroke="{K}" stroke-width="5"/>' + waves_(330)
          + f'<rect x="-10" y="440" width="230" height="40" fill="#a0683a" {O}/>' + "".join(f'<rect x="{px}" y="470" width="20" height="130" fill="#8a5626" {O4}/>' for px in (20, 110, 190)))
P["p5"] = svg("#ffe8c8", harbor + bobship(420, 480, .75, "blue") + rope(120, 440, .7) + parrot(60, 420, .35))

# p6 (Why did sailors become pirates?) both were away for months, both jobs dangerous; sailors paid little, pirates kept what they took
def panel(x, inner):
    """a little picture card resting at the bottom of the page (sailor's pay vs. pirate's share)"""
    return f'<rect x="{x - 110}" y="460" width="220" height="120" rx="18" fill="#fff6e4" {O}/>' + inner
P["p6"] = svg("#d8f2ff", sea("#d8f2ff", 260, sun_at=(520, 70)) + bobship(150, 400, .42, "blue") + bobship(440, 400, .42, "skel")
    + panel(150, coins([(130, 524, 16), (170, 524, 16)])) + panel(440, chest(440, 572, .38)))

# p7 pirates would rob ships and share the treasure; Blackbeard decided to be a pirate (the skeleton flag goes up)
P["p7"] = svg("#ffe2c0", deck(380) + chest(300, 560, .9) + coins([(110, 560, 18), (140, 580, 18), (470, 570, 18), (500, 548, 18)]) + flag("skel", 470, 80, 110, 72) + parrot(230, 262, .42))

# p8 (Do You Know?) boys eight to twelve years old had jobs on ships, helping the officers and learning to sail
P["p8"] = svg("#d8f2ff", deck(400) + wheel(450, 300, 70) + person("sam", 230, 590, .62, "happy", colors=dict(shirt="#ffffff", pants="#3d4b5c"), hat=bandana("#ef4b3c")) + mopbucket(360, 590, .7) + rope(90, 560, .6))

# p9 Everyone Was Afraid of Pirates: people gave up when they saw Blackbeard (a trading ship raises a white flag)
P["p9"] = svg("#c8d8ea", sea("#c8d8ea", 300, "#2f6fb0", sun_at=None) + smoke([(110, 120, 1.2), (480, 90, 1)]) + bobship(160, 470, .5, "white") + bobship(430, 430, .75, "skel", flip=True))

# p10 Blackbeard's pirate flag scared people too: it had a skeleton on it
P["p10"] = svg("#3a4a68", f'<rect width="600" height="600" fill="#3a4a68"/>' + part("drift", cloud(120, 110, .6, "#8a96b0") + cloud(470, 170, .5, "#8a96b0"))
    + f'<path d="M110 600 V80" stroke="{K}" stroke-width="18"/><path d="M110 600 V80" stroke="#a0683a" stroke-width="10"/>' + flag("skel", 110, 100, 400, 270)
    + f'<rect y="520" width="600" height="80" fill="#2f6fb0"/>' + waves_(520))

# p11 (Do You Know?) Blackbeard took ships as well as treasure: over forty ships
fleet = "".join(bobship(bx, by, .16, "skel", flip=bool(k % 2)) for k, (bx, by) in enumerate(((80, 380), (170, 400), (260, 380), (350, 410), (440, 385), (530, 400), (120, 470), (230, 480), (340, 470), (450, 490))))
P["p11"] = svg("#bfe9ff", sea("#bfe9ff", 330, sun_at=(520, 80)) + fleet + bobship(300, 590, .5, "skel") + badge(80, 80, "40+", "#ffd23f", 48))

# p12 A Pirate's Life: Blackbeard had four good ships; one day his best ship got stuck in the sand and couldn't move
P["p12"] = svg("#d8f2ff", sea("#d8f2ff", 300, sun_at=(90, 80)) + bobship(470, 380, .25) + bobship(540, 420, .22, flip=True) + bobship(400, 430, .22)
    + f'<path d="M-10 560 Q200 470 420 540 Q520 570 610 540 V610 H-10 Z" fill="#f2d79a" {O}/>' + ship(220, 560, .7, tilt=-12)
    + part("drift", '<path d="M80 420 l-20 -10 M90 440 l-24 0 M380 420 l20 -10" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'))

# p13 all the pirates' treasure was on Blackbeard's ship; the pirates didn't know what to do
P["p13"] = svg("#e8d2b0", room("#c99a6a", "#8a5626", 470) + "".join(f'<path d="M0 {yy} H600" stroke="#a87a4a" stroke-width="6"/>' for yy in (120, 220, 320, 420))
    + chest(170, 560, .7) + chest(420, 560, .7) + chest(300, 600, .5, open_=False) + parrot(300, 300, .5, flapping=True))

# p14 (Do You Know?) over 350 men in his crew; they robbed a lot of ships to support that many men
P["p14"] = svg("#ffe9c8", f'<rect width="600" height="600" fill="#ffe9c8"/>' + tinyhats() + badge(300, 160, 350, "#ffd23f", 90))

# p15 Blackbeard thought fast: he put the treasure on his other ships and sailed away, leaving many of his men behind
P["p15"] = svg("#bfe9ff", sea("#bfe9ff", 300, sun_at=(520, 80)) + f'<path d="M-10 600 Q150 470 330 520 Q420 540 470 600 Z" fill="#f2d79a" {O}/>' + ship(140, 560, .55, tilt=-12, sails=False)
    + bobship(460, 400, .45) + part("drift", '<path d="M560 400 h40 M560 420 h30" stroke="#fff" stroke-width="7" stroke-linecap="round"/>')
    + "".join(f'<ellipse cx="{fx}" cy="{fy}" rx="10" ry="6" fill="#d9b070"/>' for fx, fy in ((260, 540), (290, 556), (320, 545), (350, 560))))

# p16 his life was quiet for a few months; then he robbed ships again; many ships were sent to stop him
P["p16"] = svg("#d8f2ff", sea("#d8f2ff", 330, sun_at=None) + bobship(300, 420, .24, "navy") + bobship(400, 400, .24, "navy", flip=True) + bobship(500, 430, .24, "navy")
    + f'<path d="M-10 610 V520 Q120 500 250 540 Q280 580 270 610 Z" fill="#f2d79a" {O}/>'
    + f'<path d="M80 560 V250 M150 560 V250" stroke="{K}" stroke-width="18"/><path d="M80 560 V250 M150 560 V250" stroke="#a0683a" stroke-width="10"/>' + calendar_pages(115, 230, .62)
    + bobship(440, 590, .4))

# p17 Blackbeard's Last Fight: many stories were told about his life; he became the most famous pirate of all
P["p17"] = svg("#ffe9c8", room("#ffe9c8", "#c98a4b", 470) + f'<rect x="120" y="60" width="360" height="250" rx="12" fill="#bfe9ff" {O}/>'
    + f'<clipPath id="w17"><rect x="120" y="60" width="360" height="250" rx="12"/></clipPath><g clip-path="url(#w17)"><rect x="120" y="220" width="360" height="90" fill="#3f8fd0"/>{bobship(230, 280, .25, "navy")}{bobship(380, 270, .25, flip=True)}{smoke([(300, 160, .9), (230, 120, .6)])}</g>'
    + f'<path d="M300 60 V310 M120 185 H480" stroke="#a0683a" stroke-width="10"/>' + books_stack(300, 590, .8) + parrot(300, 408, .42, flip=True))

save("blackbeard-the-pirate", P)

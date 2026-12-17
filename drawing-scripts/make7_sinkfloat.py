"""Does It Sink or Float? — new pictures for Picture books 7th.
Nina (roster girl) tests things in a glass tank of water: a rock and a paper wad, a cork and a marble, a golf
ball and a coin, a watermelon and an apple.  Question pages show the two things side by side with a big
question mark; answer pages show the tank, with floaters at the top and sinkers on the bottom.  The last two
pages are a guessing chart (light bulb, key, spoon, egg, pencil, scissors) and the answers in six little tanks.
Moving parts: eyes blink, floating things bob, bubbles rise (drift), question marks bob."""
from b7lib import *

def tank(x, y, w=380, h=300, water=.62, inside=""):
    """a glass tank, bottom-centre x,y; inside is drawn in the water (picture coordinates)"""
    top = y - h; wl = y - h * water
    return (f'<rect x="{x - w / 2 - 10}" y="{y - 6}" width="{w + 20}" height="22" rx="6" fill="#3d4b5c" {O}/>'
            f'<rect x="{x - w / 2}" y="{top}" width="{w}" height="{h}" fill="#eef8ff" stroke="{K}" stroke-width="6"/>'
            f'<rect x="{x - w / 2 + 3}" y="{wl:.0f}" width="{w - 6}" height="{y - wl - 3:.0f}" fill="#9fd9f5" opacity=".85"/>'
            f'<path d="M{x - w / 2 + 3} {wl:.0f} H{x + w / 2 - 3}" stroke="#5ab8e6" stroke-width="5"/>'
            + inside + part("drift", "".join(f'<circle cx="{x + dx}" cy="{y - 30 - dy}" r="{r}" fill="none" stroke="#fff" stroke-width="3"/>' for dx, dy, r in ((-w * .3, 20, 7), (-w * .26, 60, 5), (w * .3, 40, 6))))
            + f'<path d="M{x - w / 2 + 16} {top + 16} V{y - 20}" stroke="#fff" stroke-width="8" opacity=".7"/>'
            f'<rect x="{x - w / 2 - 12}" y="{top - 14}" width="{w + 24}" height="18" rx="6" fill="#3d4b5c" {O4}/>')

def waterline(y=520, h=300, water=.62):
    return y - h * water

def floating(content):
    return part("bob", content)

# ---- the things (each centred x,y; about 100 wide at s=1) ----
def rock_(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-56 20 Q-64 -20 -30 -40 Q10 -56 44 -34 Q66 -10 56 20 Q20 40 -20 36 Q-50 34 -56 20 Z" fill="#a49a8e" {O}/>' + "".join(f'<circle cx="{dx}" cy="{dy}" r="4" fill="#7a7068"/>' for dx, dy in ((-20, -10), (10, 0), (30, -20), (-10, 20))) + '</g>'

def paperwad(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-44 0 L-30 -36 L0 -46 L34 -34 L48 -4 L36 32 L4 44 L-34 34 Z" fill="#fff" {O}/>'
            f'<path d="M-30 -36 L-4 -6 L34 -34 M-4 -6 L4 44 M-4 -6 L-44 0 M-4 -6 L48 -4" fill="none" stroke="#b9c3cf" stroke-width="3"/></g>')

def cork(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-46 -30 H46 L38 30 H-38 Z" fill="#d9a35a" {O}/><ellipse cx="0" cy="-30" rx="46" ry="14" fill="#e8bd7a" {O4}/>'
            + "".join(f'<circle cx="{dx}" cy="{dy}" r="3" fill="#a8692f"/>' for dx, dy in ((-20, -4), (10, 10), (24, -10), (-6, 20), (-30, 14))) + '</g>')

def marble(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><circle r="26" fill="#7fe0c0" {O4}/><path d="M-18 -6 Q0 -20 16 6 Q0 4 -18 -6 Z" fill="#2f9be1"/><circle cx="-8" cy="-10" r="6" fill="#fff" opacity=".8"/></g>'

def golfball(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><circle r="30" fill="#fff" {O4}/>' + "".join(f'<circle cx="{dx}" cy="{dy}" r="3" fill="#d7dde3"/>' for dx in (-14, 0, 14) for dy in (-14, 0, 14)) + '</g>'

def coin_(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse rx="34" ry="12" fill="#d9a020" {O4}/><ellipse cx="0" cy="-4" rx="34" ry="12" fill="#ffd23f" {O4}/></g>'

def melon(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse rx="90" ry="70" fill="#3f9f3a" {O}/>'
            + "".join(f'<path d="M{dx} -66 Q{dx + 20} 0 {dx} 66" fill="none" stroke="#1f6f2a" stroke-width="10"/>' for dx in (-50, -14, 22, 56)) + '</g>')

def apple_(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 -30 Q-46 -54 -50 0 Q-46 50 0 44 Q46 50 50 0 Q46 -54 0 -30 Z" fill="#e53935" {O}/>'
            f'<path d="M0 -30 Q4 -50 12 -58" stroke="#5a3a24" stroke-width="6" fill="none"/><path d="M8 -46 Q34 -64 40 -44 Q22 -36 8 -46 Z" fill="#5bbf4a" {O4}/><circle cx="-20" cy="-10" r="8" fill="#fff" opacity=".5"/></g>')

def bulb(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><circle cx="0" cy="-16" r="34" fill="#fff6c8" {O4}/><rect x="-16" y="14" width="32" height="30" fill="#c9d1d9" {O4}/>'
            f'<path d="M-16 24 H16 M-16 34 H16" stroke="{K}" stroke-width="3"/><path d="M-8 -14 l8 14 l8 -14" fill="none" stroke="#ff8a1f" stroke-width="3"/></g>')

def key(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><circle cx="-34" cy="0" r="20" fill="#ffd23f" {O4}/><circle cx="-34" cy="0" r="7" fill="#eef8ff" {O4}/><path d="M-14 -6 H40 V6 H30 V16 H20 V6 H-14 Z" fill="#ffd23f" {O4}/></g>'

def spoon_(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><ellipse cx="-30" cy="0" rx="22" ry="14" fill="#c9d1d9" {O4}/><rect x="-10" y="-5" width="60" height="10" rx="5" fill="#c9d1d9" {O4}/></g>'

def egg(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 -36 Q30 -34 30 6 Q28 34 0 34 Q-28 34 -30 6 Q-30 -34 0 -36 Z" fill="#fff8ee" {O4}/></g>'

def pencil_(x, y, s=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-44" y="-9" width="70" height="18" fill="#ffd23f" {O4}/><path d="M26 -9 L50 0 L26 9 Z" fill="#f2d3a6" {O4}/><rect x="-56" y="-9" width="14" height="18" fill="#ff8fa3" {O4}/></g>'

def scissors(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 L50 -14 L52 -6 Z M0 0 L50 14 L52 6 Z" fill="#c9d1d9" {O4}/>'
            f'<ellipse cx="-22" cy="-14" rx="16" ry="11" fill="none" stroke="{K}" stroke-width="12"/><ellipse cx="-22" cy="-14" rx="16" ry="11" fill="none" stroke="#7c4dff" stroke-width="7"/>'
            f'<ellipse cx="-22" cy="14" rx="16" ry="11" fill="none" stroke="{K}" stroke-width="12"/><ellipse cx="-22" cy="14" rx="16" ry="11" fill="none" stroke="#7c4dff" stroke-width="7"/></g>')

def lab(bg="#fff4e0"):
    return (f'<rect width="600" height="600" fill="{bg}"/>' + "".join(f'<rect x="{x}" y="{y}" width="56" height="56" fill="none" stroke="#f2dcb8" stroke-width="3"/>' for x in range(0, 600, 60) for y in range(0, 480, 60))
            + f'<rect y="500" width="600" height="100" fill="#c98a4b"/><path d="M0 500 H600" stroke="{K}" stroke-width="6"/>')

def question(a, b, nina_expr="lookup"):
    """a question page: Nina holds up one thing in each hand; a big question mark between them"""
    return (lab() + tank(470, 500, 200, 170) + person("nina", 230, 600, .7, expr=nina_expr, over=f'<g transform="translate(-92 -226)">{a}</g><g transform="translate(92 -226)">{b}</g>', wave=False)
            + part("bob", text(230, 110, "?", 110, "#7c4dff")) + text(470, 290, "sink or float?", 30, K))

def answer(floaters, sinkers):
    """an answer page: the big tank with things at the top (float) and on the bottom (sink)"""
    wl = waterline(560, 400, .64)
    inside = "".join(floating(f(x, wl, s)) for f, x, s in floaters) + "".join(f(x, 520, s) for f, x, s in sinkers)
    return lab("#e8f6ff") + tank(300, 560, 480, 400, .64, inside)

def mini(x, y, thing, floats):
    """a little answer tank for the last page; thing(x, y, s, rot)"""
    wl = y - 120 * .62
    t = thing(x, wl if floats else y - 18, .6, 0)
    return tank(x, y, 150, 120, .62, part("bob", t) if floats else t)

def chart_row(y, left, right):
    box = lambda bx, by: (f'<rect x="{bx}" y="{by}" width="54" height="40" rx="6" fill="#fff" {O4}/><rect x="{bx}" y="{by + 54}" width="54" height="40" rx="6" fill="#fff" {O4}/>'
                          + text(bx + 27, by - 6, "sink", 18) + text(bx + 27, by + 110, "float", 18))
    return (f'<rect x="40" y="{y}" width="140" height="130" rx="12" fill="#fff" {O4}/>' + left(110, y + 65, 1.1, -20) + box(200, y + 18)
            + f'<rect x="420" y="{y}" width="140" height="130" rx="12" fill="#fff" {O4}/>' + right(490, y + 65, 1.1, -20) + box(330, y + 18))

P = {}
# cover: Nina holds up a rock and a paper wad beside the tank
P["cover"] = svg("#fff4e0", lab() + tank(430, 510, 280, 240) + person("nina", 170, 600, .62, expr="excited", wave=False,
    over=f'<g transform="translate(-92 -226)">{rock_(0, -30, 1.2)}</g><g transform="translate(92 -226)">{paperwad(0, -30, 1.2)}</g>') + part("bob", text(430, 150, "?", 90, "#7c4dff")))

# p3 will the rock sink or float?  will the paper wad?
P["p3"] = svg("#fff4e0", question(rock_(0, -30, 1.2), paperwad(0, -30, 1.2)))
# p4 the paper wad floats; the rock sinks
P["p4"] = svg("#e8f6ff", answer([(paperwad, 360, 1.2)], [(rock_, 220, 1.3)]))
# p5 the cork and the marble
P["p5"] = svg("#fff4e0", question(cork(0, -30, 1.1), marble(0, -30, 1.4)))
# p6 the cork floats; the marble sinks
P["p6"] = svg("#e8f6ff", answer([(cork, 220, 1.1)], [(marble, 380, 1.4)]))
# p7 the golf ball and the coin
P["p7"] = svg("#fff4e0", question(golfball(0, -30, 1.3), coin_(0, -30, 1.3)))
# p8 the golf ball sinks and so does the coin
P["p8"] = svg("#e8f6ff", answer([], [(golfball, 230, 1.4), (coin_, 380, 1.4)]))
# p9 the watermelon and the apple (Nina hugs the big melon and holds up the apple)
P["p9"] = svg("#fff4e0", lab() + tank(480, 500, 180, 160) + text(480, 300, "sink or float?", 28, K)
    + person("nina", 230, 600, .7, expr="lookup", wave=True, over=f'<g transform="translate(128 -478)">{apple_(0, -10, 1.1)}</g>') + melon(230, 470, .9) + part("bob", text(400, 160, "?", 100, "#7c4dff")))
# p10 the apple floats; the big watermelon floats too
P["p10"] = svg("#e8f6ff", lab("#e8f6ff") + tank(300, 560, 480, 400, .64, floating(apple_(170, waterline(560, 400, .64) + 6, 1.2)) + floating(melon(370, waterline(560, 400, .64) + 20, 1.1))))
# p11 which of these might sink?  which might float?  a guessing chart with empty boxes
P["p11"] = svg("#fff8e8", f'<rect width="600" height="600" fill="#fff8e8"/>' + chart_row(20, bulb, key) + chart_row(215, spoon_, egg) + chart_row(410, pencil_, scissors))
# p12 the answers in six little tanks: bulb floats, key sinks, spoon sinks, egg sinks, pencil floats, scissors sink
P["p12"] = svg("#e8f6ff", f'<rect width="600" height="600" fill="#e8f6ff"/>'
    + mini(150, 180, bulb, True) + mini(450, 180, key, False) + mini(150, 375, spoon_, False) + mini(450, 375, egg, False)
    + mini(150, 570, pencil_, True) + mini(450, 570, scissors, False))

save("does-it-sink-or-float", P)

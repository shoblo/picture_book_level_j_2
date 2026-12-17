"""Carlos Joins the Team — new pictures for Picture books 8th.
Carlos and his little sister Selena are the same roster kids as on the 6th site (Sam and Mia); the coach is
roster Uncle in a green cap with a whistle and clipboard; Mama is roster Mom; Becky is roster Nina with a purple
bow.  The team wears green shirts.  Moving parts: eyes blink, the ball bobs, hearts and
the card bob, confetti twinkles."""
from b8lib import *

CARLOS, SELENA, COACH, MAMA, BECKY = "sam", "mia", "uncle", "mom", "nina"
TEAM = dict(shirt="#3fae49", pants="#f4f4f4", shoes="#2b2b2b")
HR, HL = (92, -226), (-92, -226)

def cap(c="#3fae49"):
    return f'<path d="M-96 -40 Q-100 -128 0 -132 Q100 -128 96 -40 Z" fill="{c}" {O}/><path d="M40 -50 Q130 -56 160 -30 Q100 -20 40 -34 Z" fill="{c}" {O}/><circle cx="0" cy="-132" r="10" fill="#fff" {O4}/>'

def bow(c="#7c4dff"):
    return f'<g transform="translate(60 -90)"><path d="M0 0 L-34 -22 V22 Z M0 0 L34 -22 V22 Z" fill="{c}" {O4}/><circle r="10" fill="{c}" {O4}/></g>'

def glove(hx, hy, s=1, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({hx} {hy}) scale({s * f} {s})"><path d="M-30 30 Q-50 -20 -30 -60 Q-20 -80 -6 -60 Q0 -90 16 -80 Q30 -90 38 -66 Q56 -70 54 -40 Q70 -30 50 10 Q40 40 -30 30 Z" fill="#b8742a" {O}/>'
            f'<path d="M-10 -40 Q10 -10 40 -20" fill="none" stroke="#7a4a1a" stroke-width="5"/><path d="M-30 30 Q10 40 50 10" fill="none" stroke="#7a4a1a" stroke-width="6"/></g>')

def ball(x, y, r=20):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" {O4}/><path d="M{x - r * .6:.0f} {y - r * .8:.0f} q{r * .4:.0f} {r * .8:.0f} 0 {r * 1.6:.0f} M{x + r * .6:.0f} {y - r * .8:.0f} q{-r * .4:.0f} {r * .8:.0f} 0 {r * 1.6:.0f}" fill="none" stroke="#ef3b2c" stroke-width="3"/>')

def whistle():
    return f'<path d="M-30 -380 Q0 -330 30 -380" fill="none" stroke="#ef3b2c" stroke-width="5"/><rect x="-14" y="-344" width="28" height="18" rx="6" fill="#b8c0ca" {O4}/>'

def clipboard(hx, hy):
    return f'<rect x="{hx - 30}" y="{hy - 90}" width="80" height="110" rx="6" fill="#a0683a" {O4}/><rect x="{hx - 20}" y="{hy - 76}" width="60" height="84" fill="#fff"/><rect x="{hx - 6}" y="{hy - 98}" width="32" height="16" rx="4" fill="#b8c0ca" {O4}/>'

def bat(hx, hy):
    return f'<path d="M{hx} {hy} L{hx + 120} {hy - 170}" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M{hx} {hy} L{hx + 120} {hy - 170}" stroke="#e0b070" stroke-width="20" stroke-linecap="round"/>'

def carlos(x, y, s=.5, expr="happy", over="", wave=False, team=False, hat=""):
    return person(CARLOS, x, y, s, expr=expr, over=over, wave=wave, hat=hat or (cap() if team else ""), colors=TEAM if team else dict(shirt="#ef4b3c"))

def selena(x, y, s=.38, expr="happy", over="", wave=False):
    return person(SELENA, x, y, s, expr=expr, over=over, wave=wave, colors=dict(shirt="#ffd23f", pants="#2f9be1"))

def coach(x, y, s=.6, expr="happy", over="", wave=False):
    return person(COACH, x, y, s, expr=expr, over=whistle() + over, wave=wave, hat=cap(), colors=dict(shirt="#3fae49", pants="#3d4b5c"))

def becky(x, y, s=.5, expr="happy", over=""):
    return person(BECKY, x, y, s, expr=expr, over=over, hat=bow(), colors=dict(shirt="#ff5fa2", pants="#7c4dff"))

def park(sky="#cfeeff"):
    fence_ = "".join(f'<path d="M{x} 150 L{x + 60} 390 M{x + 60} 150 L{x} 390" stroke="#9aa3ad" stroke-width="3"/>' for x in range(0, 600, 40))
    return (f'<rect width="600" height="600" fill="{sky}"/>' + cloud(110, 70, .7) + f'<g opacity=".7">{fence_}</g><path d="M0 150 H600" stroke="#7a838d" stroke-width="8"/>'
            + f'<path d="M-10 390 Q300 370 610 390 V610 H-10 Z" fill="#8bd46a" {O}/>')

def picnic(x, y, w=260):
    return (f'<rect x="{x - w / 2}" y="{y - 120}" width="{w}" height="26" fill="#3fae49" {O}/><rect x="{x - w / 2 + 20}" y="{y - 94}" width="18" height="94" fill="#2f8f3a" {O4}/>'
            f'<rect x="{x + w / 2 - 38}" y="{y - 94}" width="18" height="94" fill="#2f8f3a" {O4}/><rect x="{x - w / 2 - 20}" y="{y - 60}" width="{w + 40}" height="18" fill="#3fae49" {O4}/>')

def bench(x, y, w=500):
    return f'<rect x="{x - w / 2}" y="{y - 110}" width="{w}" height="24" fill="#a0683a" {O}/>' + "".join(f'<rect x="{bx}" y="{y - 86}" width="18" height="86" fill="#8a5626" {O4}/>' for bx in (x - w / 2 + 20, x + w / 2 - 38, x - 9))

def lockers():
    return (f'<rect width="600" height="600" fill="#e8ecf2"/>' + "".join(f'<rect x="{lx}" y="60" width="96" height="400" fill="#7cc7ff" {O}/><path d="M{lx + 20} 100 h50 M{lx + 20} 116 h50 M{lx + 20} 132 h50" stroke="#4a8ec8" stroke-width="5"/><rect x="{lx + 70}" y="250" width="12" height="40" rx="4" fill="#4a8ec8"/>' for lx in range(0, 600, 100))
            + f'<rect y="460" width="600" height="140" fill="#c9b89a"/><path d="M0 460 H600" stroke="{K}" stroke-width="6"/>')

def partycard(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-50" y="-70" width="100" height="130" rx="8" fill="#fff" {O4}/>'
            f'<text x="0" y="-34" text-anchor="middle" {FONT} font-size="22" fill="#ef3b2c">PARTY</text><rect x="-20" y="-10" width="40" height="34" fill="#ff8fb1" {O4}/><path d="M0 -10 V-26" stroke="{K}" stroke-width="4"/><circle cx="0" cy="-30" r="5" fill="#ffb627"/></g>')

def calendar(x, y):
    cells = "".join(f'<rect x="{x + i * 50}" y="{y + 50 + j * 44}" width="50" height="44" fill="#fff" stroke="{K}" stroke-width="3"/>' for i in range(4) for j in range(2))
    return (f'<rect x="{x}" y="{y}" width="200" height="50" fill="#ef4b3c" {O4}/>' + text(x + 100, y + 36, "SAT", 30, "#fff") + cells
            + f'<circle cx="{x + 125}" cy="{y + 72}" r="20" fill="none" stroke="#3fae49" stroke-width="6"/>' + ball(x + 125, y + 72, 12)
            + f'<rect x="{x + 110}" y="{y + 100}" width="30" height="30" fill="#ff8fb1" {O4}/>')

def stands():
    rows = ""
    who = ("mom", "dad", "teacher", "grandpa", "aunt", "uncle", "ben", "nina", "zoe", "kai")
    for j, yy in enumerate((150, 250)):
        rows += f'<rect x="-10" y="{yy + 40}" width="620" height="30" fill="#9aa3ad" {O4}/>'
        for i in range(5):
            rows += bust(who[(i + j * 5) % len(who)], 60 + i * 120 + j * 50, yy, .38, expr="happy")
    return rows

P = {}
# cover: Carlos in his team shirt and cap with his glove and a ball
P["cover"] = svg("#cfeeff", park() + carlos(300, 590, .7, team=True, over=glove(*HL, 1.1)) + part("bob", ball(400, 260, 26)))

# p3 Carlos likes to play baseball; he plays catch with his little sister Selena
P["p3"] = svg("#d8f2ff", park("#d8f2ff") + tree(520, 400, .8) + carlos(130, 590, .58, over=glove(*HL, 1)) + selena(450, 590, .44, over=glove(*HR, 1.1, True))
    + part("bob", ball(300, 300, 22)) + '<path d="M210 330 q40 -40 70 -36" fill="none" stroke="#7aa0c0" stroke-width="5" stroke-dasharray="10 10"/>')

# p4 the coach asks Carlos to join his team: "I'm so new in this school. I don't know the kids here"
P["p4"] = svg("#cfeeff", park() + person(MAMA, 470, 590, .58) + picnic(400, 590, 300) + carlos(330, 590, .48, expr="shy") + coach(120, 590, .62, over=clipboard(*HL)))

# p5 "Playing sports can help you make new friends." "Then I will join the team!"
P["p5"] = svg("#d8f2ff", park("#d8f2ff") + coach(150, 590, .64, expr="happy", over=glove(*HR, 1)) + carlos(350, 590, .5, expr="happy", wave=True)
    + person(MAMA, 480, 590, .58) + selena(300, 590, .34))

# p6 Carlos wears his glove to bed the night before his first game — still on his hand in the morning
bedroom_ = (f'<rect width="600" height="600" fill="#fff4d6"/><rect x="400" y="60" width="150" height="130" rx="10" fill="#cfeaff" {O}/>' + sun(475, 125, 30)
            + f'<rect y="470" width="600" height="130" fill="#c9a77a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>')
clock = f'<rect x="470" y="330" width="90" height="140" fill="#a0683a" {O}/><circle cx="515" cy="300" r="34" fill="#fff" {O}/><path d="M515 300 V278 M515 300 L532 306" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'
P["p6"] = svg("#fff4d6", bedroom_ + clock + f'<rect x="40" y="380" width="40" height="200" rx="12" fill="#a0683a" {O}/>' + bust(CARLOS, 150, 380, .6, expr="sleepy")
    + f'<path d="M60 430 Q260 380 430 430 V540 H60 Z" fill="#2f9be1" {O}/>' + glove(255, 445, .75) + f'<rect x="40" y="520" width="410" height="40" fill="#c98a4b" {O}/>')

# p7 at school, Becky gives Carlos a card that asks him to come to her birthday party
P["p7"] = svg("#e8ecf2", lockers() + carlos(180, 590, .6, over=partycard(HR[0] + 30, HR[1] - 40, 1.2)) + becky(420, 590, .58))

# p8 "Oh, no! We have a big game that day.  Maybe I can come to your party instead"
P["p8"] = svg("#e8ecf2", lockers() + f'<rect x="60" y="90" width="220" height="200" fill="#fff" {O}/>' + calendar(70, 100) + carlos(200, 590, .58, expr="sad", over=partycard(*HR, 1))
    + becky(440, 590, .56, expr="happy"))

# p9 Carlos asks the coach if he can miss the big game: "your team will be missing a player"
P["p9"] = svg("#cfeeff", park() + "".join(person(w, x, 560, .4, colors=TEAM, hat=cap()) for x, w in ((70, "kai"), (190, "zoe"), (310, "jack"))) + bench(300, 590, 560)
    + coach(430, 590, .6, over=clipboard(*HL)) + carlos(545, 590, .48, expr="sorry", team=True))

# p10 "I should not miss the game. The team will need me."
P["p10"] = svg("#d8f2ff", park("#d8f2ff") + person("kai", 100, 565, .42, colors=TEAM, hat=cap()) + carlos(260, 565, .46, team=True, expr="happy")
    + person("zoe", 420, 565, .42, colors=TEAM, hat=cap()) + bench(300, 590, 560) + coach(540, 590, .5) + heart(260, 140, .7))

# p11 on the day of the big game, all the families come to watch; Carlos is up to bat
P["p11"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + stands() + f'<rect x="-10" y="300" width="620" height="20" fill="#7a838d" {O4}/>'
    + f'<path d="M-10 320 H610 V610 H-10 Z" fill="#8bd46a" {O}/><path d="M220 600 L300 520 L380 600" fill="#d9b47a" {O4}/>' + carlos(280, 590, .5, team=True, over=bat(*HR)))

# p12 Carlos helps the team win; Becky brings cake for the team: everybody wins!
P["p12"] = svg("#fff4d6", park("#fff4d6") + confetti(28, 5, 30, 260) + person("kai", 80, 590, .46, colors=TEAM, hat=cap(), wave=True)
    + carlos(220, 590, .52, team=True, expr="happy", wave=True) + becky(380, 590, .5, over=f'<g transform="translate(-60 -226)">{cake(0, 0, .45, candles=0)}</g>')
    + person("zoe", 520, 590, .46, colors=TEAM, hat=cap(), wave=True))

save("carlos-joins-the-team", P)

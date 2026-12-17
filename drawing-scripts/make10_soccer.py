"""Monster Soccer — new pictures for Picture books 10th part 2 (our own drawings, not the book's).
Bonk (pink), Uzzle (teal), Lurk (green) and Snag (orange) are the monster friends of the earlier sites
(b10lib.mon), in blue team shirts. The other team are new hornless monsters (b6lib biped "monster" in our own
colours) in yellow-and-black shirts.
From the shared library: park-like field (yard), lines, stars, heart, sun, cloud.
New: team shirts with shorts, a soccer ball, a goal with a net, a team bench, a goalie glove, a house fence.
Moving parts: eyes blink, tails wag, motion lines twinkle, the ball bobs, clouds drift. The sun never moves."""
from b10lib import *

BLUE, YELLOW = "#2f9be1", "#ffd23f"
OTHERS = [("#ff9f6b", "#ffe0cc", "#c8643a"), ("#9b7fe0", "#e3dafa", "#6a4fb8"), ("#6bd46b", "#d9f5d0", "#3f9a3f"), ("#e86aa8", "#fbd6e8", "#b03f78")]


def shirt(c=BLUE, stripe=None):
    """a team shirt and shorts for mon(over=...) / biped(over=...) (body coordinates)"""
    st = "".join(f'<rect x="-74" y="{yy}" width="148" height="16" fill="{stripe}"/>' for yy in (-180, -140)) if stripe else ""
    return (f'<rect x="-74" y="-226" width="148" height="140" rx="30" fill="{c}" {O}/>' + st
            + f'<path d="M-30 -228 L0 -200 L30 -228" fill="#fff" {O4}/>'
            + f'<path d="M-78 -96 H78 L84 -40 H10 L0 -60 L-10 -40 H-84 Z" fill="{"#1f4f9f" if c == BLUE else K}" {O4}/>')


def player(who, x, y, s=.5, hands=DOWN, expr="happy", flip=False, held=""):
    return mon(who, x, y, s, hands, expr, flip=flip, over=shirt(), held=held)


def rival(k, x, y, s=.5, hands=DOWN, expr="happy", flip=False):
    """a player from the other team: k picks the colours"""
    return biped(x, y, s, "monster", hands, expr, over=shirt(YELLOW, K), flip=flip, colors=OTHERS[k % len(OTHERS)])


def ball(x, y, r=26, moving=False):
    pent = " ".join(f'{x + r * .42 * math.cos(math.radians(a - 90)):.0f},{y + r * .42 * math.sin(math.radians(a - 90)):.0f}' for a in range(0, 360, 72))
    g = (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" {O4}/><polygon points="{pent}" fill="{K}"/>'
         + "".join(f'<path d="M{x + r * .42 * math.cos(math.radians(a - 90)):.0f} {y + r * .42 * math.sin(math.radians(a - 90)):.0f} L{x + r * .9 * math.cos(math.radians(a - 90)):.0f} {y + r * .9 * math.sin(math.radians(a - 90)):.0f}" stroke="{K}" stroke-width="3"/>' for a in range(0, 360, 72)))
    return part("bob", g) if moving else g


def goal(x, y, w=200, h=130, flip=False):
    """a goal with a net, bottom-left x, y (flip: the open side faces left)"""
    net = "".join(f'<path d="M{x + i} {y - h} V{y}" stroke="#9aa3ad" stroke-width="2"/>' for i in range(14, w, 18)) + "".join(f'<path d="M{x} {y - j} H{x + w}" stroke="#9aa3ad" stroke-width="2"/>' for j in range(14, h, 18))
    return f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="#ffffff" fill-opacity=".6"/>' + net + f'<path d="M{x} {y} V{y - h} H{x + w} V{y}" fill="none" stroke="#fff" stroke-width="12"/><path d="M{x} {y} V{y - h} H{x + w} V{y}" fill="none" stroke="{K}" stroke-width="4"/>'


def benchseat(x, y, w=300):
    return f'<rect x="{x - w / 2}" y="{y - 60}" width="{w}" height="22" rx="6" fill="#c98a4b" {O}/><path d="M{x - w / 2 + 20} {y - 40} V{y} M{x + w / 2 - 20} {y - 40} V{y}" stroke="{K}" stroke-width="12"/>'


def field(gy=440, sky="#bfe9ff", sun_=True):
    return yard(sky, gy, "#8bd46a") + (sun(520, 80, 38) if sun_ else "")


def fence(y=440):
    return (f'<rect x="300" y="{y - 160}" width="300" height="160" fill="#f2cf9a" {O}/>'
            + "".join(f'<path d="M{x} {y - 160} V{y}" stroke="#c99a62" stroke-width="5"/>' for x in range(330, 600, 30)))


P = {}

# cover: the team runs after the ball
P["cover"] = svg("#bfe9ff", field() + player("bonk", 90, 560, .42, OUT, "happy") + player("uzzle", 200, 570, .36, OUT, "happy")
    + player("lurk", 320, 570, .55, OUT, "happy") + player("snag", 450, 570, .42, OUT, "happy") + ball(540, 535, 30, True) + lines(80, 520, 3, 180, 30))

# p3 Bonk, Uzzle, Lurk, and Snag start a soccer team. "I am very good at soccer," says Bonk. "Everyone should watch me."
P["p3"] = svg("#bfe9ff", field() + player("uzzle", 100, 560, .4) + player("lurk", 240, 570, .6) + player("snag", 380, 560, .45)
    + player("bonk", 500, 560, .5, ((-80, -100), (40, -230)), "proud") + ball(560, 545, 26))

# p4 Uzzle, Lurk, and Snag watch Bonk. Bonk kicks the ball hard ... dribbles it across the field ... into the goal.
P["p4"] = svg("#bfe9ff", field() + goal(380, 470, 200, 140) + ball(470, 420, 28, True) + lines(400, 430, 3, 180, 30)
    + player("bonk", 270, 560, .55, OUT, "happy") + player("uzzle", 60, 570, .3, DOWN, "look") + player("lurk", 130, 580, .42, DOWN, "look"))

# p5 "I will be the star player, okay?" ... "I don't even need a team." Uzzle, Lurk, and Snag frown. They cross their arms.
P["p5"] = svg("#bfe9ff", field() + player("bonk", 120, 570, .62, ((-80, -100), (40, -250)), "proud") + stars([(130, 220, .9)])
    + player("uzzle", 280, 570, .42, FRONT, "upset") + player("lurk", 420, 580, .62, FRONT, "upset") + player("snag", 540, 570, .42, FRONT, "upset"))

# p6 "But we want to play, too" ... "When I get tired, you can have the ball" ... Bonk plays by himself. "Not yet."
P["p6"] = svg("#bfe9ff", field() + goal(440, 460, 150, 100) + benchseat(150, 520, 260)
    + player("lurk", 80, 520, .42, DOWN, "upset") + player("uzzle", 160, 520, .3, DOWN, "look") + player("snag", 230, 520, .32, DOWN, "look")
    + player("bonk", 370, 570, .55, OUT, "happy") + ball(540, 555, 26, True))

# p7 At home, Uzzle, Lurk, and Snag practice soccer. They pass the ball ... take turns being goalie ... They cheer.
P["p7"] = svg("#bfe9ff", field(440) + fence(440) + goal(420, 520, 160, 110) + player("snag", 500, 550, .42, OUT, "happy")
    + player("uzzle", 100, 560, .4, OUT, "happy") + player("lurk", 280, 570, .55, UP, "happy") + ball(190, 360, 26, True) + lines(150, 380, 3, 200, 30))

# p8 The big game. The other team is bigger and faster. Bonk has trouble. He tries to dribble ... the other team steals it.
P["p8"] = svg("#bfe9ff", field() + rival(0, 80, 520, .45, OUT) + rival(1, 200, 520, .45, OUT) + rival(2, 320, 520, .45, OUT) + rival(3, 440, 520, .45, OUT)
    + rival(1, 260, 570, .6, OUT, "mean") + ball(330, 555, 26, True) + player("bonk", 470, 570, .48, OUT, "upset") + lines(360, 560, 3, 0, 30))

# p9 Bonk shoots at the goal. But their goalie catches it. Then the other team scores a goal. Then another. And another.
P["p9"] = svg("#bfe9ff", field() + goal(360, 520, 220, 150) + rival(0, 470, 560, .55, ((-80, -330), (80, -330)), "happy") + ball(470, 350, 28)
    + player("bonk", 170, 570, .55, OUT, "surprised") + rival(2, 60, 480, .35, OUT))

# p10 "Help!" Bonk says. Uzzle, Lurk, and Snag sit. "You said you didn't need a team" ... "You said you were the star player."
P["p10"] = svg("#bfe9ff", field() + benchseat(380, 520, 320) + player("uzzle", 270, 520, .32, FRONT, "upset") + player("lurk", 380, 520, .45, FRONT, "upset")
    + player("snag", 490, 520, .34, FRONT, "upset") + player("bonk", 120, 570, .5, UP, "surprised") + ball(330, 555, 24) + ball(400, 560, 24) + lines(40, 430, 3, 180, 30))

# p11 "I said all those things?" asks Bonk. The monsters nod their heads. "I was wrong," says Bonk. "I am sorry."
P["p11"] = svg("#bfe9ff", field() + player("bonk", 130, 570, .62, OUT, "upset") + player("uzzle", 290, 570, .42, DOWN, "look")
    + player("lurk", 430, 580, .65, DOWN, "look") + player("snag", 540, 570, .42, DOWN, "look"))

# p12 Uzzle, Lurk, and Snag jump up. They pass the ball. They dribble it down the field. They shoot the ball into the goal.
P["p12"] = svg("#bfe9ff", field() + goal(420, 470, 170, 120) + ball(500, 420, 26, True) + rival(3, 530, 470, .35, OUT, "surprised")
    + player("uzzle", 80, 560, .4, OUT, "happy") + player("lurk", 220, 570, .58, OUT, "happy") + player("snag", 360, 560, .45, OUT, "happy")
    + lines(430, 430, 3, 180, 30))

# p13 All the monsters play as a team. When the game ends, Bonk says, "I won!" "What did you say?" the other monsters ask.
P["p13"] = svg("#bfe9ff", field() + player("bonk", 110, 560, .5, UP, "proud") + ball(230, 555, 26) + player("uzzle", 300, 570, .4, DOWN, "surprised")
    + player("lurk", 430, 580, .62, DOWN, "surprised") + player("snag", 545, 570, .4, DOWN, "surprised"))

# p14 "I mean, our team won!" says Bonk. Then all the monsters cheer.
P["p14"] = svg("#bfe9ff", field() + player("bonk", 90, 560, .48, UP, "happy") + player("uzzle", 220, 560, .4, UP, "happy")
    + player("lurk", 360, 570, .6, UP, "happy") + player("snag", 510, 560, .45, UP, "happy") + stars([(300, 120, 1), (160, 150, .7), (460, 140, .8)]))

save("monster-soccer", P)

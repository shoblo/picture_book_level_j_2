"""It's Cinco de Mayo, Carlos! — new pictures for Picture books 11th part 1 (our own drawings, not the book's).
Carlos is the roster Carlos of the earlier Carlos books (sam), Maria is the roster Maria of the Maria books (maria,
set again here with the same look), Abuela is the roster abuela, Papa the roster dad and Miss Lopez the roster teacher.
New: a festival banner of paper flags (papel picado), a story book with a little town on a hill, a dance costume
(white shirt and red neckerchief for Carlos, a red-and-white ruffled skirt and a hair flower for Maria), cowboy
boots, a cereal bowl, a puppet booth, two shiny hot-rod cars with flames, a wooden stage, rows of clapping people.
Borrowed, unchanged: cap, glove and ball from make8_carlos.py, curtain from make10_alistair.py, stickfolk (used here
as the puppets) from make11_hannah.py (all through borrow11file).
From the shared library: person, bust, cut_below, room, sofa, table, think, notes, moon, sparkle, wheel4, cloud, sun, bush.
Moving parts: eyes blink, mouths talk, paper flags wag, notes twinkle, clapping hands bob, the hot-rod wheels spin.
The sun never moves."""
from b11lib import *

_C = borrow11file("make8_carlos.py", ["cap", "glove", "ball"])
cap, glove, ball = _C["cap"], _C["glove"], _C["ball"]
curtain = borrow11file("make10_alistair.py", ["curtain"])["curtain"]
stickfolk = borrow11file("make11_hannah.py", ["stickfolk"])["stickfolk"]

ROSTER["maria"] = (KD.P(style="bun", hair="#2b1a10", shirt="#7c4dff"), "#d9a066", dict(shirt="#7c4dff", pants="#3f6fb5", shoes="#ff5fa2"))
CARLOS, MARIA = "sam", "maria"
TEAMC = dict(shirt="#7cc7ff", pants="#f4f4f4", shoes="#2b2b2b")
DANCE_C = dict(shirt="#ffffff", pants="#4a4f57", shoes="#8a4a22")
DANCE_M = dict(shirt="#ffffff", pants="#ffffff", shoes="#2b2b2b")


def neckerchief():
    """a red scarf tied at the neck (body coordinates)"""
    return (f'<path d="M-50 -384 Q0 -350 50 -384 L0 -320 Z" fill="#ef3b2c" {O4}/>'
            f'<path d="M-6 -352 l-24 50 l22 -6 Z M6 -352 l24 50 l-22 -6 Z" fill="#ef3b2c" {O4}/>')


def boots():
    """brown cowboy boots over both feet (body coordinates)"""
    one = lambda bx, f: (f'<g transform="translate({bx} 0) scale({f} 1)"><path d="M-26 -96 H24 L22 -30 Q58 -24 62 0 H-30 Z" fill="#8a4a22" {O4}/>'
                         f'<path d="M-20 -70 q20 14 40 0" fill="none" stroke="#ffd23f" stroke-width="5"/></g>')
    return one(-36, -1) + one(36, 1)


def skirt(twirl=False):
    """Maria's ruffled red-and-white skirt (body coordinates), wider when she twirls"""
    w = 150 if twirl else 120
    bands = "".join(f'<path d="M{-w + k * 12} {-120 - k * 36} Q0 {-100 - k * 36} {w - k * 12} {-120 - k * 36} L{w - k * 12 - 10} {-150 - k * 36} Q0 {-134 - k * 36} {-w + k * 12 + 10} {-150 - k * 36} Z" fill="{c}" {O4}/>'
                    for k, c in enumerate(("#ef3b2c", "#ffffff", "#ef3b2c", "#ffffff")))
    return f'<path d="M-70 -270 H70 L{w} -120 Q0 -96 {-w} -120 Z" fill="#ef3b2c" {O}/>{bands}<path d="M-70 -262 H70" stroke="#3fbf7f" stroke-width="12"/>'


def hairflower():
    return (f'<g transform="translate(-70 -70)">' + "".join(f'<circle cx="{px}" cy="{py}" r="16" fill="#ef3b2c" {O4}/>' for px, py in ((0, -16), (15, 0), (0, 16), (-15, 0)))
            + f'<circle r="10" fill="#ffd23f" {O4}/><path d="M14 14 l26 14 M-14 14 l-20 20" stroke="#3fbf7f" stroke-width="8"/></g>')


def carlos(x, y, s=.5, expr="happy", team=False, dance=False, over="", wave=False):
    hat = cap("#2f6fd0") if team else ""
    colors = TEAMC if team else (DANCE_C if dance else dict(shirt="#3fbf7f"))
    extra = (neckerchief() + boots()) if dance else ""
    return person(CARLOS, x, y, s, expr, hat=hat, colors=colors, over=extra + over, wave=wave)


def maria(x, y, s=.5, expr="happy", team=False, dance=False, twirl=False, over="", wave=False):
    hat = cap("#ff5fa2") if team else (hairflower() if dance else "")
    colors = TEAMC if team else (DANCE_M if dance else None)
    extra = skirt(twirl) if dance else ""
    return person(MARIA, x, y, s, expr, hat=hat, colors=colors, over=extra + over, wave=wave)


def abuela(x, y, s=.55, expr="happy", **k):
    return person("abuela", x, y, s, expr, **k)


def flags(y=40, x0=-20, x1=620):
    cols = ("#ef3b2c", "#ffd23f", "#3fbf7f", "#ff5fa2", "#2f9be1", "#7c4dff")
    rope = f'<path d="M{x0} {y} Q300 {y + 30} {x1} {y}" fill="none" stroke="{K}" stroke-width="4"/>'
    pieces = "".join(f'<g transform="translate({fx} {y + 18 - abs(fx - 300) / 20:.0f})"><path d="M-26 0 H26 V46 L13 38 L0 46 L-13 38 L-26 46 Z" fill="{cols[k % 6]}" {O4}/>'
                     f'<circle cx="0" cy="20" r="7" fill="#fff"/></g>' for k, fx in enumerate(range(x0 + 40, x1, 66)))
    return rope + part("wag", pieces, "50% 0%")


def park(gy=440):
    bench = (f'<rect x="20" y="{gy - 60}" width="120" height="16" fill="#c98a4b" {O4}/><rect x="20" y="{gy - 30}" width="120" height="14" fill="#c98a4b" {O4}/>'
             f'<path d="M34 {gy - 16} V{gy + 20} M126 {gy - 16} V{gy + 20}" stroke="{K}" stroke-width="8"/>')
    return (f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(470, 150, .5)) + sun(80, 150, 32)
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#8bd46a"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>'
            + bush(260, gy + 10, .9) + bush(560, gy + 10, .8) + bench + flags(60))


def livingroom():
    return (room("#fff1d6", "#d9a066", 470, (430, 70))
            + f'<rect x="60" y="90" width="120" height="90" fill="#ffd23f" {O}/><rect x="74" y="104" width="92" height="62" fill="#7cc7ff"/>'
            f'<path d="M74 166 L104 130 L124 150 L140 132 L166 166 Z" fill="#3fbf7f"/>')


def storybook(x, y, s=1, rot=0, inside="town"):
    """an open story book; inside: town (a little town on a hill with a flag) or cheer (the town with fireworks)"""
    town = (f'<path d="M-130 40 Q-60 -30 0 40 Z" fill="#8bd46a" {O4}/>'
            + "".join(f'<rect x="{hx}" y="{hy}" width="24" height="22" fill="#fff1c9" {O4}/><path d="M{hx - 4} {hy} l16 -14 l16 14 Z" fill="#ef6f6c" {O4}/>' for hx, hy in ((-100, 8), (-72, -8), (-44, 8)))
            + f'<path d="M-62 -22 V-60" stroke="{K}" stroke-width="4"/><path d="M-62 -60 h30 v18 h-30 Z" fill="#3fbf7f" {O4}/>')
    right = (f'<path d="M20 30 h90 M20 0 h70 M20 -30 h90" stroke="#9aa3ad" stroke-width="6"/>' if inside == "town" else
             sparkle([(60, -20, 1.2), (30, 20, .8), (95, 20, .9)]))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-150 -70 Q-75 -90 0 -70 V70 Q-75 50 -150 70 Z" fill="#fff" {O}/>'
            f'<path d="M150 -70 Q75 -90 0 -70 V70 Q75 50 150 70 Z" fill="#fff" {O}/><g transform="translate(0 -6)">{town}{right}</g></g>')


def bowl(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-70 -40 H70 Q66 20 0 24 Q-66 20 -70 -40 Z" fill="#7c4dff" {O}/>'
            + "".join(f'<circle cx="{cx}" cy="-44" r="10" fill="#f2c46a" {O4}/>' for cx in (-40, -16, 10, 36))
            + f'<path d="M30 -50 L90 -110" stroke="{K}" stroke-width="12" stroke-linecap="round"/><path d="M30 -50 L90 -110" stroke="#c9ced6" stroke-width="6" stroke-linecap="round"/></g>')


def bootpair(x, y, s=1):
    one = lambda bx: (f'<g transform="translate({bx} 0)"><path d="M-30 -140 H30 L26 -40 Q80 -34 84 0 H-34 Z" fill="#8a4a22" {O}/>'
                      f'<path d="M-24 -110 q26 20 50 0 M-20 -80 q22 16 44 0" fill="none" stroke="#ffd23f" stroke-width="6"/>'
                      f'<path d="M-32 -140 H32" stroke="{K}" stroke-width="8"/></g>')
    return f'<g transform="translate({x} {y}) scale({s})">{one(-50)}{one(60)}</g>'


def kitchen():
    return (room("#e9f6ff", "#c98a4b", 470, (90, 70))
            + f'<rect x="330" y="80" width="200" height="390" rx="14" fill="#f4f4f4" {O}/><path d="M330 250 H530 M500 140 V210 M500 290 V370" stroke="{K}" stroke-width="7"/>')


def hotrod(x, y, s=1, c="#ef3b2c", flip=False):
    """a shiny old hot-rod car with flames on the side, wheels on y, facing right (left with flip)"""
    f = -1 if flip else 1
    flame = f'<path d="M-40 -60 q30 -10 60 -30 q-10 20 20 10 q-10 16 30 6 q-30 30 -110 24 Z" fill="#ffd23f" {O4}/>'
    return (f'<g transform="translate({x} {y}) scale({s * f} {s})"><path d="M-170 -40 V-90 Q-160 -110 -90 -110 L-60 -170 H40 L70 -110 H170 Q190 -100 190 -60 V-40 Z" fill="{c}" {O}/>'
            f'<path d="M-50 -160 H30 L50 -112 H-70 Z" fill="#cfeaff" {O4}/>{flame}<rect x="160" y="-110" width="40" height="50" rx="8" fill="#c9ced6" {O4}/>'
            + "".join(wheel4(wx, -30, 40) for wx in (-110, 120)) + '</g>')


def stagefloor(y=400):
    return (f'<rect x="0" y="{y}" width="600" height="{600 - y}" fill="#e8b468"/><path d="M0 {y} H600" stroke="{K}" stroke-width="6"/>'
            + "".join(f'<path d="M0 {yy} H600" stroke="#c98a4b" stroke-width="3"/>' for yy in range(y + 40, 600, 50)))


FOLK = ("abuela", "dad", "mom", "teacher", "nina", "uncle", "aunt", "grandpa", "ben", "zoe", "kai", "leo")


def audience(y, n=6, s=.2, x0=50, dx=100, seed=0, clap=True, cid="aud", front=None):
    """a row of smiling people (heads and shoulders) along y; clapping hands bob in front of some"""
    who = [FOLK[(seed + k * 5) % len(FOLK)] for k in range(n)]
    if front:
        who[front[0]] = front[1]
    heads = "".join(bust(w, x0 + k * dx, y, s, expr="excited" if k % 2 else "happy") for k, w in enumerate(who))
    hands = "".join(f'<g transform="translate({x0 + k * dx} {y + 190 * s:.0f})"><ellipse cx="-14" cy="0" rx="9" ry="13" fill="#f2c49a" {O4}/><ellipse cx="14" cy="0" rx="9" ry="13" fill="#f2c49a" {O4}/></g>'
                    for k in range(n) if k % 2 == 0) if clap else ""
    return cut_below(heads, y + int(250 * s), cid) + (part("bob", hands) if hands else "")


def bleachers(y0=40, y1=330):
    return (f'<rect width="600" height="{y1}" fill="#8bd46a"/>'
            + "".join(f'<rect x="-10" y="{yy}" width="620" height="22" fill="#c98a4b" {O4}/>' for yy in (165, 275) if yy < y1))


P = {}
# cover: Carlos and Maria dance in their costumes; paper flags overhead
P["cover"] = svg("#fff3c4", f'<rect width="600" height="600" fill="#fff3c4"/>' + flags(40) + stagefloor(470)
                 + carlos(200, 590, .58, "excited", dance=True, wave=True) + maria(410, 590, .58, "excited", dance=True, twirl=True)
                 + notes([(90, 230, 1.1), (520, 200, 1)], "#ef3b2c"))

# p3 Carlos and Maria walked past the city park after the baseball game. "It's almost Cinco de Mayo ..."
P["p3"] = svg("#bfe9ff", park() + maria(220, 600, .5, "happy", team=True, over=glove(-92, -226, .9))
              + carlos(390, 600, .52, "excited", team=True))

# p4 "Miss Lopez is teaching us a special dance for the festival," said Maria. "We need one more boy."
P["p4"] = svg("#bfe9ff", park() + carlos(170, 600, .52, "happy", team=True)
              + maria(390, 600, .56, "excited", team=True, over=glove(92, -226, .9) + ball(70, -300, 24)))

# p5 "Will you dance with us?" asked Maria. "Are you dancing in front of people?" asked Carlos.
P["p5"] = svg("#bfe9ff", park() + maria(180, 600, .54, "excited", team=True, wave=True)
              + carlos(390, 600, .56, "scared", team=True, over=glove(92, -226, .9)))

# p6 That evening, Carlos asked Abuela about Cinco de Mayo. "There was a big battle on May 5th, in 1862 ..."
P["p6"] = svg("#fff1d6", livingroom() + sofa(300, 590, 440, "#ff9f43", "#e8832a")
              + cut_below(bust("abuela", 200, 330, .56, "excited") + bust(CARLOS, 410, 360, .5, "happy"), 470, "s6")
              + storybook(300, 500, .7, 0))

# p7 "Only a small group of young soldiers lived in Puebla. They were scared, but they didn't give up," said Abuela.
P["p7"] = svg("#fff1d6", livingroom() + table(300, 600, 520, 170, "#c98a4b")
              + cut_below(bust(CARLOS, 510, 330, .46, "excited"), 430, "s7")
              + storybook(235, 330, 1.35, -3))

# p8 "But the young soldiers won!" she said. "So, that's what we celebrate on Cinco de Mayo!" said Carlos.
P["p8"] = svg("#fff1d6", livingroom() + abuela(220, 600, .64, "excited", wave=True)
              + carlos(440, 600, .5, "excited", wave=True))

# p9 Carlos couldn't sleep that night. He thought about the soldiers. He thought about learning the dance. "I can be brave, too."
bed9 = (f'<rect x="60" y="400" width="480" height="140" rx="20" fill="#2f6fd0" {O}/><rect x="40" y="330" width="40" height="230" rx="10" fill="#a0683a" {O}/>'
        f'<rect x="120" y="360" width="150" height="70" rx="30" fill="#fff" {O}/>')
P["p9"] = svg("#2b3a6b", f'<rect width="600" height="600" fill="#2b3a6b"/><rect x="380" y="40" width="170" height="150" fill="#16224a" {O}/>' + moon(500, 100, 34)
              + bed9 + cut_below(bust(CARLOS, 200, 370, .42, "happy"), 420, "b9")
              + f'<path d="M60 440 H540 V540 H60 Z" fill="#2f6fd0" {O}/>'
              + think(300, 150, 230, 160, carlos(300, 220, .18, "excited", dance=True, wave=True), (210, 306)))

# p10 Miss Lopez showed Carlos the steps. He stepped on Maria's foot. He tripped and slipped. "Don't worry," said Maria.
P["p10"] = svg("#fff3c4", f'<rect width="600" height="600" fill="#fff3c4"/>' + flags(40) + stagefloor(470)
               + person("teacher", 110, 590, .58, "happy", wave=True)
               + f'<g transform="rotate(-12 320 590)">{carlos(320, 590, .52, "scared")}</g>'
               + maria(470, 590, .52, "happy"))

# p11 ... His father gave him a surprise on the morning of the festival. "Real cowboy boots!" Carlos said.
P["p11"] = svg("#e9f6ff", kitchen() + table(420, 600, 300, 150) + bowl(470, 455, .8)
               + person("dad", 170, 600, .62, "happy", colors=dict(shirt="#2f9be1"), wave=True, over=bootpair(150, -380, .9))
               + cut_below(bust(CARLOS, 380, 340, .46, "excited"), 450, "k11"))

# p12 There were so many things to see. Carlos and Maria stopped to watch a puppet show. The crowd was clapping.
booth12 = (f'<rect x="150" y="120" width="300" height="300" fill="#ffd23f" {O}/><rect x="190" y="160" width="220" height="150" fill="#7cc7ff" {O4}/>'
           + curtain(210, 160, 150) + curtain(390, 160, 150) + f'<path d="M140 120 H460 L440 80 H160 Z" fill="#ef3b2c" {O}/>'
           + stickfolk(270, 280, .9, "#3fbf7f") + stickfolk(340, 280, .9, "#ef3b2c", "chef"))
P["p12"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + flags(30) + f'<rect y="420" width="600" height="180" fill="#8bd46a"/>' + booth12
               + audience(470, 6, .2, 50, 100, 2, cid="a12", front=(2, CARLOS)))

# p13 They saw rows of shining cars. "Let's look at the hot rods!" he said. "Hurry, Carlos!" said Maria.
P["p13"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + flags(30) + f'<rect y="360" width="600" height="240" fill="#8bd46a"/><path d="M0 360 H600" stroke="{K}" stroke-width="5"/>'
               + hotrod(150, 380, .6, "#7c4dff") + hotrod(450, 400, .7, "#ef3b2c", True)
               + carlos(200, 600, .42, "excited") + maria(400, 600, .42, "happy", wave=True))

# p14 It was time for their dance. Carlos looked at the big crowd. His heart pounded. "You can do it," whispered Maria.
P["p14"] = svg("#bfe9ff", bleachers(30, 330) + audience(120, 6, .18, 50, 100, 1, clap=False, cid="a14a") + audience(230, 6, .18, 100, 100, 4, clap=False, cid="a14b")
               + stagefloor(330) + curtain(40, 300, 300, "#2f6fd0")
               + carlos(190, 600, .46, "scared", dance=True) + maria(330, 600, .46, "happy", dance=True))

# p15 Then the music started. People began to clap in time to the music. Carlos stomped his feet in his new cowboy boots.
P["p15"] = svg("#bfe9ff", bleachers(30, 300) + audience(120, 6, .18, 50, 100, 3, cid="a15a") + audience(230, 6, .18, 100, 100, 6, cid="a15b")
               + stagefloor(300) + notes([(80, 360, 1), (520, 350, 1.1)], "#7c4dff")
               + carlos(220, 600, .48, "excited", dance=True, wave=True) + maria(400, 600, .48, "excited", dance=True, twirl=True))

# p16 Suddenly, the music stopped. It was over. He hadn't tripped once. The crowd cheered and clapped. Abuela's cheer was the loudest!
P["p16"] = svg("#bfe9ff", bleachers(30, 300) + audience(120, 6, .18, 50, 100, 5, cid="a16a") + audience(230, 6, .18, 100, 100, 8, cid="a16b", front=(2, "abuela"))
               + part("bob", f'<ellipse cx="270" cy="228" rx="10" ry="14" fill="#c98a5a" {O4}/><ellipse cx="330" cy="228" rx="10" ry="14" fill="#c98a5a" {O4}/>')
               + stagefloor(300) + carlos(220, 600, .48, "happy", dance=True) + maria(390, 600, .48, "happy", dance=True))

save("its-cinco-de-mayo-carlos", P)

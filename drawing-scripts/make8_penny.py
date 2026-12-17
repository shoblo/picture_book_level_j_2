"""Penny the Rude Penguin — new pictures for Picture books 8th.
Two new penguins drawn here (penguin8): Penny wears a yellow knitted scarf with a pompom-free knot, Peter a
red bobble hat (neither copies the book's look).  Poses: standing, laughing with a flipper over her beak,
spinning (motion swirls), lying flat on the ice, belly-sliding, swimming (head above the water) and hugging.
The ice field has distant bergs, a strip of sea and a cracked-ice floor; the ice slide is a curved blue chute.
Moving parts: eyes blink, flippers flap, Smack!/Poof!/Swoosh! words and snow puffs drift, waves bob."""
import math
from b8lib import *

BODY, BELLY, BEAK = "#34466e", "#ffffff", "#ff9f1c"

def scarf(c="#ffd23f", c2="#ff9f1c"):
    return (f'<path d="M-62 -186 Q0 -160 62 -186 L60 -164 Q0 -140 -60 -164 Z" fill="{c}" {O4}/>'
            f'<path d="M30 -170 L52 -96 L26 -92 L14 -160 Z" fill="{c}" {O4}/><path d="M34 -120 l18 -2 M30 -140 l18 -2" stroke="{c2}" stroke-width="5"/>'
            + "".join(f'<path d="M{x} -180 v14" stroke="{c2}" stroke-width="5"/>' for x in (-40, -14, 12)))

def bobblehat(c="#ef3b2c", c2="#fff"):
    return (f'<path d="M-52 -270 Q-56 -326 0 -330 Q56 -326 52 -270 Z" fill="{c}" {O4}/><rect x="-58" y="-280" width="116" height="20" rx="8" fill="{c2}" {O4}/>'
            f'<circle cx="0" cy="-336" r="16" fill="{c2}" {O4}/>')

def face(expr):
    """eyes, cheeks and beak (body coordinates; head centre about 0,-240)"""
    if expr == "laugh":
        eyes = f'<path d="M-34 -246 q12 -12 24 0 M10 -246 q12 -12 24 0" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/>'
        beak = f'<path d="M-20 -222 L20 -222 L0 -204 Z" fill="{BEAK}" {O4}/><path d="M-16 -214 Q0 -180 16 -214 Z" fill="#e05050" {O4}/>'
    elif expr == "sad":
        eyes = part("blink", f'<circle cx="-22" cy="-244" r="8" fill="{K}"/><circle cx="22" cy="-244" r="8" fill="{K}"/>') + f'<path d="M-36 -262 l20 6 M36 -262 l-20 6" stroke="{K}" stroke-width="5"/><path d="M-26 -228 q-6 14 0 18 q6 -4 0 -18 Z" fill="#7cc7ff" stroke="{K}" stroke-width="2"/>'
        beak = f'<path d="M-18 -220 L18 -220 L0 -204 Z" fill="{BEAK}" {O4}/>'
    elif expr == "surprised":
        eyes = f'<circle cx="-22" cy="-246" r="13" fill="#fff" {O4}/><circle cx="22" cy="-246" r="13" fill="#fff" {O4}/><circle cx="-22" cy="-244" r="6" fill="{K}"/><circle cx="22" cy="-244" r="6" fill="{K}"/>'
        beak = f'<path d="M-18 -224 L18 -224 L0 -210 Z" fill="{BEAK}" {O4}/><ellipse cx="0" cy="-200" rx="9" ry="8" fill="#e05050" {O4}/>'
    elif expr == "sorry":
        eyes = f'<path d="M-34 -242 q12 8 24 0 M10 -242 q12 8 24 0" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/>'
        beak = f'<path d="M-18 -222 L18 -222 L0 -206 Z" fill="{BEAK}" {O4}/>'
    else:
        eyes = part("blink", f'<circle cx="-22" cy="-244" r="8" fill="{K}"/><circle cx="22" cy="-244" r="8" fill="{K}"/><circle cx="-19" cy="-247" r="3" fill="#fff"/><circle cx="25" cy="-247" r="3" fill="#fff"/>')
        beak = f'<path d="M-18 -222 L18 -222 L0 -204 Z" fill="{BEAK}" {O4}/>'
    cheeks = f'<ellipse cx="-38" cy="-224" rx="10" ry="6" fill="#ff9fb0" opacity=".7"/><ellipse cx="38" cy="-224" rx="10" ry="6" fill="#ff9fb0" opacity=".7"/>'
    return eyes + cheeks + beak

def penguin8(x, y, s=.6, who="penny", expr="happy", flippers="down", rot=0, flip=False):
    """a standing penguin, feet at x,y (height about 300*s).  flippers: down, up, out, beak (one over the beak), hug"""
    wear = scarf() if who == "penny" else bobblehat() if who == "peter" else ""
    L = {"down": "M-74 -170 Q-112 -120 -100 -70 Q-80 -110 -70 -150",
         "up": "M-74 -170 Q-124 -210 -128 -270 Q-96 -220 -66 -196",
         "out": "M-74 -170 Q-130 -150 -150 -120 Q-110 -126 -70 -146",
         "beak": "M-74 -170 Q-112 -120 -100 -70 Q-80 -110 -70 -150",
         "hug": "M-74 -170 Q-112 -120 -100 -70 Q-80 -110 -70 -150"}[flippers]
    R = {"down": "M74 -170 Q112 -120 100 -70 Q80 -110 70 -150",
         "up": "M74 -170 Q124 -210 128 -270 Q96 -220 66 -196",
         "out": "M74 -170 Q130 -150 150 -120 Q110 -126 70 -146",
         "beak": "M60 -170 Q30 -190 6 -214 Q26 -170 50 -150",
         "hug": "M74 -170 Q150 -160 170 -120 Q130 -130 70 -146"}[flippers]
    fl = part("flap", f'<path d="{L} Z" fill="{BODY}" {O4}/>', "100% 0%")
    fr = part("flapR", f'<path d="{R} Z" fill="{BODY}" {O4}/>', "0% 0%")
    body = (f'<ellipse cx="-34" cy="-4" rx="30" ry="12" fill="{BEAK}" {O4}/><ellipse cx="34" cy="-4" rx="30" ry="12" fill="{BEAK}" {O4}/>'
            f'<path d="M0 -300 Q-62 -300 -70 -220 Q-96 -120 -78 -50 Q-60 -6 0 -6 Q60 -6 78 -50 Q96 -120 70 -220 Q62 -300 0 -300 Z" fill="{BODY}" {O}/>'
            f'<path d="M0 -270 Q-30 -272 -44 -240 Q-60 -200 -56 -140 Q-58 -40 0 -26 Q58 -40 56 -140 Q60 -200 44 -240 Q30 -272 0 -270 Z" fill="{BELLY}"/>')
    under = fl if flippers != "hug" else ""
    inner = under + body + face(expr) + wear + fr + (fl if flippers == "hug" else "")
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({sx} {s})">{inner}</g>'

def slider(x, y, s=.6, who="penny", expr="happy", flip=False):
    """a penguin sliding on its belly (lying along the ice, beak forward), motion lines behind"""
    lines = "".join(f'<path d="M{-330} {-60 + k * 30} h-80" stroke="#9fd0ff" stroke-width="8" stroke-linecap="round"/>' for k in range(3))
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{lines}<g transform="rotate(90 0 0) translate(0 160)">{penguin8(0, 0, 1, who, expr, "down")}</g></g>'

def swimmer(x, y, s=.6, who="penny", expr="sad"):
    """head and shoulders above the water at y"""
    cid = f"sw{x}{y}"
    return (f'<clipPath id="{cid}"><rect x="{x - 200}" y="{y - 400}" width="400" height="400"/></clipPath>'
            f'<g clip-path="url(#{cid})">{penguin8(x, y + 150 * s, s, who, expr, "up")}</g>'
            + part("bob", f'<path d="M{x - 110 * s} {y} q{25 * s} -16 {50 * s} 0 t{50 * s} 0 t{50 * s} 0 t{50 * s} 0 t{50 * s} 0" fill="none" stroke="#fff" stroke-width="6"/>'))

def spinlines(x, y, r):
    return part("drift", "".join(f'<path d="M{x + r * math.cos(a):.0f} {y + r * .35 * math.sin(a):.0f} A{r} {r * .35:.0f} 0 0 1 {x + r * math.cos(a + 1.2):.0f} {y + r * .35 * math.sin(a + 1.2):.0f}" fill="none" stroke="#9fd0ff" stroke-width="7" stroke-linecap="round"/>' for a in (0, 2.1, 4.2)))

def icefield(sky="#d8f0ff", sea_y=330):
    bergs = (f'<path d="M30 {sea_y} L60 {sea_y - 90} L110 {sea_y - 110} L150 {sea_y - 60} L170 {sea_y} Z" fill="#eef8ff" {O4}/>'
             f'<path d="M400 {sea_y} L430 {sea_y - 130} L490 {sea_y - 150} L520 {sea_y - 90} L580 {sea_y - 70} L590 {sea_y} Z" fill="#eef8ff" {O4}/>'
             f'<path d="M440 {sea_y - 120} L470 {sea_y - 20} M500 {sea_y - 130} L520 {sea_y - 30}" stroke="#bfe3ff" stroke-width="6"/>')
    floor = (f'<path d="M-10 {sea_y + 40} Q300 {sea_y + 20} 610 {sea_y + 40} V610 H-10 Z" fill="#f4fbff" {O}/>'
             + "".join(f'<path d="M{a} {b} l40 14 l30 -10" fill="none" stroke="#bfe3ff" stroke-width="5"/>' for a, b in ((60, 470), (300, 520), (450, 430), (180, 560))))
    return (f'<rect width="600" height="600" fill="{sky}"/>' + cloud(130, 80, .7, "#fff") + bergs
            + f'<rect y="{sea_y}" width="600" height="60" fill="#5ab8e6"/><path d="M0 {sea_y} H600" stroke="{K}" stroke-width="4"/>' + floor)

def iceslide():
    """a tall ice ledge on the left with a curving blue chute down to the sea on the right"""
    return (f'<rect width="600" height="600" fill="#d8f0ff"/>' + cloud(470, 80, .7, "#fff")
            + f'<rect y="430" width="600" height="170" fill="#4aa6dd"/><path d="M0 430 H600" stroke="{K}" stroke-width="4"/>'
            + part("bob", "".join(f'<path d="M{x} 480 q20 -12 40 0 t40 0" fill="none" stroke="#fff" stroke-width="5"/>' for x in (330, 450, 380)))
            + f'<path d="M-10 600 V170 L170 150 L200 600 Z" fill="#eef8ff" {O}/>'
            + f'<path d="M150 190 Q220 200 280 330 Q320 420 420 450 L420 480 Q300 460 250 350 Q200 240 150 230 Z" fill="#9fd8ff" {O}/>')

def word(x, y, w, size=46):
    return part("drift", soundword(x, y, w, size))

P = {}
# cover: Penny grins on the ice while Peter waves; icebergs behind
P["cover"] = svg("#d8f0ff", icefield() + penguin8(200, 560, .8, "penny", "laugh", "beak") + penguin8(430, 540, .66, "peter", "happy", "up", flip=True))

# p3 Penny passes Peter and whacks him with her wing — Smack! — Peter spins around (and falls on the ice)
P["p3"] = svg("#d8f0ff", icefield() + penguin8(170, 570, .72, "penny", "laugh", "out") + spinlines(410, 470, 120)
    + penguin8(410, 560, .62, "peter", "surprised", "up", rot=18) + word(460, 140, "Smack!"))

# p4 Penny thinks he looks so funny: "Oops. I'm sorry." (Peter sprawled on the ice; she doesn't really mean it)
P["p4"] = svg("#d8f0ff", icefield() + f'<g transform="rotate(-80 450 540)">{penguin8(450, 540, .55, "peter", "surprised", "out")}</g>'
    + penguin8(180, 570, .76, "penny", "laugh", "beak") + part("twinkle", "".join(f'<path d="M{x} {y} l6 14 15 2 -11 10 3 15 -13 -8 -13 8 3 -15 -11 -10 15 -2 Z" fill="#ffd23f" {O4}/>' for x, y in ((470, 380), (520, 420)))))

# p5 Penny thinks they look so funny (Peter's family tumbled in a heap on the ice)
heap = (f'<g transform="rotate(-70 430 540)">{penguin8(430, 540, .45, "", "surprised", "out")}</g>'
        + f'<g transform="rotate(60 360 520)">{penguin8(360, 520, .4, "", "sad", "up")}</g>'
        + f'<g transform="rotate(-20 500 560)">{penguin8(500, 560, .36, "peter", "surprised", "up")}</g>')
P["p5"] = svg("#d8f0ff", icefield() + heap + penguin8(150, 570, .72, "penny", "laugh", "beak"))

# p6 Penny and Peter slide on their bellies; Penny slides into Peter — Poof! — Peter goes into the snow
drift_ = f'<path d="M340 600 Q330 400 450 380 Q570 370 610 450 V610 Z" fill="#fff" {O}/>'
feet = f'<g transform="translate(450 420) rotate(170)"><ellipse cx="-20" cy="0" rx="22" ry="10" fill="{BEAK}" {O4}/><ellipse cx="22" cy="0" rx="22" ry="10" fill="{BEAK}" {O4}/></g>'
puffs = part("drift", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" {O4}/>' for x, y, r in ((360, 360, 16), (400, 330, 12), (520, 340, 14))))
P["p6"] = svg("#d8f0ff", icefield() + drift_ + feet + puffs + slider(250, 540, .5, "penny", "laugh") + word(460, 130, "Poof!"))

# p7 Penny thinks he looks so funny (Peter's head pops out of the snow bank)
pop = f'<clipPath id="pop"><rect width="600" height="430"/></clipPath><g clip-path="url(#pop)">{penguin8(460, 560, .6, "peter", "sad", "down")}</g>'
P["p7"] = svg("#d8f0ff", icefield() + pop + f'<path d="M330 600 Q330 430 460 420 Q590 420 610 470 V610 Z" fill="#fff" {O}/>' + penguin8(170, 570, .76, "penny", "laugh", "beak"))

# p8 one day Penny stands at the top of the ice slide; Peter bumps into her — Swoosh! — down into the ocean
P["p8"] = svg("#d8f0ff", iceslide() + penguin8(70, 170, .38, "peter", "surprised", "out") + f'<g transform="rotate(30 260 330)">{slider(260, 330, .3, "penny", "surprised")}</g>'
    + part("drift", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" {O4}/>' for x, y, r in ((440, 420, 14), (470, 400, 10), (500, 424, 12)))) + word(440, 200, "Swoosh!"))

# p9 she doesn't think it's funny. "Oops! I'm sorry!" says Peter — he really does mean it (he reaches out to help)
edge = f'<path d="M-10 600 V330 L320 320 L340 600 Z" fill="#eef8ff" {O}/>'
P["p9"] = svg("#d8f0ff", f'<rect width="600" height="600" fill="#ffe6c9"/>' + cloud(450, 90, .8, "#fff") + f'<rect y="360" width="600" height="240" fill="#4aa6dd"/>'
    + edge + penguin8(220, 330, .62, "peter", "sorry", "out", rot=20) + swimmer(420, 440, .62, "penny", "sad"))

# p10 Penny thinks about when she whacked, bumped and slid into Peter; it isn't funny any more
memA = penguin8(150, 205, .2, "penny", "laugh", "out") + penguin8(200, 205, .17, "peter", "surprised", "up", rot=20)
memB = slider(370, 150, .14, "penny", "laugh") + f'<path d="M420 190 Q430 120 470 118 Q510 118 510 190 Z" fill="#fff" {O4}/>'
P["p10"] = svg("#ffe6c9", icefield("#ffe6c9") + thought(180, 170, 200, 130, memA, (220, 380)) + thought(440, 150, 200, 130, memB, (290, 380))
    + penguin8(250, 570, .74, "penny", "sad", "down") + penguin8(440, 560, .62, "peter", "happy", "down", flip=True))

# p11 "No, I'm sorry," Penny says.  This time she really does mean it (a big hug)
P["p11"] = svg("#ffe6c9", icefield("#ffe6c9") + penguin8(340, 560, .78, "peter", "sorry", "hug", flip=True) + penguin8(260, 566, .74, "penny", "sorry", "hug")
    + part("bob", f'<path d="M300 150 c-20 -30 -60 -10 -40 20 l40 36 l40 -36 c20 -30 -20 -50 -40 -20 Z" fill="#ff5f7f" {O4}/>'))

save("penny-the-rude-penguin", P)

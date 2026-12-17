"""Let's Go to the Circus! — new pictures for Picture books 8th.
The monster friends (b6lib monster bipeds, colours from make6_snag.py, drawn with make8_loosetooth's mon8):
pink Bonk, green Lurk and lilac Jupe want to go to the circus but have only three pennies, a rock, a dime and a
button.  Their lemonade stand and pizza stand get no customers — until the circus monkey (b5lib monkey, with a
little blue hat) escapes up a tree and the Ringmonster (our own: a tall golden monster in a red tail-coat and top
hat) asks for help.  Bonk tempts the monkey down with pizza and lemonade.
Moving parts: eyes blink, tails wag, thought clouds and coins bob, the striped tent flags tilt."""
from b8lib import *

_s = borrow8("make6_snag.py", ["MON"]); MON = _s["MON"]
_m = borrow8("make8_loosetooth.py", ["mon8"], MON=MON); mon8 = _m["mon8"]
RING = ("#ffc94a", "#fff0c0", "#d99a1a")
HR, HL = (80, -100), (-80, -100)

def tophat():
    return f'<rect x="-46" y="-170" width="92" height="110" fill="{K}"/><rect x="-46" y="-90" width="92" height="20" fill="#ef3b2c"/><rect x="-80" y="-66" width="160" height="18" rx="8" fill="{K}"/>'

def tailcoat():
    return f'<path d="M-64 -196 L-80 -40 L-20 -60 L0 -160 L20 -60 L80 -40 L64 -196 Z" fill="#ef3b2c" {O4}/><circle cx="0" cy="-150" r="7" fill="#ffd23f"/><circle cx="0" cy="-120" r="7" fill="#ffd23f"/>'

def ring(x, y, s=.7, expr="happy", hands=(HL, HR), flip=False):
    return biped(x, y, s, "monster", hands, expr, hat=horns("#fff6c8") + tophat(), over=tailcoat(), flip=flip, colors=RING)

def chimp(x, y, s=.5, arms="down", flip=False):
    hat = f'<g transform="translate({x} {y - 205 * s:.0f}) scale({s})"><ellipse cx="0" cy="-30" rx="50" ry="12" fill="#2f9be1" {O4}/><rect x="-28" y="-80" width="56" height="50" rx="10" fill="#2f9be1" {O4}/></g>'
    return monkey(x, y, s, "#6e4a2a", None, arms, flip) + hat

def stand(x, y, w=300, label="", c="#ffd23f"):
    roof = "".join(f'<path d="M{x - w / 2 + k * w / 6:.0f} {y - 260} h{w / 6:.0f} v40 q{-w / 12:.0f} 20 {-w / 6:.0f} 0 Z" fill="{("#ef4b3c", "#fff")[k % 2]}" {O4}/>' for k in range(6))
    return (f'<rect x="{x - w / 2 + 10}" y="{y - 260}" width="14" height="260" fill="#a0683a" {O4}/><rect x="{x + w / 2 - 24}" y="{y - 260}" width="14" height="260" fill="#a0683a" {O4}/>' + roof
            + f'<rect x="{x - w / 2}" y="{y - 120}" width="{w}" height="120" fill="{c}" {O}/>' + (text(x, y - 50, label, 34, "#7a3a14") if label else ""))

def jug(x, y):
    return f'<path d="M{x - 30} {y - 90} H{x + 30} L{x + 36} {y} H{x - 36} Z" fill="#fff36b" fill-opacity=".9" {O4}/><path d="M{x + 30} {y - 70} q24 10 0 40" fill="none" stroke="{K}" stroke-width="6"/>' + "".join(f'<circle cx="{x + dx}" cy="{y - 30}" r="10" fill="#ffd23f" {O4}/>' for dx in (-12, 12))

def cup(x, y, full=True):
    return f'<path d="M{x - 16} {y - 44} H{x + 16} L{x + 12} {y} H{x - 12} Z" fill="{"#fff36b" if full else "#e8f6ff"}" {O4}/>'

def lemon(x, y, s=1):
    return f'<ellipse cx="{x}" cy="{y}" rx="{22 * s:.0f}" ry="{15 * s:.0f}" fill="#ffd23f" {O4}/>'

def park(sky="#cfeeff"):
    return f'<rect width="600" height="600" fill="{sky}"/>' + cloud(470, 70, .7) + f'<path d="M-10 420 Q300 400 610 420 V610 H-10 Z" fill="#8bd46a" {O}/>'

def tent(x, y, s=1):
    stripes = "".join(f'<path d="M{dx} 0 L0 -220 L{dx + 50} 0 Z" fill="{("#ef4b3c", "#fff")[k % 2]}" stroke="{K}" stroke-width="5"/>' for k, dx in enumerate(range(-200, 200, 50)))
    return (f'<g transform="translate({x} {y}) scale({s})">{stripes}<path d="M0 -220 V-290" stroke="{K}" stroke-width="6"/>'
            + part("tilt", f'<path d="M0 -290 L50 -276 L0 -262 Z" fill="#ffd23f" {O4}/>', "0% 50%") + f'<path d="M-40 0 Q0 -100 40 0 Z" fill="#3a2a20"/></g>')

def bigtree(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-40" y="-330" width="80" height="330" fill="#9a6235" {O}/><path d="M30 -250 L140 -300" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M30 -250 L140 -300" stroke="#9a6235" stroke-width="22" stroke-linecap="round"/><circle cx="0" cy="-360" r="150" fill="#4fae46" {O}/></g>'

P = {}
# cover: the monkey cheers from a branch; the Ringmonster, Bonk, Lurk and Jupe follow it to the striped tent
P["cover"] = svg("#cfeeff", park() + tent(450, 420, .9) + bigtree(90, 430, .8) + chimp(170, 210, .42, "up") + ring(270, 590, .55) + mon8("bonk", 380, 590, .42, "happy")
    + mon8("lurk", 480, 590, .46, "happy") + mon8("jupe", 560, 590, .38, "happy"))

# p3 the circus comes to town: Bonk dreams of cotton candy, Lurk of elephants, Jupe of clowns
candy = f'<path d="M150 180 L160 240" stroke="{K}" stroke-width="6"/><circle cx="148" cy="150" r="40" fill="#ff9fd0" {O4}/>'
elephant = f'<ellipse cx="320" cy="150" rx="46" ry="34" fill="#9aa3ad" {O4}/><circle cx="360" cy="130" r="26" fill="#9aa3ad" {O4}/><path d="M380 140 q20 20 6 46" fill="none" stroke="{K}" stroke-width="12"/><path d="M380 140 q20 20 6 46" fill="none" stroke="#9aa3ad" stroke-width="6"/>'
clown = f'<circle cx="490" cy="150" r="34" fill="#ffe0c0" {O4}/><circle cx="490" cy="156" r="10" fill="#ef3b2c"/><circle cx="460" cy="130" r="18" fill="#7cc7ff"/><circle cx="520" cy="130" r="18" fill="#7cc7ff"/>'
P["p3"] = svg("#fff4dc", f'<rect width="600" height="600" fill="#fff4dc"/><rect y="470" width="600" height="130" fill="#d9a066"/>' + tent(300, 470, .5)
    + part("bob", thought(150, 160, 150, 130, candy, (135, 420)) + thought(330, 150, 150, 120, elephant, (325, 405)) + thought(490, 150, 140, 120, clown, (490, 425)))
    + mon8("bonk", 130, 590, .5, "happy") + mon8("lurk", 320, 590, .55, "happy") + mon8("jupe", 490, 590, .48, "happy"))

# p4 do we have money? three pennies and a rock, a dime and a button, empty pockets
coin = lambda x, y, r=14: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#c98a4b" {O4}/>'
treasure = (part("bob", coin(190, 520) + coin(214, 512) + coin(236, 524) + f'<ellipse cx="120" cy="530" rx="20" ry="14" fill="#9aa3ad" {O4}/>'
            + f'<circle cx="290" cy="525" r="10" fill="#d9dde2" {O4}/><circle cx="374" cy="525" r="14" fill="#2f9be1" {O4}/><circle cx="370" cy="521" r="2" fill="{K}"/><circle cx="378" cy="529" r="2" fill="{K}"/>'))
pockets = f'<path d="M440 420 h40 v30 h-40 Z M500 420 h40 v30 h-40 Z" fill="#fff" {O4}/>'
P["p4"] = svg("#f4f0ff", f'<rect width="600" height="600" fill="#f4f0ff"/><rect y="470" width="600" height="130" fill="#c9a77a"/>' + mon8("bonk", 160, 590, .5, "upset")
    + mon8("lurk", 330, 590, .55, "upset") + mon8("jupe", 490, 590, .5, "upset", hands=((-60, -240), (60, -240))) + treasure + part("bob", text(490, 150, "?", 80, "#7c4dff")))

# p5 let's have a lemonade stand: they cut lemons and add water and sugar
P["p5"] = svg("#fff9d6", f'<rect width="600" height="600" fill="#fff9d6"/>' + mon8("bonk", 120, 470, .5, "happy") + mon8("lurk", 300, 470, .55, "happy") + mon8("jupe", 480, 470, .5, "happy")
    + f'<rect x="-10" y="420" width="620" height="200" fill="#c98a4b" {O}/>' + lemon(90, 410) + lemon(140, 404) + f'<path d="M150 418 L190 396" stroke="{K}" stroke-width="8"/>' + jug(215, 420)
    + f'<rect x="360" y="330" width="66" height="90" rx="8" fill="#fff" {O4}/>' + text(393, 385, "sugar", 18))

# p6 they wait and wait; no one is thirsty — "let's have a pizza stand"
P["p6"] = svg("#cfeeff", park() + bigtree(80, 430, .6) + stand(330, 560, 320, "Lemonade") + jug(300, 440) + cup(370, 440) + cup(410, 440)
    + mon8("lurk", 110, 590, .48, "upset") + mon8("bonk", 520, 590, .45, "happy", hands=(HL, (60, -250))))

# p7 they make the crust, add sauce and cheese, cook the pizza and wait; no one is hungry!
P["p7"] = svg("#fff4ec", park("#fff4ec") + stand(300, 560, 340, "Pizza", "#ff9f6b") + pizza(300, 440, .55)
    + mon8("bonk", 120, 590, .48, "upset") + mon8("lurk", 470, 590, .5, "upset") + mon8("jupe", 560, 590, .38, "upset"))

# p8 just then, a monkey runs by and climbs a tree; the Ringmonster from the circus chases it
P["p8"] = svg("#cfeeff", park() + bigtree(430, 440, .8) + chimp(515, 232, .36, "up") + ring(250, 590, .6, "upset", hands=(HL, (90, -220)))
    + '<path d="M120 520 h-60 M130 560 h-70" stroke="#7aa0c0" stroke-width="6" stroke-linecap="round"/>' + mon8("bonk", 60, 590, .38, "surprised"))

# p9 "Come back!" the monkey sits high in the tree and laughs; "Can you help me?"; Bonk has an idea
bulb = part("bob", f'<circle cx="380" cy="300" r="26" fill="#fff36b" {O}/><rect x="368" y="324" width="24" height="16" rx="4" fill="#b8c0ca" {O4}/>')
P["p9"] = svg("#d8f2ff", park("#d8f2ff") + bigtree(120, 440, .8) + chimp(200, 220, .38, "up") + ring(280, 590, .55, "upset", hands=(HL, (40, -250))) + mon8("bonk", 410, 590, .48, "proud") + bulb
    + mon8("lurk", 530, 590, .42, "look"))

# p10 he puts pizza on a plate and lemonade in a glass and sets them under the tree
plate = f'<ellipse cx="300" cy="560" rx="60" ry="16" fill="#fff" {O4}/>' + f'<path d="M270 552 L330 552 L300 520 Z" fill="#ffd23f" {O4}/><circle cx="300" cy="540" r="6" fill="#ef3b2c"/>'
P["p10"] = svg("#cfeeff", park() + bigtree(150, 450, .8) + chimp(230, 230, .36) + plate + cup(370, 570) + mon8("bonk", 470, 590, .55, "happy", hands=((-110, -60), HR)))

# p11 the monkey climbs down, eats the pizza, drinks the lemonade: "BURP!" — and runs back to the circus
P["p11"] = svg("#d8f2ff", park("#d8f2ff") + bigtree(100, 450, .7) + f'<ellipse cx="280" cy="570" rx="60" ry="16" fill="#fff" {O4}/>' + cup(380, 580, False)
    + chimp(300, 560, .5, "up") + soundword(430, 220, "BURP!", 54, "#fff36b", 8, "#ff6b5b") + tent(520, 430, .5))

# p12 "Thank you! Would you like to come to the circus with me?" "Yes!" "Follow the monkey!"
P["p12"] = svg("#fff4dc", park("#fff4dc") + tent(300, 420, .9) + balloons([(130, 130, "#ff5fa2"), (210, 100, "#2f9be1")], strings_to=(178, 439))
    + ring(120, 590, .58, "happy", hands=(HL, (100, -260))) + mon8("bonk", 290, 590, .45, "happy", hands=((-80, -260), (80, -260))) + mon8("lurk", 410, 590, .48, "happy") + mon8("jupe", 520, 590, .42, "happy")
    + chimp(560, 380, .3, "up"))

save("lets-go-to-the-circus", P)

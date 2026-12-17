"""Bonk's Loose Tooth — new pictures for Picture books 8th.
The same monster friends as "Bonk's Bad Dream" (b6lib monster bipeds, colours borrowed from make6_snag.py):
pink Bonk, lilac Jupe, green Lurk and orange Snag.  Bonk's loose tooth is a little white tooth that wobbles;
he wears a paper crown as "king of loose teeth".  The three stories are drawn in story clouds: a monster with
no teeth who can't chew an apple, a big pair of pliers, and a winged Tooth Monster leaving a present.
Moving parts: eyes blink, tails wag, the loose tooth wobbles (tilt), clouds/balloons bob, the Tooth Monster
flutters, confetti twinkles."""
from b8lib import *

_s = borrow8("make6_snag.py", ["MON"]); MON = _s["MON"]

def mon8(who, x, y, s=.55, expr="happy", hands=((-80, -100), (80, -100)), held="", extra_hat="", flip=False, tooth=False):
    cols, horns_ = MON[who]
    t = part("tilt", f'<rect x="2" y="-240" width="13" height="15" rx="3" fill="#fff" stroke="{K}" stroke-width="3"/>', "52% 39%") if tooth else ""
    wob = f'<path d="M-6 -226 q-6 4 -10 0 M24 -226 q6 4 10 0" fill="none" stroke="{K}" stroke-width="3"/>' if tooth else ""
    return biped(x, y, s, "monster", hands, expr, hat=horns_ + extra_hat, held=t + wob + held, flip=flip, colors=cols)

def crown():
    """a folded paper crown (head coordinates)"""
    return f'<path d="M-70 -50 L-80 -130 L-40 -96 L0 -144 L40 -96 L80 -130 L70 -50 Z" fill="#ffd23f" {O}/><path d="M-66 -64 H66" stroke="#ff9f1c" stroke-width="6"/>' + "".join(f'<circle cx="{cx}" cy="-80" r="7" fill="#ff5fa2" {O4}/>' for cx in (-36, 0, 36))

def hand_mirror(hx, hy):
    return f'<path d="M{hx} {hy} L{hx + 10} {hy - 50}" stroke="{K}" stroke-width="16" stroke-linecap="round"/><path d="M{hx} {hy} L{hx + 10} {hy - 50}" stroke="#a0683a" stroke-width="9" stroke-linecap="round"/><ellipse cx="{hx + 14}" cy="{hy - 90}" rx="30" ry="40" fill="#dff3ff" {O}/>'

def hall(wall="#d8f0d0", floor="#c9ced6"):
    return (f'<rect width="600" height="600" fill="{wall}"/><rect x="430" y="60" width="130" height="150" fill="#cfeaff" {O}/><path d="M430 60 L470 60 L452 220 L420 220 Z" fill="#b48cff" {O4}/>'
            f'<rect y="470" width="600" height="130" fill="{floor}"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>')

def wallmirror(x, y, w=150, h=200):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#b8c0ca" {O}/><rect x="{x + 12}" y="{y + 12}" width="{w - 24}" height="{h - 24}" rx="6" fill="#e6f6ff"/><path d="M{x + 30} {y + 60} l40 -30 M{x + 30} {y + 90} l60 -44" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'

def story(x, y, w, h, inner, tail):
    return part("bob", thought(x, y, w, h, inner, tail))

def apple(x, y, r=22):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ef3b2c" {O4}/><path d="M{x} {y - r} q4 -12 12 -14" fill="none" stroke="{K}" stroke-width="4"/><path d="M{x + 4} {y - r - 6} q14 -10 20 4 q-14 6 -20 -4 Z" fill="#5bbf4a" stroke="{K}" stroke-width="3"/>'

def pliers(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 L-90 70 M0 0 L-70 96" stroke="{K}" stroke-width="26" stroke-linecap="round"/><path d="M0 0 L-90 70 M0 0 L-70 96" stroke="#ef4b3c" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M0 0 L40 -30 M0 0 L46 -14" stroke="{K}" stroke-width="16" stroke-linecap="round"/><path d="M0 0 L40 -30 M0 0 L46 -14" stroke="#b8c0ca" stroke-width="8" stroke-linecap="round"/><circle r="8" fill="#ffd23f" {O4}/></g>')

def toothfairy(x, y, s=1):
    """the Tooth Monster: a small teal winged monster with a wand"""
    wings = part("flap", f'<ellipse cx="-60" cy="-260" rx="60" ry="34" fill="#e8f7ff" fill-opacity=".9" {O4}/><ellipse cx="60" cy="-260" rx="60" ry="34" fill="#e8f7ff" fill-opacity=".9" {O4}/>', "50% 70%")
    wand = f'<path d="M80 -170 L130 -260" stroke="{K}" stroke-width="6"/>' + part("twinkle", f'<path d="M130 -290 l8 20 20 2 -16 12 6 20 -18 -12 -18 12 6 -20 -16 -12 20 -2 Z" fill="#ffd23f" {O4}/>')
    return f'<g transform="translate({x} {y}) scale({s})">{wings}</g>' + mon8("uzzle", x, y, s, "happy", hands=((-80, -100), (80, -170)), held=wand)

def pillowbed(x, y, w=260):
    return (f'<rect x="{x - w / 2}" y="{y - 60}" width="{w}" height="60" rx="10" fill="#a0683a" {O}/><path d="M{x - w / 2 + 10} {y - 60} Q{x} {y - 110} {x + w / 2 - 10} {y - 60} Z" fill="#7cc7ff" {O}/>'
            f'<ellipse cx="{x - w / 2 + 60}" cy="{y - 74}" rx="46" ry="20" fill="#fff" {O}/>')

def partyroom():
    return (f'<rect width="600" height="600" fill="#e8f4ff"/>' + part("tilt", "".join(f'<path d="M{x} 0 Q{x + 75} 70 {x + 150} 0" fill="none" stroke="{c}" stroke-width="12"/>' for x, c in ((-20, "#ff5fa2"), (130, "#2f9be1"), (280, "#ffd23f"), (430, "#3fbf7f"))), "50% 0%")
            + f'<rect y="470" width="600" height="130" fill="#e0a87a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>')

def flying_tooth(x, y):
    return part("drift", f'<path d="M{x - 14} {y - 16} H{x + 14} V{y + 6} L{x + 8} {y + 18} L{x} {y + 8} L{x - 8} {y + 18} L{x - 14} {y + 6} Z" fill="#fff" {O4}/>'
                + "".join(f'<path d="M{x + 24 * math.cos(a):.0f} {y + 24 * math.sin(a):.0f} l{12 * math.cos(a):.0f} {12 * math.sin(a):.0f}" stroke="#ffb627" stroke-width="5" stroke-linecap="round"/>' for a in (0, 1, 2, 3, 4, 5)))

UP_R, UP_L = ((-80, -100), (80, -300)), ((-80, -300), (80, -100))

P = {}
# cover: Bonk looks in a hand mirror at his loose tooth
P["cover"] = svg("#d8f0d0", hall() + mon8("bonk", 280, 590, .85, "happy", hands=((-80, -100), (100, -200)), held=hand_mirror(100, -200), tooth=True)
    + f'<rect x="60" y="380" width="110" height="20" fill="#a0683a" {O4}/><rect x="70" y="400" width="20" height="70" fill="#a0683a" {O4}/><rect x="140" y="400" width="20" height="70" fill="#a0683a" {O4}/><circle cx="115" cy="340" r="40" fill="#bfe6ff" fill-opacity=".8" {O}/>')

# p3 Bonk wiggles it night and day (a sun and a moon): "I am lucky. I am growing up"
P["p3"] = svg("#d8f0d0", hall() + sun(80, 90, 36) + moon(200, 90, 30) + mon8("bonk", 200, 590, .82, "proud", hands=((-80, -100), (50, -250)), tooth=True)
    + bubble(420, 330, "I am growing up!", 30, "left"))

# p4 Jupe, Lurk and Snag check their teeth in the mirror; they push and pull: no loose teeth
P["p4"] = svg("#d8f0d0", hall() + wallmirror(240, 120) + mon8("jupe", 110, 590, .55, "mean", hands=((-80, -100), (20, -250)))
    + mon8("lurk", 320, 590, .6, "mean", hands=((-20, -250), (20, -250))) + mon8("snag", 500, 590, .5, "mean", hands=((-20, -250), (80, -100))))

# p5 "That is too bad," says Bonk; in a paper crown he is "the king of loose teeth": "Watch me wiggle"
P["p5"] = svg("#e9f6e4", hall("#e9f6e4") + mon8("bonk", 170, 590, .72, "proud", hands=((-80, -100), (60, -250)), extra_hat=crown(), tooth=True)
    + mon8("jupe", 360, 590, .45, "look") + mon8("snag", 450, 590, .42, "look") + mon8("lurk", 540, 590, .48, "look") + bubble(390, 140, "Watch me wiggle!", 30, "left"))

# p6 Lurk's story: a monster who lost all his teeth and could not chew (an apple, no teeth)
gummy = biped(360, 300, .32, "monster", ((-80, -100), (70, -200)), "upset", held=apple(80, -210), colors=("#9aa3ad", "#e9edf1", "#5d6670"))
P["p6"] = svg("#e9f6e4", hall("#e9f6e4") + story(330, 190, 300, 220, gummy, (150, 395)) + mon8("lurk", 120, 590, .62, "happy", hands=((-80, -100), (80, -260))) + mon8("bonk", 500, 590, .5, "upset", tooth=True))

# p7 "I do not like that story." Snag's story: his teeth got pulled out, it hurt (big pliers)
P["p7"] = svg("#fff4d6", hall("#fff4d6") + story(310, 190, 300, 220, tail=(140, 420), inner=pliers(330, 200, .9) + biped(250, 290, .3, "monster", expr="upset", colors=("#9aa3ad", "#e9edf1", "#5d6670"))
    + text(420, 140, "Ouch!", 32, "#ef3b2c")) + mon8("snag", 110, 590, .52, "happy", hands=((-80, -100), (80, -250))) + mon8("bonk", 490, 590, .58, "upset", tooth=True))

# p8 Bonk takes off his crown and stops wiggling: "I do not want my tooth to come out!"
P["p8"] = svg("#d8f0d0", hall() + mon8("bonk", 300, 590, .85, "upset", hands=((-110, -150), (80, -100)), held=f'<g transform="translate(-150 -150) rotate(-20)">{crown()}</g>', tooth=True)
    + bubble(300, 90, "I do not want it out!", 30, "left"))

# p9 but Bonk's tooth gets looser; Jupe holds his hand: "I know a story"
P["p9"] = svg("#d8f0d0", hall() + mon8("bonk", 220, 590, .7, "upset", hands=((-80, -100), (110, -150)), tooth=True) + mon8("jupe", 410, 590, .62, "happy", hands=((-90, -150), (80, -100)), flip=True)
    + bubble(380, 140, "I know a story.", 30, "left"))

# p10 Jupe's story: a monster's tooth fell out, under his pillow; the Tooth Monster came and left a present
sleeper = pillowbed(330, 320, 300) + f'<circle cx="245" cy="246" r="28" fill="#9aa3ad" {O4}/><path d="M232 246 q6 6 12 0 M252 246 q6 6 12 0" fill="none" stroke="{K}" stroke-width="3"/>' + gift(420, 300, .35)
P["p10"] = svg("#2b3a78", f'<rect width="600" height="600" fill="#2b3a78"/>' + stars([(60, 60, 1), (540, 80, .8), (300, 40, .6)]) + moon(80, 170, 36)
    + story(320, 230, 320, 260, sleeper + toothfairy(430, 270, .3), (150, 420)) + mon8("jupe", 120, 590, .55, "happy", hands=((-80, -100), (80, -250))))

# p11 "I like that story. Is it true?" "It is true," says Jupe
P["p11"] = svg("#e9f6e4", hall("#e9f6e4") + mon8("bonk", 210, 590, .72, "happy", hands=((-80, -100), (90, -140)), tooth=True) + mon8("jupe", 410, 590, .65, "proud", hands=((-90, -140), (80, -100)), flip=True)
    + heart(310, 170, .6))

# p12 "We are sorry," say Lurk and Snag.  "I am sorry, too," says Bonk
P["p12"] = svg("#d8f0d0", hall() + mon8("lurk", 120, 590, .62, "upset") + mon8("snag", 270, 590, .5, "upset") + mon8("bonk", 450, 590, .7, "happy", tooth=True)
    + bubble(200, 120, "We are sorry.", 30, "left"))

# p13 looser and looser — Pop! the tooth is out; Jupe, Lurk and Snag cheer
P["p13"] = svg("#e8f4ff", partyroom() + mon8("bonk", 300, 590, .75, "surprised", hands=UP_R) + flying_tooth(390, 210) + soundword(150, 160, "Pop!", 60)
    + mon8("jupe", 90, 590, .45, "happy", hands=UP_L) + mon8("lurk", 470, 590, .45, "happy", hands=UP_R) + mon8("snag", 560, 590, .4, "happy", hands=UP_L))

# p14 "Is this party for me?" "It is for you and for me — I have a loose tooth, too!"
P["p14"] = svg("#e8f4ff", partyroom() + table(300, 590, 260, 150, "#ffd23f") + balloons([(250, 150, "#ff5fa2"), (350, 130, "#7c4dff")], strings_to=(300, 414)) + cake(300, 416, .55)
    + mon8("bonk", 90, 590, .58, "happy") + mon8("jupe", 515, 590, .58, "proud", hands=((-80, -100), (20, -240)), tooth=True))

save("bonks-loose-tooth", P)

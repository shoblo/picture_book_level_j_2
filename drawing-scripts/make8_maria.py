"""Maria Joins the Team — new pictures for Picture books 8th.
Maria is a new roster girl (dark hair in a bun, red-and-white team shirt with a navy cap); her brother Luis is
roster Leo; the coach is roster Ben in a navy cap with a whistle; Mum and Dad are roster Aunt and Dad; Amos is
roster Jack.  The baseball props (glove, ball, bat, whistle, clipboard, calendar, party card, bench, stands)
are borrowed from make8_carlos.py, but every scene is laid out afresh.
Moving parts: eyes blink, the ball and balloon bob, the moon and stars twinkle."""
from b8lib import *
import kids as KD

ROSTER["maria"] = (KD.P(style="bun", hair="#2b1a10", shirt="#7c4dff"), "#d9a066", dict(shirt="#7c4dff", pants="#3f6fb5", shoes="#ff5fa2"))
_c = borrow8("make8_carlos.py", ["cap", "glove", "ball", "whistle", "clipboard", "bat", "bench", "stands", "partycard", "calendar", "park"])
cap, glove, ball, whistle, clipboard, bat, bench, stands, partycard, calendar, park = (_c[n] for n in
    ("cap", "glove", "ball", "whistle", "clipboard", "bat", "bench", "stands", "partycard", "calendar", "park"))

bed8 = borrow8("make8_baddream.py", ["bed8"])["bed8"]

HR, HL, UP = (92, -226), (-92, -226), (128, -478)
TEAM = dict(shirt="#ef4b3c", pants="#f4f4f4", shoes="#24407a")
NAVY = "#24407a"

def team_shirt():
    """white team number on the chest (body coordinates)"""
    return text(0, -290, "7", 60, "#fff")

def maria(x, y, s=.5, expr="happy", over="", wave=False, team=False):
    return person("maria", x, y, s, expr=expr, over=(team_shirt() if team else "") + over, wave=wave,
                  hat=cap(NAVY) if team else "", colors=TEAM if team else None)

def luis(x, y, s=.56, expr="happy", over="", wave=False):
    return person("leo", x, y, s, expr=expr, over=over, wave=wave, colors=dict(shirt="#3fbf7f"))

def coach(x, y, s=.62, expr="happy", over="", wave=False):
    return person("ben", x, y, s, expr=expr, over=whistle() + over, wave=wave, hat=cap(NAVY), colors=dict(shirt=NAVY, pants="#9aa3ad"))

def amos(x, y, s=.5, expr="happy", over="", wave=False):
    return person("jack", x, y, s, expr=expr, over=over, wave=wave, colors=dict(shirt="#7cc7ff"))

def yard(sky="#d8f2ff"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + sun(520, 80, 38) + cloud(150, 90, .8)
            + f'<path d="M-10 400 Q300 370 610 400 V610 H-10 Z" fill="#8bd46a" {O}/>'
            + "".join(f'<path d="M{x} 400 V330 l12 -16 l12 16 V400" fill="#fff" stroke="{K}" stroke-width="4"/>' for x in range(0, 600, 60) if x < 140 or x > 460))

P = {}
# cover: Maria in her team uniform with a bat on her shoulder
P["cover"] = svg("#cfeeff", park() + maria(300, 590, .72, team=True, over=bat(*HR)) + part("bob", ball(470, 220, 26)))

# p3 Maria likes to play baseball; she plays catch with her brother Luis (the ball is in the air between them)
P["p3"] = svg("#d8f2ff", yard() + maria(130, 590, .5, over=glove(*HR, .8)) + luis(470, 590, .55, wave=True)
    + part("bob", ball(300, 230, 18)) + f'<path d="M560 120 Q430 100 330 220" fill="none" stroke="#9aa3ad" stroke-width="4" stroke-dasharray="10 10"/>')

# p4 the coach asks Maria to join the team: "We play at four o'clock on Tuesdays"
sign = f'<rect x="60" y="80" width="220" height="150" rx="10" fill="#fff" {O}/>' + text(170, 130, "TUESDAY", 30, NAVY) + clockface(170, 180, 38, h=4, m=0)
P["p4"] = svg("#cfeeff", park() + sign + coach(400, 590, .66, over=clipboard(-92, -226)) + maria(190, 590, .48, expr="excited"))

# p5 "Mom, I really want to play. Can I?" Mom says yes and they race home to tell Dad (Dad waves from the door)
door = f'<clipPath id="door"><rect x="470" y="300" width="70" height="110"/></clipPath>'
home = (f'<rect x="400" y="250" width="200" height="160" fill="#ffd27a" {O}/><path d="M380 252 L500 160 L620 252 Z" fill="#ef6f6c" {O}/>'
        + f'<rect x="470" y="300" width="70" height="110" fill="#5a3a24" {O4}/>' + door + f'<g clip-path="url(#door)">{bust("dad", 505, 345, .3, expr="happy")}</g>')
P["p5"] = svg("#d8f2ff", f'<rect width="600" height="600" fill="#d8f2ff"/>' + cloud(150, 80, .8) + f'<path d="M-10 410 H610 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + f'<path d="M520 410 L300 610 H420 L560 410 Z" fill="#d9b47a" {O4}/>' + home + runkid("maria", 230, 600, .5) + person("aunt", 90, 600, .6, wave=True))

# p6 Maria wears her mitt to bed; she gets up for school and the mitt is still on (morning sun at the window)
bedwin = f'<rect x="60" y="70" width="160" height="140" rx="10" fill="#fff2b0" {O}/>' + sun(140, 140, 28) + f'<path d="M140 70 V210 M60 140 H220" stroke="{K}" stroke-width="6"/>'
sit = f'<clipPath id="sit"><rect width="600" height="420"/></clipPath><g clip-path="url(#sit)">{bust("maria", 320, 330, .55, expr="sleepy")}</g>'
P["p6"] = svg("#ffe9d6", f'<rect width="600" height="600" fill="#ffe9d6"/>' + bedwin + f'<rect y="470" width="600" height="130" fill="#b98ad9"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + bed8(330, 590, 420, quilt="#ffb627", check="#ff8a1f", front=False) + sit + bed8(330, 590, 420, quilt="#ffb627", check="#ff8a1f")
    + glove(420, 440, .9) + part("drift", text(470, 270, "Yawn!", 36, "#7c4dff")))

# p7 at school, Amos gives Maria a note asking her to come to his birthday party
board = f'<rect x="60" y="60" width="480" height="230" fill="#2f6b4f" stroke="#a0683a" stroke-width="16"/>' + text(300, 170, "A B C", 70, "#fff")
P["p7"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + board + f'<rect y="470" width="600" height="130" fill="#e0b47a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + amos(400, 590, .56, over=partycard(HL[0] - 30, HL[1] - 40, 1.1, -8)) + maria(170, 590, .52, expr="smile"))

# p8 "Oh, no! I can't come — I have a big game that day.  Maybe I could come to your party instead."
cal = f'<rect x="330" y="80" width="220" height="200" fill="#fff" {O}/>' + calendar(340, 90)
P["p8"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + cal + f'<rect y="470" width="600" height="130" fill="#e0b47a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
    + maria(160, 590, .54, expr="sad", over=partycard(*HR, 1)) + amos(450, 590, .5, expr="smile"))

# p9 Maria asks the coach that night; "You can miss the game, but the team will not have a shortstop"
lamp_ = f'<rect x="510" y="160" width="14" height="300" fill="#3d4651" {O4}/><path d="M486 160 h62 l-12 -30 h-38 Z" fill="#3d4651" {O4}/><path d="M492 160 L440 470 H600 L540 160 Z" fill="#fff2b0" opacity=".35"/>'
P["p9"] = svg("#24306a", f'<rect width="600" height="600" fill="#24306a"/>' + stars([(60, 60, 1), (200, 100, .7), (330, 50, .8)]) + part("twinkle", moon(420, 90, 32))
    + f'<path d="M-10 440 Q300 420 610 440 V610 H-10 Z" fill="#3f7a4a" {O}/>' + lamp_ + coach(380, 590, .64, expr="smile") + maria(160, 590, .5, expr="sorry", team=True))

# p10 "I should not miss the game. The team needs me." — Maria at shortstop, crouched and ready, teammates behind
base = lambda x, y: f'<rect x="{x - 22}" y="{y - 10}" width="44" height="20" fill="#fff" {O4}/>'
P["p10"] = svg("#cfeeff", park() + f'<path d="M80 600 L300 400 L520 600 Z" fill="#d9b47a" {O4}/>' + base(300, 420) + base(170, 520) + base(430, 520)
    + person("kai", 120, 470, .3, colors=TEAM, hat=cap(NAVY)) + person("zoe", 480, 470, .3, colors=TEAM, hat=cap(NAVY))
    + maria(300, 600, .58, expr="smile", team=True, over=glove(*HL, .9, flip=True)))

# p11 the day of the big game: all Maria's family comes to watch (Mum, Dad, Luis and Grandpa in the front row)
fam = "".join(bust(w, x, 200, .42, expr="happy") for w, x in (("aunt", 110), ("dad", 240), ("leo", 370), ("grandpa", 500)))
P["p11"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + sun(80, 60, 30)
    + f'<rect x="-10" y="120" width="620" height="200" fill="#9aa3ad" {O4}/>' + fam + f'<rect x="-10" y="250" width="620" height="70" fill="#c9ced6" {O}/>'
    + text(300, 300, "GO MARIA!", 40, "#ef4b3c") + f'<path d="M-10 320 H610 V610 H-10 Z" fill="#8bd46a" {O}/>' + maria(300, 600, .52, team=True, expr="excited", over=bat(*HR)))

# p12 after the game, Amos brings Maria a balloon — and cake, too!
P["p12"] = svg("#fff4d6", park("#fff4d6") + bench(300, 590, 520) + cake(300, 470, .6, candles=0, flames=False)
    + amos(120, 590, .52, wave=True) + balloons([(150, 120, "#ff5fa2")], strings_to=(120 + UP[0] * .52, 590 + UP[1] * .52))
    + maria(470, 590, .52, team=True, expr="excited"))

save("maria-joins-the-team", P)

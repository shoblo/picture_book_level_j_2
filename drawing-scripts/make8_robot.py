"""Rude Robot — new pictures for Picture books 8th.
Rob is roster Kai in a blue-and-white striped T-shirt; Bott is a new robot drawn here: a boxy mint-green robot
with a square head, round screen eyes, a grille mouth, a red bulb antenna, a dial on his chest and tube arms
and legs (nothing like the book's robot).  Grandma is b6lib's granny; the friends are roster Sam, Mia and Zoe.
Moving parts: eyes blink, the antenna bulb twinkles, Bott's arm waves (tilt), BURP! drifts, the cake candles
twinkle, balloons and the heart bob."""
from b8lib import *

HR, HL, UP = (92, -226), (-92, -226), (128, -478)
MINT, MINT2 = "#7fd6c2", "#4fb8a2"
ROB = dict(shirt="#2f9be1", pants="#3d4b5c", shoes="#ef4b3c")

def stripes():
    return "".join(f'<path d="M-50 {y} H50" stroke="#fff" stroke-width="11"/>' for y in (-350, -312, -274))

def rob(x, y, s=.55, expr="happy", over="", wave=False):
    return person("kai", x, y, s, expr=expr, over=stripes() + over, wave=wave, colors=ROB)

def friend(who, x, y, s=.5, expr="happy", over="", wave=False):
    return person(who, x, y, s, expr=expr, over=over, wave=wave)

def tube(d, w=26):
    return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{w + 10}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#b8c0ca" stroke-width="{w}" stroke-linecap="round"/>'

def bott(x, y, s=.55, expr="happy", arms="down", held="", sit=False):
    """Bott the robot, feet at x,y (about the height of a kid at the same s); arms: down, wave, out, napkin, up"""
    eyes = {"happy": f'<circle cx="-36" cy="-410" r="18" fill="#ffe14d" {O4}/><circle cx="36" cy="-410" r="18" fill="#ffe14d" {O4}/><circle cx="-36" cy="-410" r="7" fill="{K}"/><circle cx="36" cy="-410" r="7" fill="{K}"/>',
            "rude": f'<rect x="-56" y="-418" width="40" height="12" rx="4" fill="#ffe14d" {O4}/><rect x="16" y="-418" width="40" height="12" rx="4" fill="#ffe14d" {O4}/>',
            "blank": f'<circle cx="-36" cy="-410" r="10" fill="#ffe14d" {O4}/><circle cx="36" cy="-410" r="10" fill="#ffe14d" {O4}/>',
            "burp": f'<circle cx="-36" cy="-412" r="18" fill="#ffe14d" {O4}/><circle cx="36" cy="-412" r="18" fill="#ffe14d" {O4}/><path d="M-48 -414 h24 M24 -414 h24" stroke="{K}" stroke-width="6"/>'}[expr if expr in ("rude", "blank", "burp") else "happy"]
    mouth = {"happy": f'<path d="M-40 -372 Q0 -346 40 -372" fill="none" stroke="{K}" stroke-width="7" stroke-linecap="round"/>',
             "rude": f'<path d="M-30 -364 H30" stroke="{K}" stroke-width="7" stroke-linecap="round"/>',
             "blank": f'<rect x="-34" y="-372" width="68" height="16" rx="4" fill="#3d4651"/>' + "".join(f'<path d="M{k} -372 v16" stroke="#b8c0ca" stroke-width="3"/>' for k in (-18, 0, 18)),
             "burp": f'<ellipse cx="0" cy="-362" rx="24" ry="16" fill="#3d4651" {O4}/>'}[expr if expr in ("rude", "blank", "burp") else "happy"]
    A = {"down": (tube("M-74 -300 Q-100 -260 -92 -226"), tube("M74 -300 Q100 -260 92 -226")),
         "wave": (tube("M-74 -300 Q-100 -260 -92 -226"), part("tilt", tube("M74 -300 Q120 -380 128 -470") + f'<circle cx="128" cy="-478" r="22" fill="#b8c0ca" {O4}/>', "0% 100%")),
         "out": (tube("M-74 -300 Q-130 -300 -150 -270"), tube("M74 -300 Q130 -300 150 -270")),
         "up": (tube("M-74 -300 Q-120 -380 -128 -470"), tube("M74 -300 Q120 -380 128 -470"))}[arms]
    hands = {"down": ((-92, -226), (92, -226)), "wave": ((-92, -226),), "out": ((-150, -270), (150, -270)), "up": ((-128, -470), (128, -470))}[arms]
    claws = "".join(f'<circle cx="{hx}" cy="{hy}" r="20" fill="#b8c0ca" {O4}/>' for hx, hy in hands)
    if sit:
        legs = tube("M-40 -170 V-120 H70 V-40", 30) + tube("M40 -170 V-130 H130 V-40", 30) + f'<rect x="44" y="-44" width="52" height="30" rx="8" fill="{MINT2}" {O4}/><rect x="104" y="-44" width="52" height="30" rx="8" fill="{MINT2}" {O4}/>'
    else:
        legs = tube("M-40 -170 V-30", 30) + tube("M40 -170 V-30", 30) + f'<rect x="-76" y="-34" width="64" height="34" rx="8" fill="{MINT2}" {O4}/><rect x="12" y="-34" width="64" height="34" rx="8" fill="{MINT2}" {O4}/>'
    body = (legs + A[0] + A[1]
            + f'<rect x="-78" y="-330" width="156" height="170" rx="22" fill="{MINT}" {O}/><circle cx="0" cy="-262" r="30" fill="#fff" {O4}/><path d="M0 -262 L16 -276" stroke="#ef3b2c" stroke-width="6" stroke-linecap="round"/>'
            + "".join(f'<circle cx="{cx}" cy="-196" r="8" fill="{c}" {O4}/>' for cx, c in ((-36, "#ef4b3c"), (0, "#ffd23f"), (36, "#2f9be1")))
            + f'<rect x="-22" y="-344" width="44" height="20" fill="#b8c0ca" {O4}/>'
            + f'<path d="M0 -470 V-510" stroke="{K}" stroke-width="7"/>' + part("twinkle", f'<circle cx="0" cy="-520" r="14" fill="#ef3b2c" {O4}/>')
            + f'<rect x="-86" y="-470" width="172" height="130" rx="26" fill="{MINT}" {O}/><rect x="-102" y="-430" width="18" height="50" rx="6" fill="{MINT2}" {O4}/><rect x="84" y="-430" width="18" height="50" rx="6" fill="{MINT2}" {O4}/>'
            + part("blink", eyes) + mouth + claws + held)
    return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'

def burp(x, y, size=44):
    return part("drift", soundword(x, y, "BURP!", size, "#b6f06a", -6, "#7c4dff"))

def room(wall="#fff1e8", floor="#c9a77a"):
    return f'<rect width="600" height="600" fill="{wall}"/><rect y="470" width="600" height="130" fill="{floor}"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'

def bigbox(x, y):
    """a huge open present box, bottom-centre x,y"""
    return (f'<rect x="{x - 130}" y="{y - 180}" width="260" height="180" fill="#ff5fa2" {O}/><path d="M{x} {y - 180} V{y}" stroke="#ffd23f" stroke-width="26"/>'
            + f'<path d="M{x - 130} {y - 180} L{x - 190} {y - 250} L{x - 150} {y - 270} L{x - 110} {y - 180} Z" fill="#ff8fb8" {O4}/><path d="M{x + 130} {y - 180} L{x + 190} {y - 250} L{x + 150} {y - 270} L{x + 110} {y - 180} Z" fill="#ff8fb8" {O4}/>')

def battery(x, y, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-20" y="-40" width="40" height="80" rx="6" fill="#ffd23f" {O4}/><rect x="-20" y="-40" width="40" height="30" fill="#3d4651" {O4}/><rect x="-8" y="-50" width="16" height="10" fill="#b8c0ca" {O4}/></g>'

def sofa_(x=300, y=470, w=440, c="#ef6f6c"):
    return f'<rect x="{x - w / 2}" y="{y - 210}" width="{w}" height="140" rx="30" fill="{c}" {O}/>'

def sofa_front(x=300, y=470, w=440, c="#ef6f6c", c2="#d95654"):
    return (f'<rect x="{x - w / 2 + 20}" y="{y - 110}" width="{w - 40}" height="70" rx="14" fill="{c2}" {O}/><rect x="{x - w / 2 - 20}" y="{y - 150}" width="60" height="140" rx="22" fill="{c}" {O}/>'
            f'<rect x="{x + w / 2 - 40}" y="{y - 150}" width="60" height="140" rx="22" fill="{c}" {O}/>')

def rob_seated(x, y, s, expr="happy"):
    """Rob sitting on the sofa: his whole figure cut off at the seat line y"""
    cid = f"rs{x}"
    return f'<clipPath id="{cid}"><rect width="600" height="{y}"/></clipPath><g clip-path="url(#{cid})">{rob(x, y + 190 * s, s, expr=expr)}</g>'

def granny_seated(x, y, s, over=""):
    cid = f"gs{x}"
    return f'<clipPath id="{cid}"><rect width="600" height="{y}"/></clipPath><g clip-path="url(#{cid})">{granny(x, y + 190 * s, s, over=over)}</g>'

def park():
    return (f'<rect width="600" height="600" fill="#d8f2ff"/>' + sun(520, 80, 34) + tree(90, 420, .9)
            + f'<path d="M-10 420 Q300 400 610 420 V610 H-10 Z" fill="#8bd46a" {O}/>')

P = {}
# cover: Rob puts his arm round his new robot friend Bott
P["cover"] = svg("#fff1e8", room() + bott(380, 590, .66, "happy", "wave") + rob(220, 590, .62, wave=False))

# p3 Rob opens his huge birthday present: "A talking robot! I'll name you Bott!"
P["p3"] = svg("#fff1e8", room("#fff1e8", "#e0b47a") + cake(500, 470, .55, candles=6) + bott(300, 470, .5, "happy", "up") + bigbox(300, 590)
    + rob(110, 590, .55, expr="excited", wave=True) + balloons([(470, 110, "#ff5fa2"), (530, 140, "#2f9be1")], strings_to=(500, 330)))

# p4 Rob takes Bott to meet his friends, but one by one they stop playing with Bott (they walk off)
P["p4"] = svg("#d8f2ff", park() + bott(150, 590, .5, "rude", "down") + rob(270, 590, .5, expr="sad") + runkid("sam", 420, 600, .42) + runkid("zoe", 530, 600, .4))

# p5 Bott is rude: he never says hello or please or thank you (he grabs the last sandwich at the picnic)
picnic_ = f'<rect x="120" y="440" width="380" height="24" fill="#ef4b3c" {O}/>' + "".join(f'<path d="M{x} 456 l-12 140 M{x + 20} 456 l12 140" stroke="#a0683a" stroke-width="10"/>' for x in (160, 430))
P["p5"] = svg("#d8f2ff", park() + friend("mia", 130, 590, .48, expr="mad") + friend("sam", 470, 590, .5, expr="mad") + picnic_
    + bott(300, 590, .52, "rude", "out", held=f'<path d="M110 -290 L190 -290 L150 -250 Z" fill="#f2c46a" {O4}/>'))

# p6 Bott sits like a big tin can when Grandma comes to visit: "You should say Nice to meet you"
P["p6"] = svg("#fff1e8", room("#e8f4ff") + sofa_(380, 470, 300, "#7c4dff") + sofa_front(380, 470, 300, "#7c4dff", "#6236d9") + bott(360, 446, .45, "blank", "down", sit=True)
    + granny(110, 590, .58, wave=True) + rob(240, 590, .5, expr="sad"))

# p7 "Being rude isn't cool. A robot can learn anything, so you can learn good manners"
P["p7"] = svg("#fff1e8", room("#e8f4ff") + sofa_(400, 470, 300, "#7c4dff") + sofa_front(400, 470, 300, "#7c4dff", "#6236d9") + bott(380, 446, .45, "blank", "down", sit=True)
    + rob(170, 590, .62, expr="sorry", wave=True))

# p8 Bott nods and burps. "Say excuse me when you burp." "Excuse me." "Good job!"
P["p8"] = svg("#fff1e8", room() + bott(380, 590, .6, "burp", "down") + burp(470, 120) + rob(170, 590, .6, expr="happy", wave=True))

# p9 Rob gives Bott a new battery. "Do I say excuse me?" "No, you say thank you when a person helps you."
tools = f'<path d="M380 570 l80 -10" stroke="{K}" stroke-width="12" stroke-linecap="round"/><path d="M380 570 l80 -10" stroke="#ef4b3c" stroke-width="6" stroke-linecap="round"/>' + battery(500, 560, 80)
P["p9"] = svg("#e8f4ff", room("#e8f4ff", "#b8c0ca") + tools + rob(180, 590, .6, over=battery(HR[0] + 10, HR[1] - 30)) + bott(400, 590, .58, "happy", "out"))

# p10 Bott burps again and nods; he learns when to say hello and please and thank you. "This is easy!"
P["p10"] = svg("#fff1e8", room() + bott(300, 590, .66, "happy", "wave") + bubble(470, 110, "Hello!", 40) + rob(110, 590, .5, expr="excited"))

# p11 soon Bott opens doors, uses his napkin and waits his turn to talk: "Bott is so cool!"
tbl = table(300, 600, 520, 160, "#ffd27a") + pizza(300, 440, .5) + f'<path d="M380 440 l30 -30 l20 20 Z" fill="#fff" {O4}/>'
P["p11"] = svg("#e8f4ff", room("#e8f4ff") + f'<clipPath id="tb"><rect width="600" height="440"/></clipPath><g clip-path="url(#tb)">{bust("sam", 120, 330, .5)}{bust("zoe", 480, 330, .5, expr="excited")}</g>'
    + bott(300, 500, .42, "happy", "down", held=f'<path d="M-40 -230 h80 l-10 60 h-60 Z" fill="#fff" {O4}/>') + tbl)

# p12 "You're the best robot in the world," says Grandma. "Thank you," says Bott — as he burps. "And excuse me."
cookies = "".join(f'<circle cx="{x}" cy="508" r="16" fill="#d9a066" {O4}/><circle cx="{x - 4}" cy="504" r="3" fill="#5a3a24"/>' for x in (270, 310, 350))
P["p12"] = svg("#fff1e8", room() + sofa_(300, 470, 520, "#ef6f6c") + granny_seated(150, 360, .5) + rob_seated(450, 360, .46)
    + sofa_front(300, 470, 520) + bott(280, 446, .45, "burp", "down", sit=True) + f'<ellipse cx="310" cy="520" rx="120" ry="22" fill="#cfeaff" {O}/>' + cookies + burp(300, 110, 40)
    + part("bob", f'<path d="M150 120 c-20 -30 -60 -10 -40 20 l40 36 l40 -36 c20 -30 -20 -50 -40 -20 Z" fill="#ff5f7f" {O4}/>'))

save("rude-robot", P)

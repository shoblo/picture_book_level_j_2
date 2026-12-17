"""Long Ago and Today — new pictures for Picture books 8th.
Adam (roster Billy, in round glasses and a teal T-shirt) asks his great-grandma (the b6lib granny, with a pearl
necklace) about long ago.  Every question shows Adam with something of today (TV, a plane overhead, a video game,
plastic bricks); every answer shows Great-Grandma remembering, with her young self (roster Zoe in a smocked
dress and hair ribbon) in a sepia memory cloud: the radio, a steam train, a checkers board, wooden blocks.
Moving parts: eyes blink, memory clouds bob, the plane drifts, the train smoke drifts, the TV screen twinkles."""
from b8lib import *
import vehicles as V

HR, HL = (92, -226), (-92, -226)
ADAM = dict(shirt="#2fc4b0", pants="#3d4b5c", shoes="#ef4b3c")
SEPIA = "#f2e2c4"

def specs():
    return f'<circle cx="-36" cy="-6" r="26" fill="none" stroke="{K}" stroke-width="7"/><circle cx="36" cy="-6" r="26" fill="none" stroke="{K}" stroke-width="7"/><path d="M-10 -8 H10" stroke="{K}" stroke-width="6"/>'

def adam(x, y, s=.5, expr="happy", over="", wave=False):
    return person("billy", x, y, s, expr=expr, over=over, wave=wave, hat=specs(), colors=ADAM)

def adam_bust(x, y, s=.5, expr="happy"):
    return bust("billy", x, y, s, expr=expr, hat=specs())

def gran(x, y, s=.6, expr="smile", over="", wave=False):
    pearls = "".join(f'<circle cx="{px}" cy="{py}" r="9" fill="#fff6e8" {O4}/>' for px, py in ((-36, -382), (-18, -372), (0, -368), (18, -372), (36, -382)))
    return granny(x, y, s, expr=expr, wave=wave, over=pearls + over)

def young(x, y, s=.4, expr="happy", over=""):
    ribbon = f'<g transform="translate(60 -80)"><path d="M0 0 L-24 -16 V16 Z M0 0 L24 -16 V16 Z" fill="#ff8fb1" {O4}/></g>'
    return person("zoe", x, y, s, expr=expr, over=over, hat=ribbon, colors=dict(shirt="#d9b8e8", pants="#d9b8e8", shoes="#6e4a2a"))

def memory(x, y, w, h, inner, tail):
    """a sepia memory cloud w x h centred x,y, its dots trailing to tail (the rememberer's head);
    the picture inside is cut to the cloud's oval and tinted old-photo brown"""
    cid = f"mem{int(x)}{int(y)}"
    oval = f'<ellipse cx="{x}" cy="{y}" rx="{w / 2 + w * .08:.0f}" ry="{h / 2 + h * .08:.0f}"/>'
    body = f'<rect x="{x - w}" y="{y - h}" width="{2 * w}" height="{2 * h}" fill="{SEPIA}"/>' + inner + f'<rect x="{x - w}" y="{y - h}" width="{2 * w}" height="{2 * h}" fill="#c89a5a" opacity=".22"/>'
    return thought(x, y, w, h, f'<clipPath id="{cid}">{oval}</clipPath><g clip-path="url(#{cid})">{body}</g>', tail)

def home(wall="#eef0ff", floor="#c9a77a"):
    return (f'<rect width="600" height="600" fill="{wall}"/>' + "".join(f'<path d="M{x} 0 V470" stroke="#dde0f6" stroke-width="16"/>' for x in range(40, 600, 80))
            + f'<rect y="470" width="600" height="130" fill="{floor}"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>')

def tv(x, y, w=180):
    return (f'<rect x="{x - w / 2}" y="{y - 130}" width="{w}" height="120" rx="12" fill="#3d4651" {O}/>' + part("twinkle", f'<rect x="{x - w / 2 + 12}" y="{y - 118}" width="{w - 24}" height="96" rx="6" fill="#7cc7ff"/>')
            + f'<circle cx="{x - 20}" cy="{y - 72}" r="16" fill="#ffd23f"/><rect x="{x - 30}" y="{y - 10}" width="60" height="14" fill="#3d4651" {O4}/>')

def radio(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 0 V-110 Q-60 -170 0 -170 Q60 -170 60 -110 V0 Z" fill="#c98a4b" {O}/>'
            + "".join(f'<path d="M{dx} -140 V-60" stroke="#7a4a22" stroke-width="6"/>' for dx in (-30, -15, 0, 15, 30))
            + "".join(f'<circle cx="{dx}" cy="-30" r="9" fill="#f2e2c4" {O4}/>' for dx in (-25, 0, 25)) + '</g>')

def notes_(x, y):
    return f'<path d="M{x} {y} v-36 l20 -6 v34" fill="none" stroke="{K}" stroke-width="4"/><ellipse cx="{x - 6}" cy="{y}" rx="8" ry="6" fill="{K}"/><ellipse cx="{x + 14}" cy="{y - 6}" rx="8" ry="6" fill="{K}"/>'

def train(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-120" y="-90" width="150" height="70" rx="10" fill="#5a3a2a" {O}/><rect x="30" y="-130" width="80" height="110" fill="#5a3a2a" {O}/>'
            f'<rect x="44" y="-118" width="50" height="40" fill="#f2e2c4" {O4}/><rect x="-90" y="-140" width="30" height="50" fill="#5a3a2a" {O4}/>'
            + "".join(f'<circle cx="{wx}" cy="-16" r="20" fill="#3a2a20" {O4}/>' for wx in (-90, -30, 70))
            + part("drift", f'<circle cx="-76" cy="-170" r="20" fill="#fff" {O4}/><circle cx="-50" cy="-200" r="14" fill="#fff" {O4}/>') + '</g>')

def board(x, y, w=160):
    cells = "".join(f'<rect x="{x - w / 2 + i * w / 6:.0f}" y="{y - w / 6 * (j + 1) * .5:.0f}" width="{w / 6:.0f}" height="{w / 12:.0f}" fill="{K if (i + j) % 2 else "#fff"}"/>' for i in range(6) for j in range(3))
    return f'<g>{cells}</g>' + "".join(f'<ellipse cx="{x - w / 2 + cx}" cy="{y - cy}" rx="9" ry="5" fill="{c}" {O4}/>' for cx, cy, c in ((20, 10, "#ef4b3c"), (70, 30, "#ef4b3c"), (110, 20, "#f2e2c4"), (140, 40, "#f2e2c4")))

def blocks(x, y, wooden=True):
    cs = ("#c98a4b", "#a8743f", "#d9a066") if wooden else ("#ef4b3c", "#2f9be1", "#ffd23f")
    g = "".join(f'<rect x="{x + i * 44}" y="{y - (j + 1) * 34}" width="44" height="34" fill="{cs[(i + j) % 3]}" {O4}/>' for j in range(3) for i in range(3 - j))
    if not wooden:
        g += "".join(f'<rect x="{x + i * 44 + 8}" y="{y - (j + 1) * 34 - 8}" width="10" height="8" fill="{cs[(i + j) % 3]}" {O4}/><rect x="{x + i * 44 + 26}" y="{y - (j + 1) * 34 - 8}" width="10" height="8" fill="{cs[(i + j) % 3]}" {O4}/>' for j in range(3) for i in range(3 - j))
    return g

def gamepad(hx, hy):
    return f'<rect x="{hx - 40}" y="{hy - 20}" width="80" height="40" rx="18" fill="#3d4651" {O4}/><circle cx="{hx + 18}" cy="{hy}" r="7" fill="#ef4b3c"/><path d="M{hx - 26} {hy} h18 M{hx - 17} {hy - 9} v18" stroke="#fff" stroke-width="4"/>'

def album(hx, hy):
    return f'<rect x="{hx - 70}" y="{hy - 80}" width="120" height="100" rx="8" fill="#a0683a" {O}/>' + text(hx - 10, hy - 30, "Photos", 20, "#fff")

P = {}
# cover: Great-Grandma and Adam look at the photo album; her young self plays checkers in the memory cloud
P["cover"] = svg("#eef0ff", home() + gran(390, 590, .62, over=album(*HL)) + adam(180, 590, .52) + memory(300, 135, 380, 180, board(260, 190) + young(400, 230, .2), (360, 290)))

# p3 "Great-Grandma, what was it like long ago, when you were young like me?" (milk and cookies)
table_ = f'<rect x="80" y="430" width="440" height="40" rx="10" fill="#c98a4b" {O}/><rect x="110" y="470" width="20" height="120" fill="#a0683a" {O4}/><rect x="470" y="470" width="20" height="120" fill="#a0683a" {O4}/>'
cookies = "".join(f'<ellipse cx="{cx}" cy="424" rx="24" ry="10" fill="#d9a066" {O4}/>' for cx in (260, 300, 340)) + f'<rect x="180" y="370" width="36" height="56" rx="6" fill="#fff" {O4}/><rect x="380" y="370" width="36" height="56" rx="6" fill="#fff" {O4}/>'
P["p3"] = svg("#eef0ff", home() + adam_bust(160, 330, .55) + gran(430, 590, .62) + table_ + cookies + part("bob", text(160, 170, "?", 70, "#7c4dff")))

# p4 did you watch TV long ago? (Adam on the armchair with popcorn in front of the TV)
P["p4"] = svg("#eef0ff", home() + tv(450, 470, 220) + f'<rect x="390" y="470" width="120" height="110" fill="#a0683a" {O4}/>' + armchair(170, 520, .8, "#8ad45a", "#5aa93a")
    + adam_bust(170, 330, .5) + f'<path d="M140 420 H220 L210 460 H150 Z" fill="#ffd23f" {O4}/>' + "".join(f'<circle cx="{px}" cy="416" r="9" fill="#fff" {O4}/>' for px in (160, 180, 200)))

# p5 "No, dear Adam, we did not have TV. I listened to the radio when I was young like you."
P["p5"] = svg("#eef0ff", home() + adam(70, 590, .42) + gran(190, 590, .6) + memory(400, 250, 240, 260, radio(360, 370, .75) + young(450, 380, .24) + notes_(350, 180), (230, 300)))

# p6 did you fly in an airplane long ago? (Adam's arms out like wings, a plane in the sky outside)
window = f'<rect x="300" y="80" width="260" height="260" fill="#cfeeff" {O}/>' + cloud(380, 150, .5) + part("drift", V.plane(450, 230, .35)) + f'<path d="M430 80 V340 M300 210 H560" stroke="{K}" stroke-width="6"/>'
P["p6"] = svg("#eef0ff", home() + window + adam(160, 590, .55, over=f'<path d="M-60 -330 L-170 -360 M60 -330 L170 -360" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M-60 -330 L-170 -360 M60 -330 L170 -360" stroke="#2fc4b0" stroke-width="22" stroke-linecap="round"/>'))

# p7 "No, dear Adam, we did not fly in airplanes. I rode on a train when I was young like you."
P["p7"] = svg("#eef0ff", home() + gran(110, 590, .6) + memory(350, 250, 300, 270, f'<rect x="180" y="330" width="400" height="10" fill="#7a5a3a"/>' + train(330, 330, .75) + young(400, 300, .17), (140, 310)))

# p8 did you play video games long ago?
screen = f'<rect x="280" y="160" width="260" height="190" rx="14" fill="#3d4651" {O}/><rect x="296" y="176" width="228" height="158" fill="#2b2b5a"/><rect x="330" y="290" width="160" height="16" fill="#3fbf7f"/>' + part("bob", f'<rect x="400" y="250" width="26" height="40" rx="4" fill="#ffd23f"/>') + stars([(330, 200, .5), (480, 210, .5)])
P["p8"] = svg("#eef0ff", home() + screen + adam(160, 590, .55, over=gamepad(0, -230)))

# p9 "No, dear Adam, we did not have video games. I played board games when I was young like you."
P["p9"] = svg("#eef0ff", home() + adam(70, 590, .42) + gran(190, 590, .6) + memory(400, 250, 240, 260, board(375, 320, 150) + young(455, 300, .21), (230, 300)))

# p10 did you have plastic toys long ago? (a tower of bright plastic bricks)
P["p10"] = svg("#eef0ff", home() + blocks(320, 560, wooden=False) + blocks(420, 560, wooden=False) + adam(180, 590, .55))

# p11 "No, dear Adam, we did not have plastic toys. I played with wooden toys when I was young like you."
P["p11"] = svg("#eef0ff", home() + gran(120, 590, .6) + memory(360, 250, 290, 270, blocks(300, 350) + young(430, 360, .25), (150, 310)))

# p12 "Great-Grandma, were you happy when you were young like me?" (she waters her flowers by the window)
can_ = f'<g transform="translate(92 -226) rotate(30)"><rect x="-10" y="-30" width="80" height="60" rx="12" fill="#7cc7ff" {O}/><path d="M70 -20 L120 -50" stroke="{K}" stroke-width="12" stroke-linecap="round"/></g>'
pots_ = "".join(f'<path d="M{px - 40} 470 H{px + 40} L{px + 30} 540 H{px - 30} Z" fill="#d9774a" {O4}/>' + flower(px, 470, .5, c, 60) for px, c in ((430, "#ff5fa2"), (530, "#ffd23f")))
P["p12"] = svg("#eef0ff", home() + pots_ + gran(330, 590, .6, over=can_) + adam(130, 590, .5, expr="happy"))

# p13 "Yes, Adam, I was happy when I was young like you." (showing the photo album)
P["p13"] = svg("#fff4e6", home("#fff4e6") + sofa(300, 590, 460, "#8ad45a", "#5aa93a") + bust("billy", 200, 380, .5, hat=specs()) + granny(390, 600, .58, over=album(*HL)) + heart(300, 170, .7))

# p14 "I had a grandma who loved me just like I love you." (memory: young Great-Grandma holding her own grandma's hand)
P["p14"] = svg("#fff4e6", home("#fff4e6") + memory(330, 170, 380, 230, f'<rect x="110" y="250" width="440" height="80" fill="#c9d6a8"/>' + granny(320, 290, .25, over=f'<path d="M-80 -300 L-60 -60 H60 L80 -300 Z" fill="#e8895a" {O4}/>') + young(390, 290, .19) + sun(470, 110, 20), (150, 340))
    + gran(110, 590, .5) + adam(230, 590, .38) + heart(480, 470, .6) + heart(540, 420, .4))

save("long-ago-and-today", P)

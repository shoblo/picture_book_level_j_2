"""Mother's Day — new pictures for Picture books 7th.
Sam (roster boy, in mint pyjamas with white dots) and Dad (roster dad, in navy pyjamas with yellow stars)
sneak downstairs early and make Mom breakfast: scrambled eggs, sizzling bacon, popping toast and juice,
then a tray with a flower and a card, carried upstairs to Mom (roster mom) in bed: Happy Mother's Day!
Moving parts: eyes blink, the sun and curtains sway, toast pops (bob), the pan sizzles, steam drifts."""
from b7lib import *

DOTS = "".join(f'<circle cx="{dx}" cy="{dy}" r="7" fill="#fff"/>' for dx, dy in ((-40, -350), (10, -330), (44, -300), (-20, -290), (30, -260), (-50, -260), (-30, -160), (30, -120), (-30, -80), (30, -40)))
STARS = "".join(f'<path d="M{dx} {dy - 10} l3 7 h8 l-6 5 l2 8 l-7 -4 l-7 4 l2 -8 l-6 -5 h8 Z" fill="#ffd23f"/>' for dx, dy in ((-40, -350), (20, -330), (40, -280), (-30, -280), (-34, -170), (30, -130), (-30, -70), (30, -40)))

def sam(x, y, s=.5, expr="happy", wave=False, over=""):
    return person("sam", x, y, s, expr, wave=wave, over=DOTS + over, colors=dict(shirt="#7fe0c0", pants="#7fe0c0", shoes="#7fe0c0"))

def dad(x, y, s=.66, expr="happy", wave=False, over=""):
    return person("dad", x, y, s, expr, wave=wave, over=STARS + over, colors=dict(shirt="#24407a", pants="#24407a", shoes="#24407a"))

def kitchen(wall="#fff4c9"):
    return (f'<rect width="600" height="600" fill="{wall}"/>' + "".join(f'<rect x="{x}" y="40" width="110" height="120" rx="6" fill="#ffd27a" {O4}/>' for x in (30, 160, 360, 490))
            + f'<rect y="470" width="600" height="130" fill="#c9a77a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>')

def counter(x=300, y=600, w=580, h=120):
    return f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="#7cc7ff" {O}/><rect x="{x - w / 2 - 10}" y="{y - h - 16}" width="{w + 20}" height="20" rx="6" fill="#fff" {O}/>'

def behind_counter(content, cid, top=470):
    return cut_below(content, top, cid)

def bowl(x, y, s=1, fill="#ffd23f"):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 -40 H80 Q70 30 0 34 Q-70 30 -80 -40 Z" fill="#3fbf7f" {O}/><ellipse cx="0" cy="-40" rx="80" ry="16" fill="{fill}" {O4}/></g>'

def egg(x, y, cracked=False):
    if cracked:
        return f'<path d="M{x - 30} {y} Q{x - 30} {y - 40} {x - 6} {y - 44} L{x} {y - 30} L{x + 6} {y - 44} Q{x + 30} {y - 40} {x + 30} {y} Z" fill="#fff8ee" {O4}/>' + part("drift", f'<ellipse cx="{x}" cy="{y + 30}" rx="10" ry="14" fill="#ffd23f" {O4}/>')
    return f'<ellipse cx="{x}" cy="{y}" rx="24" ry="30" fill="#fff8ee" {O4}/>'

def pan(x, y, s=1):
    bacon = "".join(f'<path d="M{dx} -30 q12 -10 24 0 t24 0 t24 0" fill="none" stroke="{K}" stroke-width="16" stroke-linecap="round"/><path d="M{dx} -30 q12 -10 24 0 t24 0 t24 0" fill="none" stroke="#d9583a" stroke-width="9" stroke-linecap="round"/>' for dx in (-60, -50))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M100 -30 H220" stroke="{K}" stroke-width="20" stroke-linecap="round"/><ellipse cx="0" cy="-20" rx="110" ry="30" fill="#3d4b5c" {O}/>'
            f'<g transform="translate(0 6)">{bacon}</g><g transform="translate(0 26)">{bacon}</g>' + part("drift", "".join(f'<path d="M{dx} -70 q-10 -20 0 -40" fill="none" stroke="#fff" stroke-width="6"/>' for dx in (-40, 0, 40))) + '</g>')

def toaster(x, y, s=1):
    toast = lambda dx: f'<g transform="translate({dx} -150)"><path d="M-30 30 V-20 Q-34 -46 -10 -46 Q0 -56 10 -46 Q34 -46 30 -20 V30 Z" fill="#e8b468" {O4}/><path d="M-22 26 V-16 Q-24 -36 -6 -36 Q0 -44 6 -36 Q24 -36 22 -16 V26" fill="#f6dcb0"/></g>'
    return (f'<g transform="translate({x} {y}) scale({s})">' + part("bob", toast(-40) + toast(40))
            + f'<rect x="-110" y="-130" width="220" height="130" rx="40" fill="#ef3b2c" {O}/><rect x="-74" y="-136" width="60" height="16" rx="6" fill="{K}"/><rect x="14" y="-136" width="60" height="16" rx="6" fill="{K}"/>'
            f'<rect x="110" y="-80" width="20" height="40" rx="6" fill="#d7dde3" {O4}/></g>')

def jug(x, y, rot=0, s=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-40 0 V-110 Q-40 -130 -20 -130 H30 L50 -150 L40 -120 Q50 -110 50 -90 V0 Z" fill="#cfeaff" fill-opacity=".8" {O4}/>'
            f'<rect x="-36" y="-80" width="82" height="76" fill="#ff9f1c" opacity=".8"/><path d="M50 -100 Q80 -90 70 -40 Q60 -20 48 -30" fill="none" stroke="{K}" stroke-width="8"/></g>')

def cup(x, y, full=True):
    return f'<path d="M{x - 30} {y - 80} H{x + 30} L{x + 24} {y} H{x - 24} Z" fill="#fff" fill-opacity=".7" {O4}/>' + (f'<path d="M{x - 27} {y - 50} H{x + 27} L{x + 24} {y - 4} H{x - 24} Z" fill="#ff9f1c"/>' if full else "")

def tray(x, y, s=1, flower_=True):
    g = (f'<g transform="translate({x} {y}) scale({s})"><path d="M-170 0 H170 L150 30 H-150 Z" fill="#c98a4b" {O}/>'
         f'<ellipse cx="-80" cy="-10" rx="60" ry="16" fill="#fff" {O4}/><ellipse cx="-90" cy="-18" rx="26" ry="10" fill="#ffd23f" {O4}/><path d="M-60 -20 q8 -6 16 0 t16 0" fill="none" stroke="#d9583a" stroke-width="7"/>'
         f'<rect x="10" y="-40" width="50" height="34" rx="6" fill="#e8b468" {O4}/>' + cup(110, -4))
    if flower_:
        g += f'<path d="M-140 -10 V-80" stroke="#3f8f3a" stroke-width="6"/><rect x="-156" y="-40" width="32" height="40" rx="6" fill="#b06cff" {O4}/>' + flower(-140, -40, .5, "#ff5fa2", 50)
        g += f'<path d="M40 -60 L90 -110 L130 -70 L80 -20 Z" fill="#fff" {O4}/>' + heart(85, -64, .25, cls="")
    return g + '</g>'

def stairs():
    g = f'<rect width="600" height="600" fill="#e8f0ff"/>' + "".join(f'<rect x="{60 + k * 60}" y="{140 + k * 60}" width="600" height="60" fill="{("#c98a4b", "#b07a3a")[k % 2]}" {O4}/>' for k in range(8))
    return g + f'<path d="M30 110 L540 600" stroke="{K}" stroke-width="14"/><path d="M30 110 L540 600" stroke="#a8692f" stroke-width="8"/>' + "".join(f'<path d="M{60 + k * 60} {140 + k * 60} V{80 + k * 60}" stroke="#a8692f" stroke-width="8"/>' for k in range(8))

def bedroom(wall="#ffe4ee"):
    return (f'<rect width="600" height="600" fill="{wall}"/><rect x="380" y="60" width="180" height="170" rx="8" fill="#ffe9a8" {O}/>' + sun(470, 150, 34, True)
            + part("tilt", f'<path d="M370 50 Q400 150 380 240 H350 V50 Z M570 50 Q540 150 560 240 H590 V50 Z" fill="#7cc7ff" {O4}/>', "50% 0%")
            + f'<rect y="470" width="600" height="130" fill="#c9a77a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>')

def bed(x, y, w=380, quilt="#ffd0e0"):
    return (f'<rect x="{x - w / 2 - 20}" y="{y - 200}" width="30" height="200" rx="8" fill="#a8692f" {O}/><rect x="{x - w / 2}" y="{y - 90}" width="{w}" height="70" fill="#fff" {O}/>'
            f'<path d="M{x - w / 2 + 70} {y - 100} H{x + w / 2} V{y - 20} H{x - w / 2 + 70} Z" fill="{quilt}" {O}/>' + "".join(f'<circle cx="{x - w / 2 + 110 + k * 60}" cy="{y - 60}" r="10" fill="#ff8fb1"/>' for k in range(5)))

P = {}
# cover: Sam and Dad carry the breakfast tray up to Mom, hearts floating
P["cover"] = svg("#ffe4ee", bedroom() + dad(400, 590, .66, "happy", over=tray(0, -226, .8)) + sam(170, 590, .5, "excited", wave=True) + heart(300, 120, .7) + heart(200, 200, .4))

# p3 a special day: Sam sits up in bed and smiles at the morning sun
P["p3"] = svg("#e8f0ff", bedroom("#e8f0ff") + f'<rect x="40" y="380" width="60" height="90" fill="#a8692f" {O4}/><rect x="48" y="330" width="44" height="50" fill="#fff" {O4}/>' + heart(70, 355, .25, cls="")
    + cut_below(sam(260, 650, .6, "excited", wave=True), 445, "sam3") + bed(300, 560, 380, "#ffe08a"))

# p4 Dad and Sam sneak downstairs, quietly, quietly
P["p4"] = svg("#e8f0ff", stairs() + sam(280, 320, .42, "lookdown") + dad(420, 440, .55, "smile", over=f'<path d="M92 -226 Q60 -380 40 -440" fill="none" stroke="{K}" stroke-width="5"/>') + part("bob", text(120, 470, "shh!", 40, "#7c4dff")))

# p5 eggs: Sam cracks an egg into the bowl while Dad scrambles
P["p5"] = svg("#fff4c9", kitchen() + behind_counter(dad(450, 650, .62, "happy"), "d5") + behind_counter(sam(160, 570, .5, "excited"), "s5") + counter()
    + bowl(310, 462, .8) + egg(300, 380, True) + egg(400, 455) + egg(430, 458) + soundword(470, 200, "scramble!", 30, "#fff", -8, "#3fbf7f"))

# p6 bacon: Sam lays the bacon in the pan and it sizzles
P["p6"] = svg("#fff4c9", kitchen() + behind_counter(dad(460, 650, .62, "happy"), "d6") + behind_counter(sam(150, 570, .5, "happy"), "s6") + counter() + pan(290, 465, .75)
    + soundword(450, 200, "sizzle!", 34, "#fff36b", -8, "#ef3b2c"))

# p7 toast: pop!  Sam claps as the toast jumps out of the toaster
P["p7"] = svg("#fff4c9", kitchen() + behind_counter(sam(170, 570, .5, "excited", wave="both"), "s7") + counter() + toaster(380, 466, .9) + soundword(500, 200, "POP!", 40, "#fff36b", 8, "#ff8a1f"))

# p8 juice: Sam pours orange juice into a cup, Dad watching
P["p8"] = svg("#fff4c9", kitchen() + behind_counter(dad(470, 650, .62, "smile"), "d8") + behind_counter(sam(150, 570, .5, "lookdown"), "s8") + counter()
    + jug(250, 464, 30, .8) + cup(350, 466) + part("drift", f'<path d="M300 380 Q325 395 340 405" fill="none" stroke="#ff9f1c" stroke-width="10"/>'))

# p9 the tray: a flower in a little vase and a card with a heart - done!
P["p9"] = svg("#fff4c9", kitchen() + behind_counter(sam(480, 570, .5, "excited"), "s9") + behind_counter(dad(120, 650, .62, "happy"), "d9") + counter() + tray(300, 456, .95)
    + soundword(300, 180, "Done!", 36, "#fff", -6, "#ff5fa2"))

# p10 upstairs: Sam hugs Mom in bed while Dad hands her the breakfast tray
P["p10"] = svg("#ffe4ee", bedroom() + cut_below(person("mom", 230, 680, .58, "excited"), 450, "mom10") + cut_below(sam(140, 680, .5, "excited"), 450, "sam10") + bed(260, 560, 400)
    + dad(480, 590, .62, "happy", over=tray(-60, -226, .7)) + bubble(260, 110, "Happy Mother's Day!", 28, "right") + heart(120, 200, .5))

save("mothers-day", P)

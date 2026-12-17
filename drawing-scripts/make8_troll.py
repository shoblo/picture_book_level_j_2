"""Troll Bridge — new pictures for Picture books 8th.
Two characters drawn here: goat8, a brown-and-white billy goat with curled gray horns, a little beard and a
red scarf; and troll8, a tall green troll with a big round nose, two little tusks, shaggy orange hair, a
patched brown vest and huge bare feet (not the book's round yellow troll).  The bridge is a stone arch with a
wooden rail over a river; the sun moves to show "the next day" and "the following day".  What the troll
asks for (a log, a rope, a big stone) is drawn in his speech bubble.
Moving parts: eyes blink, the goat's tail wags, the troll's arm points (tilt), splash drops drift, ripples bob."""
from b8lib import *

GREEN, GREEN2 = "#7cbf4a", "#5a9a34"

def goat8(x, y, s=.6, expr="happy", flip=False, swim=False, rot=0):
    """a billy goat facing right, feet at x,y (about 260 tall at s=1); swim: only head and shoulders above water"""
    legs = "".join(f'<rect x="{lx}" y="-110" width="20" height="106" rx="8" fill="#f4efe6" {O4}/><rect x="{lx}" y="-14" width="20" height="14" fill="#3d2a1a"/>' for lx in (-70, -40, 40, 66)) if not swim else ""
    tail = part("wag", f'<path d="M-96 -150 l-22 -20 l8 26 Z" fill="#f4efe6" {O4}/>', "100% 100%")
    body = f'<ellipse cx="0" cy="-140" rx="104" ry="54" fill="#f4efe6" {O}/><path d="M-60 -180 q40 -16 70 8 q-20 40 -60 30 Z" fill="#a0683a"/>'
    if expr == "laugh":
        mouth = f'<path d="M136 -186 q12 18 26 0 Z" fill="#e05050" {O4}/>'; eye = f'<path d="M100 -232 q10 -8 20 0" fill="none" stroke="{K}" stroke-width="5"/>'
    elif expr == "scared":
        mouth = f'<ellipse cx="148" cy="-186" rx="8" ry="10" fill="#e05050" {O4}/>'; eye = f'<circle cx="110" cy="-232" r="10" fill="#fff" {O4}/><circle cx="112" cy="-232" r="4" fill="{K}"/>'
    elif expr == "mad":
        mouth = f'<path d="M138 -188 h20" stroke="{K}" stroke-width="5"/>'; eye = part("blink", f'<circle cx="110" cy="-230" r="6" fill="{K}"/>') + f'<path d="M98 -246 L122 -238" stroke="{K}" stroke-width="5"/>'
    else:
        mouth = f'<path d="M138 -190 q10 8 20 0" fill="none" stroke="{K}" stroke-width="4"/>'; eye = part("blink", f'<circle cx="110" cy="-230" r="6" fill="{K}"/><circle cx="112" cy="-232" r="2" fill="#fff"/>')
    head = (f'<path d="M60 -170 Q80 -230 100 -250 Q150 -260 166 -200 Q170 -176 150 -172 Q120 -168 100 -180 Z" fill="#f4efe6" {O}/>'
            f'<path d="M84 -246 Q60 -300 20 -270 Q40 -250 60 -262 Q70 -250 84 -240" fill="#b8b8c0" {O4}/><path d="M90 -236 l-30 10 l26 10 Z" fill="#a0683a" {O4}/>'
            f'<path d="M140 -174 l-4 30 l-10 -26 Z" fill="#e8e0d0" {O4}/><circle cx="160" cy="-200" r="4" fill="{K}"/>' + eye + mouth
            + f'<path d="M64 -180 Q90 -150 112 -176" fill="none" stroke="#ef3b2c" stroke-width="16" stroke-linecap="round"/><path d="M90 -164 l6 30 l12 -26" fill="#ef3b2c" stroke="{K}" stroke-width="3"/>')
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({sx} {s})">{tail}{legs}{body}{head}</g>'

def troll8(x, y, s=.6, expr="grumpy", arms="cross", flip=False):
    """a tall troll facing the viewer, feet at x,y (about 560 tall at s=1); arms: cross, point, toss, hold, wave"""
    feet = f'<ellipse cx="-60" cy="-14" rx="62" ry="22" fill="{GREEN}" {O}/><ellipse cx="60" cy="-14" rx="62" ry="22" fill="{GREEN}" {O}/>'
    legs = f'<rect x="-84" y="-160" width="56" height="150" rx="20" fill="{GREEN}" {O}/><rect x="28" y="-160" width="56" height="150" rx="20" fill="{GREEN}" {O}/>'
    body = (f'<path d="M-120 -150 Q-150 -340 -60 -380 H60 Q150 -340 120 -150 Z" fill="#8a5a33" {O}/><path d="M-110 -160 Q-120 -260 -90 -330 L90 -330 Q120 -260 110 -160 Z" fill="#c9a36a" {O4}/>'
            f'<rect x="20" y="-240" width="44" height="40" fill="#7cc7ff" {O4}/><path d="M24 -236 l36 32 M60 -236 l-36 32" stroke="{K}" stroke-width="2"/><path d="M-120 -170 H120" stroke="{K}" stroke-width="5"/>')
    A = {"cross": f'<path d="M-110 -320 Q-60 -240 80 -260 M110 -320 Q60 -230 -80 -250" fill="none" stroke="{K}" stroke-width="58" stroke-linecap="round"/><path d="M-110 -320 Q-60 -240 80 -260 M110 -320 Q60 -230 -80 -250" fill="none" stroke="{GREEN}" stroke-width="46" stroke-linecap="round"/>',
         "point": f'<path d="M-110 -320 Q-150 -240 -130 -170" fill="none" stroke="{K}" stroke-width="58" stroke-linecap="round"/><path d="M-110 -320 Q-150 -240 -130 -170" fill="none" stroke="{GREEN}" stroke-width="46" stroke-linecap="round"/>'
                  + part("tilt", f'<path d="M110 -320 Q190 -330 240 -360" fill="none" stroke="{K}" stroke-width="58" stroke-linecap="round"/><path d="M110 -320 Q190 -330 240 -360" fill="none" stroke="{GREEN}" stroke-width="46" stroke-linecap="round"/><path d="M250 -366 l40 -20" stroke="{K}" stroke-width="18" stroke-linecap="round"/><path d="M250 -366 l40 -20" stroke="{GREEN}" stroke-width="10" stroke-linecap="round"/>', "0% 100%"),
         "toss": f'<path d="M-110 -320 Q-170 -380 -190 -460 M110 -320 Q170 -380 190 -460" fill="none" stroke="{K}" stroke-width="58" stroke-linecap="round"/><path d="M-110 -320 Q-170 -380 -190 -460 M110 -320 Q170 -380 190 -460" fill="none" stroke="{GREEN}" stroke-width="46" stroke-linecap="round"/>',
         "hold": f'<path d="M-110 -320 Q-150 -260 -60 -220 M110 -320 Q150 -260 60 -220" fill="none" stroke="{K}" stroke-width="58" stroke-linecap="round"/><path d="M-110 -320 Q-150 -260 -60 -220 M110 -320 Q150 -260 60 -220" fill="none" stroke="{GREEN}" stroke-width="46" stroke-linecap="round"/>'}[arms]
    if expr == "happy":
        brows = f'<path d="M-60 -500 q20 -14 40 0 M20 -500 q20 -14 40 0" fill="none" stroke="{K}" stroke-width="7"/>'; mouth = f'<path d="M-60 -420 Q0 -370 60 -420 Z" fill="#c03a5a" {O4}/>'
    elif expr == "sad":
        brows = f'<path d="M-60 -496 l40 -14 M60 -496 l-40 -14" stroke="{K}" stroke-width="7"/>'; mouth = f'<path d="M-40 -404 Q0 -430 40 -404" fill="none" stroke="{K}" stroke-width="7"/>'
    else:
        brows = f'<path d="M-64 -510 l44 16 M64 -510 l-44 16" stroke="{K}" stroke-width="9"/>'; mouth = f'<path d="M-50 -410 Q0 -428 50 -410" fill="none" stroke="{K}" stroke-width="7"/>'
    head = (f'<path d="M-100 -520 Q-120 -600 -40 -610 Q0 -650 40 -610 Q120 -600 100 -520 Z" fill="#ff8a3a" {O}/>'
            f'<ellipse cx="0" cy="-460" rx="100" ry="90" fill="{GREEN}" {O}/><ellipse cx="-106" cy="-470" rx="20" ry="30" fill="{GREEN}" {O4}/><ellipse cx="106" cy="-470" rx="20" ry="30" fill="{GREEN}" {O4}/>'
            + part("blink", f'<circle cx="-40" cy="-480" r="14" fill="#fff" {O4}/><circle cx="40" cy="-480" r="14" fill="#fff" {O4}/><circle cx="-38" cy="-478" r="6" fill="{K}"/><circle cx="42" cy="-478" r="6" fill="{K}"/>')
            + brows + mouth + f'<ellipse cx="0" cy="-444" rx="34" ry="28" fill="{GREEN2}" {O4}/><path d="M-30 -414 l6 -16 l6 16 M24 -414 l6 -16 l6 16" fill="#fff" stroke="{K}" stroke-width="3"/>')
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{feet}{legs}{body}{A}{head}</g>'

def bridge_scene(sun_x=100, sky="#cfeeff"):
    """a stone arch bridge (deck at y 360) over a river"""
    stones = "".join(f'<path d="M{x} {y} h50" stroke="#8a8f9e" stroke-width="3"/>' for x in range(60, 540, 60) for y in (380, 410))
    return (f'<rect width="600" height="600" fill="{sky}"/>' + sun(sun_x, 70, 32) + cloud(400, 80, .7)
            + f'<path d="M-10 330 Q100 280 200 330 L200 470 H-10 Z M400 330 Q500 280 610 330 V470 H400 Z" fill="#6fbf55" {O}/>'
            + f'<rect y="470" width="600" height="130" fill="#3fa6e0"/><path d="M0 470 H600" stroke="{K}" stroke-width="4"/>'
            + part("bob", "".join(f'<path d="M{x} {y} q20 -10 40 0" fill="none" stroke="#fff" stroke-width="5"/>' for x, y in ((40, 540), (480, 560), (300, 590))))
            + f'<rect x="140" y="330" width="320" height="140" fill="#4f9a5a"/><rect x="140" y="440" width="320" height="30" fill="#3fa6e0"/>'
            + f'<path d="M20 360 H580 V450 H460 Q460 330 300 330 Q140 330 140 450 H20 Z" fill="#b8b0a6" {O}/>' + stones
            + f'<path d="M140 450 Q140 340 300 340 Q460 340 460 450" fill="none" stroke="{K}" stroke-width="5"/>'
            + "".join(f'<rect x="{x}" y="310" width="12" height="50" fill="#a0683a" {O4}/>' for x in range(30, 580, 50)) + f'<rect x="20" y="300" width="560" height="14" rx="4" fill="#a0683a" {O4}/>')

def splash(x, y):
    return part("drift", "".join(f'<path d="M{x + dx} {y} q{dx * .3:.0f} -40 {dx * .6:.0f} -60" fill="none" stroke="#9fd8ff" stroke-width="8" stroke-linecap="round"/>' for dx in (-60, -24, 24, 60))
                + "".join(f'<circle cx="{x + dx}" cy="{y - dy}" r="7" fill="#9fd8ff" {O4}/>' for dx, dy in ((-80, 70), (70, 80), (10, 110))))

def swimgoat(x, y, s=.5, expr="mad"):
    cid = f"sg{x}"
    return f'<clipPath id="{cid}"><rect width="600" height="{y}"/></clipPath><g clip-path="url(#{cid})">{goat8(x, y + 110 * s, s, expr)}</g>' + splash(x + 40 * s, y)

def logpic(x, y):
    return f'<rect x="{x - 50}" y="{y - 16}" width="100" height="32" rx="14" fill="#a0683a" {O4}/><ellipse cx="{x + 50}" cy="{y}" rx="12" ry="16" fill="#e0b070" {O4}/><circle cx="{x + 50}" cy="{y}" r="5" fill="none" stroke="#a0683a" stroke-width="2"/>'

def ropepic(x, y):
    return "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .6:.0f}" fill="none" stroke="#c9a36a" stroke-width="7"/>' for r in (40, 28, 16)) + f'<path d="M{x + 40} {y} q20 10 30 30" fill="none" stroke="#c9a36a" stroke-width="7"/>'

def stonepic(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 20 Q-60 -20 -20 -34 Q30 -44 50 -10 Q60 20 30 30 Q-20 36 -50 20 Z" fill="#9a958c" {O4}/></g>'

def speech(x, y, inner, tail_x, tail_y):
    return f'<ellipse cx="{x}" cy="{y}" rx="90" ry="56" fill="#fff" {O}/><path d="M{x - 20} {y + 50} L{tail_x} {tail_y} L{x + 20} {y + 50} Z" fill="#fff" {O4}/><ellipse cx="{x}" cy="{y}" rx="88" ry="54" fill="#fff"/>' + inner

P = {}
# cover: the grumpy troll on the bridge, the billy goat on its way across
P["cover"] = svg("#cfeeff", bridge_scene() + troll8(380, 360, .5) + goat8(150, 360, .5))

# p3 one day a billy goat went to cross a bridge; a grumpy troll was waiting
P["p3"] = svg("#cfeeff", bridge_scene() + goat8(110, 360, .45) + troll8(420, 360, .5, "grumpy", "cross"))

# p4 "You must bring me a log or you cannot pass," growled the troll
P["p4"] = svg("#cfeeff", bridge_scene() + goat8(140, 360, .5, "scared") + troll8(400, 360, .52, "grumpy", "point", flip=True) + speech(250, 90, logpic(250, 90), 330, 150))

# p5 "Get it yourself!" snorted the goat — then the troll threw him into the river
P["p5"] = svg("#cfeeff", bridge_scene() + troll8(300, 360, .5, "grumpy", "toss") + swimgoat(300, 520, .5, "mad") + text(140, 230, "Splash!", 40, "#2f7de1"))

# p6 the next day the billy goat again went to cross the bridge; the grumpy troll was waiting
P["p6"] = svg("#cfeeff", bridge_scene(300) + goat8(110, 360, .45) + troll8(420, 360, .5, "grumpy", "cross"))

# p7 "You must bring me a piece of rope or you cannot pass," growled the troll
P["p7"] = svg("#cfeeff", bridge_scene(300) + goat8(140, 360, .5, "scared") + troll8(400, 360, .52, "grumpy", "point", flip=True) + speech(250, 90, ropepic(240, 90), 330, 150))

# p8 "Get it yourself!" — into the river again
P["p8"] = svg("#cfeeff", bridge_scene(300) + troll8(300, 360, .5, "grumpy", "toss") + swimgoat(220, 520, .5, "mad") + text(470, 230, "Splash!", 40, "#2f7de1"))

# p9 the following day the billy goat again went to cross; the grumpy troll was waiting
P["p9"] = svg("#ffe9c9", bridge_scene(500, "#ffe9c9") + goat8(110, 360, .45) + troll8(420, 360, .5, "grumpy", "cross"))

# p10 "You must bring me a large stone…"  The billy goat didn't want to be tossed off the bridge again
P["p10"] = svg("#ffe9c9", bridge_scene(500, "#ffe9c9") + goat8(140, 360, .5, "scared") + troll8(400, 360, .52, "grumpy", "point", flip=True) + speech(250, 90, stonepic(250, 94), 330, 150))

# p11 "Why do you want those things?"  "I'm fixing the bridge so it won't fall down. But no one wants to help me."
crack = f'<path d="M250 360 l20 30 l-14 20 l24 30" fill="none" stroke="{K}" stroke-width="6"/><rect x="330" y="372" width="50" height="30" fill="#5a6470" {O4}/>'
P["p11"] = svg("#ffe9c9", bridge_scene(500, "#ffe9c9") + crack + logpic(450, 340) + ropepic(520, 342) + goat8(140, 360, .5, "happy") + troll8(330, 360, .5, "sad", "hold"))

# p12 "I can help you!"  "Great! There are some nice big stones right down there." — and he tossed the goat into the river
riverstones = "".join(stonepic(x, y, .6) for x, y in ((120, 570), (380, 580), (480, 560)))
P["p12"] = svg("#ffe9c9", bridge_scene(500, "#ffe9c9") + riverstones + troll8(300, 360, .5, "happy", "toss") + swimgoat(240, 520, .5, "laugh"))

save("troll-bridge", P)

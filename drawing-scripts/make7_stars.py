"""Friends in the Stars — new pictures for Picture books 7th.
A white mother dog with dark ears and her spotted puppy sit on a grassy hill at night and find pictures in
the stars.  Each constellation is a faint, glowing figure joined up by star dots: an eagle, a dragon, a snake,
a fox, a king on his throne, a queen with a wand, a white swan and a little bear (who waves).  The two dogs
take turns looking up, nose to nose, lying down and sitting.
Moving parts: stars twinkle, eyes blink, tails wag, the constellations slowly drift."""
from b7lib import *

SKY_TOP, SKY_BOT = "#24164f", "#4a3a9a"

def night(cid):
    g = (f'<defs><linearGradient id="{cid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SKY_TOP}"/><stop offset="1" stop-color="{SKY_BOT}"/></linearGradient></defs>'
         f'<rect width="600" height="600" fill="url(#{cid})"/>')
    r = random.Random(len(cid) * 7 + sum(map(ord, cid)))
    g += part("twinkle", "".join(f'<circle cx="{r.randint(10, 590)}" cy="{r.randint(10, 400)}" r="{r.choice((2, 2, 3))}" fill="#fff" opacity=".8"/>' for _ in range(50)))
    g += f'<path d="M-10 470 Q200 420 400 450 Q520 470 610 440 V610 H-10 Z" fill="#3f8f3a" {O}/>' + "".join(f'<path d="M{x} 470 l6 -20 l6 20" fill="none" stroke="#2f6f2a" stroke-width="4"/>' for x in range(20, 600, 50))
    return g

def constellation(figure, pts, links):
    """a faint glowing figure with bright star dots joined by thin lines"""
    lines = "".join(f'<path d="M{pts[a][0]} {pts[a][1]} L{pts[b][0]} {pts[b][1]}" stroke="#fff6c8" stroke-width="3" opacity=".8"/>' for a, b in links)
    stars_ = "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#fff6c8" stroke="#ffd23f" stroke-width="3"/>' for x, y in pts)
    return part("drift", f'<g opacity=".45">{figure}</g>{lines}' + part("twinkle", stars_))

# ---- the star pictures (all drawn around the top of the sky, x 80..520, y 40..330) ----
def eagle_fig():
    fig = (f'<path d="M300 170 Q200 90 90 120 Q180 150 230 200 Q260 220 300 220 Q340 220 370 200 Q420 150 510 120 Q400 90 300 170 Z" fill="#c98a4b"/>'
           f'<ellipse cx="300" cy="215" rx="40" ry="70" fill="#a8692f"/><circle cx="300" cy="150" r="30" fill="#fff"/><path d="M300 160 l14 10 l-14 6 Z" fill="#ffd23f"/><path d="M280 280 L300 320 L320 280 Z" fill="#a8692f"/>')
    pts = [(110, 120), (210, 140), (300, 150), (390, 140), (490, 120), (300, 220), (300, 310)]
    return constellation(fig, pts, [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5), (5, 6)])

def dragon_fig():
    fig = (f'<path d="M120 260 Q180 180 260 220 Q320 250 380 200 Q440 150 500 170" fill="none" stroke="#7fe0a0" stroke-width="40" stroke-linecap="round"/>'
           f'<path d="M240 210 L200 110 L290 180 Z M330 220 L340 120 L390 200 Z" fill="#5fc080"/><ellipse cx="510" cy="160" rx="40" ry="28" fill="#7fe0a0"/>'
           f'<path d="M550 160 Q590 140 600 120 Q580 170 550 172 Z" fill="#ff8a1f"/>')
    pts = [(120, 260), (190, 210), (260, 220), (330, 235), (390, 195), (450, 165), (510, 160), (200, 120), (340, 130)]
    return f'<g transform="translate(-60 10)">' + constellation(fig, pts, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (2, 7), (3, 8)]) + '</g>'

def snake_fig():
    fig = f'<path d="M90 280 Q160 160 240 240 Q320 320 380 200 Q430 100 510 140" fill="none" stroke="#c9e86a" stroke-width="34" stroke-linecap="round"/><ellipse cx="515" cy="138" rx="30" ry="22" fill="#c9e86a"/>'
    pts = [(90, 280), (150, 210), (220, 225), (290, 290), (360, 240), (410, 150), (470, 125), (515, 138)]
    return constellation(fig, pts, [(i, i + 1) for i in range(7)])

def fox_fig():
    fig = (f'<path d="M140 220 Q220 170 330 190 L400 150 L420 110 L440 150 L470 160 L440 190 Q420 230 360 240 L320 300 M220 230 L180 300" fill="#ff8a5a" stroke="#ff8a5a" stroke-width="24" stroke-linejoin="round"/>'
           f'<path d="M140 220 Q80 200 60 150 Q110 170 150 200 Z" fill="#ff8a5a"/>')
    pts = [(70, 160), (150, 215), (240, 190), (330, 195), (410, 150), (450, 160), (330, 280), (190, 290)]
    return constellation(fig, pts, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (3, 6), (2, 7)])

def king_fig(queen=False):
    robe = "#c9a0ff" if not queen else "#ffb3d9"
    crown = f'<path d="M260 100 L270 60 L285 85 L300 50 L315 85 L330 60 L340 100 Z" fill="#ffd23f"/>'
    throne = f'<rect x="200" y="110" width="200" height="220" rx="16" fill="#ff8fa3"/>' if not queen else ""
    fig = (throne + f'<path d="M240 330 L260 160 Q300 140 340 160 L360 330 Z" fill="{robe}"/><circle cx="300" cy="130" r="32" fill="#ffe0bd"/>' + crown
           + (f'<path d="M360 200 L430 120" stroke="#ffd23f" stroke-width="8"/><circle cx="436" cy="114" r="14" fill="#ffd23f"/>' if not queen else
              f'<path d="M350 190 Q400 150 420 90" stroke="#ffe0bd" stroke-width="16" fill="none"/><path d="M240 200 L200 140" stroke="#ffd23f" stroke-width="6"/><circle cx="196" cy="132" r="12" fill="#fff"/>'))
    pts = [(270, 70), (300, 55), (330, 70), (300, 130), (260, 200), (340, 200), (250, 320), (350, 320)] + ([(430, 120)] if not queen else [(420, 95)])
    return constellation(fig, pts, [(0, 1), (1, 2), (1, 3), (3, 4), (3, 5), (4, 6), (5, 7), (5, 8)])

def swan_fig():
    fig = (f'<path d="M300 200 Q200 130 100 160 Q190 190 250 230 Z M300 200 Q400 130 500 160 Q410 190 350 230 Z" fill="#ffffff"/>'
           f'<ellipse cx="300" cy="230" rx="60" ry="34" fill="#fff"/><path d="M300 210 Q300 120 380 90" fill="none" stroke="#fff" stroke-width="20"/><path d="M380 90 l30 4 l-26 10 Z" fill="#ff8a1f"/>')
    pts = [(110, 160), (200, 175), (300, 220), (400, 175), (490, 160), (330, 130), (385, 90), (240, 250)]
    return constellation(fig, pts, [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5), (5, 6), (2, 7)])

def bear_fig():
    fig = (f'<ellipse cx="300" cy="220" rx="140" ry="80" fill="#c98a4b"/><circle cx="440" cy="170" r="50" fill="#c98a4b"/><circle cx="420" cy="125" r="18" fill="#c98a4b"/><circle cx="470" cy="128" r="18" fill="#c98a4b"/>'
           f'<rect x="190" y="260" width="40" height="80" rx="16" fill="#c98a4b"/><rect x="340" y="260" width="40" height="80" rx="16" fill="#c98a4b"/>')
    pts = [(170, 210), (240, 160), (330, 160), (400, 180), (450, 160), (480, 190), (210, 330), (360, 330)]
    return constellation(fig, pts, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (0, 6), (2, 7)])

# ---- the dogs ----
MOM_PATCH, PUP_PATCH = "#3d3330", "#c9783a"

def momma(x, y, s=.75, flip=False, head_dy=-10):
    return standdog(x, y, s, flip, head_dy, MOM_PATCH)

def momma_sit(x, y, s=.9, flip=False):
    return fluffy(x, y, s, ear="#3d3330", collar="#7c4dff", flip=flip)

def puppy(x, y, s=.45, flip=False, head_dy=-10):
    return standdog(x, y, s, flip, head_dy, PUP_PATCH)

def puppy_sit(x, y, s=.55, flip=False):
    return fluffy(x, y, s, ear="#c9783a", collar="#ffd23f", flip=flip)

P = {}
# cover: the two dogs sit on the hill under the moon and a sky full of stars and the dragon constellation
P["cover"] = svg(SKY_TOP, night("skc") + moon(510, 90, 40) + dragon_fig() + momma_sit(380, 560, .95) + puppy_sit(220, 570, .6))
# p3 the eagle: Momma looks up at it, the puppy asks
P["p3"] = svg(SKY_TOP, night("sk3") + eagle_fig() + puppy(170, 560, .45, head_dy=-20) + momma(400, 570, .7, True, -30))
# p4 the dragon breathing fire: the puppy looks up, Momma leans in nose to nose
P["p4"] = svg(SKY_TOP, night("sk4") + dragon_fig() + momma(200, 570, .7, False, 0) + puppy(420, 560, .48, True, -30))
# p5 the snake slithering across the sky
P["p5"] = svg(SKY_TOP, night("sk5") + snake_fig() + puppy_sit(150, 570, .55) + momma_sit(420, 560, .9, True))
# p6 the fox hunting eagles: the puppy hops up excited
P["p6"] = svg(SKY_TOP, night("sk6") + fox_fig() + momma(160, 570, .7, False, -20) + part("bob", puppy(420, 545, .48, True, -30)))
# p7 the fair king on his throne
P["p7"] = svg(SKY_TOP, night("sk7") + king_fig() + puppy_sit(120, 575, .55) + momma_sit(470, 565, .9, True))
# p8 the pretty queen waving
P["p8"] = svg(SKY_TOP, night("sk8") + king_fig(queen=True) + momma(160, 570, .7, False, -30) + puppy(430, 560, .46, True, -30))
# p9 the white swan flying away
P["p9"] = svg(SKY_TOP, night("sk9") + swan_fig() + puppy_sit(200, 575, .55) + momma_sit(400, 565, .9))
# p10 the little bear making friends: the puppy lifts a paw to wave back
wave_paw = f'<g transform="translate(268 505)">' + part("tilt", f'<ellipse cx="0" cy="0" rx="14" ry="22" fill="#fff8ee" {O4} transform="rotate(30)"/>', "50% 100%") + '</g>'
P["p10"] = svg(SKY_TOP, night("sk10") + bear_fig() + momma_sit(430, 565, .9, True) + puppy_sit(200, 575, .6) + wave_paw)

save("friends-in-the-stars", P)

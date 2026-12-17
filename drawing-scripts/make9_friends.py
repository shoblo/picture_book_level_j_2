"""Friends Around the World — new pictures for Picture books 9th.
Six children with this site's own looks and outfits (not the book's): Chang-Yong (blue silk jacket with a gold
trim), Jessica (orange top, yellow bow), Natasha (fair braids, green top; red fur hat and coat in winter), Manka
(purple top, a round many-coloured bead collar), Kipanik (blue parka with a furry hood) - plus Jessica's mother
and grandmother.  New here: the children standing round the globe, a grill of barbecued beef, a kangaroo family
(make6_pouch kangaroos in natural colours), apartment blocks, a plate of pancakes, a hut with a grass roof, cows
(make8_food), a well with a bucket, little clay toys, sled dogs pulling a sled (b3lib sniffer dogs in grey and
white), hockey on a frozen pond, a plate of meat with ketchup.  Moving parts: eyes blink, tails wag, snow
twinkles, smoke drifts, the joey bobs, the hockey puck slides.  The sun never moves."""
import random
from b9lib import *

K6 = borrow9("make6_pouch.py", ["kangaroo", "pouch"])
kangaroo = K6["kangaroo"]
cow8 = borrow9("make8_food.py", ["cow8"])["cow8"]
ROO = ("#c98a5a", "#f2dcc0", "#8a5a34")

def ground(sky, gc, gy=440, sun_at=None, far=""):
    return f'<rect width="600" height="600" fill="{sky}"/>' + (sun(*sun_at, 38) if sun_at else "") + far + f'<path d="M-10 {gy} Q300 {gy - 20} 610 {gy} V610 H-10 Z" fill="{gc}" {O}/>'

def silk(c="#2f9be1", trim="#ffd23f"):
    """a silk jacket with a gold trim and a little cloud pattern (person body coordinates)"""
    dots = "".join(f'<path d="M{dx - 10} {dy} q10 -10 20 0" fill="none" stroke="{trim}" stroke-width="4"/>' for dx, dy in ((-50, -340), (40, -320), (-30, -280), (50, -270)))
    return (f'<path d="M-70 -380 Q0 -400 70 -380 L76 -246 H-76 Z" fill="{c}" {O}/>{dots}'
            f'<path d="M-30 -388 L10 -300 L40 -388" fill="none" stroke="{trim}" stroke-width="10"/><path d="M-76 -252 H76" stroke="{trim}" stroke-width="8"/>')

def beadcollar(cols=("#ef3b2c", "#ffd23f", "#2f9be1", "#3fbf7f", "#ffffff")):
    """a round many-coloured bead collar lying on the shoulders (person body coordinates): bands from wide to narrow"""
    d = "M-96 -396 Q0 -300 96 -396"
    bands = f'<path d="{d}" fill="none" stroke="{K}" stroke-width="66" stroke-linecap="round"/>'
    bands += "".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{56 - k * 11}" stroke-linecap="round"/>' for k, c in enumerate(cols))
    return bands + "".join(f'<circle cx="{bx}" cy="{by}" r="4" fill="#fff"/>' for bx, by in ((-70, -360), (-30, -338), (30, -338), (70, -360)))

def furhat(c="#ef3b2c", fur="#f4ead8"):
    """a fur hat (person head coordinates: centre 0,0, radius 98)"""
    return (f'<path d="M-96 -40 Q-100 -140 0 -144 Q100 -140 96 -40 Z" fill="{c}" {O}/>'
            + blob([(-80, -40, 30), (-40, -34, 30), (0, -32, 30), (40, -34, 30), (80, -40, 30)], fur, w=5))

def parkahood(c="#5a8ae0", fur="#f4ead8"):
    """a parka hood with a furry rim framing the face (person head coordinates)"""
    return (f'<path d="M-130 40 Q-150 -150 0 -160 Q150 -150 130 40" fill="none" stroke="{K}" stroke-width="58"/><path d="M-130 40 Q-150 -150 0 -160 Q150 -150 130 40" fill="none" stroke="{fur}" stroke-width="44"/>'
            + "".join(f'<path d="M{fx} {fy} l-8 -10 M{fx} {fy} l8 -10" stroke="#d9c8a8" stroke-width="4"/>' for fx, fy in ((-120, -40), (-90, -130), (0, -160), (90, -130), (120, -40))))

def wintercoat(c, trim="#f4ead8"):
    """a long winter coat over shirt and trousers (person body coordinates)"""
    return (f'<path d="M-76 -390 Q0 -404 76 -390 L96 -150 H-96 Z" fill="{c}" {O}/><path d="M0 -396 V-150" stroke="{K}" stroke-width="4"/>'
            f'<path d="M-96 -160 H96" stroke="{trim}" stroke-width="18"/><path d="M-60 -392 Q0 -360 60 -392" fill="none" stroke="{trim}" stroke-width="16"/>')

def grill(x, y, s=1):
    meat = "".join(f'<path d="M{mx - 30} -96 Q{mx} -120 {mx + 30} -96 Q{mx} -84 {mx - 30} -96 Z" fill="#a0482a" {O4}/>' for mx in (-60, 0, 60))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 -80 H110 L90 -20 H-90 Z" fill="#3d4b5c" {O}/><path d="M-110 -86 H110" stroke="{K}" stroke-width="8"/>{meat}'
            f'<path d="M-60 -20 L-80 0 M60 -20 L80 0" stroke="{K}" stroke-width="10"/>' + part("drift", '<path d="M-30 -140 q-10 -20 0 -40 M30 -140 q10 -20 0 -40" fill="none" stroke="#c9ced6" stroke-width="7"/>') + '</g>')

def apartments(gy=440):
    return "".join(f'<rect x="{bx}" y="{gy - h}" width="{w}" height="{h}" fill="{c}" {O}/>' + "".join(f'<rect x="{bx + 14 + cx * 30}" y="{gy - h + 16 + cy * 36}" width="18" height="22" fill="#fff6c8" {O4}/>' for cx in range(int((w - 20) // 30)) for cy in range(int((h - 30) // 36)))
                   for bx, w, h, c in ((20, 150, 300, "#c98a6a"), (200, 170, 360, "#9ab0d0"), (400, 170, 280, "#d9a070")))

def pancakes(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="110" ry="26" fill="#fff" {O}/>'
            + "".join(f'<ellipse cx="0" cy="{-8 - k * 14}" rx="76" ry="18" fill="#e8b468" {O4}/>' for k in range(4)) + f'<ellipse cx="10" cy="-58" rx="24" ry="8" fill="#ef3b2c" {O4}/></g>')

def snowfall(seed=4, n=26, y1=430):
    r = random.Random(seed)
    return part("twinkle", "".join(f'<circle cx="{r.randint(5, 595)}" cy="{r.randint(5, y1)}" r="{r.randint(4, 8)}" fill="#fff" stroke="#9fb0c8" stroke-width="2"/>' for _ in range(n)))

def hut(x, y, s=1):
    straw = "".join(f'<path d="M{sx} {-170 + abs(sx) * .25:.0f} l-6 22 M{sx + 10} {-170 + abs(sx) * .25:.0f} l4 22" stroke="#a07a3a" stroke-width="4"/>' for sx in range(-150, 160, 30))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-140" y="-120" width="280" height="120" fill="#c9905a" {O}/><path d="M-60 0 V-80 Q-30 -100 0 -80 V0 Z" fill="#3d2a1a" {O4}/>'
            f'<path d="M-180 -110 Q0 -260 180 -110 Q0 -130 -180 -110 Z" fill="#e0c070" {O}/>{straw}</g>')

def well(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 0 V-90 H90 V0 Z" fill="#a8a8b4" {O}/>' + "".join(f'<path d="M-90 {-30 * k} H90" stroke="{K}" stroke-width="3" opacity=".4"/>' for k in (1, 2))
            + f'<path d="M-80 -90 V-220 M80 -90 V-220 M-100 -220 H100" stroke="{K}" stroke-width="16"/><path d="M-80 -90 V-220 M80 -90 V-220 M-100 -220 H100" stroke="#a0683a" stroke-width="8"/>'
            f'<path d="M0 -220 V-150" stroke="{K}" stroke-width="3"/><path d="M-26 -150 H26 L20 -110 H-20 Z" fill="#c98a4b" {O4}/></g>')

def claytoys(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="-60" cy="-20" rx="36" ry="22" fill="#c0703a" {O4}/><circle cx="-24" cy="-40" r="16" fill="#c0703a" {O4}/>'
            f'<path d="M-80 -2 v14 M-46 -2 v14" stroke="{K}" stroke-width="6"/><path d="M40 0 Q20 -60 60 -70 Q100 -60 80 0 Z" fill="#b0603a" {O4}/><path d="M50 -50 h20" stroke="{K}" stroke-width="4"/></g>')

def sled(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 -40 H100 L120 -60" fill="none" stroke="{K}" stroke-width="10"/><rect x="-100" y="-90" width="180" height="40" rx="6" fill="#c98a4b" {O}/>'
            f'<path d="M-80 -50 V-36 M60 -50 V-36" stroke="{K}" stroke-width="8"/></g>')

def huskies(x, y, s=1):
    """two grey-and-white sled dogs in harness, facing right"""
    g = sniffer(0, 0, 1, False, c="#9aa3ad", patch="#ffffff") + f'<g transform="translate(-300 0)">{sniffer(0, 0, 1, False, c="#7a8490", patch="#ffffff")}</g>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}<path d="M-480 -130 L-330 -150 M-180 -130 L20 -150" stroke="#ef3b2c" stroke-width="10" fill="none"/></g>'

def pond_ice(gy=430):
    return f'<ellipse cx="300" cy="{gy + 90}" rx="330" ry="90" fill="#dff3ff" {O}/><path d="M120 {gy + 80} l80 10 M380 {gy + 110} l90 -10" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'

def hockeystick():
    """a hockey stick held in both hands (person body coordinates, hands at (+-92, -226))"""
    return f'<path d="M-92 -226 L60 -20 H130" fill="none" stroke="{K}" stroke-width="18" stroke-linecap="round"/><path d="M-92 -226 L60 -20 H130" fill="none" stroke="#c98a4b" stroke-width="9" stroke-linecap="round"/>'

def ketchup(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-26 0 V-90 Q-26 -110 -10 -120 H10 Q26 -110 26 -90 V0 Z" fill="#ef3b2c" {O}/><rect x="-10" y="-150" width="20" height="30" fill="#fff" {O4}/>'
            f'<rect x="-18" y="-70" width="36" height="34" rx="4" fill="#fff"/><ellipse cx="80" cy="0" rx="70" ry="18" fill="#fff" {O}/><path d="M50 -10 Q80 -36 110 -10 Z" fill="#a0482a" {O4}/></g>')

KIDS = ("changyong", "jessica", "natasha", "manka", "kipanik")

P = {}
# cover: the children stand together and wave, a big globe behind them
P["cover"] = svg("#c8f0a8", f'<rect width="600" height="600" fill="#c8f0a8"/>' + globe(300, 250, 190)
    + person("changyong", 90, 590, .5, "happy", over=silk()) + person("jessica", 195, 590, .5, "excited", wave=True) + person("natasha", 300, 590, .5, "happy")
    + person("manka", 405, 590, .5, "excited", over=beadcollar(), wave=True) + person("kipanik", 510, 590, .5, "happy", wear=("shirt", "pants", "shoes", "jacket"), colors=dict(jacket="#5a8ae0")))

# p3 new friends are all around the world; some are like you, and some are different
P["p3"] = svg("#d8f2ff", f'<rect width="600" height="600" fill="#d8f2ff"/>' + sun(520, 80, 36) + globe(300, 560, 300)
    + "".join(person(w, px, py, .32, "happy") for w, px, py in (("changyong", 110, 330), ("jessica", 210, 280), ("natasha", 300, 262), ("manka", 390, 280), ("kipanik", 490, 330))))

# p4 I am Chang-Yong, and I am ten; my family lives in South Korea
P["p4"] = svg("#e8f6ff", ground("#e8f6ff", "#8bd46a", 440, (520, 80), f'<path d="M-10 440 L120 250 L260 440 Z M200 440 L350 220 L500 440 Z" fill="#9ab8a0" {O}/>')
    + person("changyong", 300, 590, .82, "happy"))

# p5 I like going to school and playing ball; my best jacket is made of silk; my favorite food is barbecued beef
P["p5"] = svg("#fff1d6", ground("#fff1d6", "#8bd46a", 440) + person("changyong", 200, 590, .78, "excited", over=silk()) + grill(450, 560, .9)
    + ballz(110, 560, 30, "#ef3b2c", "#fff"))

# p6 Jessica is my name; I live in Australia; I am six
P["p6"] = svg("#ffe8c8", ground("#ffe8c8", "#e0a060", 440, (90, 80), f'<path d="M-10 440 Q150 360 300 410 Q450 340 610 400 V440 H-10 Z" fill="#c97a4a" {O}/>')
    + person("jessica", 300, 590, .82, "happy"))

# p7 I live with my mother and grandmother; my mother is a cook; I love to watch kangaroos hop around
joey = part("bob", f'<circle cx="0" cy="-130" r="24" fill="{ROO[0]}" {O4}/><path d="M-12 -152 l-6 -22 l14 12 Z M12 -152 l6 -22 l-14 12 Z" fill="{ROO[0]}" {O4}/><circle cx="-7" cy="-134" r="4" fill="{K}"/><circle cx="7" cy="-134" r="4" fill="{K}"/>')
P["p7"] = svg("#ffe8c8", ground("#ffe8c8", "#e0a060", 430, (520, 80)) + kangaroo(150, 560, .7, baby=joey, colors=ROO) + kangaroo(320, 520, .45, colors=ROO, flip=True)
    + person("jessica", 470, 600, .62, "excited"))

# p8 I am Natasha, and I am seven; my home is an apartment in Moscow, Russia; I like dancing
P["p8"] = svg("#e8e8f8", ground("#e8e8f8", "#c9ced6", 440, None, apartments()) + person("natasha", 300, 590, .78, "excited", wave="both"))

# p9 I wear a fur hat and coat in winter; I play in the snow; I love to eat pancakes
P["p9"] = svg("#cfdcec", f'<rect width="600" height="600" fill="#cfdcec"/>' + snowfall() + f'<path d="M-10 440 Q300 420 610 440 V610 H-10 Z" fill="#ffffff" {O}/>'
    + person("natasha", 220, 590, .8, "happy", hat=furhat(), over=wintercoat("#ef3b2c")) + pancakes(460, 560, .9))

# p10 I live in Tanzania; Manka is my name; we live in a hut with a grass roof; my father takes care of our cows
P["p10"] = svg("#ffe9c0", ground("#ffe9c0", "#c9b86a", 430, (520, 80)) + hut(170, 450, .9) + cow8(450, 470, .34) + cow8(520, 520, .3, "beef")
    + person("manka", 330, 590, .78, "excited", over=beadcollar()))

# p11 I get water from a well; I make toys out of clay
P["p11"] = svg("#ffe9c0", ground("#ffe9c0", "#c9b86a", 430, (90, 80)) + well(420, 560, .9) + person("manka", 200, 590, .78, "happy", over=beadcollar()) + claytoys(300, 590, .7))

# p12 I am Kipanik; I live in Canada, where it is cold; my dogs pull me on my sled
P["p12"] = svg("#d8e8f8", f'<rect width="600" height="600" fill="#d8e8f8"/>' + "".join(pine(px, 420, .55) for px in (60, 160, 520))
    + f'<path d="M-10 420 Q300 400 610 420 V610 H-10 Z" fill="#ffffff" {O}/>' + snowfall(12, 16, 400)
    + person("kipanik", 110, 590, .68, "happy", hat=parkahood(), wear=("shirt", "pants", "shoes", "jacket"), colors=dict(jacket="#5a8ae0")) + sled(250, 580, .75) + huskies(500, 570, .36))

# p13 I play hockey with my friends; our dads hunt animals for food; I like meat with ketchup
P["p13"] = svg("#d8e8f8", f'<rect width="600" height="600" fill="#d8e8f8"/>' + "".join(pine(px, 430, .5) for px in (60, 540)) + f'<path d="M-10 430 Q300 410 610 430 V610 H-10 Z" fill="#ffffff" {O}/>'
    + pond_ice() + person("kipanik", 230, 590, .72, "excited", hat=parkahood("#ef3b2c"), wear=("shirt", "pants", "shoes", "jacket"), colors=dict(jacket="#5a8ae0"), over=hockeystick())
    + part("drift", f'<ellipse cx="380" cy="575" rx="20" ry="8" fill="{K}"/>')
    + f'<rect x="400" y="372" width="170" height="16" rx="5" fill="#a0683a" {O4}/><path d="M416 388 V432 M554 388 V432" stroke="{K}" stroke-width="10"/>' + ketchup(440, 372, .6))

# p14 how are you like these children?  How are you different?
P["p14"] = svg("#ffe9f0", f'<rect width="600" height="600" fill="#ffe9f0"/>' + f'<path d="M-10 470 Q300 450 610 470 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + person("changyong", 80, 600, .52, "happy", over=silk()) + person("jessica", 190, 600, .52, "happy") + person("natasha", 300, 600, .52, "excited", wave=True)
    + person("manka", 410, 600, .52, "happy", over=beadcollar()) + person("kipanik", 520, 600, .52, "happy", wear=("shirt", "pants", "shoes", "jacket"), colors=dict(jacket="#5a8ae0"))
    + part("bob", f'<text x="300" y="150" text-anchor="middle" {FONT} font-size="120" fill="#ff5fa2" stroke="{K}" stroke-width="3">?</text>'))

save("friends-around-the-world", P)

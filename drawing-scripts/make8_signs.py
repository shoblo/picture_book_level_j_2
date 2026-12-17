"""Signs Are Everywhere — new pictures for Picture books 8th.
A new little town drawn here (not the book's street): a toy shop, a cafe and a flower shop with signs on
their fronts, posts with a bus-stop and a parking sign, an OPEN sign in a window, PUSH on a door and a banner
over the street; a crossing with a traffic light and a walk signal; a road with direction arrows and a speed
sign; warning diamonds for children and for ducks; a winding country road; a yard-sale sign and a lost-cat
poster; and an ice-cream shop with a big NEW sign.  Kids from the roster walk through.
Moving parts: eyes blink, the banner and hanging signs swing (tilt), the traffic light and the
NEW sign twinkle, balloons bob."""
from b8lib import *

car = borrow8("make_city.py", ["car", "wheel"])["car"]

def sky(c="#d8f2ff"):
    return f'<rect width="600" height="600" fill="{c}"/>' + sun(520, 70, 30) + cloud(150, 70, .7)

def pavement(y=470):
    return f'<rect y="{y}" width="600" height="{600 - y}" fill="#c9ced6"/><path d="M0 {y} H600" stroke="{K}" stroke-width="6"/>'

def post(x, y, h=240):
    return f'<rect x="{x - 8}" y="{y - h}" width="16" height="{h}" fill="#8a8f9e" {O4}/>'

def board(x, y, w, h, c, label, tc="#fff", size=30, shape="rect"):
    """a sign face centred at x,y"""
    if shape == "diamond":
        face = f'<path d="M{x} {y - h / 2} L{x + w / 2} {y} L{x} {y + h / 2} L{x - w / 2} {y} Z" fill="{c}" {O}/>'
    elif shape == "octagon":
        r = w / 2; k = r * .414
        face = f'<path d="M{x - k} {y - r} H{x + k} L{x + r} {y - k} V{y + k} L{x + k} {y + r} H{x - k} L{x - r} {y + k} V{y - k} Z" fill="{c}" {O}/>'
    elif shape == "circle":
        face = f'<circle cx="{x}" cy="{y}" r="{w / 2}" fill="{c}" {O}/>'
    else:
        face = f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="8" fill="{c}" {O}/>'
    lines = label.split("|")
    txt = "".join(text(x, y + size * .35 + (i - (len(lines) - 1) / 2) * size * 1.05, t, size, tc) for i, t in enumerate(lines)) if label else ""
    return face + txt

def shop(x, w, c, label, awning, y=470, h=230):
    stripes = "".join(f'<rect x="{x + k}" y="{y - h - 4}" width="{min(30, w - k)}" height="40" fill="{awning if (k // 30) % 2 == 0 else "#fff"}"/>' for k in range(0, int(w), 30))
    return (f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{c}" {O}/>' + board(x + w / 2, y - h - 36, w - 20, 50, "#fff", label, K, 28)
            + stripes + f'<rect x="{x}" y="{y - h - 4}" width="{w}" height="40" fill="none" {O4}/>'
            + f'<rect x="{x + 14}" y="{y - 150}" width="{w * .5:.0f}" height="90" fill="#cfeaff" {O4}/><rect x="{x + w - 64}" y="{y - 130}" width="50" height="130" fill="#7a4a22" {O4}/>')

def trafficlight(x, y, lit="red"):
    cols = {"red": "#ef3b2c", "amber": "#ffb627", "green": "#3fbf7f"}
    lamps = "".join((part("twinkle", f'<circle cx="{x}" cy="{y - 330 + i * 54}" r="20" fill="{cols[k]}" {O4}/>') if k == lit else f'<circle cx="{x}" cy="{y - 330 + i * 54}" r="20" fill="#3d4651" {O4}/>') for i, k in enumerate(("red", "amber", "green")))
    return post(x, y, 260) + f'<rect x="{x - 34}" y="{y - 370}" width="68" height="170" rx="12" fill="#2b2b2b" {O}/>' + lamps

def walksign(x, y, walk=True):
    figure = (f'<circle cx="{x}" cy="{y - 290}" r="8" fill="#fff"/><path d="M{x} {y - 280} l-4 26 l-12 22 M{x - 4} {y - 254} l14 20 M{x} {y - 274} l14 12 M{x} {y - 274} l-16 8" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
              if walk else f'<path d="M{x - 14} {y - 250} v-40 a6 6 0 0 1 12 0 v20 v-30 a6 6 0 0 1 12 0 v30 v-24 a6 6 0 0 1 12 0 v44 q0 20 -20 20 h-6 q-20 0 -22 -20 Z" fill="#ff8a1f"/>')
    return post(x, y, 230) + f'<rect x="{x - 40}" y="{y - 320}" width="80" height="90" rx="10" fill="#2b2b2b" {O}/>' + figure

def icon_kids(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{K}"><circle cx="-18" cy="-34" r="9"/><circle cx="18" cy="-28" r="8"/>'
            f'<path d="M-24 -22 h12 l6 30 l-10 0 l-4 -14 l-6 14 l-10 0 Z M12 -16 h12 l5 26 h-9 l-3 -12 l-5 12 h-9 Z"/></g>')

def icon_duck(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})" fill="{K}"><ellipse cx="0" cy="6" rx="28" ry="16"/><circle cx="20" cy="-14" r="11"/><path d="M30 -16 l14 4 l-14 4 Z"/><path d="M-26 0 l-12 -10 l4 16 Z"/></g>'

def icon_wiggle(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 40 V20 Q-20 6 0 -8 Q20 -22 0 -36" fill="none" stroke="{K}" stroke-width="10"/><path d="M-14 -30 L0 -50 L14 -30 Z" fill="{K}"/></g>'

def lostcat_poster(x, y, rot=-4):
    cat = (f'<ellipse cx="0" cy="10" rx="26" ry="18" fill="#ff9f43" {O4}/><circle cx="0" cy="-16" r="16" fill="#ff9f43" {O4}/>'
           f'<path d="M-14 -26 l-4 -16 l12 8 M14 -26 l4 -16 l-12 8" fill="#ff9f43" stroke="{K}" stroke-width="3"/><circle cx="-6" cy="-18" r="2.5" fill="{K}"/><circle cx="6" cy="-18" r="2.5" fill="{K}"/>')
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-60" y="-80" width="120" height="160" fill="#fff" {O4}/>' + text(0, -50, "LOST", 26, "#ef3b2c")
            + f'<g transform="translate(0 6)">{cat}</g>' + text(0, 66, "CAT", 22, K) + "</g>")

P = {}
# cover: a little street with signs on the shops and on posts; a kid points at them
street = sky() + shop(20, 170, "#ffd27a", "TOYS", "#ef4b3c") + shop(210, 180, "#cfe8ff", "CAFE", "#2f9be1") + shop(410, 170, "#ffd6e6", "FLOWERS", "#3fbf7f") + pavement()
P["cover"] = svg("#d8f2ff", street + post(560, 590, 200) + board(560, 400, 70, 70, "#2f9be1", "P", "#fff", 46) + person("zoe", 300, 590, .4, wave=True))

# p3 signs are everywhere: on posts and on buildings
P["p3"] = svg("#d8f2ff", street + post(80, 590, 230) + board(80, 390, 110, 60, "#3fbf7f", "BUS", "#fff", 30) + post(520, 590, 200) + board(520, 400, 70, 70, "#2f9be1", "P", "#fff", 46))

# p4 signs in windows and on doors; they hang above streets.  Where else do you see signs?
banner = part("tilt", f'<path d="M0 40 Q300 90 600 40" fill="none" stroke="{K}" stroke-width="4"/><rect x="190" y="56" width="220" height="56" rx="8" fill="#ff5fa2" {O}/>' + text(300, 96, "FAIR TODAY", 30, "#fff"), "50% 0%")
win = board(140, 380, 80, 34, "#ef3b2c", "OPEN", "#fff", 20) + board(520, 400, 46, 24, "#fff", "PUSH", K, 14) + board(360, 380, 80, 34, "#ffd23f", "SALE", K, 20)
P["p4"] = svg("#d8f2ff", sky() + shop(40, 220, "#ffd27a", "BOOKS", "#7c4dff") + shop(330, 240, "#cfe8ff", "SHOES", "#ef4b3c") + pavement() + win + banner)

# p5 signs tell us what to do: when to walk and when not to walk, when to stop and when to go
crossing = f'<rect y="470" width="600" height="130" fill="#5a6470"/>' + "".join(f'<rect x="{x}" y="490" width="40" height="100" fill="#fff"/>' for x in range(140, 460, 70))
P["p5"] = svg("#d8f2ff", sky() + f'<rect y="300" width="600" height="170" fill="#a8d88a"/>' + crossing + trafficlight(90, 470, "red") + walksign(520, 470, False)
    + board(300, 250, 110, 110, "#ef3b2c", "STOP", "#fff", 30, "octagon") + post(300, 470, 160) + person("sam", 420, 470, .32, expr="lookup"))

# p6 signs tell us where to go, how far to go and how fast we can go.  What do these signs tell us?
road = f'<path d="M180 600 L280 300 H320 L420 600 Z" fill="#5a6470" {O4}/><path d="M300 600 V300" stroke="#ffd23f" stroke-width="6" stroke-dasharray="24 18"/>'
P["p6"] = svg("#d8f2ff", sky() + f'<path d="M-10 300 H610 V610 H-10 Z" fill="#8bd46a" {O}/>' + road
    + post(100, 520, 300) + board(100, 250, 170, 110, "#3fae49", "ZOO →|PARK ←", "#fff", 28) + post(500, 520, 240) + board(500, 300, 120, 110, "#fff", "SPEED|50", K, 28)
    + board(500, 420, 110, 54, "#3fae49", "BEACH 5", "#fff", 22))

# p7 signs give us warnings: about children playing, about animals on the road (ducks by the pond)
pond = f'<ellipse cx="500" cy="560" rx="110" ry="30" fill="#5ab8e6" {O4}/>'
ducks = "".join(f'<g transform="translate({x} 548)"><ellipse cx="0" cy="0" rx="20" ry="12" fill="#fff" {O4}/><circle cx="14" cy="-14" r="9" fill="#fff" {O4}/><path d="M22 -14 l10 3 l-10 3 Z" fill="#ff9f1c" stroke="{K}" stroke-width="2"/></g>' for x in (470, 520))
P["p7"] = svg("#d8f2ff", sky() + f'<path d="M-10 380 H610 V610 H-10 Z" fill="#8bd46a" {O}/><rect y="440" width="600" height="60" fill="#5a6470"/>' + pond + part("bob", ducks)
    + post(140, 440, 220) + board(140, 260, 120, 120, "#ffd23f", "", K, 20, "diamond") + icon_kids(140, 270, 1.1)
    + post(400, 440, 220) + board(400, 260, 120, 120, "#ffd23f", "", K, 20, "diamond") + icon_duck(400, 264, 1.1)
    + person("mia", 260, 590, .34, wave=True))

# p8 they tell us to drive slowly on winding roads.  What do these signs warn us about?
wind = f'<path d="M260 600 C120 520 520 470 330 400 C200 350 420 330 330 300" fill="none" stroke="{K}" stroke-width="56"/><path d="M260 600 C120 520 520 470 330 400 C200 350 420 330 330 300" fill="none" stroke="#5a6470" stroke-width="46"/>'
P["p8"] = svg("#d8f2ff", sky() + f'<path d="M-10 300 Q300 270 610 300 V610 H-10 Z" fill="#8bd46a" {O}/>' + wind
    + post(110, 560, 230) + board(110, 380, 120, 120, "#ffd23f", "", K, 20, "diamond") + icon_wiggle(110, 384, 1.1)
    + post(500, 560, 230) + board(500, 380, 100, 100, "#fff", "SLOW", K, 26, "circle") + car(380, 560, .5, "#2f9be1"))

# p9 people make signs for lots of things: for sales and for lost animals
house_ = f'<rect x="300" y="200" width="270" height="270" fill="#fff3d6" {O}/><path d="M280 202 L435 110 L590 202 Z" fill="#7a8fa6" {O}/><rect x="410" y="350" width="60" height="120" fill="#2f9be1" {O4}/><rect x="330" y="250" width="60" height="50" fill="#cfeaff" {O4}/>'
yard = post(360, 560, 120) + part("tilt", board(360, 440, 190, 70, "#ffd23f", "YARD SALE", K, 26), "50% 0%")
P["p9"] = svg("#d8f2ff", sky() + house_ + f'<path d="M-10 470 H610 V610 H-10 Z" fill="#8bd46a" {O}/>' + tree(130, 470, 1.0) + lostcat_poster(130, 380)
    + yard + f'<rect x="440" y="500" width="120" height="16" fill="#a0683a" {O4}/><circle cx="470" cy="488" r="12" fill="#ef4b3c" {O4}/><rect x="500" y="474" width="40" height="26" fill="#2f9be1" {O4}/>'
    + person("leo", 230, 590, .36, expr="lookup"))

# p10 people make signs to advertise things.  What other things do people make signs for?
icecream = f'<path d="M-20 0 L0 50 L20 0 Z" fill="#e8b468" {O4}/><circle cx="0" cy="-10" r="22" fill="#ff8fb1" {O4}/>'
P["p10"] = svg("#d8f2ff", sky() + f'<rect x="90" y="220" width="420" height="250" fill="#e8f7ff" {O}/>' + board(300, 190, 300, 64, "#ff5fa2", "ICE CREAM", "#fff", 36)
    + f'<rect x="120" y="290" width="200" height="110" fill="#cfeaff" {O4}/><rect x="380" y="320" width="90" height="150" fill="#7a4a22" {O4}/>'
    + f'<g transform="translate(220 360) scale(1.2)">{icecream}</g>' + part("twinkle", board(420, 262, 100, 50, "#ffd23f", "NEW!", "#ef3b2c", 28)) + pavement()
    + balloons([(60, 150, "#ff5fa2"), (130, 110, "#3fbf7f")], strings_to=(100, 225)) + person("nina", 140, 590, .36, wave=True))

save("signs-are-everywhere", P)

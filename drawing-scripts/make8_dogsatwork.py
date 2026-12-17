"""Dogs at Work — new pictures for Picture books 8th.
Each page shows working dogs in one or two rounded panels: a hearing dog nudging its owner when the doorbell
rings, a guide dog in a harness at a crossing, a helper dog fetching a phone, a sheepdog, a dog pointing at birds
in the reeds, a dog chasing geese off a runway, a dog sniffing a wooden wall for bugs, a police dog, a fire-scene
dog, a dog checking bags, a water-rescue dog and a search dog, and a dog that is simply a friend.
Dogs are side-view sniffers (b3lib) in many coats, plus the sitting critter dog.
Moving parts: tails wag, eyes blink, birds and geese flap, the bell and hearts bob, water wobbles."""
from b8lib import *
import animals as A
import vehicles as V

_g = borrow8("make7_gaggle.py", ["goose"]); goose = _g["goose"]
_s = borrow8("make5_clouds.py", ["sheep"]); sheep = _s["sheep"]
_c = borrow8("make_city.py", ["car", "wheel"]); car = _c["car"]

COATS = {"gold": ("#e0a84a", "#b8742a"), "choc": ("#8a5626", "#5a3414"), "cream": ("#f2e2c0", "#c9a070"),
         "grey": ("#9aa3ad", "#5d6670"), "black": ("#4a4a52", "#2b2b30"), "red": ("#c9602a", "#8a3a14")}

def dog(x, y, s=.6, coat="gold", flip=False, head_dy=0, vest=""):
    c, patch = COATS[coat]
    g = sniffer(0, 0, 1, flip, c=c, patch=patch, head_dy=head_dy)
    f = -1 if flip else 1
    if vest:
        g += f'<g transform="scale({f} 1)"><path d="M-60 -130 Q0 -150 60 -130 L60 -86 Q0 -70 -60 -86 Z" fill="{vest}" {O4}/></g>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'

def harness(x, y, s=.6, flip=False):
    """a guide-dog harness handle over the dog's back"""
    f = -1 if flip else 1
    return f'<g transform="translate({x} {y}) scale({s * f} {s})"><path d="M-20 -140 L-50 -240 H20" fill="none" stroke="{K}" stroke-width="12" stroke-linecap="round"/><path d="M-70 -130 Q0 -150 50 -130" fill="none" stroke="#ef4b3c" stroke-width="16"/></g>'

def shades():
    """dark glasses (head coordinates)"""
    return f'<ellipse cx="-36" cy="-12" rx="30" ry="22" fill="{K}"/><ellipse cx="36" cy="-12" rx="30" ry="22" fill="{K}"/><path d="M-8 -14 H8" stroke="{K}" stroke-width="8"/>'

def panel(x, y, w, h, inner, cid, bg="#dff3ff"):
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22"/></clipPath>'
            f'<g clip-path="url(#{cid})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>{inner}</g>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="none" stroke="{K}" stroke-width="7"/>')

def two(left, right, bgl="#dff3ff", bgr="#fff4d6", page=""):
    return (f'<rect width="600" height="600" fill="#fffbe8"/>' + panel(20, 60, 270, 480, left, f"L{page}", bgl) + panel(310, 60, 270, 480, right, f"R{page}", bgr))

def grass_strip(x, w, y=430, c="#8bd46a"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{600 - y}" fill="{c}"/><path d="M{x} {y} H{x + w}" stroke="{K}" stroke-width="5"/>'

def bird(x, y, s=1):
    return part("flap", f'<path transform="translate({x} {y}) scale({s})" d="M-30 0 Q-15 -20 0 0 Q15 -20 30 0" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/>', "50% 50%")

P = {}
# cover: a gold guide dog in a red harness walks a man in sunglasses to the crossing
crossing = f'<rect y="430" width="600" height="170" fill="#7d8794"/>' + "".join(f'<rect x="{x}" y="470" width="50" height="110" fill="#fff"/>' for x in range(330, 600, 90))
P["cover"] = svg("#ffe98a", f'<rect width="600" height="600" fill="#ffe98a"/>' + crossing + f'<rect x="40" y="190" width="14" height="250" fill="#5d6670" {O4}/><rect x="20" y="150" width="54" height="60" rx="8" fill="#3d4651" {O4}/><circle cx="47" cy="180" r="16" fill="#3fbf7f"/>'
    + person("ben", 240, 560, .6, hat=shades()) + dog(380, 580, .9, "gold") + harness(380, 580, .9))

# p3 Introduction: dogs are friendly and smart; a girl throws a flying disc and her pup leaps for it
disc = part("drift", f'<ellipse cx="430" cy="170" rx="44" ry="14" fill="#ff5fa2" {O4}/>')
P["p3"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/>' + cloud(110, 80, .7) + grass_strip(0, 600, 440) + person("zoe", 160, 590, .6, wave=True) + disc
    + f'<g transform="rotate(-18 420 420)">{dog(420, 470, .7, "cream")}</g>')

# p4 Dogs that help people: a dog hears the doorbell for its owner; a guide dog walks its owner safely
left = (f'<rect x="20" y="60" width="270" height="480" fill="#fff1d6"/><rect x="200" y="140" width="80" height="300" fill="#7cc35a" {O4}/>' + part("bob", f'<circle cx="230" cy="110" r="22" fill="#ffd23f" {O4}/><path d="M205 90 q-10 20 0 40 M255 90 q10 20 0 40" fill="none" stroke="{K}" stroke-width="4"/>')
        + armchair(90, 440, .55, "#7cc7ff", "#5aa9e6") + bust("dad", 95, 300, .45, expr="happy") + dog(160, 470, .45, "choc", head_dy=-20) + grass_strip(20, 270, 470, "#d9a066"))
right = (f'<rect x="310" y="60" width="270" height="480" fill="#dff3ff"/>' + grass_strip(310, 270, 440, "#c9ced6") + person("ben", 400, 520, .42, hat=shades())
         + dog(490, 530, .5, "gold") + harness(490, 530, .5))
P["p4"] = svg("#fffbe8", two(left, right, page="4"))

# p5 a dog fetches a phone for a man who can't move; a little dog makes a sad lady smile
phone = f'<rect x="0" y="0" width="34" height="54" rx="6" fill="#3d4651" stroke="{K}" stroke-width="4"/>'
left = (grass_strip(20, 270, 440, "#d9a066") + dog(150, 500, .55, "gold") + f'<g transform="translate(205 395) rotate(20)">{phone}</g>')
right = (grass_strip(310, 270, 440, "#d9a066") + armchair(440, 470, .6, "#ff9f6b", "#e07a4a") + bust("grandpa", 440, 330, .45, expr="happy")
         + A.critter(510, 535, .32, "dog") + heart(500, 200, .5))
P["p5"] = svg("#fffbe8", two(left, right, "#e8f6ff", "#ffe9f2", page="5"))

# p6 Some dogs work outdoors: a sheepdog brings home a lost sheep; a dog points at wild birds in the reeds
left = (f'<path d="M20 330 Q150 300 290 330 V540 H20 Z" fill="#8bd46a" stroke="#000" stroke-width="5"/>' + sheep(90, 330, .5) + sheep(200, 320, .45) + sheep(250, 420, .5)
        + dog(130, 520, .55, "black"))
right = (grass_strip(310, 270, 380) + "".join(f'<path d="M{rx} 560 Q{rx + 6} 420 {rx + 16} 360" fill="none" stroke="#3f9a3a" stroke-width="8"/>' for rx in (320, 350, 380, 540, 565))
         + dog(450, 540, .55, "choc", head_dy=-30) + bird(390, 150) + bird(460, 120, .8) + bird(520, 170, .9))
P["p6"] = svg("#fffbe8", two(left, right, "#cfeeff", "#dff6ff", page="6"))

# p7 Some work is strange: a dog chases geese away from an airport; a dog sniffs out bugs in a wooden wall
left = (f'<rect x="20" y="380" width="270" height="160" fill="#9aa3ad"/><path d="M40 460 H270" stroke="#fff" stroke-width="8" stroke-dasharray="30 20"/>' + V.plane(150, 160, .3)
        + part("flap", goose(90, 340, .45)) + part("flap", goose(220, 300, .4, flip=True)) + dog(170, 520, .5, "cream"))
wall = "".join(f'<rect x="440" y="{yy}" width="140" height="60" fill="#c98a4b" stroke="#8a5626" stroke-width="4"/>' for yy in range(60, 480, 60))
bugs = "".join(f'<g transform="translate({bx} {by})"><ellipse rx="9" ry="6" fill="{K}"/><path d="M-6 -4 l-6 -6 M6 -4 l6 -6" stroke="{K}" stroke-width="2"/></g>' for bx, by in ((470, 180), (520, 260), (490, 330)))
right = wall + part("bob", bugs) + grass_strip(310, 270, 480, "#d9a066") + dog(390, 540, .55, "choc", head_dy=-40)
P["p7"] = svg("#fffbe8", two(left, right, "#cfeeff", "#fff4d6", page="7"))

# p8 Dogs help keep us safe: a police dog runs beside a police car; a dog sniffs burnt wood to find how a fire started
left = (grass_strip(20, 270, 400, "#c9ced6") + car(150, 390, .7, "#2f7de1") + person("uncle", 250, 520, .35, hat=policecap(), colors=dict(shirt="#24407a", pants="#24407a")) + dog(110, 530, .5, "grey"))
burnt = "".join(f'<rect x="{bx}" y="{by}" width="80" height="18" rx="6" fill="#3d3030" {O4}/>' for bx, by in ((360, 470), (430, 490), (400, 510)))
right = grass_strip(310, 270, 420, "#b8b0a6") + f'<path d="M340 420 V300 L380 250 L420 300 V420 Z" fill="#7a6a6a" {O4}/>' + burnt + dog(500, 530, .5, "cream", head_dy=-30)
P["p8"] = svg("#fffbe8", two(left, right, "#dff3ff", "#e9e2da", page="8"))

# p9 a dog sniffs bags at the airport; a dog swims out to a swimmer; a dog finds a lost hiker
bag = f'<rect x="60" y="430" width="90" height="70" rx="12" fill="#7c4dff" {O4}/><rect x="90" y="414" width="30" height="20" rx="6" fill="none" stroke="#000" stroke-width="5"/>'
c1 = panel(20, 60, 180, 480, grass_strip(20, 180, 500, "#c9ced6") + bag + dog(140, 530, .38, "gold", flip=True, head_dy=30), "c1", "#e9e2ff")
water = part("bob", f'<rect x="210" y="300" width="180" height="240" fill="#5aa9e6"/>' + "".join(f'<path d="M{wx} {wy} q15 -10 30 0" fill="none" stroke="#fff" stroke-width="4"/>' for wx, wy in ((230, 340), (300, 380), (250, 450))))
ring = f'<circle cx="250" cy="314" r="24" fill="none" stroke="#ef4b3c" stroke-width="12"/>'
c2 = panel(210, 60, 180, 480, bust("kai", 250, 280, .2, expr="happy") + water + ring + f'<g transform="translate(330 300) scale(.42)"><ellipse cx="0" cy="-40" rx="90" ry="40" fill="#e0a84a" {O}/><circle cx="-90" cy="-60" r="40" fill="#e0a84a" {O}/><circle cx="-100" cy="-66" r="6" fill="{K}"/></g>', "c2", "#dff6ff")
c3 = panel(400, 60, 180, 480, bust("jack", 470, 390, .25, expr="happy") + grass_strip(400, 180, 420) + gift(530, 520, .3, "#fff", "#ef3b2c") + dog(520, 520, .38, "grey", flip=True), "c3", "#eaf8e0")
P["p9"] = svg("#fffbe8", f'<rect width="600" height="600" fill="#fffbe8"/>' + c1 + c2 + c3)

# p10 Conclusion: dogs learn many jobs — but a dog's best work is to be a friend
P["p10"] = svg("#ffe9f2", f'<rect width="600" height="600" fill="#ffe9f2"/>' + hills(430) + person("mia", 200, 590, .6, wave=True) + dog(380, 590, .75, "gold")
    + heart(300, 160, .9) + heart(200, 200, .5) + heart(420, 210, .5))

save("dogs-at-work", P)

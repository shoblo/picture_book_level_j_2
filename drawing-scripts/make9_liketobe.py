"""I'd Like to Be — new pictures for Picture books 9th (the Level H reading of this book).
Kai (a roster boy) dreams of a job or character on every page and acts it out in a scene of its own; the
costume pieces are borrowed from the 6th site's version (clown wig, ruffle, jersey, garden hat, watering can,
mermaid tail, cowboy hat, vest, beret, palette, brush, pirate hat and coat, sword, space suit and helmet, safari
hat, trumpet) but every scene here is new: a circus ring with a crying friend cheering up, a street court, a
vegetable patch with seed packets and weeds, a rock in the sea with two dolphins, a camp under the stars with a
horse and cows, a dance floor with notes, a city wall mural, a pirate deck with a gold chest, space with a rocket
and a new planet, a zoo pool with a seal doing a trick, a park band, and Kai with friends dreaming in thought clouds.
Moving parts: eyes blink, notes and the ball bob, stars twinkle, waves and dolphins tilt, the cloud drifts.
The sun never moves, and nothing here spins."""
from b9lib import *

_C = borrow9("make6_idliketobe.py", ["clownwig", "ruffle", "jersey", "gardenhat", "wateringcan", "mermaidtail", "seaweed", "cowboyhat", "vestbandana",
                                      "beret", "palette", "brush", "piratehat", "sword", "piratecoat", "helmet", "spacesuit", "safarihat", "trumpet"])
clownwig, ruffle, jersey, gardenhat, wateringcan = _C["clownwig"], _C["ruffle"], _C["jersey"], _C["gardenhat"], _C["wateringcan"]
mermaidtail, seaweed, cowboyhat, vestbandana = _C["mermaidtail"], _C["seaweed"], _C["cowboyhat"], _C["vestbandana"]
beret, palette, brush, piratehat, sword, piratecoat = _C["beret"], _C["palette"], _C["brush"], _C["piratehat"], _C["sword"], _C["piratecoat"]
helmet, spacesuit, safarihat, trumpet = _C["helmet"], _C["spacesuit"], _C["safarihat"], _C["trumpet"]
chest, ship = (lambda d: (d["chest"], d["ship"]))(borrow9("make9_blackbeard.py", ["chest", "coins", "ship", "flag"]))
cow8 = borrow9("make8_food.py", ["cow8"])["cow8"]
campfire = borrow9("make7_camping.py", ["campfire"])["campfire"]
seedpack = borrow9("make9_butterfly.py", ["seedpack"])["seedpack"]
rocket = borrow9("make_goingaway.py", ["rocket"])["rocket"]
seal = borrow9("make6_animals.py", ["seal"])["seal"]

KAI = "kai"
def kai(x, y, s=.7, expr="happy", hat="", over="", under="", wave=False, colors=None, wear=("shirt", "pants", "shoes")):
    return person(KAI, x, y, s, expr, hat=hat, over=over, under=under, wave=wave, colors=colors, wear=wear)

def hoopstand(x, y):
    return (f'<rect x="{x - 8}" y="{y - 330}" width="16" height="330" fill="#8a96a0" {O4}/><rect x="{x - 70}" y="{y - 420}" width="140" height="100" fill="#fff" {O}/>'
            f'<rect x="{x - 30}" y="{y - 390}" width="60" height="44" fill="none" stroke="#ef4b3c" stroke-width="6"/><ellipse cx="{x}" cy="{y - 330}" rx="44" ry="10" fill="none" stroke="#ff8a1f" stroke-width="7"/>'
            + "".join(f'<path d="M{x + dx} {y - 330} L{x + dx * .6:.0f} {y - 280}" stroke="#fff" stroke-width="3"/>' for dx in (-40, -14, 14, 40)))

def bball(x, y, r=34):
    return part("bob", f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ff8a1f" {O}/><path d="M{x - r} {y} H{x + r} M{x} {y - r} V{y + r} M{x - r * .7:.0f} {y - r * .7:.0f} Q{x} {y} {x - r * .7:.0f} {y + r * .7:.0f} M{x + r * .7:.0f} {y - r * .7:.0f} Q{x} {y} {x + r * .7:.0f} {y + r * .7:.0f}" fill="none" stroke="{K}" stroke-width="3"/>')

def veg(x, y, kind):
    if kind == "carrot":
        return f'<path d="M{x - 14} {y} L{x} {y + 40} L{x + 14} {y} Z" fill="#ff8a1f" {O4}/><path d="M{x} {y} l-14 -30 M{x} {y} l0 -34 M{x} {y} l14 -30" stroke="#3fae49" stroke-width="7" stroke-linecap="round"/>'
    return f'<circle cx="{x}" cy="{y - 10}" r="22" fill="#7cd35a" {O4}/><circle cx="{x - 8}" cy="{y - 18}" r="7" fill="#bff07a"/>'

def weed(x, y):
    return f'<path d="M{x} {y} q-16 -30 -6 -50 M{x} {y} q4 -36 18 -46 M{x} {y} q-30 -10 -34 -26" fill="none" stroke="#6a8a2a" stroke-width="7" stroke-linecap="round"/>'

def mural(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff6e4" {O}/><path d="M{x} {y + h} Q{x + w * .3} {y + h * .3} {x + w * .55} {y + h} Z" fill="#3fbf7f"/>'
            f'<path d="M{x + w * .4} {y + h} Q{x + w * .7} {y + h * .2} {x + w} {y + h} Z" fill="#7c4dff"/><circle cx="{x + w * .25}" cy="{y + h * .3}" r="{h * .14}" fill="#ef4b3c"/>'
            f'<path d="M{x + w * .5} {y + h * .25} q40 -30 80 0" fill="none" stroke="#2f9be1" stroke-width="12" stroke-linecap="round"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{K}" stroke-width="6"/>')

def bricks(c="#d98a6a", top=0, bottom=470):
    return f'<rect y="{top}" width="600" height="{bottom - top}" fill="{c}"/>' + "".join(
        f'<path d="M0 {yy} H600" stroke="#b5664a" stroke-width="3"/>' + "".join(f'<path d="M{xx + (30 if (yy // 30) % 2 else 0)} {yy} v30" stroke="#b5664a" stroke-width="3"/>' for xx in range(0, 600, 60)) for yy in range(top, bottom, 30))

def gold(x, y):
    return part("twinkle", "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="13" fill="#ffd23f" {O4}/>' for dx, dy in ((-40, 0), (-14, -6), (12, 0), (38, -4), (-26, -22), (0, -26), (26, -22))))

def dreamhat(kind):
    """a small picture for a thought cloud"""
    return {"helmet": f'<circle cx="0" cy="0" r="40" fill="#dff3ff" {O}/><rect x="-24" y="34" width="48" height="12" rx="4" fill="#d7dde3" {O4}/>',
            "cowboy": f'<g transform="scale(.32)">{cowboyhat()}</g>',
            "pirate": f'<g transform="scale(.32)">{piratehat(False)}</g>',
            "clown": f'<g transform="scale(.3)">{clownwig()}</g><circle cx="0" cy="0" r="10" fill="#ef4b3c" {O4}/>',
            "brush": f'<g transform="translate(-30 30) scale(.5)">{brush(0, 0)}</g>',
            "ball": f'<circle cx="0" cy="0" r="30" fill="#ff8a1f" {O}/><path d="M-30 0 H30 M0 -30 V30" stroke="{K}" stroke-width="3"/>'}[kind]

P = {}
# cover: Kai dreams about being lots of things: helmet, cowboy hat, pirate hat in a thought cloud
dreams = "".join(f'<g transform="translate({300 + dx} {150 + dy})">{dreamhat(k)}</g>' for dx, dy, k in ((-90, 0, "helmet"), (0, -6, "cowboy"), (90, 0, "pirate")))
P["cover"] = svg("#e6e0ff", f'<rect width="600" height="600" fill="#e6e0ff"/>' + part("twinkle", stars([(60, 360, .8), (540, 380, .8), (520, 520, .5)], "#ffd23f"))
    + think(300, 150, 360, 170, dreams, head=(250, 330)) + kai(250, 590, .62, "lookup"))

# p3 a silly clown, to see your frown turn upside down: Kai the clown cheers up a sad friend in the circus ring
P["p3"] = svg("#ffe2ec", f'<rect width="600" height="600" fill="#ffe2ec"/>' + "".join(f'<path d="M{x} 0 L{x + 60} 0 L300 330 Z" fill="#ffb3c8" opacity=".6"/>' for x in range(-60, 660, 120))
    + f'<ellipse cx="300" cy="540" rx="320" ry="90" fill="#ef4b3c" {O}/><ellipse cx="300" cy="545" rx="270" ry="66" fill="#ffd27a"/>'
    + person("nina", 450, 590, .52, "sad") + kai(220, 590, .62, "excited", hat=clownwig() + f'<circle cx="0" cy="14" r="18" fill="#ef4b3c" {O4}/>', over=ruffle(), wave=True, colors=dict(shirt="#2f9be1", pants="#ffd23f"))
    + part("bob", f'<circle cx="360" cy="230" r="20" fill="#3fbf7f" {O4}/><circle cx="400" cy="190" r="20" fill="#ffd23f" {O4}/><circle cx="440" cy="230" r="20" fill="#7c4dff" {O4}/>'))

# p4 play a game of ball and be a star when I grow tall: Kai shoots at a street hoop
P["p4"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + part("drift", cloud(120, 90, .5)) + f'<rect y="470" width="600" height="140" fill="#9aa3ad" {O}/><path d="M60 600 Q300 500 540 600" fill="none" stroke="#fff" stroke-width="6"/>'
    + hoopstand(470, 520) + kai(230, 590, .66, "excited", over=jersey(), wave="both", colors=dict(shirt="#ef4b3c", pants="#2f3f8a")) + bball(330, 180, 30)
    + part("twinkle", stars([(110, 120, .7), (420, 80, .5)], "#ffd23f")))

# p5 a gardener: sow many seeds, water the plants, and pull out the weeds
P["p5"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/>' + sun(520, 80, 36) + f'<rect y="430" width="600" height="180" fill="#8a5a34" {O}/>'
    + "".join(veg(x, 470, "carrot" if k % 2 else "cabbage") for k, x in enumerate((340, 400, 460, 520))) + weed(70, 560) + weed(560, 560)
    + seedpack(100, 450, .7, -10) + kai(220, 590, .64, "happy", hat=gardenhat(), over=wateringcan(), colors=dict(shirt="#3fbf7f", pants="#3f6fb5")))

# p6 a mermaid swimming in the sea, singing to the dolphins and having them sing to me
P["p6"] = svg("#5ab8e6", f'<rect width="600" height="600" fill="#5ab8e6"/><rect y="250" width="600" height="360" fill="#2f86d0"/>' + waves(250)
    + f'<path d="M120 600 Q140 430 260 420 Q380 430 400 600 Z" fill="#9aa3ad" {O}/>' + seaweed(60, 600, 220) + seaweed(540, 600, 200)
    + kai(260, 520, .5, "smile", over=mermaidtail(), wear=("shirt",), colors=dict(shirt="#ffd23f"))
    + part("tilt", A.dolphin(480, 300, .55, flip=True), "50% 50%") + part("tilt", A.dolphin(130, 230, .45), "50% 50%")
    + notes([(350, 140, .8), (420, 110, .7), (190, 120, .7)]))

# p7 a cowboy riding on a horse, sleeping under the stars, and seeing the cows, of course
P["p7"] = svg("#2a2e5e", f'<rect width="600" height="600" fill="#2a2e5e"/>' + part("twinkle", stars([(60, 60, .7), (180, 120, .5), (300, 50, .6), (430, 100, .5), (550, 60, .7), (500, 200, .4)], "#fff36b"))
    + moon(110, 110, 34) + f'<path d="M-10 420 Q300 400 610 420 V610 H-10 Z" fill="#5a7a3a" {O}/>'
    + cow8(510, 440, .35) + cow8(410, 430, .3, flip=True) + horse(110, 470, .5) + campfire(450, 575, .7)
    + kai(300, 590, .55, "happy", hat=cowboyhat(), over=vestbandana(), colors=dict(pants="#3f6fb5")))

# p8 a dancer dancing to the beat; music makes me happy, you see it in my feet
P["p8"] = svg("#f7d9ff", f'<rect width="600" height="600" fill="#f7d9ff"/>' + "".join(f'<path d="M{x} -10 L{x - 110} 600 H{x + 110} Z" fill="#fff6c8" opacity=".35"/>' for x in (180, 440))
    + f'<rect y="490" width="600" height="110" fill="#c98a4b" {O}/>' + "".join(f'<rect x="{x}" y="490" width="60" height="110" fill="{"#ff5fa2" if k % 2 else "#7c4dff"}" opacity=".35"/>' for k, x in enumerate(range(0, 600, 60)))
    + kai(300, 590, .7, "excited", wave="both", colors=dict(shirt="#ff5fa2", pants="#2b2b36")) + notes([(110, 160, 1), (500, 180, 1), (140, 330, .7), (470, 340, .7)]))

# p9 an artist painting in the city: red, blue, green and purple will make it very pretty
P["p9"] = svg("#cfeeff", f'<rect width="600" height="600" fill="#cfeeff"/>' + bricks() + mural(60, 70, 480, 290) + f'<rect y="470" width="600" height="140" fill="#d7dde3" {O}/>'
    + "".join(f'<rect x="{x}" y="540" width="40" height="40" rx="4" fill="{c}" {O4}/>' for x, c in ((420, "#ef4b3c"), (470, "#2f9be1"), (520, "#3fbf7f")))
    + kai(240, 590, .62, "happy", hat=beret(), over=palette() + brush(), colors=dict(shirt="#fff", pants="#7c4dff")))

# p10 a pirate, strong and very bold, sailing all day looking for gold
P["p10"] = svg("#bfe6ff", f'<rect width="600" height="600" fill="#bfe6ff"/>' + sun(510, 80, 36) + f'<rect y="300" width="600" height="300" fill="#2f86d0"/>' + waves(300)
    + ship(130, 330, .35, flag_kind="skel") + f'<rect y="460" width="600" height="150" fill="#a8743f" {O}/>' + "".join(f'<path d="M0 {yy} H600" stroke="#7a4a24" stroke-width="4"/>' for yy in (500, 540, 580))
    + chest(460, 560, .9) + gold(460, 470) + kai(230, 590, .62, "excited", hat=piratehat(), over=piratecoat() + sword(), colors=dict(pants="#3d2a24")))

# p11 an astronaut working in space, flying a rocket to see a brand new place
P["p11"] = svg("#1c1640", f'<rect width="600" height="600" fill="#1c1640"/>' + part("twinkle", stars([(50, 60, .6), (200, 40, .5), (560, 90, .6), (80, 380, .5), (520, 470, .5), (300, 560, .4)], "#fff36b"))
    + f'<circle cx="470" cy="470" r="120" fill="#7c4dff" {O}/><path d="M360 440 Q470 400 590 460" fill="none" stroke="#b39dff" stroke-width="16"/><circle cx="430" cy="510" r="18" fill="#5a36c8"/>'
    + rocket(130, 300, .6) + part("bob", kai(320, 380, .5, "excited", hat=helmet(), over=spacesuit(), wave=True, colors=dict(shirt="#f2f2f2", pants="#f2f2f2", shoes="#d7dde3"))))

# p12 working with animals, a keeper at the zoo, teaching them silly tricks
P["p12"] = svg("#d8f2ff", f'<rect width="600" height="600" fill="#d8f2ff"/>' + part("drift", cloud(120, 80, .5)) + f'<rect y="430" width="600" height="180" fill="#c9e8a0" {O}/>'
    + f'<ellipse cx="420" cy="520" rx="170" ry="60" fill="#5ab8e6" {O}/><path d="M250 470 H600" stroke="#8a96a0" stroke-width="10"/>'
    + seal(420, 500, .7, flip=True) + bball(390, 330, 26) + kai(170, 590, .62, "excited", hat=safarihat(), wave=True, colors=dict(shirt="#c9a77a", pants="#7a5a3a")))

# p13 make music and play a tune so sweet, to share with people when we meet
P["p13"] = svg("#e9f7e0", f'<rect width="600" height="600" fill="#e9f7e0"/>' + sun(90, 80, 34) + tree(530, 440, .6) + f'<path d="M-10 440 Q300 420 610 440 V610 H-10 Z" fill="#8bd46a" {O}/>'
    + kai(260, 590, .64, "happy", over=trumpet(), colors=dict(shirt="#2f3f8a", pants="#2f3f8a")) + person("ben", 440, 590, .5, "excited", wave="both") + person("zoe", 90, 590, .48, "excited", wave=True)
    + notes([(360, 160, 1), (430, 120, .8), (500, 200, .7)]))

# p14 everyone has a dream of what they'd like to be; listen to your talents to find what you will be
P["p14"] = svg("#fff6c8", f'<rect width="600" height="600" fill="#fff6c8"/>' + part("twinkle", stars([(300, 40, .6), (40, 330, .5), (560, 330, .5)], "#ffd23f"))
    + "".join(think(cx, cy, 140, 96, f'<g transform="translate({cx} {cy})">{dreamhat(k)}</g>', head=(cx, hy)) for cx, cy, k, hy in ((105, 110, "brush", 350), (300, 210, "ball", 370), (495, 110, "clown", 350)))
    + person("zoe", 105, 590, .5, "lookup") + kai(300, 590, .46, "lookup") + person("nina", 495, 590, .5, "lookup"))

save("id-like-to-be", P)

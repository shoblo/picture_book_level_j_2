"""I Live in the City — new pictures for Picture books 9th.
Anna is drawn as roster girl Mia (a red top and a yellow skirt-coloured pair of pants), with Mom and Dad from the
roster; her friend Sasha is roster girl Nina; Mr. Abul, the grocer, is roster Uncle in a green apron.
New city props: Anna's brick apartment building (number 888 over the door, flat 2B at the window), tall towers
around the city centre, a busy street (the borrowed city bus and taxi, a car), a city park with trees, a pond and a
bench, a school with a bell, the grocery (borrowed shop) and a bank with columns, an art museum with big bright
paintings, and a history museum with a dinosaur skeleton and a small model train going round its track.
Moving parts: eyes blink, pigeons peck (tilt), clouds drift, the kite and ball bob, the bus and train wheels spin,
the city lights twinkle.  The sun never moves."""
from b9lib import *

citybus, taxi = (lambda d: (d["citybus"], d["taxi"]))(borrow9("make5_getaround.py", ["citybus", "taxi", "face"]))
pigeon, parkbench = (lambda d: (d["pigeon"], d["parkbench"]))(borrow9("make6_cityanimals.py", ["pigeon", "parkbench"]))
grocery = borrow9("make5_neighborhood.py", ["grocery"])["grocery"]
kite = borrow9("b4lib.py", ["kite"])["kite"]

ANNA = dict(shirt="#ef4b3c", pants="#ffb627", shoes="#ffffff")

def anna(x, y, s=.6, expr="happy", wave=False, over=""):
    return person("mia", x, y, s, expr, wave=wave, over=over, colors=ANNA)

def sky(c="#cfeeff", sun_at=(520, 80)):
    return f'<rect width="600" height="600" fill="{c}"/>' + (sun(*sun_at, 36) if sun_at else "") + part("drift", cloud(130, 80, .5))

def tower(x, y, w, h, c, win="#fff6c8", top=None):
    """a tall city tower standing on y"""
    cols = max(2, int((w - 20) // 26)); rows = max(2, int((h - 30) // 34))
    wins = "".join(f'<rect x="{x + 12 + i * (w - 24) / cols:.0f}" y="{y - h + 18 + j * 34}" width="{(w - 24) / cols - 8:.0f}" height="20" fill="{win}" {O4}/>' for i in range(cols) for j in range(rows))
    roof = {None: "", "spire": f'<path d="M{x + w / 2 - 16} {y - h} L{x + w / 2} {y - h - 70} L{x + w / 2 + 16} {y - h} Z" fill="{c}" {O}/>',
            "step": f'<rect x="{x + w * .2:.0f}" y="{y - h - 30}" width="{w * .6:.0f}" height="30" fill="{c}" {O}/>'}[top]
    return roof + f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{c}" {O}/>' + wins

def sidewalk(y=470, c="#d7dde3"):
    return f'<rect x="-10" y="{y}" width="620" height="140" fill="{c}" {O}/>' + "".join(f'<path d="M{xx} {y} L{xx - 30} 610" stroke="{K}" stroke-width="3" opacity=".2"/>' for xx in range(60, 700, 120))

def bank(x, y, w=260, h=230):
    cols = "".join(f'<rect x="{x + 30 + k * (w - 60) / 3:.0f}" y="{y - h + 70}" width="26" height="{h - 100}" fill="#f2f2ea" {O4}/>' for k in range(4))
    return (f'<rect x="{x}" y="{y - h + 50}" width="{w}" height="{h - 50}" fill="#dcd8c8" {O}/><path d="M{x - 14} {y - h + 54} L{x + w / 2} {y - h} L{x + w + 14} {y - h + 54} Z" fill="#cfcabb" {O}/>'
            + cols + f'<rect x="{x - 10}" y="{y - 30}" width="{w + 20}" height="30" fill="#bdb8a8" {O4}/>'
            + f'<circle cx="{x + w / 2}" cy="{y - h + 34}" r="14" fill="#ffd23f" {O4}/><text x="{x + w / 2}" y="{y - h + 40}" text-anchor="middle" font-size="18" {FONT}>$</text>')

def aptbuilding(x, y, w=380, h=420):
    """Anna's brick apartment building, door with 888 above it, steps, flat 2B window at (x+w-110, y-h+... )"""
    bricks = "".join(f'<path d="M{x} {yy} H{x + w}" stroke="#a0503a" stroke-width="2" opacity=".5"/>' for yy in range(y - h + 20, y, 22))
    wins = "".join(f'<rect x="{x + 30 + i * 90}" y="{y - h + 30 + j * 110}" width="60" height="76" fill="#cfeaff" {O4}/><path d="M{x + 60 + i * 90} {y - h + 30 + j * 110} v76" stroke="{K}" stroke-width="3"/>'
                   for i in range(4) for j in range(2) if not (i == 3 and j == 1))
    door = (f'<rect x="{x + w / 2 - 44}" y="{y - 140}" width="88" height="120" rx="8" fill="#3f7a5a" {O}/><circle cx="{x + w / 2 + 24}" cy="{y - 80}" r="6" fill="#ffd23f"/>'
            f'<rect x="{x + w / 2 - 50}" y="{y - 176}" width="100" height="30" rx="6" fill="#fff" {O4}/><text x="{x + w / 2}" y="{y - 153}" text-anchor="middle" font-size="24" {FONT}>888</text>')
    steps = "".join(f'<rect x="{x + w / 2 - 70 - k * 14}" y="{y - 20 + k * 10}" width="{140 + k * 28}" height="12" fill="#bdb8a8" {O4}/>' for k in range(3))
    return f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="#c96a4a" {O}/>' + bricks + wins + door + steps

def car(x, y, s=1, c="#ffb627"):
    wheels = part("spin", f'<circle cx="-60" cy="0" r="24" fill="#2b2b2b" {O4}/><circle cx="-60" cy="0" r="8" fill="#ccc"/>', "-60px 0px") + \
             part("spin", f'<circle cx="60" cy="0" r="24" fill="#2b2b2b" {O4}/><circle cx="60" cy="0" r="8" fill="#ccc"/>', "60px 0px")
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-110 -10 V-50 Q-100 -70 -60 -72 L-36 -110 H40 L70 -72 Q110 -70 110 -40 V-10 Z" fill="{c}" {O}/>'
            f'<path d="M-28 -100 H0 V-74 H-46 Z M10 -100 H36 L56 -74 H10 Z" fill="#cfeaff" {O4}/>{wheels}</g>')

def painting(x, y, w, h, kind, frame="#d9a35a"):
    inner = {"sun": f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#7fc8ff"/><circle cx="{x + w * .7}" cy="{y + h * .35}" r="{h * .2}" fill="#ffd23f"/><path d="M{x} {y + h} L{x + w * .4} {y + h * .45} L{x + w * .8} {y + h} Z" fill="#3fae49"/>',
             "shapes": f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff4e0"/><circle cx="{x + w * .3}" cy="{y + h * .4}" r="{h * .22}" fill="#ef4b3c"/><rect x="{x + w * .5}" y="{y + h * .2}" width="{w * .35}" height="{h * .5}" fill="#2f9be1"/><path d="M{x + w * .1} {y + h * .9} H{x + w * .9}" stroke="#7c4dff" stroke-width="10"/>',
             "flowers": f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#e9f7e0"/>' + "".join(f'<circle cx="{x + w * fx}" cy="{y + h * .45}" r="{h * .14}" fill="{c}"/><path d="M{x + w * fx} {y + h * .55} V{y + h * .95}" stroke="#3fae49" stroke-width="6"/>' for fx, c in ((.25, "#ff5fa2"), (.5, "#ffd23f"), (.75, "#7c4dff")))}[kind]
    return f'<rect x="{x - 14}" y="{y - 14}" width="{w + 28}" height="{h + 28}" fill="{frame}" {O}/>' + inner + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{K}" stroke-width="4"/>'

def museum_room(wall="#f3ead8", floor="#c9a06a", fy=470):
    return f'<rect width="600" height="600" fill="{wall}"/><rect y="{fy}" width="600" height="140" fill="{floor}" {O}/>' + "".join(f'<path d="M{xx} {fy} L{xx - 40} 600" stroke="{K}" stroke-width="3" opacity=".2"/>' for xx in range(80, 700, 130))

def skeleton(x, y, s=1):
    """a dinosaur skeleton on a stand, feet at x,y, facing left"""
    bone = "#f6efe0"
    ribs = "".join(f'<path d="M{rx} -250 Q{rx + 6} -200 {rx - 4} -170" fill="none" stroke="{K}" stroke-width="16" stroke-linecap="round"/><path d="M{rx} -250 Q{rx + 6} -200 {rx - 4} -170" fill="none" stroke="{bone}" stroke-width="8" stroke-linecap="round"/>' for rx in range(-60, 70, 24))
    spine = f'<path d="M-140 -330 Q-90 -260 0 -255 Q120 -250 230 -160" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M-140 -330 Q-90 -260 0 -255 Q120 -250 230 -160" fill="none" stroke="{bone}" stroke-width="12" stroke-linecap="round" stroke-dasharray="18 6"/>'
    legs = "".join(f'<path d="M{lx} -250 L{lx + 10} -130 L{lx - 6} -20" fill="none" stroke="{K}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/><path d="M{lx} -250 L{lx + 10} -130 L{lx - 6} -20" fill="none" stroke="{bone}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>' for lx in (-40, 60))
    skull = f'<path d="M-200 -360 Q-180 -400 -130 -380 Q-110 -350 -130 -320 L-210 -320 Q-230 -340 -200 -360 Z" fill="{bone}" {O}/><circle cx="-160" cy="-358" r="9" fill="{K}"/><path d="M-210 -330 l10 8 l10 -8 l10 8 l10 -8" fill="none" stroke="{K}" stroke-width="3"/>'
    stand = f'<rect x="-160" y="-20" width="420" height="30" rx="6" fill="#8a96a0" {O}/>'
    return f'<g transform="translate({x} {y}) scale({s})">{stand}{legs}{ribs}{spine}{skull}</g>'

def toytrain(x, y, s=1):
    track = f'<ellipse cx="0" cy="0" rx="150" ry="36" fill="none" stroke="#7a4a24" stroke-width="12"/><ellipse cx="0" cy="0" rx="150" ry="36" fill="none" stroke="#c9a06a" stroke-width="4" stroke-dasharray="6 10"/>'
    def wheel(cx):
        return part("spin", f'<circle cx="{cx}" cy="0" r="9" fill="#2b2b2b" stroke="{K}" stroke-width="3"/>', f"{cx}px 0px")
    eng = (f'<g transform="translate(-40 34)"><rect x="-40" y="-50" width="60" height="40" fill="#ef4b3c" {O4}/><rect x="10" y="-70" width="34" height="60" fill="#ef4b3c" {O4}/>'
           f'<rect x="-30" y="-70" width="14" height="22" fill="#2b2b2b" {O4}/><rect x="60" y="-46" width="50" height="36" fill="#2f9be1" {O4}/>' + wheel(-26) + wheel(30) + wheel(74) + wheel(100) + '</g>')
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-180" y="-10" width="360" height="90" rx="10" fill="#6a4a8a" {O}/>{track}{eng}</g>'

def ballcatch(x, y):
    return part("bob", f'<circle cx="{x}" cy="{y}" r="16" fill="#fff" {O4}/><path d="M{x - 10} {y - 10} q8 10 0 20 M{x + 10} {y - 10} q-8 10 0 20" fill="none" stroke="#ef4b3c" stroke-width="3"/>')

def mitt(hx, hy, flip=False):
    f = -1 if flip else 1
    return f'<g transform="translate({hx} {hy}) scale({f} 1)"><path d="M-30 -10 Q-40 -60 0 -64 Q40 -60 34 -10 Q20 20 -20 18 Z" fill="#a8643a" {O}/><path d="M-14 -50 v40 M6 -54 v44" stroke="#5a3418" stroke-width="4"/></g>'

def sign_right(x, y):
    return (f'<rect x="{x - 4}" y="{y - 160}" width="8" height="160" fill="#8a96a0" {O4}/><rect x="{x - 60}" y="{y - 200}" width="120" height="50" rx="8" fill="#3fae49" {O4}/>'
            f'<path d="M{x - 36} {y - 175} H{x + 20} M{x + 6} {y - 188} L{x + 24} {y - 175} L{x + 6} {y - 162}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')

P = {}
# cover: Anna waves on the sidewalk below the tall buildings, pigeons at her feet
P["cover"] = svg("#bfe2ff", sky("#bfe2ff") + tower(10, 470, 120, 330, "#9ab0d0", top="step") + tower(150, 470, 110, 400, "#7f97c0", top="spire") + tower(380, 470, 120, 360, "#a9c1dd") + tower(500, 470, 110, 280, "#8aa6c8")
    + sidewalk() + anna(300, 590, .7, "excited", wave="both") + pigeon(120, 570, .4) + part("tilt", pigeon(480, 575, .4, flip=True), "50% 100%"))

# p3 my name is Anna; I live in the city, in an apartment: 888 Elm Street, apartment 2B
P["p3"] = svg("#cfeeff", sky(sun_at=(548, 70)) + aptbuilding(110, 480) + f'<rect x="388" y="256" width="44" height="26" rx="5" fill="#fff" {O4}/><text x="410" y="276" text-anchor="middle" font-size="18" {FONT}>2B</text>'
    + sidewalk(480) + person("mom", 120, 590, .5, "smile") + anna(220, 590, .42, "happy", wave=True))

# p4 my family lives near the city center; there are tall buildings all around us
P["p4"] = svg("#a9d8ff", f'<rect width="600" height="600" fill="#a9d8ff"/>' + tower(-10, 520, 140, 480, "#7f97c0", top="spire") + tower(140, 520, 110, 380, "#c9a06a") + tower(260, 520, 100, 440, "#9ab0d0", top="step") + tower(370, 520, 120, 500, "#8aa6c8") + tower(500, 520, 110, 360, "#b0889a")
    + sidewalk(520) + person("dad", 230, 595, .4, "lookup") + anna(330, 595, .32, "lookup"))

# p5 many people live and work in the city; the streets are full of cars and buses
P["p5"] = svg("#cfeeff", sky(sun_at=None) + tower(0, 300, 140, 300, "#c9a06a") + tower(150, 300, 130, 260, "#9ab0d0") + tower(300, 300, 140, 300, "#b0889a") + tower(460, 300, 140, 250, "#8aa6c8")
    + sidewalk(300) + f'<rect y="390" width="600" height="220" fill="#6a6f78" {O}/><path d="M0 495 H600" stroke="#fff" stroke-width="8" stroke-dasharray="40 30"/>'
    + person("uncle", 40, 385, .22, "smile") + person("aunt", 480, 385, .22, "happy") + person("ben", 560, 385, .18, "happy")
    + citybus(260, 480, .75) + car(470, 590, 1, "#ef4b3c") + taxi(140, 590, .7))

# p6 the city doesn't have many grassy places, but the city park has grass and trees
P["p6"] = svg("#cfeeff", sky(sun_at=None) + tower(0, 300, 120, 220, "#9ab0d0") + tower(130, 300, 90, 280, "#8aa6c8") + tower(400, 300, 100, 260, "#b0889a") + tower(500, 300, 110, 200, "#9ab0d0")
    + f'<path d="M-10 330 Q300 300 610 330 V610 H-10 Z" fill="#7cd35a" {O}/>' + tree(90, 470, .8) + tree(520, 450, .7) + tree(330, 380, .5)
    + f'<ellipse cx="300" cy="520" rx="140" ry="40" fill="#5ab8e6" {O}/>' + parkbench(440, 590, .7) + part("tilt", pigeon(200, 590, .35), "50% 100%"))

# p7 I go to the park with my mom and dad: Dad and I play catch, Mom and I fly kites
P["p7"] = svg("#d8f2ff", sky("#d8f2ff", (90, 80)) + f'<path d="M-10 420 Q300 400 610 420 V610 H-10 Z" fill="#8bd46a" {O}/>' + tree(560, 440, .6)
    + kite(470, 110, .8, tail_to=(430, 330)) + person("mom", 470, 590, .5, "happy", wave=True)
    + person("dad", 90, 590, .55, "happy", over=mitt(92, -226)) + anna(280, 590, .45, "excited", over=mitt(-92, -226, flip=True)) + ballcatch(180, 330))

# p8 everything is close in the city: Mom walks me to school; we walk two blocks then go right
school = (f'<rect x="300" y="200" width="300" height="270" fill="#f2c98a" {O}/><path d="M290 205 L450 120 L610 205 Z" fill="#ef4b3c" {O}/><circle cx="450" cy="170" r="20" fill="#ffd23f" {O4}/>'
          + "".join(f'<rect x="{wx}" y="250" width="60" height="60" fill="#cfeaff" {O4}/>' for wx in (330, 510)) + f'<rect x="420" y="370" width="60" height="100" fill="#2f9be1" {O4}/>')
P["p8"] = svg("#cfeeff", sky() + school + sidewalk() + sign_right(250, 470) + person("mom", 110, 590, .6, "smile") + anna(220, 590, .46, "happy"))

# p9 sometimes Sasha walks with us, past Mr. Abul's store and the bank; all our neighbors wave and say hi
P["p9"] = svg("#cfeeff", sky(sun_at=None) + grocery(-20, 470) + bank(330, 470) + sidewalk()
    + person("uncle", 70, 470, .35, "happy", wave=True, colors=dict(shirt="#3fae49")) + person("grandpa", 560, 470, .3, "smile", wave=True)
    + person("mom", 230, 595, .48, "smile") + anna(340, 595, .38, "happy", wave=True) + person("nina", 440, 595, .38, "excited", wave=True))

# p10 on Saturdays we go to museums; at the art museum I like the big paintings
P["p10"] = svg("#f3ead8", museum_room() + painting(40, 80, 220, 160, "sun") + painting(320, 60, 240, 200, "shapes") + painting(200, 290, 170, 120, "flowers")
    + person("dad", 110, 595, .45, "smile") + anna(300, 595, .38, "excited") + person("mom", 480, 595, .45, "happy"))

# p11 at the history museum I like to watch the small train, and the dinosaurs best
P["p11"] = svg("#e8e0f3", museum_room("#e8e0f3", "#b0a090") + skeleton(330, 430, .95) + toytrain(170, 520, .8) + anna(470, 595, .42, "excited", wave="both"))

# p12 I love living in the city; there's always something to do; the city is a great place to live
P["p12"] = svg("#ffb27a", f'<rect width="600" height="600" fill="#ffb27a"/><rect y="200" width="600" height="300" fill="#ffd27a"/>' + sun(300, 240, 50)
    + tower(-10, 470, 120, 300, "#6a5a8a", top="step") + tower(110, 470, 90, 220, "#7a6a9a") + tower(400, 470, 100, 280, "#6a5a8a", top="spire") + tower(500, 470, 110, 230, "#7a6a9a")
    + sidewalk(470, "#c9b8c8") + person("mom", 130, 590, .55, "happy", wave=True) + anna(300, 590, .5, "excited", wave="both") + person("dad", 470, 590, .58, "happy", wave=True))

save("i-live-in-the-city", P)

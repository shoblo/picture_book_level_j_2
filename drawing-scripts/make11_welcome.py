"""Welcome, Carlos! — new pictures for Picture books 11th part 2 (our own drawings, not the book's).
Carlos is the roster boy sam, as in the earlier Carlos books; his family are roster people (mom, dad, mateo,
mia as Selena, abuela).  Maria is drawn here with long hair, because Carlos's drawing of her shows long, soft hair.
The principal is the roster teacher.
New: Carlos's poster (his name, little framed photos, a book, a ball and a taco), little photos (his parents, the
old house, the Monterrey mountains, the solar factory, his brother and sister, abuela), a box of photos, a glue
bottle, an apartment hallway with doors, a principal's office, a baseball bat, a drawing of a smiling girl.
Borrowed, unchanged: markers from make10_winter.py, crayons from make9_brothers.py (through borrow11file).
From the shared library: person, bust, cut_below, room, table, think, sun, cloud.
Moving parts: eyes blink, mouths talk, the thought cloud bobs.  Suns inside the little photos never move."""
from b11lib import *

markers = borrow11file("make10_winter.py", ["markers"])["markers"]
crayons = borrow11file("make9_brothers.py", ["crayons"])["crayons"]

ROSTER["maria"] = (KD.P(style="long", hair="#2b1a10", shirt="#ff5fa2"), SKINS["tan"], dict(shirt="#ff5fa2", pants="#3f6fb5", shoes="#ffd23f"))
CARLOS, MARIA = "sam", "maria"
FONT = 'font-family="Arial, sans-serif" font-weight="700"'


def pic(x, y, w, h, inner, rot=0, cid="p"):
    """a little photo: white frame, picture drawn in its own 0..w, 0..h box, clipped"""
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-6" y="-6" width="{w + 12}" height="{h + 12}" rx="4" fill="#fff" {O}/>'
            f'<clipPath id="{cid}"><rect width="{w}" height="{h}"/></clipPath><g clip-path="url(#{cid})"><rect width="{w}" height="{h}" fill="#bfe9ff"/>{inner}</g>'
            f'<rect width="{w}" height="{h}" fill="none" stroke="{K}" stroke-width="3"/></g>')


def ph_parents(w, h):
    return (f'<rect y="{h * .7:.0f}" width="{w}" height="{h * .3:.0f}" fill="#8bd46a"/>'
            + bust("mom", w * .32, h * .45, h / 340, "happy") + bust("dad", w * .7, h * .42, h / 320, "happy"))


def ph_house(w, h):
    return (f'<rect y="{h * .72:.0f}" width="{w}" height="{h * .28:.0f}" fill="#8bd46a"/>'
            f'<rect x="{w * .25:.0f}" y="{h * .38:.0f}" width="{w * .5:.0f}" height="{h * .36:.0f}" fill="#ffb45c" stroke="{K}" stroke-width="3"/>'
            f'<path d="M{w * .18:.0f} {h * .4:.0f} L{w * .5:.0f} {h * .14:.0f} L{w * .82:.0f} {h * .4:.0f} Z" fill="#ef4b3c" stroke="{K}" stroke-width="3"/>'
            f'<rect x="{w * .44:.0f}" y="{h * .54:.0f}" width="{w * .12:.0f}" height="{h * .2:.0f}" fill="#7a4a22"/>')


def ph_mountains(w, h, sunny=True):
    sunny_g = f'<circle cx="{w * .82:.0f}" cy="{h * .2:.0f}" r="{h * .1:.0f}" fill="#ffd23f" stroke="{K}" stroke-width="2"/>' if sunny else ""
    return (sunny_g + f'<path d="M0 {h * .8:.0f} L{w * .3:.0f} {h * .3:.0f} L{w * .5:.0f} {h * .55:.0f} L{w * .7:.0f} {h * .25:.0f} L{w} {h * .8:.0f} Z" fill="#8a9bb5" stroke="{K}" stroke-width="3"/>'
            f'<rect y="{h * .8:.0f}" width="{w}" height="{h * .2:.0f}" fill="#8bd46a"/>')


def ph_factory(w, h):
    panels = "".join(f'<path d="M{w * (.06 + .16 * k):.0f} {h * .86:.0f} l{w * .12:.0f} 0 l{w * .04:.0f} {-h * .14:.0f} l{-w * .12:.0f} 0 Z" fill="#2f6fd0" stroke="{K}" stroke-width="2"/>' for k in range(6))
    return (f'<circle cx="{w * .85:.0f}" cy="{h * .18:.0f}" r="{h * .1:.0f}" fill="#ffd23f" stroke="{K}" stroke-width="2"/>'
            f'<rect x="{w * .1:.0f}" y="{h * .3:.0f}" width="{w * .55:.0f}" height="{h * .4:.0f}" fill="#c9d1d9" stroke="{K}" stroke-width="3"/>'
            f'<rect x="{w * .48:.0f}" y="{h * .14:.0f}" width="{w * .08:.0f}" height="{h * .18:.0f}" fill="#9aa3ad" stroke="{K}" stroke-width="3"/>'
            f'<rect y="{h * .86:.0f}" width="{w}" height="{h * .14:.0f}" fill="#8bd46a"/>' + panels)


def ph_kids(w, h):
    return (f'<rect y="{h * .7:.0f}" width="{w}" height="{h * .3:.0f}" fill="#8bd46a"/>'
            + bust("mateo", w * .32, h * .4, h / 330, "happy") + bust("mia", w * .72, h * .52, h / 420, "excited"))


def ph_abuela(w, h):
    return f'<rect width="{w}" height="{h}" fill="#ffe3f0"/>' + bust("abuela", w * .5, h * .45, h / 330, "smile")


def ph_ball(w, h):
    return (f'<rect width="{w}" height="{h}" fill="#dff3ff"/><circle cx="{w / 2}" cy="{h / 2}" r="{h * .32:.0f}" fill="#fff" stroke="{K}" stroke-width="3"/>'
            f'<path d="M{w / 2 - h * .18:.0f} {h * .22:.0f} q{h * .14:.0f} {h * .28:.0f} 0 {h * .56:.0f} M{w / 2 + h * .18:.0f} {h * .22:.0f} q{-h * .14:.0f} {h * .28:.0f} 0 {h * .56:.0f}" fill="none" stroke="#ef4b3c" stroke-width="3"/>')


def ph_book(w, h):
    return (f'<rect width="{w}" height="{h}" fill="#fff6c9"/><rect x="{w * .2:.0f}" y="{h * .2:.0f}" width="{w * .6:.0f}" height="{h * .6:.0f}" fill="#2f9be1" stroke="{K}" stroke-width="3"/>'
            f'<path d="M{w * .3:.0f} {h * .2:.0f} V{h * .8:.0f}" stroke="{K}" stroke-width="3"/>')


def ph_taco(w, h):
    return (f'<rect width="{w}" height="{h}" fill="#fff1d6"/><path d="M{w * .15:.0f} {h * .7:.0f} A{w * .35:.0f} {h * .4:.0f} 0 0 1 {w * .85:.0f} {h * .7:.0f} Z" fill="#ffd27a" stroke="{K}" stroke-width="3"/>'
            f'<path d="M{w * .25:.0f} {h * .55:.0f} Q{w * .5:.0f} {h * .3:.0f} {w * .75:.0f} {h * .55:.0f}" fill="none" stroke="#3fbf7f" stroke-width="8"/>')


def girl_drawing(w, h):
    """Carlos's crayon drawing of a smiling girl with long hair"""
    cx, cy = w / 2, h * .42
    return (f'<rect width="{w}" height="{h}" fill="#fffdf4"/><path d="M{cx - 34:.0f} {cy:.0f} Q{cx - 40:.0f} {cy - 44:.0f} {cx:.0f} {cy - 44:.0f} Q{cx + 40:.0f} {cy - 44:.0f} {cx + 34:.0f} {cy:.0f} L{cx + 38:.0f} {cy + 60:.0f} H{cx - 38:.0f} Z" fill="#5a3a24"/>'
            f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="26" fill="#f2c49a" stroke="{K}" stroke-width="2"/>'
            f'<circle cx="{cx - 9:.0f}" cy="{cy - 4:.0f}" r="3" fill="{K}"/><circle cx="{cx + 9:.0f}" cy="{cy - 4:.0f}" r="3" fill="{K}"/>'
            f'<path d="M{cx - 10:.0f} {cy + 8:.0f} Q{cx:.0f} {cy + 18:.0f} {cx + 10:.0f} {cy + 8:.0f}" fill="none" stroke="#ef4b3c" stroke-width="3"/>'
            f'<path d="M{cx - 24:.0f} {cy + 72:.0f} L{cx:.0f} {cy + 26:.0f} L{cx + 24:.0f} {cy + 72:.0f} Z" fill="#ff5fa2" stroke="{K}" stroke-width="2"/>')


def poster(x, y, w=360, h=250, more=(), girl=False, cid="pst"):
    """Carlos's poster lying flat: his name on top and little pictures (top-left x, y)"""
    name = f'<text x="{x + w / 2}" y="{y + 40}" text-anchor="middle" {FONT} font-size="30" fill="#2f6fd0">CARLOS</text>'
    slots = [ph_parents, ph_house, ph_mountains] + list(more)
    if girl:                                  # her picture goes in the last place on the poster
        slots[5] = girl_drawing
    pw, ph = 92, 74
    boxes = "".join(pic(x + 22 + (pw + 24) * (k % 3), y + 62 + (ph + 22) * (k // 3), pw, ph, f(pw, ph), (-4, 3, -2, 4, -3, 2)[k], f"{cid}{k}")
                    for k, f in enumerate(slots[:6]))
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#fff6a8" {O}/>' + name + boxes


def kitchen():
    return room("#fff4dc", "#c9a77a", 470, (420, 60))


def glue(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-18" y="-70" width="36" height="70" rx="8" fill="#fff" {O4}/>'
            f'<path d="M-8 -70 L0 -96 L8 -70 Z" fill="#ff8a1f" {O4}/><rect x="-18" y="-50" width="36" height="22" fill="#2f9be1"/></g>')


def photobox(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-70" y="-60" width="140" height="60" fill="#c98a4b" {O}/>'
            + "".join(f'<rect x="{-56 + 30 * k}" y="{-84 + 6 * (k % 2)}" width="34" height="28" fill="#fff" stroke="{K}" stroke-width="3" transform="rotate({(-8, 6, -4, 8)[k]} {-40 + 30 * k} -70)"/>' for k in range(4))
            + f'<rect x="-70" y="-60" width="140" height="18" fill="#a0683a" {O4}/></g>')


def hallway():
    doors = "".join(f'<rect x="{dx}" y="190" width="130" height="280" fill="{c}" {O}/><circle cx="{dx + 108}" cy="340" r="9" fill="#ffd23f" {O4}/>'
                    f'<rect x="{dx + 45}" y="220" width="40" height="22" rx="4" fill="#fff" {O4}/>' for dx, c in ((30, "#a0683a"), (440, "#7a4a22")))
    return (f'<rect width="600" height="470" fill="#e6efe0"/><rect y="470" width="600" height="130" fill="#b99a7a"/><path d="M0 470 H600" stroke="{K}" stroke-width="6"/>'
            + doors + f'<path d="M0 150 H600" stroke="#c9d6c0" stroke-width="10"/>')


def opendoor():
    """the open door of Maria's apartment (right side)"""
    return (f'<rect x="300" y="170" width="200" height="300" fill="#fff1d6" {O}/>'
            f'<path d="M500 170 L560 150 V490 L500 470 Z" fill="#7a4a22" {O}/>')


def office():
    return (room("#e8f1ff", "#c9a77a", 470) + f'<rect x="40" y="70" width="170" height="120" fill="#fff" {O}/>'
            + f'<path d="M60 160 L100 110 L130 140 L160 100 L190 160 Z" fill="#8bd46a" {O4}/>'
            + f'<rect x="380" y="90" width="170" height="40" rx="6" fill="#2f6fd0" {O4}/>')


def bat(sw=False):
    """a baseball bat held in both hands (person body coordinates), up over the shoulder or swung level"""
    if sw:
        return f'<path d="M100 -232 L360 -300" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M100 -232 L360 -300" stroke="#d99a52" stroke-width="24" stroke-linecap="round"/>'
    return f'<path d="M80 -226 L190 -470" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M80 -226 L190 -470" stroke="#d99a52" stroke-width="24" stroke-linecap="round"/>'


def kids_at_table(cexpr="happy", mexpr="happy", poster_g="", cid="kt"):
    heads = cut_below(bust(CARLOS, 150, 262, .55, cexpr) + bust(MARIA, 450, 262, .55, mexpr), 400, cid)
    return heads + table(300, 600, 580, 180, "#c98a4b") + poster_g


P = {}
# cover: Carlos and Maria with his finished poster
P["cover"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470, (230, 50)) + kids_at_table("excited", "happy", poster(90, 345, 420, 250, (ph_ball, ph_book, ph_taco), True, "cv"), "kc"))

# p3 Carlos at the kitchen table with paper, glue, markers and a box of photos: what should I put on it?
P["p3"] = svg("#fff4dc", kitchen() + cut_below(bust(CARLOS, 300, 290, .6, "lookup"), 420, "c3") + table(300, 600, 560, 180, "#c98a4b")
              + f'<rect x="200" y="400" width="200" height="40" fill="#fff6a8" stroke="{K}" stroke-width="3"/>' + glue(110, 440, .8) + markers(440, 440, .6)
              + photobox(520, 450, .6) + think(470, 140, 150, 110, f'<text x="470" y="164" text-anchor="middle" {FONT} font-size="70" fill="#2f6fd0">?</text>', head=(330, 200)))

# p4 Carlos has just met his new principal: "You can bring this poster on the first day of school."
P["p4"] = svg("#e8f1ff", office() + person("teacher", 420, 600, .62, "happy") + person("mom", 110, 600, .6, "smile") + person(CARLOS, 250, 600, .46, "happy"))

# p5 Carlos picked photos of his family and their old home in Monterrey, and wrote about books, sports and foods.
P["p5"] = svg("#fff4dc", kitchen() + table(300, 600, 580, 180, "#c98a4b") + poster(120, 250, 360, 250, (ph_book, ph_ball, ph_taco), False, "p5"))

# p6 He carried his poster across the hall and knocked. A smiling girl opened it. "Hola, Carlos!" said Maria.
P["p6"] = svg("#e6efe0", hallway() + opendoor() + person(MARIA, 400, 600, .48, "excited", wave=True)
              + person(CARLOS, 180, 600, .5, "happy", over=f'<rect x="-120" y="-330" width="240" height="160" rx="6" fill="#fff6a8" {O}/>'))

# p7 "Do you want to see my poster? It's for the first day of school." "Oh, yes!" said Maria.
P["p7"] = svg("#e6efe0", hallway() + opendoor() + person(MARIA, 410, 600, .5, "excited")
              + person(CARLOS, 190, 600, .5, "happy", over=f'<rect x="-120" y="-330" width="240" height="160" rx="6" fill="#fff6a8" {O}/>'))

# p8 Carlos spread out the poster: my parents, our house, the mountains in Monterrey.
P["p8"] = svg("#fff1d6", kids_at_table("happy", "smile", poster(90, 345, 420, 250, (), False, "p8"), "k8"))

# p9 "My padre works for a big solar energy company from Monterrey. They moved us here to open a new factory."
P["p9"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470) + pic(110, 70, 380, 260, ph_factory(380, 260), -2, "fac")
              + person(CARLOS, 140, 600, .44, "happy") + person(MARIA, 460, 600, .44, "smile"))

# p10 "Monterrey looks beautiful." "It was sunny and a great place to do things outdoors." "We'll visit during the holidays."
P["p10"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470) + pic(90, 60, 420, 270, ph_mountains(420, 270), 2, "mty")
               + person(CARLOS, 160, 600, .44, "happy") + person(MARIA, 440, 600, .44, "excited"))

# p11 "That's my older brother, Mateo. This is my little sister, Selena. My abuela will come to live with us soon."
P["p11"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470) + pic(60, 80, 250, 180, ph_kids(250, 180), -4, "kd")
               + pic(360, 90, 170, 170, ph_abuela(170, 170), 4, "ab") + person(CARLOS, 170, 600, .44, "happy") + person(MARIA, 430, 600, .44, "happy"))

# p12 Maria read that Carlos liked to play baseball. "You could join our baseball team!"
P["p12"] = svg("#fff1d6", kids_at_table("happy", "excited", poster(90, 345, 420, 250, (ph_ball, ph_book, ph_taco), False, "p12"), "k12"))

# p13 He showed Maria his best batting swing. "That's a good hit, for sure!" laughed Maria.
P["p13"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470) + person(CARLOS, 160, 600, .54, "excited", over=bat(True)) + person(MARIA, 500, 600, .5, "excited"))

# p14 Maria brought out crayons and markers. Together they colored the rest of the poster.
P["p14"] = svg("#fff1d6", kids_at_table("happy", "happy", poster(90, 345, 420, 250, (ph_ball, ph_book, ph_taco), False, "p14")
                                        + crayons([(70, 560, 20), (520, 560, -30), (540, 530, 10)]) + markers(20, 520, .5), "k14"))

# p15 Carlos drew a picture of a smiling girl with long, soft hair. "Is that your friend in Monterrey?"
P["p15"] = svg("#fff1d6", kids_at_table("happy", "lookdown", poster(90, 345, 420, 250, (ph_ball, ph_book, ph_taco), True, "p15")
                                        + crayons([(60, 560, 20), (540, 560, -30)]), "k15"))

# p16 "No, it's my first friend in America!" said Carlos.
P["p16"] = svg("#fff1d6", room("#fff1d6", "#c9a77a", 470) + pic(210, 70, 180, 220, girl_drawing(180, 220), -3, "gd")
               + person(CARLOS, 170, 600, .5, "excited", wave=True) + person(MARIA, 430, 600, .5, "excited"))

save("welcome-carlos", P)

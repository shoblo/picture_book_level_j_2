"""I'm the Tall One — new pictures for Picture books 11th part 1 (our own drawings, not the book's).
The tall boy (tallboy), his older sister (bigsis), and two school friends (shortpal, shortgal) are new roster people
with our own looks; Mom and Dad are the roster mom and dad.  The tall boy is drawn at a bigger scale than the
other children so he always stands a head above them.
New: a small school desk, a height chart on the wall, a speech bubble with a little sun and cloud, a ticket booth
with a price board, a teacup ride, a "you must be this tall" sign with a hand line, a roller-coaster car on a
track, a dragon ride gate, a kitchen with a high shelf.
Borrowed, unchanged: cottoncandy from make11_healthy.py (through borrow11file).
From the shared library: person, bust, cut_below, table, tree, bush, cloud, sun.
Moving parts: eyes blink, mouths talk, clouds drift, tears bob, flags wag.  The sun never moves."""
from b11lib import *

cottoncandy = borrow11file("make11_healthy.py", ["cottoncandy"])["cottoncandy"]

ROSTER.update({
    "tallboy": (KD.P(style="messy", hair="#6b3f1f", shirt="#3fbf7f"), SKINS["light"], dict(shirt="#3fbf7f", pants="#2f4fa0", shoes="#ffffff")),
    "bigsis": (KD.P(style="long", hair="#6b3f1f", bow="#ff5fa2", shirt="#ff8fb1"), SKINS["light"], dict(shirt="#ff8fb1", pants="#7c4dff", shoes="#ffd23f")),
    "shortpal": (KD.P(style="short", hair="#1f1a17", shirt="#ffd23f"), SKINS["brown"], dict(shirt="#ffd23f", pants="#a0683a", shoes="#2b2b2b")),
    "shortgal": (KD.P(style="braids", hair="#f0c64a", bow="#2f9be1", shirt="#7cc7ff"), SKINS["light"], dict(shirt="#7cc7ff", pants="#3f6fb5", shoes="#ef4b3c")),
})
TALL, SIS = "tallboy", "bigsis"
TS = 1.25          # the tall boy is drawn this much bigger than another child


def tall(x, y, s, expr="happy", **k):
    return person(TALL, x, y, s * TS, expr, **k)


def skydays(sky="#bfe9ff", gy=470, gc="#8bd46a", with_sun=True):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + part("drift", cloud(130, 80, .55)) + (sun(520, 80, 36) if with_sun else "")
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="{gc}"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>')


def clipbox(content, x0, y0, x1, y1, cid):
    """show content only inside the box x0..x1, y0..y1 (coordinates of the group it sits in); cid must be unique"""
    return f'<clipPath id="{cid}"><rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}"/></clipPath><g clip-path="url(#{cid})">{content}</g>'


def mom(x, y, s=.56, expr="happy", **k):
    return person("mom", x, y, s, expr, **k)


def dad(x, y, s=.62, expr="happy", **k):
    return person("dad", x, y, s, expr, colors=dict(shirt="#ef4b3c"), **k)


def schooldesk(x, y, s=1):
    """a small school desk, front view, feet at y"""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-90" y="-150" width="180" height="26" rx="6" fill="#ef4b3c" {O}/>'
            f'<rect x="-80" y="-124" width="160" height="40" fill="#d93a2c" {O4}/>'
            f'<path d="M-70 -84 V0 M70 -84 V0" stroke="{K}" stroke-width="14"/><path d="M-70 -84 V0 M70 -84 V0" stroke="#c9ced6" stroke-width="7"/></g>')


def heightchart(x, y0, y1):
    marks = "".join(f'<path d="M{x} {yy} h{24 if k % 2 == 0 else 14}" stroke="{K}" stroke-width="4"/>' for k, yy in enumerate(range(y1, y0, -30)))
    return f'<rect x="{x - 6}" y="{y0}" width="40" height="{y1 - y0}" fill="#fff36b" {O4}/>{marks}'


def bubble(x, y, w, h, inner, tail):
    """a speech bubble with a pointed tail ending at tail=(tx, ty)"""
    tx, ty = tail
    return (f'<path d="M{x - 24} {y + h / 2 - 6} L{tx} {ty} L{x + 24} {y + h / 2 - 6} Z" fill="#fff" {O4}/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{w / 2}" ry="{h / 2}" fill="#fff" {O}/>'
            f'<path d="M{x - 26} {y + h / 2 - 4} L{x + 26} {y + h / 2 - 4}" stroke="#fff" stroke-width="8"/>{inner}')


def bean(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-60 0 Q-60 -18 -40 -16 Q0 -10 40 -16 Q60 -18 60 0 Q60 18 40 16 Q0 10 -40 16 Q-60 18 -60 0 Z" fill="#6cc04a" {O}/>'
            + "".join(f'<circle cx="{bx}" cy="0" r="6" fill="#4f9f3a"/>' for bx in (-30, 0, 30)) + '</g>')


def classroom():
    return (f'<rect width="600" height="600" fill="#fff4d6"/><rect x="60" y="60" width="300" height="170" rx="8" fill="#2f5d4a" {O}/>'
            f'<rect x="420" y="70" width="140" height="130" fill="#bfe9ff" {O}/><path d="M490 70 V200 M420 135 H560" stroke="{K}" stroke-width="5"/>'
            f'<path d="M90 110 h120 M90 150 h180 M90 190 h90" stroke="#fff" stroke-width="6" opacity=".8"/>'
            f'<rect y="470" width="600" height="130" fill="#d9a066"/><path d="M0 470 H600" stroke="{K}" stroke-width="5"/>')


def kitchen():
    cups = "".join(f'<rect x="{cx}" y="200" width="34" height="40" rx="6" fill="{c}" {O4}/>' for cx, c in ((100, "#ef4b3c"), (150, "#2f9be1"), (200, "#ffd23f")))
    return (f'<rect width="600" height="600" fill="#fff1d6"/><rect x="70" y="240" width="200" height="18" fill="#a0683a" {O4}/>{cups}'
            f'<rect x="380" y="60" width="160" height="200" fill="#bfe9ff" {O}/><path d="M460 60 V260 M380 160 H540" stroke="{K}" stroke-width="5"/>'
            f'<rect x="0" y="380" width="300" height="100" fill="#e0b070" {O}/><rect x="-10" y="366" width="320" height="20" fill="#c9ced6" {O4}/>'
            f'<rect y="480" width="600" height="120" fill="#d9a066"/><path d="M0 480 H600" stroke="{K}" stroke-width="5"/>')


def booth(x, y, s=1, seller=True):
    """a ticket booth with a striped roof, a window with a seller and a price board, bottom at y"""
    stripes = "".join(f'<path d="M{-160 + 64 * k} -330 L{-128 + 64 * k} -400 L{-96 + 64 * k} -330 Z" fill="{"#ef4b3c" if k % 2 else "#fff"}" {O4}/>' for k in range(5))
    board = (f'<rect x="60" y="-250" width="96" height="120" rx="8" fill="#fff36b" {O}/>'
             + "".join(f'<circle cx="80" cy="{-222 + 28 * k}" r="7" fill="{c}"/><path d="M96 {-222 + 28 * k} h44" stroke="{K}" stroke-width="5"/>'
                       for k, c in enumerate(("#3fbf7f", "#2f9be1", "#ef4b3c"))))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-170" y="-330" width="340" height="330" fill="#ffd23f" {O}/>{stripes}'
            f'<rect x="-120" y="-300" width="160" height="140" fill="#bfe9ff" {O}/>'
            f'<g transform="translate(-40 0)"><clipPath id="win{x}"><rect x="-80" y="-300" width="160" height="140"/></clipPath><g clip-path="url(#win{x})">'
            f'{bust("otero", 0, -240, .4, expr="happy") if seller else ""}</g></g>'
            f'<rect x="-130" y="-160" width="180" height="20" fill="#a0683a" {O4}/>{board}</g>')


def teacup(x, y, s=1, c="#ff8fb1", rider=""):
    return (f'<g transform="translate({x} {y}) scale({s})">{rider}<path d="M-80 -70 H80 Q78 0 0 6 Q-78 0 -80 -70 Z" fill="{c}" {O}/>'
            f'<path d="M80 -56 q40 4 30 30 q-8 16 -28 12" fill="none" stroke="{K}" stroke-width="12"/><path d="M80 -56 q40 4 30 30 q-8 16 -28 12" fill="none" stroke="{c}" stroke-width="5"/>'
            + "".join(f'<circle cx="{dx}" cy="-36" r="8" fill="#fff"/>' for dx in (-44, 0, 44)) + '</g>')


def tallsign(x, y, line_y):
    """a ride sign: an arrow-hand at height line_y; the post stands at x with its foot at y"""
    return (f'<rect x="{x - 14}" y="{line_y - 160}" width="28" height="{y - line_y + 160}" fill="#a0683a" {O}/>'
            f'<rect x="{x - 90}" y="{line_y - 250}" width="180" height="120" rx="14" fill="#ffd23f" {O}/>'
            f'<path d="M{x - 60} {line_y - 220} l40 30 l40 -40 l40 30" fill="none" stroke="#ef4b3c" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="M{x + 14} {line_y} H{x + 120}" stroke="#ef4b3c" stroke-width="12"/><path d="M{x + 120} {line_y} l-24 -16 v32 Z" fill="#ef4b3c" {O4}/>')


def track(points):
    d = "M" + " L".join(f"{px} {py}" for px, py in points)
    posts = "".join(f'<path d="M{px} {py + 10} V600" stroke="#ef4b3c" stroke-width="12"/>' for px, py in points[1:-1])
    return f'{posts}<path d="{d}" fill="none" stroke="{K}" stroke-width="22"/><path d="{d}" fill="none" stroke="#ffd23f" stroke-width="12"/>'


def coastercar(x, y, s=1, riders=(), rot=0):
    """a roller-coaster car with riders' busts sitting in it (riders: (who, expr) pairs), bottom at y"""
    seats = "".join(bust(w, -70 + 130 * k, -110, .34, expr=e) for k, (w, e) in enumerate(riders))
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{clipbox(seats, -160, -260, 170, -40, f"car{x}")}'
            f'<path d="M-140 -60 H130 Q160 -60 160 -30 V0 H-140 Z" fill="#2f9be1" {O}/><path d="M-140 -40 H160" stroke="#fff" stroke-width="8"/>'
            + "".join(f'<circle cx="{wx}" cy="6" r="16" fill="#3d4b5c" {O4}/>' for wx in (-100, 110)) + '</g>')


def dragongate(x, y, s=1):
    """a ride gate shaped like a friendly green dragon's head and tail, bottom at y"""
    spikes = "".join(f'<path d="M{sx} -300 l20 -36 l20 36 Z" fill="#ef4b3c" {O4}/>' for sx in range(-180, 180, 44))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-200" y="-300" width="400" height="300" fill="#6cc04a" {O}/>{spikes}'
            f'<rect x="-120" y="-220" width="240" height="220" fill="#2f5d4a" {O4}/>'
            f'<circle cx="-150" cy="-250" r="20" fill="#fff" {O4}/><circle cx="-146" cy="-248" r="9" fill="{K}"/>'
            f'<circle cx="150" cy="-250" r="20" fill="#fff" {O4}/><circle cx="146" cy="-248" r="9" fill="{K}"/></g>')


def flagpole(x, y, h, c="#ef4b3c"):
    return (f'<path d="M{x} {y} V{y - h}" stroke="{K}" stroke-width="6"/>'
            + part("wag", f'<path d="M{x} {y - h} l50 14 l-50 14 Z" fill="{c}" {O4}/>', f"{x}px {y - h}px"))


P = {}
# cover: the tall boy walks with his friends at school, a head above everyone
P["cover"] = svg("#bfe9ff", skydays() + tree(70, 470, .8) + bush(560, 480, .8)
                 + person("shortpal", 150, 590, .5, "happy") + tall(300, 590, .5, "happy", wave=True) + person("shortgal", 460, 590, .5, "excited"))

# p3 I've always been taller than everyone else my age. My legs didn't fit under the desks at school ...
P["p3"] = svg("#fff4d6", classroom() + heightchart(540, 230, 470)
              + cut_below(bust("shortgal", 120, 330, .42, "happy"), 420, "c1") + schooldesk(120, 560, .9)
              + tall(330, 580, .45, "sorry") + schooldesk(330, 580, .9))

# p4 I was also extremely skinny. Others teased me ... "How's the weather up there?"
P["p4"] = svg("#bfe9ff", skydays(with_sun=False) + person("shortpal", 130, 590, .46, "excited") + person("shortgal", 470, 590, .46, "excited")
              + tall(300, 590, .46, "sorry")
              + bubble(120, 150, 180, 130, part("drift", cloud(100, 168, .3)) + sun(146, 132, 22), (140, 300))
              + bubble(480, 150, 180, 120, bean(480, 150, .9, -12), (460, 300)))

# p5 I hated being so tall because I felt different and odd.
P["p5"] = svg("#bfe9ff", skydays() + tree(520, 470, .8)
              + person("shortpal", 100, 600, .4, "happy") + person("shortgal", 210, 600, .4, "happy") + person("kai", 470, 600, .4, "happy")
              + tall(330, 600, .4, "sad"))

# p6 I tried to slouch to look shorter, but Mom wouldn't let me. She always nudged my back and said, "Stand up straight!"
P["p6"] = svg("#fff1d6", kitchen() + mom(220, 600, .64, "excited") + tall(380, 600, .45, "sorry"))

# p7 "Being tall is great!" Dad would say. He was tall, too. "You're crazy," I would reply.
P["p7"] = svg("#fff1d6", kitchen() + dad(150, 600, .78, "excited", wave=True)
              + table(450, 600, 220, 150) + cut_below(bust(TALL, 450, 360, .5, "sorry"), 450, "t7"))

# p8 One year, my family went to a big amusement park. The man selling tickets thought I was older than ten.
P["p8"] = svg("#bfe9ff", skydays() + flagpole(60, 470, 200) + booth(230, 480, 1)
              + tall(430, 600, .38, "happy") + dad(530, 600, .56, "happy"))

# p9 He said my parents had to pay more money for my ticket ... My older sister laughed at me when I almost started to cry.
P["p9"] = svg("#bfe9ff", skydays() + booth(150, 480, .85)
              + tall(310, 600, .38, "sad") + person(SIS, 420, 600, .38, "excited") + mom(530, 600, .52, "happy"))

# p10 Mom and Dad paid the extra money, and I felt really bad ... Mom had to keep nudging my back.
P["p10"] = svg("#bfe9ff", skydays() + flagpole(570, 470, 180, "#2f9be1")
               + mom(100, 600, .52, "happy") + tall(230, 600, .38, "sorry") + dad(360, 600, .56, "happy")
               + person(SIS, 480, 600, .38, "happy", over=cottoncandy(92, -280, 2.2)))

# p11 When we went on rides for kids my own age, people gave me weird looks ... which was pretty cool.
P["p11"] = svg("#bfe9ff", skydays() + f'<ellipse cx="300" cy="520" rx="290" ry="70" fill="#ffd23f" {O}/>'
               + teacup(130, 500, .8, "#7cc7ff", clipbox(bust("shortpal", 0, -110, .3, "happy"), -100, -200, 100, -40, "u0"))
               + teacup(450, 490, .8, "#3fbf7f", clipbox(bust("shortgal", 0, -110, .3, "excited"), -100, -200, 100, -40, "u1"))
               + teacup(290, 560, 1.05, "#ff8fb1", clipbox(bust(TALL, 0, -170, .44, "happy"), -100, -300, 100, -40, "u2")))

# p12 After lunch, my older sister wanted to see the scary rides ... Dad said I should measure myself—and I was tall enough!
P["p12"] = svg("#bfe9ff", skydays() + track([(-20, 240), (120, 120), (260, 300), (400, 160), (620, 300)])
               + tallsign(90, 600, 330) + person(SIS, 220, 600, .4, "sorry") + tall(340, 600, .4, "excited")
               + dad(490, 600, .58, "happy"))

# p13 Mom didn't like scary rides ... Dad and I went on the rides ... the most fun I'd had in my life!
P["p13"] = svg("#bfe9ff", skydays() + track([(-20, 330), (200, 180), (380, 330), (620, 160)])
               + coastercar(268, 234, .95, ((TALL, "excited"), ("dad", "excited")), 40)
               + mom(440, 600, .36, "happy") + person(SIS, 520, 600, .28, "sad"))

# p14 "Still think being tall is horrible?" Dad asked ... "No way!" ... the first time I felt proud of my height.
P["p14"] = svg("#bfe9ff", skydays() + dragongate(300, 470, .9)
               + tall(200, 600, .44, "excited") + dad(340, 600, .62, "happy")
               + person("shortgal", 470, 600, .38, "happy") + person("kai", 555, 600, .38, "happy"))

save("im-the-tall-one", P)

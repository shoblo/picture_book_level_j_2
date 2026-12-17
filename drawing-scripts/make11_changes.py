"""Changes — new pictures for Picture books 11th part 1 (our own drawings, not the book's).
The girl who tells the story is a new roster kid (rosa) with our own look; her mom, dad, Aunt Barbara, her friend
Robin and the new friends Sarah, Ana and Mary Lou are roster people with our own outfits.
New: a lost-kitty poster, a sad/happy pair of faces, a moving van with boxes, mountains, a pile of moving
boxes, a hand mirror and a tiny tooth, a tooth-fairy note and a quarter, an acorn-to-oak and
caterpillar-to-butterfly pair, a heart.
Borrowed, unchanged: truck and boxbody from make7_trucking.py, airplane from make10_flying.py, inbed from make10_healthy.py.
From the shared library: person, bust, room, sofa, armchair, house, table, plate, clockface, desk, sitcat, runcat,
caterpillar, monarch, acorn, tree, easel, think, cloud, sun, greycloud, rain, stars.
Moving parts: eyes blink, wheels spin, wings flap, the cat's tail wags, stars twinkle, clouds drift.
The sun never moves."""
from b11lib import *

_T = borrow11("make7_trucking.py", ["truck", "cab", "wheel", "boxbody"])
truck, boxbody = _T["truck"], _T["boxbody"]
airplane = borrow11("make10_flying.py", ["airplane", "prop"])["airplane"]
inbed = borrow11("make10_healthy.py", ["inbed"])["inbed"]

ROSTER.update({
    "rosa": (KD.P(style="long", hair="#1f1a17", shirt="#7c4dff", bow="#ffd23f"), SKINS["tan"], dict(shirt="#7c4dff", pants="#2f9be1", shoes="#ff5fa2")),
    "robin": (KD.P(style="braids", hair="#8a3a14", bow="#3fbf7f", shirt="#ff8a1f"), SKINS["light"], dict(shirt="#ff8a1f", pants="#3d4b5c", shoes="#ffffff")),
    "rmom": (KD.P(style="bun", hair="#1f1a17", shirt="#ef4b3c"), SKINS["tan"], dict(shirt="#ef4b3c", pants="#3d4b5c", shoes="#2b2b2b")),
    "rdad": (KD.P(style="short", hair="#6b6b6b", shirt="#3f9f4a", beard=True), SKINS["tan"], dict(shirt="#3f9f4a", pants="#3d4b5c", shoes="#5a3a24")),
    "barbara": (KD.P(style="short", hair="#8a5a34", shirt="#2f6fd0"), SKINS["tan"], dict(shirt="#2f6fd0", pants="#6b5a8a", shoes="#5a3a24")),
    "sarah": (KD.P(style="long", hair="#e8c050", shirt="#3fbf7f"), SKINS["light"], dict(shirt="#3fbf7f", pants="#3f6fb5", shoes="#ffd23f")),
    "ana": (KD.P(style="braids", hair="#3b2414", bow="#ff5fa2", shirt="#ffd23f"), SKINS["brown"], dict(shirt="#ffd23f", pants="#7c4dff", shoes="#ef4b3c")),
    "marylou": (KD.P(style="bun", hair="#2b2118", shirt="#ff5fa2"), SKINS["dark"], dict(shirt="#ff5fa2", pants="#3d4b5c", shoes="#2f9be1")),
})


def rosa(x, y=590, s=.55, expr="happy", wave=False, over=""):
    return person("rosa", x, y, s, expr, wave=wave, over=over)


def poster(x, y, s=1):
    """a LOST KITTY poster with a little orange cat on it"""
    return (f'<g transform="translate({x} {y}) rotate(4) scale({s})"><rect x="-80" y="-100" width="160" height="200" fill="#fff" {O}/>'
            f'<text x="0" y="-62" text-anchor="middle" {FONT} font-size="30" fill="#ef4b3c">LOST</text>'
            + sitcat(0, 80, .32, []) + '</g>')


def taffycat(x, y, s=.5):
    return sitcat(x, y, s, [])


def boxes(x, y, s=1):
    return "".join(f'<g transform="translate({x + bx * s} {y + by * s}) scale({s})"><rect x="-50" y="-70" width="100" height="70" fill="#c98a4b" {O}/><path d="M-50 -50 H50 M0 -70 V-50" stroke="#a0683a" stroke-width="5"/></g>'
                   for bx, by in ((0, 0), (110, 0), (55, -70)))


def mountains(gy=470):
    return (f'<path d="M-20 {gy} L140 200 L260 360 L380 150 L620 {gy} Z" fill="#8a9bb5" {O}/>'
            f'<path d="M140 200 L105 250 L130 240 L150 256 L172 236 Z M380 150 L340 210 L370 196 L392 214 L420 196 Z" fill="#ffffff" {O4}/>'
            f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#8bd46a"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="5"/>')


def handmirror(x, y, s=1, rot=-10):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-10" y="0" width="20" height="80" rx="8" fill="#c98a4b" {O}/>'
            f'<ellipse cx="0" cy="-50" rx="48" ry="56" fill="#c98a4b" {O}/><ellipse cx="0" cy="-50" rx="38" ry="46" fill="#dff3ff"/>'
            f'<path d="M-20 -76 l18 -12" stroke="#fff" stroke-width="6" stroke-linecap="round"/></g>')


def tooth(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 -16 Q-16 -30 0 -26 Q16 -30 14 -16 Q14 4 8 14 L4 2 L-4 2 L-8 14 Q-14 4 -14 -16 Z" fill="#fff" {O4}/></g>'


def note(x, y, s=1, rot=-8):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-56" y="-38" width="112" height="76" fill="#fff6b0" {O}/>'
            f'<path d="M-40 -16 h80 M-40 2 h70 M-40 20 h50" stroke="#c9a24a" stroke-width="4"/><path d="M30 18 c-6 -8 -16 0 -8 8 l8 8 l8 -8 c8 -8 -2 -16 -8 -8 Z" fill="#ff5fa2"/></g>')


def quarter(x, y, r=20):
    return coin(x, y, r, "#c9ced6", "#eef2f6", "25")


def arrow_(x1, y1, x2):
    return f'<path d="M{x1} {y1} H{x2}" stroke="{K}" stroke-width="10" stroke-linecap="round"/><path d="M{x2 - 18} {y1 - 18} L{x2} {y1} L{x2 - 18} {y1 + 18}" fill="none" stroke="{K}" stroke-width="10" stroke-linecap="round"/>'


def home(wall="#fff1d6", window=(420, 80)):
    return room(wall, "#d9a066", 470, window)


def outside(gy=470):
    return f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(120, 80, .6) + cloud(330, 130, .45)) + sun(520, 80, 38) + yard("#bfe9ff", gy, "#8bd46a", False)


P = {}
# cover: the girl watches the moving van drive off
P["cover"] = svg("#bfe9ff", outside(440) + sidewalk(470, 40) + truck(470, 520, .62, "#ff8a1f", boxbody("#ff8a1f", 220)) + rosa(130, 590, .58, "sorry"))

# p3 Things are always changing, like the clock, the weather, and even me.
RAIN = "".join(f'<path d="M{dx} {dy} l-6 14" stroke="#5aa9e6" stroke-width="5" stroke-linecap="round"/>' for dx, dy in ((450, 190), (480, 210), (510, 190), (470, 236), (530, 224)))
P["p3"] = svg("#fff1d6", home("#fff1d6", None) + clockface(110, 130, 60, 3, 0)
              + f'<rect x="260" y="60" width="300" height="200" rx="12" fill="#bfe9ff" {O}/><path d="M410 60 V260" stroke="{K}" stroke-width="6"/>'
              + sun(335, 160, 34) + greycloud(485, 140, .45) + RAIN + rosa(300, 590, .55, "happy", wave=True))

# p4 My life has been full of changes. Sometimes I don't feel good about them, but then later it gets better.
P["p4"] = svg("#fff6d8", f'<rect x="0" y="0" width="300" height="600" fill="#bfe1ff"/><rect x="300" y="0" width="300" height="600" fill="#fff36b"/>'
              + bust("rosa", 150, 300, 1.0, "sad") + bust("rosa", 450, 300, 1.0, "happy") + arrow_(260, 120, 340))

# p5 Taffy, my kitty, ran away. We have looked for him all over. I miss Taffy a lot, and I am sad.
P["p5"] = svg("#e9dcff", home("#e9dcff", None) + poster(470, 200, .9) + sofa(260, 590, 420, "#6cbf5a", "#4f9f40") + rosa(220, 590, .5, "sad"))

# p6 Dad says that we can get another kitty. I will always remember Taffy.
P["p6"] = svg("#dff3ff", home("#dff3ff", None) + armchair(360, 590, 1.2) + person("rdad", 380, 590, .6, "happy") + rosa(220, 590, .48, "sorry")
              + think(160, 120, 200, 140, taffycat(160, 170, .4), (212, 262)))

# p7 My best friend, Robin, just moved away. The moving van took away everything, and the house is empty.
P["p7"] = svg("#bfe9ff", outside(440) + house(320, 440, 220, 170, "#ffd27a", "#ef6f6c", "#2f9be1") + sidewalk(470, 40)
              + truck(470, 560, .58, "#ff8a1f", boxbody("#ff8a1f", 220)) + rosa(110, 590, .55, "sad"))

# p8 Robin now lives in the mountains. Mom says we can take an airplane, so I can see Robin again.
P["p8"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + mountains(470) + pine(80, 560, .7) + pine(520, 560, .6)
              + airplane(310, 110, .55) + person("robin", 300, 590, .55, "happy", wave=True))

# p9 The day I started the new school year, I was scared of all the new children in my class.
P["p9"] = svg("#fff4e0", room("#fff4e0", "#d9a066", 470) + board(170, 50, 260, 140, "Hi!")
              + person("sarah", 110, 560, .42) + person("ana", 250, 560, .42) + person("marylou", 390, 560, .42)
              + desk(110, 600, .55) + desk(250, 600, .55) + desk(390, 600, .55) + rosa(520, 590, .5, "scared"))

# p10 Now I am happy: new friends Sarah, Ana, and Mary Lou, who makes me laugh. I love my class and my teacher.
P["p10"] = svg("#e8ffd8", room("#e8ffd8", "#d9a066", 470) + person("sarah", 80, 590, .46) + rosa(200, 590, .5, "excited")
               + person("ana", 320, 590, .46) + person("marylou", 430, 590, .46, wave=True) + person("teacher", 545, 590, .5)
               + heart(300, 110, 1.2, "#ff5c8a"))

# p11 Mom just took a new job ... My Aunt Barbara is here to give me cookies and milk.
COOKIES = "".join(f'<circle cx="{cx}" cy="{cy}" r="18" fill="#d9a066" {O4}/><circle cx="{cx - 5}" cy="{cy - 4}" r="3" fill="#5a3418"/><circle cx="{cx + 6}" cy="{cy + 4}" r="3" fill="#5a3418"/>'
                  for cx, cy in ((270, 458), (300, 450), (330, 458)))
MILK = f'<path d="M380 410 H420 L416 464 H384 Z" fill="#ffffff" {O4}/>'
P["p11"] = svg("#fff1d6", home() + person("barbara", 150, 590, .56) + rosa(470, 590, .5) + table(300, 600, 300, 130)
               + f'<ellipse cx="300" cy="466" rx="70" ry="14" fill="#fff" {O4}/>' + COOKIES + MILK)

# p12 I wait for Mom. When the hands of the clock point straight up and down, she comes home.
DOOR = f'<rect x="60" y="210" width="170" height="260" fill="#bfe9ff" {O}/><path d="M60 210 L0 230 V490 L60 470 Z" fill="#c98a4b" {O}/>'
P["p12"] = svg("#fff1d6", home("#fff1d6", None) + DOOR + clockface(380, 120, 56, 6, 0) + person("rmom", 150, 560, .5, "happy")
               + rosa(440, 590, .5, "excited", wave=True))

# p13 Things are always changing, even with me. I lost my first tooth (my face looked like a Halloween pumpkin).
P["p13"] = svg("#f0ffe0", home("#f0ffe0", None) + "".join(flower(fx, fy, .35, "#ff8a1f", 0) for fx in range(60, 600, 120) for fy in (80, 220))
               + rosa(250, 590, .58, "excited", over=handmirror(-92, -250, 1.1) + tooth(96, -240, 1.4)))

# p14 My tooth was gone from under my pillow. There was a note from the tooth fairy and a whole quarter.
P["p14"] = svg("#2f2a6b", f'<rect width="600" height="600" fill="#fff1d6"/>' + inbed("rosa", 300, 560, 460, "#7c4dff")
               + note(160, 380, .9) + quarter(250, 370, 22) + stars([(80, 100, .8), (500, 90, .7)]))

# p15 Crawly caterpillars change into butterflies; tiny acorns grow into great big oak trees.
P["p15"] = svg("#dff3ff", f'<rect width="600" height="600" fill="#dff3ff"/><path d="M0 470 H600 V600 H0 Z" fill="#8bd46a"/><path d="M0 470 H600" stroke="{K}" stroke-width="5"/>'
               + caterpillar(165, 180, .7) + arrow_(230, 180, 320) + monarch(450, 170, .9)
               + acorn(130, 420, .5) + arrow_(230, 420, 320) + tree(450, 560, .75))

# p16 Mom says that long ago, she was little like me. Some day I will change and be a grownup. I will be an artist.
P["p16"] = svg("#dff3ff", home("#dff3ff", None) + rosa(170, 590, .58, "happy")
               + think(380, 200, 250, 240, easel(420, 300, .55, "") + person("rosa", 335, 300, .22), (232, 252)))

save("changes", P)

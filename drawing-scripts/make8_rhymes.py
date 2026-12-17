"""How Many Rhymes? — new pictures for Picture books 8th.
A girl (roster Zoe) tells silly rhymes: a little dog with a blank name tag, a pony with a bandaged leg, a funny
book, a brown cow and her calf, a kitty in a city window, a fancy bike for Mike (roster Kai), and a bad dream
of eighty wiggly legs and a dozen eggs.  The refrain page — a pig in a wig, a dog in a bog, a flag in a bag and
a nag with a tag — comes back four times, each time under a different sky (morning, sunset, evening, rainbow)
and in a new arrangement.  Moving parts: eyes blink, tails wag, the flag waves (tilt), stars twinkle."""
from b8lib import *
import animals as A
import vehicles as V

_p = borrow8("make7_threepigs.py", ["pighead", "PIG"]); pighead, PIG = _p["pighead"], _p["PIG"]

def wig():
    """a curly yellow wig (head coordinates of the pig)"""
    return "".join(f'<circle cx="{cx}" cy="{cy}" r="22" fill="#ffd23f" {O4}/>' for cx, cy in ((-64, -30), (-58, -66), (-30, -88), (6, -94), (40, -84), (64, -56), (70, -22)))

def pig_wig(x, y, s=.5, flip=False):
    """our pig (the 7th site's pig colours and head) in a curly yellow wig and a green dress"""
    dress = f'<path d="M-76 -190 Q0 -214 76 -190 L90 -40 Q0 -20 -90 -40 Z" fill="#3fbf7f" {O4}/>'
    return biped(x, y, s, "bear", ((-80, -100), (80, -100)), "happy", hat=pighead(wig()), over=dress, flip=flip, colors=PIG)

def dog_bog(x, y, s=.55, flip=False):
    mud = f'<ellipse cx="{x}" cy="{y}" rx="{150 * s:.0f}" ry="{40 * s:.0f}" fill="#7a5a3a" {O}/>' + "".join(f'<path d="M{x + dx} {y} Q{x + dx + 6} {y - 90 * s:.0f} {x + dx + 14} {y - 130 * s:.0f}" fill="none" stroke="#3f9a3a" stroke-width="6"/><ellipse cx="{x + dx + 14}" cy="{y - 130 * s:.0f}" rx="7" ry="18" fill="#a0683a" {O4}/>' for dx in (-120 * s, 110 * s))
    pup = A.critter(x, y + 30 * s, s, "dog")
    return mud + f'<clipPath id="bog{int(x)}"><rect x="{x - 200}" y="0" width="400" height="{y}"/></clipPath><g clip-path="url(#bog{int(x)})">{pup}</g>' + f'<ellipse cx="{x}" cy="{y}" rx="{100 * s:.0f}" ry="{18 * s:.0f}" fill="#7a5a3a"/>'

def flag_bag(x, y, s=1, c="#ff5fa2"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M10 -70 V-170" stroke="{K}" stroke-width="6"/>' + part("tilt", f'<path d="M10 -170 L90 -150 L10 -126 Z" fill="#fff" {O4}/>', "0% 50%")
            + f'<path d="M-40 -80 H60 L50 0 H-30 Z" fill="{c}" {O}/><path d="M-20 -80 Q10 -130 40 -80" fill="none" stroke="{K}" stroke-width="7"/></g>')

def nag_tag(x, y, s=.6, flip=False):
    f = -1 if flip else 1
    return horse(x, y, s, flip, "#c98a4b", "#6e4a22") + f'<circle cx="{x + f * 140 * s:.0f}" cy="{y - 230 * s:.0f}" r="{18 * s + 6:.0f}" fill="#7cc7ff" {O4}/>'

def meadow(sky, gc="#9ad66a", extra=""):
    return f'<rect width="600" height="600" fill="{sky}"/>' + extra + f'<path d="M-10 390 Q300 360 610 390 V610 H-10 Z" fill="{gc}" {O}/>'

def refrain(sky, gc, extra, order):
    things = {"pig": lambda x: pig_wig(x, 560, .5), "dog": lambda x: dog_bog(x, 540, .5), "flag": lambda x: flag_bag(x, 560, 1.1), "nag": lambda x: nag_tag(x, 560, .4)}
    return meadow(sky, gc, extra) + "".join(things[k](x) for k, x in order)

def reading_girl(x, y, s=.5, expr="happy"):
    book = f'<rect x="-40" y="-280" width="80" height="60" rx="6" fill="#2f9be1" {O4}/><path d="M0 -280 V-220" stroke="#fff" stroke-width="4"/>'
    return person("zoe", x, y, s, expr=expr, over=book)

P = {}
# cover: the girl reads her rhyme book; the pig in the wig and the cow and calf listen
P["cover"] = svg("#dff3ff", meadow("#dff3ff", extra=cloud(120, 80, .8) + cloud(470, 60, .7)) + reading_girl(130, 590, .58) + pig_wig(300, 560, .45)
    + A.baby(470, 560, .75, "cow") + A.baby(390, 590, .4, "calf"))

# p3 I had a little dog with no name (a blank tag) and a pretty pony that was lame (a bandaged leg)
pony = horse(475, 560, .56, True, "#c98a4b", "#6e4a22") + f'<g transform="translate(475 560) scale(-.56 .56)"><rect x="96" y="-100" width="40" height="44" rx="8" fill="#fff" {O4}/><path d="M104 -86 h24 M104 -70 h24" stroke="#ef4b3c" stroke-width="5"/></g>'
P["p3"] = svg("#e9f6ff", meadow("#e9f6ff", extra=cloud(480, 70, .7)) + pony + runpup(70, 560, .48, "#c98a4b", "#2f9be1")
    + f'<circle cx="122" cy="487" r="13" fill="#ffd23f" {O4}/>' + text(122, 493, "?", 16) + person("zoe", 255, 590, .42, expr="sad"))

# p4 refrain (morning): a pig in a wig, a dog in a bog, a flag in a bag, a nag with a tag
P["p4"] = svg("#dff3ff", refrain("#dff3ff", "#9ad66a", cloud(110, 80, .7) + sun(520, 80, 34), (("pig", 70), ("dog", 200), ("flag", 320), ("nag", 470))))

# p5 I had a funny book and it made me laugh; I had a brown cow and she had a calf
P["p5"] = svg("#eaf8e0", meadow("#eaf8e0", extra=cloud(470, 70, .7)) + reading_girl(140, 590, .58, "happy") + text(140, 150, "Ha ha!", 40, "#ff5fa2")
    + A.baby(420, 560, .8, "cow") + A.baby(540, 590, .42, "calf") + flower(260, 580, .4, "#ffd23f", 30) + flower(310, 590, .4, "#ff5fa2", 30))

# p6 refrain (sunset): same friends, new places
P["p6"] = svg("#ffd9b8", refrain("#ffd9b8", "#8fcf62", sun(110, 120, 44), (("nag", 130), ("flag", 290), ("pig", 400), ("dog", 520))))

# p7 I had a little kitty that lived in the city; I had a fancy bike and I gave it to Mike
city = (f'<rect width="600" height="600" fill="#e8ecf2"/>' + building(20, 420, 160, 300, "#b8c0ca", rows=4, cols=2) + building(420, 420, 160, 340, "#c9b8a8", rows=4, cols=2)
        + f'<rect x="230" y="150" width="140" height="110" fill="#cfeaff" {O}/><rect x="220" y="255" width="160" height="16" fill="#fff" {O4}/>' + sitcat(300, 255, .4)
        + f'<rect y="420" width="600" height="180" fill="#c9ced6"/><path d="M0 420 H600" stroke="{K}" stroke-width="6"/>')
P["p7"] = svg("#e8ecf2", city + person("zoe", 150, 590, .5) + V.bike(310, 560, .6, "#ff5fa2") + person("kai", 470, 590, .5, wave=True) + heart(310, 340, .5))

# p8 refrain (evening): stars come out
P["p8"] = svg("#3a3f8a", refrain("#3a3f8a", "#5a9a4a", moon(500, 90, 40) + stars([(80, 80, 1), (200, 50, .7), (330, 110, .8), (420, 40, .6)]),
    (("dog", 80), ("nag", 240), ("pig", 400), ("flag", 520))))

# p9 I had a bad dream and it made me scream: I had eighty legs and a dozen large eggs
legs = "".join(f'<path d="M{380 + 4 * math.cos(a):.0f} 300 Q{380 + 90 * math.cos(a):.0f} {300 + 90 * math.sin(a) * .6:.0f} {380 + 150 * math.cos(a):.0f} {300 + 120 * math.sin(a) * .7 + 60:.0f}" fill="none" stroke="{K}" stroke-width="12" stroke-linecap="round"/>'
               f'<path d="M{380 + 4 * math.cos(a):.0f} 300 Q{380 + 90 * math.cos(a):.0f} {300 + 90 * math.sin(a) * .6:.0f} {380 + 150 * math.cos(a):.0f} {300 + 120 * math.sin(a) * .7 + 60:.0f}" fill="none" stroke="#ffd0b0" stroke-width="6" stroke-linecap="round"/>' for a in [i * math.pi / 8 for i in range(-1, 10)])
eggs = "".join(f'<ellipse cx="{ex}" cy="{ey}" rx="16" ry="21" fill="#fffbe8" {O4}/>' for ex, ey in ((260, 420), (295, 430), (330, 425), (440, 430), (475, 425), (510, 420), (280, 395), (500, 395), (360, 440), (400, 440), (320, 400), (460, 400)))
dream = legs + f'<clipPath id="dreamcut"><rect width="600" height="300"/></clipPath><g clip-path="url(#dreamcut)">{bust("zoe", 380, 260, .32, expr="scared")}</g>' + eggs
bed_ = f'<rect x="20" y="380" width="230" height="110" rx="14" fill="#c9a2e8" {O}/><rect x="10" y="300" width="26" height="200" rx="10" fill="#a0683a" {O}/><rect x="240" y="350" width="26" height="150" rx="10" fill="#a0683a" {O}/>'
P["p9"] = svg("#f0f8ff", f'<rect width="600" height="600" fill="#f0f8ff"/><rect y="490" width="600" height="110" fill="#cfd6de"/>' + f'<clipPath id="bedcut"><rect width="600" height="420"/></clipPath><g clip-path="url(#bedcut)">{bust("zoe", 110, 350, .38, expr="scared")}</g>' + bed_
    + thought(375, 300, 300, 300, dream, (160, 330)) + text(130, 220, "Eek!", 40, "#ef3b2c"))

# p10 refrain (rainbow): how many rhymes did I say?
P["p10"] = svg("#e6f9ff", refrain("#e6f9ff", "#9ad66a", rainbow(300, 390, 280), (("flag", 70), ("pig", 190), ("nag", 350), ("dog", 520))))

save("how-many-rhymes", P)

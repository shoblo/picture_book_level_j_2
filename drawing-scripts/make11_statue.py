"""The Story of the Statue — new pictures for Picture books 11th part 2 (our own drawings; the book has photographs).
New: a cartoon Statue of Liberty of our own (a green robed figure with a spiked crown, a raised torch and a tablet),
drawn in copper, brown or green; its star-shaped base on a little island; a city skyline; a huge gift box with a
French flag and a US flag; a workshop with an iron frame and a giant copper hand; crates on a steamship;
fireworks; a tall-building measure; a row of little cars; a penny; a ferry boat with visitors; a tablet with
JULY IV MDCCLXXVI.
The real people the book names (the Frenchman with the idea, the president at the party) are not drawn.
Borrowed, unchanged: firework from make9b_sam.py (through borrow11file).
From the shared library: person, bust, hardhat, cloud, sun, text.
Moving parts: eyes blink, the torch flame twinkles, fireworks twinkle, flags wag, waves and clouds drift.
The sun never moves."""
import math
from b11lib import *

firework = borrow11file("make9b_sam.py", ["firework"])["firework"]

GREEN, GREEN2, COPPER = "#6fc2a8", "#4fa58a", "#d9884a"


def statue(x, y, s=1, c=GREEN, c2=GREEN2, base=True):
    """the statue standing on its base, base bottom at y (statue is about 560 tall at s=1 with the base)"""
    b = (f'<rect x="-80" y="-170" width="160" height="170" fill="#c9b9a0" {O}/><rect x="-100" y="-30" width="200" height="30" fill="#b8a888" {O4}/>'
         + "".join(f'<rect x="{wx}" y="-140" width="20" height="50" fill="#a89878" {O4}/>' for wx in (-50, -10, 30))) if base else ""
    top = -170 if base else 0
    robe = (f'<path d="M-60 {top} L-40 {top - 260} Q0 {top - 290} 40 {top - 260} L60 {top} Z" fill="{c}" {O}/>'
            f'<path d="M-30 {top - 20} Q-20 {top - 140} -10 {top - 250} M10 {top - 30} Q20 {top - 150} 20 {top - 250}" fill="none" stroke="{c2}" stroke-width="6"/>')
    arm = (f'<path d="M30 {top - 250} L70 {top - 340}" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path d="M30 {top - 250} L70 {top - 340}" stroke="{c}" stroke-width="20" stroke-linecap="round"/>'
           f'<rect x="58" y="{top - 380}" width="26" height="40" rx="4" fill="{c}" {O4}/><path d="M56 {top - 382} H86" stroke="{K}" stroke-width="5"/>'
           + part("twinkle", f'<path d="M71 {top - 386} q-18 -24 0 -54 q18 30 0 54 Z" fill="#ffd23f" stroke="#ff8a1f" stroke-width="4"/>'))
    tablet = f'<rect x="-66" y="{top - 220}" width="44" height="70" rx="4" fill="{c}" {O} transform="rotate(-12 -44 {top - 185})"/>'
    head = (f'<circle cx="0" cy="{top - 290}" r="30" fill="{c}" {O}/>'
            + "".join(f'<path d="M{-28 + 14 * k} {top - 312} L{-40 + 20 * k} {top - 350} L{-20 + 14 * k} {top - 314} Z" fill="{c}" {O4}/>' for k in range(5))
            + part("blink", f'<path d="M-14 {top - 292} h8 M6 {top - 292} h8" stroke="{K}" stroke-width="4"/>')
            + f'<path d="M-8 {top - 276} q8 5 16 0" fill="none" stroke="{K}" stroke-width="3"/>')
    return f'<g transform="translate({x} {y}) scale({s})">{b}{robe}{tablet}{arm}{head}</g>'


def sea(gy=420, sky="#bfe9ff"):
    waves = part("drift", "".join(f'<path d="M{wx} {wy} q20 -12 40 0" fill="none" stroke="#fff" stroke-width="5"/>' for wx, wy in ((60, 470), (420, 450), (260, 560), (500, 540))))
    return (f'<rect width="600" height="600" fill="{sky}"/>' + sun(80, 80, 34) + part("drift", cloud(330, 80, .5))
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#2f9be1"/><path d="M0 {gy} H600" stroke="{K}" stroke-width="4"/>{waves}')


def isle(x, y, w=260):
    star = " ".join(f"{x + (w * .42 if k % 2 == 0 else w * .25) * math.cos(math.radians(-90 + 36 * k)):.0f},{y - 10 + (w * .12 if k % 2 == 0 else w * .07) * math.sin(math.radians(-90 + 36 * k)):.0f}" for k in range(10))
    return f'<ellipse cx="{x}" cy="{y}" rx="{w / 2}" ry="30" fill="#8bd46a" {O}/><polygon points="{star}" fill="#c9b9a0" {O4}/>'


def skyline(gy=420, x0=300):
    bs = ((0, 120, 60), (70, 180, 50), (130, 90, 70), (210, 150, 50), (270, 200, 40))
    return "".join(f'<rect x="{x0 + bx}" y="{gy - h}" width="{w}" height="{h}" fill="#9bb7d4" {O4}/>' + "".join(f'<rect x="{x0 + bx + 10}" y="{gy - h + 14 + 26 * r}" width="{w - 20}" height="10" fill="#fff3b0"/>' for r in range(h // 26 - 1)) for bx, h, w in bs)


def flag_fr(x, y, s=1):
    cloth = f'<rect x="0" y="0" width="30" height="60" fill="#2f5bd9"/><rect x="30" y="0" width="30" height="60" fill="#fff"/><rect x="60" y="0" width="30" height="60" fill="#ef3b2c"/><rect width="90" height="60" fill="none" {O4}/>'
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V200" stroke="{K}" stroke-width="8"/>' + part("wag", cloth, "0% 0%") + '</g>'


def flag_us(x, y, s=1):
    stripes = "".join(f'<rect x="0" y="{k * 60 / 7:.1f}" width="90" height="{60 / 7:.1f}" fill="{"#ef3b2c" if k % 2 == 0 else "#fff"}"/>' for k in range(7))
    cloth = f'{stripes}<rect width="40" height="32" fill="#2f5bd9"/><rect width="90" height="60" fill="none" {O4}/>'
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V200" stroke="{K}" stroke-width="8"/>' + part("wag", cloth, "0% 0%") + '</g>'


def giftbox(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-130" y="-200" width="260" height="200" fill="#ef4b3c" {O}/>'
            f'<rect x="-150" y="-240" width="300" height="50" fill="#ef4b3c" {O}/><path d="M-20 -240 V0 H20 V-240 Z" fill="#ffd23f" {O4}/>'
            f'<path d="M0 -240 Q-80 -320 -100 -260 Q-80 -230 0 -240 Q80 -230 100 -260 Q80 -320 0 -240 Z" fill="#ffd23f" {O}/></g>')


def steamship(x, y, s=1, crates=True, people=()):
    box = "".join(f'<rect x="{cx}" y="-150" width="60" height="50" fill="#c98a4b" {O4}/>' for cx in (-160, -90, 40, 110)) if crates else ""
    folk = (f'<clipPath id="sf{x}"><rect x="-240" y="-260" width="480" height="160"/></clipPath><g clip-path="url(#sf{x})">'
            + "".join(bust(w, -150 + 70 * k, -170, .22, "excited") for k, w in enumerate(people)) + '</g>') if people else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-20" y="-260" width="50" height="110" fill="#ef4b3c" {O}/>'
            + part("drift", f'<circle cx="10" cy="-290" r="20" fill="#c9ced6" opacity=".9"/><circle cx="30" cy="-320" r="26" fill="#c9ced6" opacity=".9"/>')
            + f'{box}{folk}<path d="M-240 -100 H240 L200 0 H-200 Z" fill="#3d4b5c" {O}/><path d="M-230 -80 H230" stroke="#fff" stroke-width="8"/></g>')


def workshop():
    return (f'<rect width="600" height="600" fill="#e8dcc4"/><rect y="470" width="600" height="130" fill="#b8a888"/><path d="M0 470 H600" stroke="{K}" stroke-width="5"/>'
            + "".join(f'<path d="M{sx} 60 V470" stroke="#8a6a4a" stroke-width="14"/>' for sx in (60, 540)) + f'<path d="M60 120 H540 M60 300 H540" stroke="#8a6a4a" stroke-width="12"/>')


def ironframe(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-80 0 L-40 -360 L40 -360 L80 0 M-70 -90 H70 M-60 -180 H60 M-50 -270 H50 M-80 0 L50 -270 M80 0 L-50 -270" '
            f'fill="none" stroke="#5a5f66" stroke-width="10"/></g>')


def bighand(x, y, s=1):
    fingers = "".join(f'<rect x="{fx}" y="-190" width="30" height="110" rx="15" fill="{COPPER}" {O4}/>' for fx in (-60, -25, 10, 45))
    return f'<g transform="translate({x} {y}) scale({s})">{fingers}<rect x="-70" y="-110" width="150" height="110" rx="30" fill="{COPPER}" {O}/></g>'


def littlecar(x, y, s=1, c="#ef4b3c"):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -14 V-34 Q-30 -54 0 -54 Q30 -54 40 -34 V-14 Z" fill="{c}" {O4}/>'
            f'<circle cx="-22" cy="-10" r="10" fill="#3d4b5c" {O4}/><circle cx="22" cy="-10" r="10" fill="#3d4b5c" {O4}/></g>')


def penny(x, y, r=40):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{COPPER}" {O}/><circle cx="{x}" cy="{y}" r="{r * .7:.0f}" fill="none" stroke="#b8682a" stroke-width="4"/>'


def ferry(x, y, s=1, people=()):
    folk = "".join(bust(w, -120 + 70 * k, -150, .22, "excited") for k, w in enumerate(people))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-160" y="-130" width="320" height="70" rx="10" fill="#fff" {O}/>'
            f'<clipPath id="fe{x}"><rect x="-160" y="-220" width="320" height="120"/></clipPath><g clip-path="url(#fe{x})">{folk}</g><path d="M-200 -70 H200 L170 0 H-170 Z" fill="#2f6fd0" {O}/>'
            + "".join(f'<circle cx="{wx}" cy="-40" r="10" fill="#cfeaff" {O4}/>' for wx in (-120, -60, 0, 60, 120)) + '</g>')


P = {}
# cover: the statue stands on its island with the city behind
P["cover"] = svg("#bfe9ff", sea() + skyline(420, 330) + isle(200, 520, 300) + statue(200, 510, .8))

# p3 Introduction. The Statue of Liberty is the tallest statue in the United States. It can be seen from far away ...
P["p3"] = svg("#bfe9ff", sea() + isle(420, 450, 200) + statue(420, 440, .55) + ferry(160, 580, .6, ("kai", "nina")))

# p4 A Gift from France. In 1865, a man in France wanted to help America celebrate its 100th birthday ...
P["p4"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + flag_fr(70, 120, 1) + flag_us(450, 120, 1) + giftbox(300, 560, 1.1)
              + text(300, 110, "100", 90, "#ef4b3c"))

# p5 First, the United States and France found a place to put the statue. They decided to put it on an island near New York.
P["p5"] = svg("#bfe9ff", sea() + skyline(420, 280) + isle(170, 500, 300))

# p6 Building the Statue. The United States built the base for the statue. France built the statue itself ... iron ... copper.
P["p6"] = svg("#e8dcc4", workshop() + ironframe(170, 470, 1) + bighand(420, 470, 1.2)
              + person("ben", 300, 600, .4, "happy", hat=hardhat()) + person("aunt", 540, 600, .4, "happy", hat=hardhat()))

# p7 The statue was put together, but it was too big to move in one piece. So it was taken apart again! ... sent to America on a big ship.
P["p7"] = svg("#bfe9ff", sea(400) + steamship(300, 480, 1))

# p8 The statue was finally done in 1886. The president of the United States spoke at a big celebration.
P["p8"] = svg("#2b3a6b", f'<rect width="600" height="600" fill="#2b3a6b"/>' + firework(120, 120, 60, "#ef4b3c") + firework(480, 100, 50, "#ffd23f")
              + firework(300, 70, 40, "#3fbf7f") + f'<rect y="440" width="600" height="160" fill="#1f5fa0"/>' + isle(300, 470, 260) + statue(300, 460, .6, COPPER, "#b8682a"))

# p9 Big and Green. The Statue of Liberty now looks like a big green woman. It weighs as much as 115 cars. It is as tall as a 30-story building ...
P["p9"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + sun(80, 80, 34) + f'<rect y="540" width="600" height="60" fill="#8bd46a"/>'
              + f'<rect x="380" y="40" width="130" height="500" fill="#9bb7d4" {O}/>' + "".join(f'<rect x="395" y="{60 + 16 * r}" width="100" height="8" fill="#fff3b0"/>' for r in range(30))
              + statue(220, 545, .9) + "".join(littlecar(60 + 50 * k, 590, .5, ("#ef4b3c", "#ffd23f", "#2f9be1")[k % 3]) for k in range(10)))

# p10 The statue started out the color of a new penny. Over the years, the air turned the copper green.
P["p10"] = svg("#fff6e0", f'<rect width="600" height="600" fill="#fff6e0"/>' + penny(80, 120) + statue(140, 560, .55, COPPER, "#b8682a")
               + statue(300, 560, .55, "#a8865a", "#8a6a4a") + statue(460, 560, .55))

# p11 What the Statue Means. The Statue of Liberty is a work of art. It is also a sign of friendship. It has welcomed many people ...
P["p11"] = svg("#bfe9ff", sea() + isle(470, 440, 180) + statue(470, 430, .45) + steamship(220, 560, .8, False, ("kai", "nina", "zoe", "leo", "dad")))

# p12 The Statue of Liberty also has special meaning. The torch in its right hand stands for freedom. The tablet ... July 4, 1776 ...
tablet12 = (f'<g transform="rotate(-6 200 330)"><rect x="80" y="160" width="240" height="340" rx="10" fill="{GREEN}" {O}/>'
            + text(200, 360, "JULY IV", 40, "#2f5a4a") + text(200, 410, "MDCCLXXVI", 34, "#2f5a4a") + '</g>')
torch12 = (f'<rect x="420" y="300" width="70" height="230" rx="10" fill="{GREEN}" {O}/><path d="M400 300 H510 L490 250 H420 Z" fill="{GREEN}" {O}/>'
           + part("twinkle", f'<path d="M455 250 q-60 -70 0 -180 q60 110 0 180 Z" fill="#ffd23f" stroke="#ff8a1f" stroke-width="6"/>'))
P["p12"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + tablet12 + torch12)

# p13 Visiting the Statue. Many people from around the world visit the Statue of Liberty each year.
P["p13"] = svg("#bfe9ff", sea() + isle(450, 440, 220) + statue(450, 430, .5) + ferry(200, 560, .8, ("kai", "nina", "zoe", "leo")))

# p14 They come to see the statue that stands for freedom.
P["p14"] = svg("#bfe9ff", f'<rect width="600" height="600" fill="#bfe9ff"/>' + part("drift", cloud(470, 120, .5)) + f'<rect y="480" width="600" height="120" fill="#8bd46a"/>'
               + statue(380, 560, .9) + person("nina", 120, 600, .36, "excited", wave=True) + person("dad", 200, 600, .48, "happy"))

save("the-story-of-the-statue", P)

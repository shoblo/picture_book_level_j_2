"""Animal Eyes — new pictures for Picture books 8th.
A guessing game: a close-up of an eye ("What animal has eyes that look like this?"), then the whole animal:
a friendly jumping spider with eight dot eyes, an owl at night turning its head, a chameleon whose two eyes
look two ways at once (a fly on one side, a butterfly on the other), and a dragonfly with huge eyes made of
tiny eyes.  Zoe and her puppy open the book; Kai ends it, looking around the pond.
Moving parts: eyes blink, the dragonfly's wings flap, the owl's head turns (tilt), the ? bobs, leaves sway."""
from b8lib import *

_o = borrow8("make_birdcolors.py", ["owl"]); owl = _o["owl"]
_p = borrow8("make7_stars.py", ["puppy_sit"]); puppy_sit = _p["puppy_sit"]

def qmark(x, y, size=90, c="#7c4dff"):
    return part("bob", text(x, y, "?", size, c))

def frame(bg, inner, cid):
    """a round 'zoom' window (close-up) in the middle of the page"""
    return (f'<rect width="600" height="600" fill="{bg}"/><clipPath id="{cid}"><circle cx="300" cy="290" r="230"/></clipPath>'
            f'<g clip-path="url(#{cid})">{inner}</g><circle cx="300" cy="290" r="230" fill="none" stroke="{K}" stroke-width="10"/>'
            f'<path d="M462 452 L560 560" stroke="{K}" stroke-width="40" stroke-linecap="round"/><path d="M462 452 L560 560" stroke="#a0683a" stroke-width="26" stroke-linecap="round"/>')

def spider(x, y, s=1):
    """a round, fuzzy jumping spider facing us, eight dot eyes (two big in front), bottom at y"""
    legs = "".join(f'<path d="M{sx * 40} -70 Q{sx * (80 + 22 * k)} {-120 + 30 * k} {sx * (110 + 18 * k)} {-10 + 6 * k}" fill="none" stroke="{K}" stroke-width="16" stroke-linecap="round"/>'
                   f'<path d="M{sx * 40} -70 Q{sx * (80 + 22 * k)} {-120 + 30 * k} {sx * (110 + 18 * k)} {-10 + 6 * k}" fill="none" stroke="#7a5a3a" stroke-width="8" stroke-linecap="round"/>' for sx in (-1, 1) for k in range(4))
    eyes_ = part("blink", f'<circle cx="-26" cy="-80" r="22" fill="{K}"/><circle cx="26" cy="-80" r="22" fill="{K}"/><circle cx="-18" cy="-88" r="7" fill="#fff"/><circle cx="34" cy="-88" r="7" fill="#fff"/>'
                 + "".join(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="{K}"/>' for dx, dy, r in ((-60, -96, 9), (60, -96, 9), (-40, -124, 8), (40, -124, 8), (-14, -132, 6), (14, -132, 6))), "50% 50%")
    return (f'<g transform="translate({x} {y}) scale({s})">{legs}<ellipse cx="0" cy="-40" rx="62" ry="44" fill="#a07a50" {O}/>'
            f'<path d="M-40 -40 Q0 -20 40 -40" fill="none" stroke="#fff" stroke-width="6" opacity=".6"/>'
            f'<ellipse cx="0" cy="-96" rx="80" ry="62" fill="#c9a070" {O}/>'
            + "".join(f'<path d="M{dx} -150 l{dx * .08:.0f} -16" stroke="{K}" stroke-width="3"/>' for dx in range(-60, 70, 20))
            + eyes_ + f'<path d="M-14 -52 Q0 -42 14 -52" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round"/></g>')

def chameleon(x, y, s=1, look_l=(-1, 0), look_r=(1, 0)):
    """a green chameleon on a branch facing right, two turret eyes that look different ways; feet at y"""
    def turret(cx, cy, lx, ly):
        return (f'<circle cx="{cx}" cy="{cy}" r="26" fill="#6cc04a" {O4}/>' + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#3f9a3a" stroke-width="3"/>' for r in (12, 19))
                + f'<circle cx="{cx + lx * 12}" cy="{cy + ly * 12}" r="8" fill="{K}"/><circle cx="{cx + lx * 12 + 2}" cy="{cy + ly * 12 - 3}" r="2.5" fill="#fff"/>')
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-120 -40 Q-200 -40 -200 -100 Q-200 -140 -160 -140 Q-130 -140 -134 -110 Q-140 -84 -160 -96" fill="none" stroke="{K}" stroke-width="22" stroke-linecap="round"/>'
            f'<path d="M-120 -40 Q-200 -40 -200 -100 Q-200 -140 -160 -140 Q-130 -140 -134 -110 Q-140 -84 -160 -96" fill="none" stroke="#8ad45a" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M-130 -30 Q-120 -120 0 -120 Q90 -120 110 -60 Q120 -20 80 -16 L-120 -16 Z" fill="#8ad45a" {O}/>'
            f'<path d="M-100 -110 L-80 -136 L-60 -112 L-40 -136 L-20 -114 L0 -136 L20 -118" fill="#ffd23f" {O4}/>'
            f'<path d="M80 -110 Q150 -120 170 -70 Q160 -40 100 -40 Z" fill="#8ad45a" {O}/><path d="M120 -60 Q140 -54 158 -64" fill="none" stroke="{K}" stroke-width="4"/>'
            + "".join(f'<path d="M{lx} -24 l-10 26 M{lx} -24 l10 26" stroke="{K}" stroke-width="9" stroke-linecap="round"/>' for lx in (-80, 40))
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="8" fill="#ffd23f" opacity=".8"/>' for cx, cy in ((-60, -70), (-10, -86), (40, -64), (-90, -50)))
            + part("blink", turret(92, -104, *look_l) + turret(152, -92, *look_r), "50% 50%") + '</g>')

def dragonfly8(x, y, s=1, c="#ff5fa2"):
    """a dragonfly from above, wings out, head with two huge eyes; centre x,y"""
    wings = part("flap", "".join(f'<ellipse cx="{sx * 90}" cy="{dy}" rx="86" ry="22" transform="rotate({sx * r} {sx * 90} {dy})" fill="#e8f7ff" fill-opacity=".8" {O4}/>' for sx in (-1, 1) for dy, r in ((-20, -8), (14, 8))), "50% 50%")
    return (f'<g transform="translate({x} {y}) scale({s})">{wings}<rect x="-10" y="0" width="20" height="160" rx="10" fill="{c}" {O4}/>'
            + "".join(f'<path d="M-10 {yy} H10" stroke="{K}" stroke-width="3"/>' for yy in range(30, 160, 22))
            + f'<ellipse cx="0" cy="-6" rx="18" ry="30" fill="{c}" {O4}/>'
            + part("blink", f'<circle cx="-18" cy="-44" r="22" fill="#2f9be1" {O4}/><circle cx="18" cy="-44" r="22" fill="#2f9be1" {O4}/><circle cx="-24" cy="-52" r="6" fill="#fff"/><circle cx="12" cy="-52" r="6" fill="#fff"/>', "50% 50%") + '</g>')

def hexes(r=14, w=600, h=600, c1="#5a3a2a", c2="#7a5238"):
    out = []
    for j in range(-2, int(h / (r * 1.5)) + 3):
        for i in range(-2, int(w / (r * 1.73)) + 3):
            x = i * r * 1.732 + (j % 2) * r * .866; y = j * r * 1.5
            pts = " ".join(f"{x + r * math.cos(math.pi / 6 + k * math.pi / 3):.1f},{y + r * math.sin(math.pi / 6 + k * math.pi / 3):.1f}" for k in range(6))
            out.append(f'<polygon points="{pts}" fill="{c1 if (i + j) % 3 else c2}" stroke="#2a1a10" stroke-width="2"/>')
    return "".join(out)

def branch(y=470, c="#9a6235"):
    return (f'<path d="M-10 {y} Q300 {y - 30} 610 {y + 10}" fill="none" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M-10 {y} Q300 {y - 30} 610 {y + 10}" fill="none" stroke="{c}" stroke-width="22" stroke-linecap="round"/>'
            + part("tilt", "".join(f'<path transform="translate({lx} {y - 10}) rotate({r})" d="M0 0 Q30 -30 70 -6 Q30 16 0 0 Z" fill="#5bbf4a" {O4}/>' for lx, r in ((80, -40), (420, -130), (520, -30))), "50% 80%"))

def pond_bg(sky="#dff6ff"):
    return (f'<rect width="600" height="600" fill="{sky}"/><path d="M-10 380 Q300 350 610 380 V610 H-10 Z" fill="#8bd46a" {O}/>'
            f'<ellipse cx="380" cy="480" rx="220" ry="70" fill="#5aa9e6" {O}/>' + "".join(f'<path d="M{x} 470 Q{x + 6} 380 {x + 18} 330" fill="none" stroke="#3f9a3a" stroke-width="8"/><ellipse cx="{x + 18}" cy="336" rx="9" ry="22" fill="#a0683a" {O4}/>' for x in (120, 150, 560)))

P = {}
# cover: the owl, the chameleon and a dragonfly all peek at us
P["cover"] = svg("#ffe9b8", f'<rect width="600" height="600" fill="#ffe9b8"/>' + branch(440, "#a0683a") + owl(150, 400, .85) + chameleon(390, 440, .9, (-1, .3), (1, -.3))
    + dragonfly8(470, 140, .7, "#7c4dff"))

# p3 Zoe and her puppy, both looking with their eyes
P["p3"] = svg("#fff1f6", room("#fff1f6", "#e0b48a", 470) + sofa(300, 560, 470, "#7cc7ff", "#5aa9e6") + bust("zoe", 220, 420, .95, expr="happy")
    + puppy_sit(400, 560, .9) + heart(310, 150, .6))

# p4 a patchwork of six animal eyes, big and small, some strange
def eyepatch(x, y, w, h, bg, iris, pupil, slit=False, dots=False):
    p = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{bg}" {O4}/>')
    cx, cy = x + w / 2, y + h / 2
    if dots:
        return p + "".join(f'<circle cx="{cx + dx}" cy="{cy + dy}" r="{r}" fill="{K}"/>' for dx, dy, r in ((-24, 6, 18), (24, 6, 18), (-56, -16, 8), (56, -16, 8), (-30, -34, 6), (30, -34, 6)))
    pup = f'<ellipse cx="{cx}" cy="{cy}" rx="7" ry="34" fill="{K}"/>' if slit else f'<circle cx="{cx}" cy="{cy}" r="{pupil}" fill="{K}"/>'
    return p + f'<ellipse cx="{cx}" cy="{cy}" rx="{w * .36:.0f}" ry="{h * .34:.0f}" fill="{iris}" {O4}/>' + pup + f'<circle cx="{cx - 10}" cy="{cy - 14}" r="6" fill="#fff"/>'
grid = (eyepatch(40, 50, 250, 160, "#b0a090", "#c8e07a", 0, slit=True) + eyepatch(310, 50, 250, 160, "#9a8a7a", "#ffd23f", 34)
        + eyepatch(40, 225, 160, 150, "#6cc04a", "#e8d84a", 0, slit=True) + eyepatch(215, 225, 170, 150, "#c9a070", "", 0, dots=True)
        + eyepatch(400, 225, 160, 150, "#5a8a9a", "#2a3a4a", 26) + eyepatch(40, 390, 520, 170, "#8ad45a", "#e0c070", 22))
P["p4"] = svg("#fff7d6", f'<rect width="600" height="600" fill="#fff7d6"/>' + part("blink", grid, "50% 50%"))

# p5 close-up: a fuzzy face with two big dot eyes and six little ones
P["p5"] = svg("#e7f1ff", frame("#e7f1ff", f'<rect width="600" height="600" fill="#c9a070"/>' + "".join(f'<path d="M{x} {y} l{(x * 7) % 11 - 5} -18" stroke="#8a6a40" stroke-width="4"/>' for x in range(70, 540, 26) for y in range(80, 560, 40))
    + spider(300, 640, 2.4), "zoomA") + qmark(90, 120))

# p6 the jumping spider sits on a leaf: eight dot eyes; it sees a fly move
leafbig = f'<path d="M20 560 Q100 360 330 380 Q560 400 590 560 Z" fill="#5bbf4a" {O}/><path d="M60 540 Q300 420 560 540" fill="none" stroke="#3f9a3a" stroke-width="6"/>'
P["p6"] = svg("#f0fff0", f'<rect width="600" height="600" fill="#e8ffe0"/>' + leafbig + spider(300, 500, 1.4) + part("bob", fly(480, 160, .9)) + '<path d="M420 170 q-20 -10 -40 0" fill="none" stroke="#7aa0c0" stroke-width="4"/>')

# p7 close-up: one huge round yellow eye in brown feathers
feathers = "".join(f'<path d="M{x} {y} q20 30 40 0" fill="none" stroke="#6e4a2a" stroke-width="6"/>' for x in range(40, 580, 50) for y in range(60, 600, 46))
P["p7"] = svg("#ffefd6", frame("#ffefd6", f'<rect width="600" height="600" fill="#a8774a"/>' + feathers + f'<circle cx="300" cy="290" r="150" fill="#ffd23f" {O}/>'
    + part("blink", f'<circle cx="300" cy="290" r="80" fill="{K}"/><circle cx="270" cy="250" r="24" fill="#fff"/>', "50% 48%"), "zoomB") + qmark(90, 120))

# p8 the owl at night on a branch; its head turns to look around (it can't move its eyes)
P["p8"] = svg("#1c1640", f'<rect width="600" height="600" fill="#1c2a5a"/>' + stars([(60, 60, 1), (200, 40, .8), (520, 150, 1), (380, 60, .7), (90, 200, .9), (560, 270, .8)])
    + moon(470, 110, 50) + branch(470, "#7a4a22") + part("tilt", owl(300, 450, 1.25), "50% 70%") + '<path d="M150 260 q-30 20 0 40 M450 260 q30 20 0 40" fill="none" stroke="#fff" stroke-width="5" opacity=".7"/>')

# p9 close-up: a bumpy, scaly cone with a small eye in the tip
scales_ = "".join(f'<circle cx="{x + (y // 40 % 2) * 20}" cy="{y}" r="20" fill="{c}" stroke="#2f6a2a" stroke-width="3"/>' for y in range(40, 600, 36) for x, c in ((x, ("#8ad45a", "#6cc04a", "#a8e070")[(x // 40 + y // 36) % 3]) for x in range(20, 620, 40)))
cone = "".join(f'<circle cx="300" cy="300" r="{r}" fill="{c}" stroke="#2f6a2a" stroke-width="4"/>' for r, c in ((150, "#7fcf5a"), (115, "#9ae070"), (80, "#7fcf5a"), (48, "#c8f0a0")))
P["p9"] = svg("#e9ffe6", frame("#e9ffe6", scales_ + cone + part("blink", f'<circle cx="300" cy="300" r="26" fill="{K}"/><circle cx="292" cy="292" r="7" fill="#fff"/>', "50% 50%"), "zoomC") + qmark(90, 120))

# p10 the chameleon: the left eye watches a fly, the right eye watches a butterfly
butterfly = part("flap", f'<path d="M0 -4 Q-50 -64 -56 -18 Q-54 0 0 -4 Z M0 -4 Q50 -64 56 -18 Q54 0 0 -4 Z" fill="#ffb627" {O4}/><path d="M0 0 Q-40 40 -30 10 Z M0 0 Q40 40 30 10 Z" fill="#ff7a1a" {O4}/>', "50% 50%") + f'<rect x="-5" y="-30" width="10" height="44" rx="5" fill="{K}"/>'
P["p10"] = svg("#fff7e6", f'<rect width="600" height="600" fill="#fff4dc"/>' + branch(470, "#9a6235") + chameleon(330, 460, 1.2, (-1, -.2), (1, -.4))
    + part("bob", fly(90, 210, .9)) + f'<g transform="translate(520 160)">{butterfly}</g>'
    + '<path d="M420 330 L130 230 M470 330 L510 180" stroke="#7c4dff" stroke-width="4" stroke-dasharray="10 10"/>')

# p11 close-up: two huge eyes made of many tiny eyes
P["p11"] = svg("#eaf6ff", frame("#eaf6ff", f'<rect width="600" height="600" fill="#3a6a3a"/>'
    + f'<clipPath id="ce1"><circle cx="175" cy="250" r="118"/></clipPath><clipPath id="ce2"><circle cx="425" cy="250" r="118"/></clipPath>'
    + f'<g clip-path="url(#ce1)">{hexes()}</g><g clip-path="url(#ce2)">{hexes(c1="#6a4a32", c2="#4a2e1e")}</g>'
    + '<circle cx="175" cy="250" r="118" fill="none" stroke="#000" stroke-width="8"/><circle cx="425" cy="250" r="118" fill="none" stroke="#000" stroke-width="8"/>'
    + f'<path d="M250 400 Q300 370 350 400 L340 560 H260 Z" fill="#7fcf5a" {O}/><ellipse cx="300" cy="140" rx="34" ry="50" fill="#7fcf5a" {O}/>', "zoomD") + qmark(90, 120))

# p12 the dragonfly over the pond, and Kai using his eyes to spot animal eyes all around
P["p12"] = svg("#dff6ff", pond_bg() + dragonfly8(360, 170, .9) + kid("kai", 150, 590, .6) + part("bob", frog(470, 470, .35))
)

save("animal-eyes", P)

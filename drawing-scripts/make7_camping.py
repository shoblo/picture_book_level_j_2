"""Our Camping Trip — new pictures for Picture books 7th.
The storyteller is roster sam in glasses and a teal T-shirt with a red camera round his neck; Dad (roster
dad, plaid red shirt), Mom (roster mom, purple fleece) and little sister Abby (roster nina, small, in a
yellow raincoat-coloured top).  They pack the car, pitch an orange tent by the lake, cook hot dogs over the
fire, sleep under the stars, see a bear eating berries across the water, fish (Mom gets three fish, Abby a
turtle), pack up, and show Grandma the photo album.  Every "Click!" is a little camera flash.
Moving parts: eyes blink, the fire flickers (bob), stars twinkle, ripples drift, the flash twinkles."""
from b7lib import *

CAM = f'<path d="M-40 -400 L0 -330 L40 -400" fill="none" stroke="{K}" stroke-width="5"/><rect x="-30" y="-340" width="60" height="42" rx="8" fill="#ef3b2c" {O4}/><circle cx="0" cy="-319" r="13" fill="#cfeaff" {O4}/>'
PLAID = "".join(f'<path d="M{xx} -380 V-240" stroke="#7a1f1f" stroke-width="7"/>' for xx in (-40, -10, 20, 50)) + "".join(f'<path d="M-66 {yy} H66" stroke="#7a1f1f" stroke-width="7"/>' for yy in (-350, -310, -270))

def sam(x, y, s=.55, expr="happy", wave=False, over=""):
    return person("sam", x, y, s, expr, wave=wave, wear=("shirt", "pants", "shoes", "glasses"), over=CAM + over, colors=dict(shirt="#2ec4b6", pants="#3d4b5c", shoes="#ef4b3c"))

def dad(x, y, s=.66, expr="happy", wave=False, over=""):
    return person("dad", x, y, s, expr, wave=wave, over=PLAID + over, colors=dict(shirt="#d94a3a", pants="#6b5a4a", shoes="#5a3a24"))

def mom(x, y, s=.62, expr="happy", wave=False, over=""):
    return person("mom", x, y, s, expr, wave=wave, over=over, colors=dict(shirt="#9b4dff", pants="#3f6fb5", shoes="#fff"))

def abby(x, y, s=.4, expr="happy", wave=False, over=""):
    return person("nina", x, y, s, expr, wave=wave, over=over, colors=dict(shirt="#ffd23f", pants="#7cc7ff", shoes="#ff5fa2"))

def click(x, y):
    return part("twinkle", f'<path d="M{x} {y - 40} L{x + 10} {y - 10} L{x + 40} {y} L{x + 10} {y + 10} L{x} {y + 40} L{x - 10} {y + 10} L{x - 40} {y} L{x - 10} {y - 10} Z" fill="#fff6b0" stroke="{K}" stroke-width="3"/>') + text(x, y + 72, "Click!", 30, "#ef3b2c")

def lakeside(sky="#cfeaff", wy=330, gy=430):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + "".join(pine(x, wy, .45, "#2f7f4a") for x in (40, 130, 470, 560))
            + f'<rect y="{wy}" width="600" height="{gy - wy}" fill="#5ab8e6"/>' + part("drift", f'<path d="M100 {wy + 40} q20 -8 40 0 M380 {wy + 60} q20 -8 40 0" fill="none" stroke="#fff" stroke-width="5"/>')
            + f'<rect y="{gy}" width="600" height="{600 - gy}" fill="#8bd46a"/><path d="M0 {gy} H600 M0 {wy} H600" stroke="{K}" stroke-width="6"/>')

def tent(x, y, s=1, open_=True, inner=""):
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-200 0 L0 -220 L200 0 Z" fill="#ff8a1f" {O}/><path d="M0 -220 L0 0" stroke="#d9661a" stroke-width="6"/>'
    if open_:
        g += f'<path d="M-70 0 L0 -150 L70 0 Z" fill="#3d2f2a"/>{inner}<path d="M-70 0 L0 -150 L-30 0 Z" fill="#ffad5a" {O4}/>'
    return g + f'<path d="M-200 0 L-230 10 M200 0 L230 10" stroke="{K}" stroke-width="4"/></g>'

def campfire(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<ellipse cx="{dx}" cy="0" rx="22" ry="14" fill="#9aa3ad" {O4}/>' for dx in (-60, -30, 0, 30, 60))
            + f'<path d="M-50 -10 L50 -30 M-50 -30 L50 -10" stroke="#7a4a22" stroke-width="16" stroke-linecap="round"/>'
            + part("bob", f'<path d="M-40 -20 Q-50 -80 -10 -120 Q-10 -80 10 -70 Q20 -110 40 -130 Q60 -70 40 -20 Z" fill="#ff8a1f" {O4}/><path d="M-20 -24 Q-20 -60 0 -80 Q20 -60 20 -24 Z" fill="#ffd23f"/>') + '</g>')

def hotdog_stick(x0, y0, x1, y1):
    return f'<path d="M{x0} {y0} L{x1} {y1}" stroke="#7a4a22" stroke-width="7"/><rect x="{x1 - 24}" y="{y1 - 8}" width="48" height="16" rx="8" fill="#c9583a" {O4} transform="rotate({math.degrees(math.atan2(y1 - y0, x1 - x0)):.0f} {x1} {y1})"/>'

def picnic(x, y, w=260):
    return f'<rect x="{x - w / 2}" y="{y - 110}" width="{w}" height="20" rx="4" fill="#a8692f" {O}/><path d="M{x - w / 2 + 30} {y - 90} L{x - w / 2 + 10} {y} M{x + w / 2 - 30} {y - 90} L{x + w / 2 - 10} {y}" stroke="#7a4a22" stroke-width="14"/><rect x="{x - w / 2 - 20}" y="{y - 50}" width="{w + 40}" height="14" rx="4" fill="#a8692f" {O4}/>'

def bear(x, y, s=1, flip=False):
    return A.sitter(x, y, s, "bear")

def berrybush(x, y, s=1):
    return bush(x, y, s, "#3f8f3a") + "".join(f'<circle cx="{x + dx * s:.0f}" cy="{y + dy * s:.0f}" r="{7 * s:.0f}" fill="#5a3aa8" {O4}/>' for dx, dy in ((-40, -60), (-10, -80), (20, -50), (40, -70), (0, -40)))

def bag(x, y, c, w=90, h=60):
    return f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" rx="14" fill="{c}" {O4}/><path d="M{x - 20} {y - h} q20 -20 40 0" fill="none" stroke="{K}" stroke-width="5"/>'

def rolled(x, y, c="#3fbf7f", w=120):
    return f'<rect x="{x - w / 2}" y="{y - 50}" width="{w}" height="50" rx="25" fill="{c}" {O4}/><ellipse cx="{x + w / 2 - 20}" cy="{y - 25}" rx="16" ry="25" fill="none" stroke="{K}" stroke-width="4"/>'

def photo(x, y, rot, inner, bg, cid, w=120, h=90):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-w / 2 - 8}" y="{-h / 2 - 8}" width="{w + 16}" height="{h + 16}" fill="#fff" {O4}/>'
            f'<clipPath id="{cid}"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{cid})"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="{bg}"/>{inner}</g></g>')

P = {}
# cover: the family waves beside their tent by the lake; Sam holds up his camera
P["cover"] = svg("#cfeaff", lakeside() + tent(430, 520, .8) + dad(110, 590, .55, wave=True) + mom(220, 590, .52) + abby(300, 590, .36, "excited") + sam(560, 590, .45, "excited") + click(500, 90))

# p3 packing up: Dad loads the car with the tent, sleeping bags and cooking gear; "Don't forget the camera!"
P["p3"] = svg("#dff3ff", yard("#dff3ff", 440) + house(10, 440, 200, 170, "#fff", "#7c9cf0") + V.familycar(380, 560, 1.0, "#3fbf7f")
    + f'<rect x="300" y="380" width="170" height="20" rx="6" fill="{K}"/>' + bag(330, 380, "#ff8a1f") + bag(420, 380, "#7c4dff", 80, 50)
    + dad(190, 590, .55, over=rolled(0, -200, "#2f9be1")) + sam(70, 590, .45, "excited", wave=True) + bubble(260, 90, "Don't forget the camera!", 24, "left"))

# p4 at the lake Dad pitches the tent while Mom unrolls a sleeping bag; click!
P["p4"] = svg("#cfeaff", lakeside() + tent(330, 520, .9, False) + dad(200, 590, .58, "happy", over=f'<path d="M92 -226 L130 -120" stroke="{K}" stroke-width="8"/>') + mom(480, 590, .55, over=rolled(0, -210, "#3fbf7f"))
    + sam(70, 590, .42, "excited") + click(90, 90))

# p5 nighttime: a campfire cooks hot dogs; Dad and Abby hold sticks over it
P["p5"] = svg("#2a2350", f'<rect width="600" height="600" fill="#2a2350"/>' + part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#fff"/>' for x, y in ((60, 60), (200, 40), (360, 90), (520, 50), (440, 160), (120, 180))))
    + "".join(pine(x, 420, .45, "#1f4a2f") for x in (60, 540)) + f'<rect y="420" width="600" height="180" fill="#3f6f3a"/><path d="M0 420 H600" stroke="{K}" stroke-width="6"/>'
    + picnic(470, 600, 200) + campfire(300, 560, 1.1) + dad(130, 590, .58, over=hotdog_stick(92, -226, 230, -150)) + abby(480, 590, .4, "excited") + click(520, 120))

# p6 time for bed: Sam and Abby in their sleeping bags in the tent door, looking up at the stars
inside = (f'<clipPath id="door6"><path d="M-70 0 L0 -150 L70 0 Z"/></clipPath><g clip-path="url(#door6)">'
          + bust("sam", -4, -48, .2, "lookup") + bust("nina", 36, -42, .18, "lookup")
          + f'<rect x="-40" y="-26" width="58" height="30" rx="12" fill="#2ec4b6" {O4}/><rect x="16" y="-22" width="54" height="26" rx="12" fill="#ff5fa2" {O4}/></g>')
P["p6"] = svg("#1c1640", f'<rect width="600" height="600" fill="#1c1640"/>' + moon(470, 100, 44) + part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#fff"/>' for x, y in ((60, 60), (160, 120), (260, 50), (360, 150), (560, 220), (110, 250), (300, 230))))
    + f'<path d="M140 180 l60 -20" stroke="#fff6b0" stroke-width="5"/><rect y="440" width="600" height="160" fill="#2f4a3a"/><path d="M0 440 H600" stroke="{K}" stroke-width="6"/>'
    + tent(300, 560, 1.2, True, inside) + click(530, 330))

# p7 in the morning a bear eats berries across the lake; Sam takes a picture from behind a log
P["p7"] = svg("#e0f4ff", lakeside("#e0f4ff", 280, 470) + berrybush(160, 280, .9) + bear(260, 280, .45) + berrybush(380, 280, .7)
    + f'<rect x="20" y="520" width="300" height="60" rx="30" fill="#8a5a33" {O}/>' + cut_below(sam(420, 590, .55, "excited", wave=True), 600, "s7") + click(510, 90))

# p8 time for fishing: Mom holds up three fish on a string, Abby holds a little turtle
fishes = f'<path d="M-92 -226 L-130 -100" stroke="{K}" stroke-width="3"/>' + "".join(fish(-130, -110 + k * 50, .5, "#9fb3c8", "#dfe8f0") for k in range(3))
P["p8"] = svg("#cfeaff", lakeside() + dad(110, 590, .58, over=f'<path d="M92 -226 L200 -420" stroke="{K}" stroke-width="7"/>') + mom(330, 590, .58, "excited", over=fishes)
    + abby(470, 590, .4, "excited", over=tortoise(0, -170, .5)) + click(540, 90))

# p9 time to go home: the tent is rolled up, the car is packed; Sam takes one last picture
P["p9"] = svg("#cfeaff", lakeside() + V.familycar(220, 560, 1.0, "#3fbf7f") + f'<rect x="140" y="380" width="170" height="20" rx="6" fill="{K}"/>' + rolled(220, 380, "#ff8a1f", 150)
    + sam(470, 590, .55, "sad") + click(520, 90))

# p10 the next day at Grandma's table: Sam tries to remember everything ...
P["p10"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470, None) + cut_below(grandma(400, 560, .6, "smile"), 470, "gm10") + cut_below(sam(190, 560, .56, "lookup"), 470, "s10")
    + table(300, 600, 520, 130, "#e8b468") + thought(170, 110, 200, 120, f'<g transform="translate(120 60) scale(.25)">{tent(0, 200, 1, False)}</g>' + text(220, 120, "?", 44, "#7c4dff"), (180, 250)))

# p11 ... so he shows Grandma all his pictures in an album
album = (f'<g transform="translate(300 400) scale(.62) translate(-300 -400)"><rect x="120" y="300" width="360" height="200" rx="10" fill="#fff" {O}/><path d="M300 300 V500" stroke="{K}" stroke-width="5"/>'
         + photo(210, 350, -4, f'<path d="M-60 45 L0 -20 L60 45 Z" fill="#ff8a1f" {O4}/>', "#cfeaff", "ph1") + photo(390, 350, 3, campfire(0, 40, .4), "#2a2350", "ph2")
         + photo(210, 450, 2, A.sitter(0, 40, .18, "bear"), "#8bd46a", "ph3") + photo(390, 450, -3, fish(0, 0, .4, "#9fb3c8", "#dfe8f0"), "#5ab8e6", "ph4") + '</g>')
P["p11"] = svg("#fff4e0", room("#fff4e0", "#c9a77a", 470, None) + cut_below(grandma(450, 540, .6, "happy"), 470, "gm11") + cut_below(sam(150, 540, .56, "excited"), 470, "s11")
    + table(300, 600, 560, 120, "#e8b468") + f'<g transform="translate(0 -12)">{album}</g>' + heart(300, 110, .6))

save("our-camping-trip", P)

"""How to Make a Snow Person — new pictures for Picture books 7th.
Two friends in winter coats, Kai (green coat, orange hat) and Nina (purple coat, teal hat), build a snow
person step by step in a snowy wood: the supplies laid out (hat, scarf, carrot, pebbles, sticks), a big
bottom ball, a smaller middle ball, a small head, stacking, the plain body, arms, eyes, nose and mouth,
a big nose or a small one and a smile or a frown, a hat and a striped scarf, and finally the finished snow
person with a little snow friend beside it.
Moving parts: eyes blink, snow twinkles, balls roll (bob), the scarf sways."""
from b7lib import *

def coatkid(who, x, y, s=.55, coat="#3fbf7f", hatc="#ff8a1f", expr="happy", wave=False, over=""):
    hat = f'<g transform="scale(1.45)">{b_beanie(hatc, "#fff")}</g>'
    return person(who, x, y, s, expr, hat=hat, wave=wave, wear=("shirt", "pants", "shoes", "jacket"), over=over,
                  colors=dict(jacket=coat, shirt=coat, pants="#3d4b5c", shoes="#5a3a24"))

def kai(x, y, s=.55, **kw):
    return coatkid("kai", x, y, s, "#3fbf7f", "#ff8a1f", **kw)

def nina(x, y, s=.55, **kw):
    return coatkid("nina", x, y, s, "#9b6cff", "#2ec4b6", **kw)

def snowwood(gy=420, sky="#dbe6f2"):
    return (f'<rect width="600" height="600" fill="{sky}"/>' + "".join(f'<rect x="{x}" y="0" width="34" height="{gy}" fill="#5a4a3a" {O4}/>' for x in (30, 140, 470, 560))
            + part("twinkle", "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" stroke="{K}" stroke-width="2"/>' for x, y in ((90, 80), (230, 40), (330, 120), (420, 60), (520, 180), (260, 220))))
            + f'<path d="M-10 {gy} Q300 {gy - 30} 610 {gy} V610 H-10 Z" fill="#fff" {O}/>')

def ball(x, y, r, roll=False):
    """a snowball sitting on y"""
    g = f'<circle cx="{x}" cy="{y - r}" r="{r}" fill="#fff" {O}/><path d="M{x - r * .6:.0f} {y - r * 1.4:.0f} q{r * .3:.0f} -{r * .2:.0f} {r * .5:.0f} 0" fill="none" stroke="#c9d9ea" stroke-width="5"/>'
    return part("bob", g) if roll else g

def snowperson(x, y, s=1, stage=9, nose="carrot", mouth="smile", eyes=True):
    """stage: 1 bottom, 2 + middle, 3 + head (stacked), 4 + arms, 5 + eyes, nose, mouth, 6 + hat, 7 + scarf"""
    g = [f'<ellipse cx="0" cy="0" rx="150" ry="20" fill="#dbe6f2"/>', f'<circle cx="0" cy="-110" r="110" fill="#fff" {O}/>']
    if stage >= 2:
        g.append(f'<circle cx="0" cy="-280" r="80" fill="#fff" {O}/>')
    if stage >= 4:
        g.append(part("wag", f'<path d="M-70 -290 L-170 -360 M-130 -332 L-150 -380" stroke="#7a4a22" stroke-width="10" stroke-linecap="round"/>', "100% 100%")
                 + f'<path d="M70 -290 L170 -350 M140 -332 L170 -380" stroke="#7a4a22" stroke-width="10" stroke-linecap="round"/>' + "".join(f'<circle cx="0" cy="{cy}" r="9" fill="{K}"/>' for cy in (-300, -260)))
    if stage >= 3:
        g.append(f'<circle cx="0" cy="-410" r="60" fill="#fff" {O}/>')
    if stage >= 5:
        if eyes:
            g.append(part("blink", f'<circle cx="-22" cy="-425" r="8" fill="{K}"/><circle cx="22" cy="-425" r="8" fill="{K}"/>', "50% 50%"))
        g.append({"carrot": f'<path d="M0 -412 L56 -400 L0 -392 Z" fill="#ff8a1f" {O4}/>', "big": f'<path d="M0 -418 L110 -400 L0 -386 Z" fill="#ff8a1f" {O4}/>',
                  "small": f'<circle cx="6" cy="-404" r="9" fill="#ff8a1f" {O4}/>'}[nose])
        dots = [(-26, -380), (-12, -372), (0, -370), (12, -372), (26, -380)] if mouth == "smile" else [(-26, -368), (-12, -376), (0, -378), (12, -376), (26, -368)]
        g.append("".join(f'<circle cx="{dx}" cy="{dy}" r="5" fill="{K}"/>' for dx, dy in dots))
    if stage >= 6:
        g.append(f'<rect x="-60" y="-480" width="120" height="22" rx="6" fill="#2b2b38" {O4}/><rect x="-40" y="-550" width="80" height="74" fill="#2b2b38" {O4}/><rect x="-40" y="-500" width="80" height="12" fill="#ef3b2c"/>')
    if stage >= 7:
        g.append(f'<path d="M-62 -360 Q0 -336 62 -360 L58 -340 Q0 -318 -58 -340 Z" fill="#ef3b2c" {O4}/>'
                 + part("tilt", f'<path d="M30 -340 L60 -250 L28 -256 Z" fill="#ef3b2c" {O4}/><path d="M38 -310 l14 -4 M44 -290 l14 -4" stroke="#fff" stroke-width="6"/>', "0% 0%")
                 + "".join(f'<path d="M{dx} -352 v18" stroke="#fff" stroke-width="7"/>' for dx in (-40, -10, 20)))
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(g) + '</g>'

def supplies(x, y):
    return (f'<g transform="translate({x} {y})">'
            f'<rect x="-210" y="-40" width="90" height="16" rx="5" fill="#2b2b38" {O4}/><rect x="-196" y="-90" width="62" height="54" fill="#2b2b38" {O4}/>'
            f'<path d="M-90 -20 Q-40 -50 20 -20 Q60 0 100 -20" fill="none" stroke="{K}" stroke-width="22"/><path d="M-90 -20 Q-40 -50 20 -20 Q60 0 100 -20" fill="none" stroke="#ef3b2c" stroke-width="14"/>'
            f'<path d="M130 -30 L210 -16 L130 -6 Z" fill="#ff8a1f" {O4}/>' + "".join(f'<circle cx="{dx}" cy="10" r="9" fill="{K}"/>' for dx in (-60, -36, -12, 12, 36))
            + f'<path d="M-200 30 L-100 20 M-80 34 L20 26" stroke="#7a4a22" stroke-width="9" stroke-linecap="round"/></g>')

P = {}
# cover: the finished snow person between the two friends
P["cover"] = svg("#dbe6f2", snowwood() + snowperson(300, 570, .9, 7) + kai(110, 590, .5, wave=True) + nina(500, 590, .5, expr="excited"))

# p3 what you need: a bottom, a middle, a top - and the supplies laid out on the snow
P["p3"] = svg("#dbe6f2", snowwood() + ball(140, 420, 70) + ball(300, 420, 52) + ball(430, 420, 38) + text(140, 262, "bottom", 30) + text(300, 302, "middle", 30) + text(430, 330, "top", 30)
    + supplies(300, 520))

# p4 first, roll up a big ball for the bottom
P["p4"] = svg("#dbe6f2", snowwood() + ball(300, 570, 120, True) + kai(130, 590, .55) + nina(480, 590, .55, expr="excited")
    + f'<path d="M60 560 Q160 540 180 570" fill="none" stroke="#c9d9ea" stroke-width="14"/>')

# p5 second, a smaller ball for the middle
P["p5"] = svg("#dbe6f2", snowwood() + ball(150, 580, 110) + ball(400, 580, 80, True) + nina(530, 590, .5) + kai(270, 590, .5, expr="excited"))

# p6 third, a smaller ball still for the head
P["p6"] = svg("#dbe6f2", snowwood() + ball(130, 580, 100) + ball(330, 580, 72) + ball(480, 580, 50, True) + kai(530, 590, .45, expr="lookdown"))

# p7 fourth, the middle goes on the base, then the head on top
P["p7"] = svg("#dbe6f2", snowwood() + snowperson(280, 570, .85, 2) + part("bob", ball(470, 290, 50)) + f'<path d="M410 230 Q340 160 300 230" fill="none" stroke="#7c9cf0" stroke-width="8" stroke-dasharray="14 10"/>'
    + nina(470, 590, .55, wave=True, expr="excited"))

# p8 now you have a body, ready for details
P["p8"] = svg("#dbe6f2", snowwood() + snowperson(300, 570, .9, 3) + kai(110, 590, .5, expr="smile") + nina(490, 590, .5, expr="smile") + part("bob", text(300, 90, "?", 70, "#7c4dff")))

# p9 add stick arms, pebble eyes, a carrot nose and a pebble mouth
P["p9"] = svg("#dbe6f2", snowwood() + snowperson(300, 570, .9, 5) + kai(100, 590, .5, expr="happy")
    + f'<path d="M520 540 L560 548 L520 556 Z" fill="#ff8a1f" {O4}/>' + "".join(f'<circle cx="{x}" cy="560" r="8" fill="{K}"/>' for x in (470, 490)))

# p10 a big nose or a small one?  smiling or frowning?
P["p10"] = svg("#eef4ff", f'<rect width="600" height="600" fill="#eef4ff"/>' + f'<rect x="10" y="10" width="285" height="580" rx="20" fill="#dbe6f2" {O}/><rect x="305" y="10" width="285" height="580" rx="20" fill="#dbe6f2" {O}/>'
    + snowperson(152, 560, .55, 5, "big", "smile") + snowperson(447, 560, .55, 5, "small", "frown"))

# p11 then a hat on the head and a scarf around the neck
P["p11"] = svg("#dbe6f2", snowwood() + snowperson(300, 570, .9, 7) + nina(500, 590, .5, wave=True, expr="excited") + kai(100, 590, .5))

# p12 you made a snow person!  The friends hug it, and a little snow friend stands beside
P["p12"] = svg("#dbe6f2", snowwood() + snowperson(230, 570, .85, 7) + snowperson(430, 570, .45, 5, "small") + kai(80, 590, .48, expr="excited") + nina(530, 590, .46, wave=True, expr="excited")
    + heart(330, 120, .6))

save("how-to-make-a-snow-person", P)
